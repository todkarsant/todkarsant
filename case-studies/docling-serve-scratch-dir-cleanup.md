# Docling Serve Contribution: Scratch Directory Cleanup Logic Fix

**Repository:** [docling-project / docling-serve](https://github.com/docling-project/docling-serve)  
**Pull request:** [#790 — fix(lifespan): invert scratch directory cleanup condition](https://github.com/docling-project/docling-serve/pull/790)  
**Merged:** 26 November 2026  
**Author:** `todkarsant`

---

## 1. What the problem was (plain language)

Docling Serve processes documents in a temporary working directory called the scratch directory. There are two cases:

- **Auto mode:** The server creates a temporary directory itself under `/tmp`. When the server shuts down, this directory should be deleted — it was created by the server and is no longer needed.
- **User-specified mode:** An operator sets an explicit `scratch_path` in the config pointing to their own directory. When the server shuts down, this directory should be left alone — the user chose it and may want to inspect the files or reuse it.

The cleanup condition was inverted. The server was doing the exact opposite of what it should: **deleting the user's directory on shutdown and leaking the auto-created temp directory on every restart.**

---

## 2. Root cause

In `app.py`, the cleanup block during the lifespan shutdown phase:

```python
# Bug: condition is inverted
if docling_serve_settings.scratch_path is not None:
    shutil.rmtree(scratch_path)
```

The comment directly above this line reads: *"Remove scratch directory in case it was a tempfile."* The intent is unambiguous. The condition should check whether `scratch_path` is **None** (meaning the server auto-created it) — but it checks `is not None` instead, triggering cleanup precisely when the user set an explicit path.

---

## 3. What changed

**File:** `app.py`

```python
# Before — deletes user directory, leaks temp directory
if docling_serve_settings.scratch_path is not None:
    shutil.rmtree(scratch_path)

# After — deletes temp directory, preserves user directory
if docling_serve_settings.scratch_path is None:
    shutil.rmtree(scratch_path)
```

One character change: `is not None` → `is None`.

---

## 4. Review

Reviewer **dolfim-ibm** approved with "lgtm" with no change requests.

---

## 5. Why the bug existed

The variable `scratch_path` (the runtime path, possibly auto-generated) and `docling_serve_settings.scratch_path` (the config value, possibly None) are two different things. The condition checks the settings value to infer whether the runtime path was auto-generated, which is correct — but the boolean sense was flipped.

This class of bug — an inverted boolean guard — is easy to introduce because both conditions compile and run without errors. The error is only observable at runtime: a container restart leaks disk space, and a user with an explicit `scratch_path` loses their directory.

---

## 6. Why it matters

| Audience | Impact |
| :-- | :-- |
| Business | In container or Kubernetes deployments where `scratch_path` is unset, every server restart previously leaked a directory under `/tmp`. Over many restarts this fills disk space. |
| Operations / DevOps | Operators who set `scratch_path` to a persistent volume no longer lose their scratch directory on a graceful shutdown. |
| Developer | The fix is a one-line inversion that matches the stated intent in the comment directly above the condition. |

---

## 7. Scope and limitations

- Only the lifespan shutdown path is affected. The creation logic is unchanged.
- No test was added for this specific fix because the lifespan event is integration-tested at a higher level and the behaviour change is a startup/shutdown side effect that is hard to unit-test without a running server instance.

---

## 8. Primary evidence

- [Pull request #790](https://github.com/docling-project/docling-serve/pull/790) — diff, review, merge commit.
