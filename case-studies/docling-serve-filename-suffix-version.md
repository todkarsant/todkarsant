# Docling Serve Contribution: Fallback Filename and Version Typo Fix

**Repository:** [docling-project / docling-serve](https://github.com/docling-project/docling-serve)  
**Pull request:** [#789 — fix: correct fallback filename suffix and version response typo](https://github.com/docling-project/docling-serve/pull/789)  
**Merged:** 26 November 2026  
**Author:** `todkarsant`

---

## 1. What the problems were (plain language)

**Bug 1 — Wrong filename for single-file uploads**

When a client uploads a single file without providing a filename, docling-serve generates a fallback name. The intent is `file.pdf` for one file and `file_0.pdf`, `file_1.pdf`, ... for multiple files. The logic always produced `file_0.pdf` for a single file, never `file.pdf`.

**Bug 2 — Typo in the `/version` API response**

The `GET /version` endpoint returns a JSON object describing the server. One key was misspelled as `"plaform"` instead of `"platform"`, breaking any client that tried to read the platform field by name.

---

## 2. Root cause

**Bug 1:** The suffix decision used `len(file_sources)` as the counter. The variable `file_sources` is the list being populated inside the same loop iteration — items are appended after the check runs. So `len(file_sources)` is always 0 at the moment the check executes, making every upload look like a single-file upload and suppressing the numeric suffix. The correct variable to check is `len(files)`, the input list of uploaded files.

**Bug 2:** A simple typo `"plaform"` in a dictionary literal in `helper_functions.py`. No logic error; just a misspelled key.

---

## 3. What changed

**File:** `app.py`

```python
# Before — file_sources is always 0 at this point
suffix = f"_{len(file_sources)}" if len(file_sources) > 0 else ""

# After — files is the input list; count is correct
suffix = f"_{len(files)}" if len(files) > 1 else ""
```

Note: the condition also changed from `> 0` to `> 1`. A single-file upload (`len(files) == 1`) produces no suffix; two or more files get numeric suffixes starting at 0.

**File:** `helper_functions.py`

```python
# Before
"plaform": platform.system()

# After
"platform": platform.system()
```

---

## 4. Review

Reviewer **dolfim-ibm** approved with "lgtm" with no change requests. No iterations needed.

---

## 5. Design trade-off considered

The filename suffix logic could have been redesigned more broadly (e.g. using the original uploaded filename when available). The fix was kept minimal: change only the counter variable and condition, so the existing naming convention is preserved and no unrelated behaviour changes.

---

## 6. Why it matters

| Audience | Impact |
| :-- | :-- |
| Business | Documents exported from the API now have predictable, correct filenames. Single-file uploads produce `file.pdf`, not `file_0.pdf`. |
| Developer | The `/version` API response is reliable. Any integration reading `platform` by key no longer silently receives `None` or throws a `KeyError`. |
| DevOps / QA | These are silent data bugs — no crash, just wrong values. Easy to miss in testing but noticeable in downstream file handling or monitoring scripts. |

---

## 7. Scope and limitations

- Both fixes are isolated to their respective files and have no interaction.
- The filename fallback only affects uploads where the client does not supply a filename.
- If the client provides an explicit filename, neither code path is exercised.

---

## 8. Primary evidence

- [Pull request #789](https://github.com/docling-project/docling-serve/pull/789) — diff, review, merge commit.
