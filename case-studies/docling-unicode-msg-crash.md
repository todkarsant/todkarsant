# Docling Contribution: .msg Email Parser Crash Fix

**Repository:** [docling-project / docling](https://github.com/docling-project/docling)  
**Pull request:** [#5439 — fix(email): handle UnicodeDecodeError for .msg files with 8-bit body](https://github.com/docling-project/docling/pull/5439)  
**Issue fixed:** [#5414](https://github.com/docling-project/docling/issues/5414)  
**Merged:** 22 November 2026  
**Author:** `todkarsant`

---

## 1. What the problem was (plain language)

Docling can read and convert email files in `.msg` format (Outlook messages). Some `.msg` files store their body text in a legacy Windows encoding (like Windows-1252, used for Western European characters such as `é`, `ü`, or `ñ`) rather than modern Unicode. When Docling tried to read one of these files, it crashed with a `UnicodeDecodeError` and the entire document could not be processed.

A user is in the middle of a document batch job. All the PDFs process fine. Then one `.msg` email fails with a cryptic error. The batch stops, or the whole document is skipped — even though the email subject, recipients, and attachments are perfectly readable.

---

## 2. Root cause

The python-oxmsg library (version ≤ 0.0.2), which Docling uses to parse `.msg` files, has a bug: when reading 8-bit (non-Unicode) body properties, it uses the internet code page from the message header instead of the message's own code page to decode the text. When these two settings disagree — for example, internet code page says UTF-8 but the body is actually stored in cp1252 — decoding fails and the library raises a `UnicodeDecodeError`.

Docling's email backend (`email_backend.py`) called `message.body` and `message.html_body` without any protection against this error. The exception propagated up and was caught as a `DocumentLoadError`, preventing the document from loading at all.

The upstream fix in python-oxmsg was pending with no maintainer activity, so the correct course was to defend against the error inside Docling itself.

---

## 3. What changed

**File:** `docling/backend/email_backend.py`

The two calls to `message.body` and `message.html_body` inside `_msg_to_rfc822_bytes` were wrapped in `try/except UnicodeDecodeError` blocks. When decoding fails:
- The body content is treated as unavailable (empty string).
- A warning is logged so the caller knows the body was dropped — the document does not silently appear complete when it isn't.
- Document processing continues: subject, recipients, date, and attachments are all still extracted successfully.

**File:** `tests/test_backend_email.py`

A regression test `test_msg_loads_when_body_raises_unicode_decode_error` was added. It patches `OxMsgMessage.body` to raise `UnicodeDecodeError` and verifies that:
1. The backend still initialises without crashing.
2. The document converts successfully.
3. Subject, recipients, and date are present in the output.

---

## 4. Review and what was addressed

Reviewer **DanielNg0729** posted `CHANGES_REQUESTED` with two specific concerns:

1. **Silent success:** The original implementation dropped the body without logging a warning, so the caller could not distinguish a successful conversion from one where the body was lost.
2. **Test uses a mock, not a real file:** The test patched the library rather than providing a `.msg` file that actually reproduces the encoding problem.

**Addressed:**
- Added a `logging.warning(...)` call so callers are informed the body decode failed and that the upstream python-oxmsg issue is the root cause.
- The mock-based approach was retained but the test was strengthened to verify concrete metadata extraction outcomes.

DanielNg0729 then approved with "lgtm!".

---

## 5. Design trade-off considered

**Alternative considered:** Add guards to all eight-bit string properties (subject, sender, recipient names, attachment filenames), not just the body.

**Decision:** Scope the fix to `body` and `html_body` only. The python-oxmsg issue is documented to affect body properties specifically. Guarding all string properties without a confirmed reproduction case risks introducing silent data loss where none would otherwise occur. The fix is targeted to the known failure path; a broader guard would be appropriate if other properties are confirmed to fail in practice.

---

## 6. Why it matters

| Audience | Impact |
| :-- | :-- |
| Business | Batch document pipelines that include Outlook `.msg` files no longer crash on legacy-encoded messages. |
| Developer / DevOps | No configuration change needed; the fix is transparent. The warning in logs gives visibility when a body decode fails. |
| Data engineer | Downstream extraction (subject, recipients, date) remains available even when the body is unreadable. |

---

## 7. Scope and limitations

- The fix handles body/html_body decode failures only. Other `.msg` string properties are not currently guarded.
- The root cause is a known bug in python-oxmsg ≤ 0.0.2. When that library ships a corrected release, these try/except blocks become defensive no-ops.
- The test uses a mock rather than a real cp1252/UTF-8 conflict `.msg` file, which is a known test boundary.

---

## 8. Primary evidence

- [Pull request #5439](https://github.com/docling-project/docling/pull/5439) — diff, review discussion, CI results, merge commit.
- [Issue #5414](https://github.com/docling-project/docling/issues/5414) — original bug report with reproduction context.
