"""Scout target repos for new unclaimed issues suitable for contribution.

Runs on GitHub Actions every 4 hours. Fetches issues created in the last
6 hours, filters for unclaimed Python-relevant bugs, checks for competing
PRs, claim signals in comments, self-fix intent in the body, and scope.
Creates/updates a GitHub issue with prioritized results.
"""

import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

LOOKBACK_HOURS = 6
SCRIPT_DIR = Path(__file__).parent
TARGET_REPOS_FILE = SCRIPT_DIR / "target_repos.json"
SCOUT_ISSUE_TITLE = "[Scout] New unclaimed issues"

CLAIM_PHRASES = re.compile(
    r"(?i)(i['\u2019]?d like to (work on|take)|i['\u2019]?ll (submit|open|send) a pr"
    r"|i have a (fix|working|patch)|working on this|i can take this"
    r"|happy to (submit|open)|plan to submit|let me (take|work on)"
    r"|i['\u2019]?m (working|looking into) (this|it))",
)

SELF_FIX_PHRASES = re.compile(
    r"(?i)(i (already )?have a working|i (already )?have a (fix|patch|diff)"
    r"|i can open a pr|happy to open|i['\u2019]?ll open a pr"
    r"|candidate (fix|patch)|a focused patch can be proposed"
    r"|offered to open|i['\u2019]?ll submit)",
)

FEATURE_TITLE_RE = re.compile(r"(?i)^\[feat(ure)?\]|\[feature\s*request\]")
LARGE_BODY_THRESHOLD = 2000


def gh_api(endpoint, jq_filter=None):
    """Call gh api and return parsed JSON."""
    cmd = ["gh", "api", endpoint]
    if jq_filter:
        cmd += ["--jq", jq_filter]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        return None
    output = result.stdout.strip()
    if not output:
        return None
    try:
        return json.loads(output)
    except json.JSONDecodeError:
        return output


def fetch_recent_issues(owner, repo, since_iso):
    """Fetch open issues created after since_iso with no assignee."""
    endpoint = (
        f"repos/{owner}/{repo}/issues"
        f"?state=open&sort=created&direction=desc&per_page=20&since={since_iso}"
    )
    jq = (
        '[.[] | select(.pull_request == null and .assignee == null) '
        '| {number, title, labels: [.labels[].name], comments, '
        'created_at, user: .user.login, html_url: .html_url, '
        'body: .body[:3000]}]'
    )
    return gh_api(endpoint, jq) or []


def has_competing_pr(owner, repo, issue_number):
    """Check if any open PR references this issue number."""
    endpoint = f"repos/{owner}/{repo}/pulls?state=open&per_page=30"
    jq = f'[.[] | select(.body != null and (.body | test("#{issue_number}"))) | .number]'
    result = gh_api(endpoint, jq)
    if result and len(result) > 0:
        return True

    jq_title = f'[.[] | select(.title | test("#{issue_number}")) | .number]'
    result = gh_api(endpoint, jq_title)
    return bool(result and len(result) > 0)


def is_claimed_in_comments(owner, repo, issue_number):
    """Check if any non-bot commenter used claim language."""
    endpoint = (
        f"repos/{owner}/{repo}/issues/{issue_number}/comments"
        f"?per_page=5"
    )
    jq = '[.[] | {user: .user.login, body: .body[:500]}]'
    comments = gh_api(endpoint, jq)
    if not comments:
        return False
    for comment in comments:
        user = comment.get("user", "")
        if user.endswith("[bot]"):
            continue
        body = comment.get("body", "")
        if CLAIM_PHRASES.search(body):
            return True
    return False


def has_self_fix_intent(body):
    """Check if the issue reporter signals they plan to self-fix."""
    if not body:
        return False
    return bool(SELF_FIX_PHRASES.search(body))


def is_oversized_feature(title, body):
    """Check if this is a large feature proposal unlikely to be a single PR."""
    if not FEATURE_TITLE_RE.search(title):
        return False
    body_len = len(body) if body else 0
    return body_len > LARGE_BODY_THRESHOLD


def is_python_relevant(labels):
    """Check if the issue is likely Python-relevant based on labels."""
    skip_labels = {"javascript", "typescript", "go", "rust", "java", "c++", "ruby"}
    lower_labels = {l.lower() for l in labels}
    if lower_labels & skip_labels:
        return False
    return True


def compute_confidence(issue, competition):
    """Compute confidence level for an issue."""
    comments = issue.get("comments", 0)
    lower_labels = {l.lower() for l in issue.get("labels", [])}
    is_bug = bool(lower_labels & {"bug"})

    if competition == "hot":
        return "LOW"

    if is_bug and comments == 0:
        if competition == "slow":
            return "HIGH"
        return "HIGH"

    if comments == 0:
        if competition == "slow":
            return "HIGH"
        return "MEDIUM"

    return "LOW"


def scout_repo(owner, repo, since_iso, competition="normal"):
    """Scout a single repo for unclaimed issues."""
    issues = fetch_recent_issues(owner, repo, since_iso)
    if not issues:
        return []

    targets = []
    for issue in issues:
        if not is_python_relevant(issue.get("labels", [])):
            continue

        created = issue.get("created_at", "")
        if created < since_iso:
            continue

        body = issue.get("body", "")

        if has_self_fix_intent(body):
            print(f"    #{issue['number']}: skipped (self-fix intent)")
            continue

        if is_oversized_feature(issue.get("title", ""), body):
            print(f"    #{issue['number']}: skipped (oversized feature)")
            continue

        if has_competing_pr(owner, repo, issue["number"]):
            print(f"    #{issue['number']}: skipped (competing PR)")
            continue

        if issue.get("comments", 0) > 0:
            if is_claimed_in_comments(owner, repo, issue["number"]):
                print(f"    #{issue['number']}: skipped (claimed in comments)")
                continue

        confidence = compute_confidence(issue, competition)

        targets.append({
            "owner": owner,
            "repo": repo,
            "number": issue["number"],
            "title": issue["title"],
            "url": issue["html_url"],
            "labels": issue.get("labels", []),
            "comments": issue.get("comments", 0),
            "created_at": created,
            "user": issue.get("user", ""),
            "confidence": confidence,
            "competition": competition.upper(),
        })

    return targets


def build_issue_body(targets, scan_time):
    """Build the GitHub issue body from scouted targets."""
    if not targets:
        return f"No new unclaimed issues found in the last {LOOKBACK_HOURS} hours.\n\nScanned at {scan_time} UTC."

    conf_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    targets.sort(key=lambda t: (conf_order.get(t["confidence"], 9), t["created_at"]))

    lines = [
        f"**{len(targets)} new unclaimed issue(s)** found in the last {LOOKBACK_HOURS} hours.",
        f"Scanned at {scan_time} UTC.\n",
        "| Confidence | Repo | Issue | Title | Competition | Comments |",
        "| :--------: | :--- | :---: | :---- | :---------: | :------: |",
    ]

    for t in targets:
        repo = f"`{t['owner']}/{t['repo']}`"
        issue_link = f"[#{t['number']}]({t['url']})"
        conf_badge = {"HIGH": "\u2705", "MEDIUM": "\u26a0\ufe0f", "LOW": "\u274c"}.get(t["confidence"], "")
        lines.append(
            f"| {conf_badge} {t['confidence']} | {repo} | {issue_link} | {t['title']} | {t['competition']} | {t['comments']} |"
        )

    lines.append(
        f"\n**Legend:** \u2705 HIGH = bug, 0 comments, slow repo | "
        f"\u26a0\ufe0f MEDIUM = enhancement or normal repo | "
        f"\u274c LOW = hot repo or has comments"
    )
    lines.append(f"\n---\n*Auto-generated by issue-scout workflow.*")
    return "\n".join(lines)


def find_existing_scout_issue():
    """Find the most recent open scout issue."""
    endpoint = (
        "repos/todkarsant/todkarsant/issues"
        "?state=open&creator=github-actions[bot]&per_page=5"
    )
    jq = f'[.[] | select(.title | startswith("{SCOUT_ISSUE_TITLE}")) | .number][0]'
    result = gh_api(endpoint, jq)
    if result and isinstance(result, int):
        return result

    endpoint_self = (
        "repos/todkarsant/todkarsant/issues"
        "?state=open&creator=todkarsant&per_page=10"
    )
    jq_self = f'[.[] | select(.title | startswith("{SCOUT_ISSUE_TITLE}")) | .number][0]'
    result = gh_api(endpoint_self, jq_self)
    if result and isinstance(result, int):
        return result

    return None


def create_or_update_issue(body, scan_date):
    """Create or update the scout issue."""
    title = f"{SCOUT_ISSUE_TITLE} \u2014 {scan_date}"
    existing = find_existing_scout_issue()

    if existing:
        subprocess.run(
            ["gh", "api", f"repos/todkarsant/todkarsant/issues/{existing}",
             "-X", "PATCH", "-f", f"body={body}", "-f", f"title={title}"],
            capture_output=True, text=True, timeout=30,
        )
        print(f"Updated existing scout issue #{existing}")
    else:
        result = subprocess.run(
            ["gh", "api", "repos/todkarsant/todkarsant/issues",
             "-f", f"title={title}", "-f", f"body={body}"],
            capture_output=True, text=True, timeout=30,
        )
        if result.returncode != 0:
            print(f"Failed to create issue: {result.stderr}")
        else:
            print(f"Created new scout issue")


def main():
    with open(TARGET_REPOS_FILE) as f:
        repos = json.load(f)

    since = datetime.now(timezone.utc) - timedelta(hours=LOOKBACK_HOURS)
    since_iso = since.strftime("%Y-%m-%dT%H:%M:%SZ")
    scan_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    scan_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    print(f"Scanning {len(repos)} repos for issues since {since_iso}...")

    all_targets = []
    for repo_def in repos:
        owner = repo_def["owner"]
        repo = repo_def["repo"]
        competition = repo_def.get("competition", "normal")
        try:
            targets = scout_repo(owner, repo, since_iso, competition)
            if targets:
                print(f"  {owner}/{repo}: {len(targets)} unclaimed issue(s)")
                all_targets.extend(targets)
            else:
                print(f"  {owner}/{repo}: no new issues")
        except Exception as e:
            print(f"  {owner}/{repo}: error - {e}")

    body = build_issue_body(all_targets, scan_time)

    if all_targets:
        create_or_update_issue(body, scan_date)
    else:
        print("No new unclaimed issues found. Skipping issue creation.")

    print(f"\nDone. {len(all_targets)} total target(s) found.")


if __name__ == "__main__":
    main()
