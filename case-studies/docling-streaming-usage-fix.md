# Fixing Missing Token Usage in Docling Streaming VLM Requests

**Repo:** docling-project/docling  
**PR:** [#5736](https://github.com/docling-project/docling/pull/5736)  
**Merged:** 2026-12-30 by DanielNg0729  
**Issue:** [#5735](https://github.com/docling-project/docling/issues/5735)

---

## Architecture Context

Docling converts documents (PDF, Office, HTML, email) into a unified format for AI pipelines. For pages containing images or complex layouts, it delegates to Vision Language Models (VLMs) via `api_image_request_streaming` in `docling/utils/api_image_request.py`. This function sends pages to any OpenAI-compatible endpoint and streams back the structured content — it is the core inference path for all layout-aware document conversion.

Token usage tracking flows from the final SSE chunk emitted by the server when `stream_options: {include_usage: true}` is present in the request payload. The existing IndexError handler already skipped empty `choices` lists (which that final chunk has), so the usage extraction code after it was wired correctly — the payload just never asked for it.

## Root Cause

`api_image_request_streaming` built the streaming payload as:

```python
payload = {"messages": messages, "stream": True, **params}
```

No `stream_options` key was included. The OpenAI streaming API only emits the final usage chunk when `stream_options: {include_usage: true}` is explicitly requested. Without it, the server never sends usage data, so token counts remained `None`/`0` for every streaming call — affecting cost tracking, rate-limit planning, and any downstream consumer that depended on usage metadata.

## Design Trade-offs

Three approaches were considered:

1. **Always inject `stream_options`** — simple, but breaks servers that reject unknown OpenAI-extension fields with HTTP 400 (some LM Studio and proxy deployments).
2. **User-opt-in flag** — adds API surface and breaks existing callers.
3. **Default-on with opt-out** — inject `include_usage: true` by default; callers can pass `stream_options=None` to suppress the field entirely, or a dict to override individual keys.

Option 3 was chosen: it makes the common case work without configuration while giving operators running non-compliant servers an escape hatch.

The merge logic was extracted into a module-level `_stream_options_payload` helper (commit refactor step) after a ruff C901 complexity check flagged the in-line `if/elif` branches — bringing `api_image_request_streaming` from complexity 32 to 29.

## Implementation

**`docling/utils/api_image_request.py`** — `_stream_options_payload` helper:

```python
_STREAM_OPTIONS_SENTINEL = object()

def _stream_options_payload(caller_opts=_STREAM_OPTIONS_SENTINEL):
    if caller_opts is None:
        return {}                          # caller wants the field omitted entirely
    base = {"include_usage": True}
    if caller_opts is not _STREAM_OPTIONS_SENTINEL:
        base.update(caller_opts)          # caller dict wins on conflicts
    return {"stream_options": base}
```

Called in the payload construction:

```python
payload = {
    "messages": messages,
    "stream": True,
    **_stream_options_payload(params.pop("stream_options", _STREAM_OPTIONS_SENTINEL)),
    **params,
}
```

## Tests Added

**`tests/test_api_image_request.py`** — two new test functions:

- `test_streaming_request_includes_usage_option` — asserts `stream_options: {include_usage: true}` is present in the sent JSON body when no override is supplied.
- `test_streaming_request_suppresses_stream_options_on_none` — asserts the field is absent when `stream_options=None` is passed, verifying the escape hatch.

Both use the existing `respx` / `httpx.Response` mock pattern already in the file.

## Review Journey

The PR went through four rebase cycles (upstream was actively developed during the review period) and one complexity fix after a `ruff --select C901` lint failure caught by the reviewer (DanielNg0729). A DCO sign-off remediation commit was required because the refactor commit was pushed without `--signoff`. The fix demonstrates that DCO remediation commits (`git commit --allow-empty -s -m "DCO Remediation..."`) are a clean path that avoids force-pushing when a repo supports them.

## What Changed

| File | Change |
|------|--------|
| `docling/utils/api_image_request.py` | +29 lines: `_stream_options_payload` helper + integration at payload construction site |
| `tests/test_api_image_request.py` | +43 lines: two regression tests for include_usage default and None-suppression |
