# AWS AgentCore Samples: Remove Stale memory_observability.py Documentation

**Repository:** [awslabs / agentcore-samples](https://github.com/awslabs/agentcore-samples)  
**Pull request:** [#2458](https://github.com/awslabs/agentcore-samples/pull/2458)  
**Merged:** 16 December 2026  
**Author:** `todkarsant`

---

## 1. The problem

The observability README documented a `memory_observability.py` script (table row, paragraph, run commands, code sample, full section) but that file did not exist in the repository. Any developer following the README would run `python memory_observability.py` and immediately hit `No such file or directory`. The mismatch was first reported in agentcore-samples#2285.

## 2. Root cause

The README was written alongside a planned script that was never committed (or was removed without updating docs). A `find` and GitHub search both confirmed zero matches for the filename across the entire repo.

## 3. What changed

**File:** `01-features/06-observe-evaluate-optimize-your-agent/01-observe/README.md`

- Removed the `memory_observability.py` row from the Samples table
- Removed the paragraph reference below the table
- Removed the entire "memory + observability" section (run commands, code, description)
- Preserved the two official AgentCore memory documentation links in Additional Resources

Pure documentation deletion — no code, no logic changes.

## 4. Review

Reviewer **wilmatos** approved with no change requests. Merged 2026-12-16 (11 days after PR open).

## 5. Impact

Developers following the observe/evaluate/optimize workflow as a first step toward operational readiness would hit a broken command on the memory+observability path, creating a poor first impression in a samples repo whose purpose is to accelerate adoption.
