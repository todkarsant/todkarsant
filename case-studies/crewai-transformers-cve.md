# Mitigating GHSA-x9r9-c232-4q39 in crewAI's transformers Dependency

## Context

crewAI is a Python framework used by AI engineers to orchestrate fleets of autonomous AI agents. It supports local model inference through the `transformers` library (HuggingFace), which allows agents to run open-weight models without sending data to external APIs. As of late 2026, crewAI had over 61,000 GitHub stars and is used in production AI pipelines at scale.

## The Vulnerability

**CVE / Advisory:** GHSA-x9r9-c232-4q39  
**Affected versions:** `transformers < 5.17.0`

In the affected range, `transformers` loaded custom model code (the `custom_generate()` path) from a remote repository *before* the `trust_remote_code` check ran. The intended security contract was: set `trust_remote_code=False` → no remote code executes. The vulnerability broke this contract — remote code from a malicious model could execute even when the user explicitly did not consent to it.

The impact for crewAI users: any agent workflow that loaded an open-weight model from a hub (a common crewAI pattern) could be exploited if the model's author had pushed malicious `modeling_*.py` code.

## Root Cause

The `AutoModel.from_pretrained()` call in older transformers resolved the custom-model Python file path and partially executed module loading logic before the `trust_remote_code` guard. The fix in 5.17.0 moved the check to gate all custom-code loading paths, not just the final execution step.

## The Fix

**Before (`pyproject.toml`):**
```toml
transformers>=5.4.0
```

**After:**
```toml
transformers>=5.17.0; python_version >= '3.10'
```

The PR also regenerated `uv.lock`, which resolved `transformers` to `5.20.2` on Python < 3.11 and `5.24.1` on 3.11+, with matching `huggingface-hub`, `tokenizers`, and `safetensors` pins.

## Design Trade-offs

| Option | Trade-off |
|--------|-----------|
| Pin to exact version (`==5.17.0`) | Too restrictive — blocks patch releases and forces lock-file churn |
| `>=5.17.0` floor (chosen) | Minimal change — picks up the fix while letting users take newer patch/minor releases |
| `>=5.17.0,<6.0` | Would need revisiting at every major bump; not standard for this repo |

## Outcome

The PR was closed on 2026-12-04 without a merge commit. However, inspection of the upstream `pyproject.toml` on the same date shows the fix is now present in `main`:

```toml
# transformers <5.17.0 has GHSA-x9r9-c232-4q39 (custom_generate fetched before trust_remote_code check); force 5.17.0+.
transformers>=5.17.0; python_version >= '3.10'
```

The fix and the comment wording closely match the PR. The maintainers applied the same remediation.

## What Changed

| File | Change |
|------|--------|
| `pyproject.toml` | `transformers` floor bumped from `5.4.0` → `5.17.0` |
| `uv.lock` | Regenerated; `transformers` resolves to 5.20.2 / 5.24.1 depending on Python version |

## Lessons

Security dependency bumps in widely-used AI frameworks move fast — concurrent contributions are common. The right approach is to file the PR immediately when a CVE is identified, document the advisory clearly in the commit message and PR body, and move on. The fix landing means users are protected regardless of attribution.
