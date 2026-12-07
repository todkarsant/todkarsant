# Qualcomm AI Hub Models Contribution: Machine-Readable CLI Output

**Repository:** [qualcomm / ai-hub-models](https://github.com/qualcomm/ai-hub-models)  
**Pull request:** [#377 — feat(cli): add --json output to catalog and inspection commands](https://github.com/qualcomm/ai-hub-models/pull/377)  
**Issue closed:** [#352](https://github.com/qualcomm/ai-hub-models/issues/352)  
**Accepted:** Cherry-picked as commit `89a03fbe` by maintainer kory on 2 December 2026  
**Author:** `todkarsant`

---

## 1. What the problem was (plain language)

The Qualcomm AI Hub Models CLI lets developers browse the catalog of optimised models, list supported devices and chipsets, inspect performance benchmarks, and get model metadata. All of these commands produced formatted table output designed for a human reader.

There was no way to get structured output for scripting. If a developer wanted to write a script that filtered models by a property, integrated the catalog into a CI pipeline, or fed results into another tool, they had to parse the human-readable table — fragile work that breaks when column widths or formatting changes.

---

## 2. What changed

A `--json` flag was added to six CLI commands: `models`, `devices`, `chipsets`, `perf`, `numerics`, and `info`.

When `--json` is passed:
- Output is emitted as a single valid JSON document on stdout.
- Protobuf messages are serialised using `google.protobuf.json_format.MessageToDict`, which produces consistent, field-named output.
- No table borders, metric footers, or upgrade notices appear — only the data.
- Empty results produce valid JSON (`[]` or `{}`).
- Existing human-readable table output is the default; `--json` is strictly opt-in.

**Files changed:**
- `args.py` — Added a shared `add_json_arg(parser)` helper so the `--json` argument is defined once and registered consistently across all six commands, avoiding drift.
- `cli.py` — Each `_run_*` function gained an early-return JSON branch that uses `MessageToDict` and `json.dumps`.

---

## 3. Test plan from the PR

The PR description included a checklist confirming that `--json` on each command produces valid JSON (array or object as appropriate) and that filters still work correctly in JSON mode. Empty results produce `[]` or `{}` rather than an error or empty output.

---

## 4. Maintainer response

Maintainer **kory** acknowledged the contribution directly:

> "Thank you! We merged a PR derived from your change here: [89a03fbe](https://github.com/qualcomm/ai-hub-models/commit/89a03fbe61f81088ff1415c645c667ff0341afb3)"

The PR was not merged through GitHub's standard button — kory cherry-picked the change into the main branch, which is a common pattern in projects with internal CI or release-gate requirements.

---

## 5. Design trade-offs considered

**Output format:** JSON was chosen over CSV or YAML because it is the most widely supported format for programmatic consumption, matches the protobuf MessageToDict output natively, and is what the issue requested.

**Shared helper vs. inline argument registration:** `add_json_arg(parser)` was introduced as a one-line shared helper rather than repeating the `parser.add_argument` call in each command's setup function. Six identical `add_argument` calls are a maintenance hazard; a shared helper makes the flag consistent and means any future change (help text, short flag) is made once.

**Default behaviour unchanged:** JSON output is opt-in. No existing script or user workflow is affected.

---

## 6. Why it matters

| Audience | Impact |
| :-- | :-- |
| Business | Enables automation of model catalog queries in CI/CD pipelines and integration tools without fragile table parsing. |
| Developer | Scripts can reliably access model metadata, performance numbers, and device compatibility in a stable JSON schema. |
| Data / MLOps engineer | Filtering, sorting, and feeding catalog data to other tooling becomes a standard `jq` or Python one-liner. |

---

## 7. Scope and limitations

- The `--json` flag is additive; it does not change the structure of the underlying data, only its presentation.
- The JSON schema is determined by protobuf field names via `MessageToDict`. Schema stability depends on upstream protobuf definition stability.
- The PR was cherry-picked, so the GitHub PR itself shows as closed rather than merged.

---

## 8. Primary evidence

- [Pull request #377](https://github.com/qualcomm/ai-hub-models/pull/377) — diff, review discussion, cherry-pick acknowledgement.
- [Issue #352](https://github.com/qualcomm/ai-hub-models/issues/352) — original feature request.
- [Cherry-pick commit 89a03fbe](https://github.com/qualcomm/ai-hub-models/commit/89a03fbe61f81088ff1415c645c667ff0341afb3) — the upstream commit that accepted the change.
