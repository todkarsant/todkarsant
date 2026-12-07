# Qualcomm AIMET Contribution: ONNX Export Encoding Assignment Order Fix

**Repository:** [qualcomm / aimet](https://github.com/qualcomm/aimet)  
**Pull request:** [#4153 — fix(export): preserve graph order for input encoding assignment](https://github.com/qualcomm/aimet/pull/4153)  
**Issue fixed:** [#4141](https://github.com/qualcomm/aimet/issues/4141)  
**Accepted:** Cherry-picked by maintainer abhikhobare on 5 December 2026  
**Author:** `todkarsant`

---

## 1. What the problem was (plain language)

AIMET (AI Model Efficiency Toolkit) is Qualcomm's tool for quantising neural networks — converting models from 32-bit floating point to 8-bit integers so they run faster and use less memory on device. During this process, AIMET assigns quantisation parameters (called encodings: scale and zero-point) to each tensor in the model.

When exporting a quantised model to ONNX format with the direct export path (`EXPORT_TO_ONNX_DIRECT = True`), the encoding for one tensor could be assigned to the wrong tensor. The result was a model where quantisation parameters were scrambled: the data input might receive the encoding intended for the indices input, or vice versa. The exported ONNX model would then produce incorrect numerical results at inference time — wrong outputs, without any error or warning.

---

## 2. Root cause

In `_get_layer_input_tensors`, the function that gathers the input tensors for each layer, one intermediate variable was built as a Python `set()`:

```python
start_op_names = set()
for op_name in op_names:
    start_op_names.add(op_name)
```

Python sets do not preserve insertion order. The iteration order of a set is determined by the hash seed (`PYTHONHASHSEED`), which varies between Python processes and even between runs in the same process. When `start_op_names` was later converted to a list and used to build `input_tensors`, the ordering of the resulting list was non-deterministic.

This list was then `zip`'d with `input_encodings` by index position:

```python
for tensor, encoding in zip(input_tensors, input_encodings):
    tensor.encoding = encoding
```

Pairing by index without guaranteed order means: on some runs the first encoding lands on the correct tensor; on other runs it lands on a different one. For modules that expand to many ONNX ops (like ScatterND, which may expand to ~40 ops), the chance of a scrambled assignment is high.

---

## 3. What changed

**File:** `aimet_torch/onnx_utils.py` (the `_get_layer_input_tensors` function)

```python
# Before — set iteration order is non-deterministic
start_op_names = set()
for op_name in op_names:
    start_op_names.add(op_name)

# After — list preserves graph order; set is used only for deduplication
seen = set()
start_op_names = []
for op_name in op_names:
    if op_name not in seen:
        seen.add(op_name)
        start_op_names.append(op_name)
```

The fix uses the same `list + dedup set` pattern already used on the output side of the same file in `find_op_names_for_layer` (lines 1527–1546). The change is minimal and matches the existing convention in the codebase.

---

## 4. Maintainer response

Maintainer **abhikhobare** acknowledged the fix and confirmed acceptance:

> "Apologies for the slight delay. Thanks a lot for your contributions @todkarsant. And congratulations on your first contribution. This has now been merged."

The PR was cherry-picked into the main branch rather than merged through GitHub's standard button.

---

## 5. Design trade-offs considered

**Why not sort the names?** Sorting by name would be deterministic but would impose alphabetical order, which may not match graph topological order. Graph order is semantically correct for this use case; alphabetical order is an arbitrary substitute that could introduce different mismatches.

**Why not rewrite the loop more extensively?** The function had additional logic around the set that was retained unchanged. The smallest surgical fix — replacing `set()` with `list + dedup set` — minimises the diff and reduces review risk. The pattern directly mirrors the existing output-side implementation in the same file.

---

## 6. Why it matters

| Audience | Impact |
| :-- | :-- |
| Business | Quantised ONNX models exported for on-device deployment no longer have silently scrambled quantisation parameters. Incorrect model outputs in production are avoided. |
| ML engineer | ONNX export results are now deterministic regardless of `PYTHONHASHSEED`. Reproducibility across export runs is restored. |
| Compiler / runtime engineer | The quantisation encodings match the graph topology, which is a prerequisite for correct downstream compilation by Qualcomm's on-device runtime. |

---

## 7. Scope and limitations

- The fix applies only to the direct ONNX export path (`EXPORT_TO_ONNX_DIRECT = True`).
- The non-direct export path uses a different code path and is not affected.
- The issue is most likely to manifest in modules that expand to many ONNX ops with multiple inputs of the same type (e.g. ScatterND, Gather). Simpler modules with two clearly distinct inputs are less likely to produce an observable difference.

---

## 8. Primary evidence

- [Pull request #4153](https://github.com/qualcomm/aimet/pull/4153) — diff, review, cherry-pick acknowledgement.
- [Issue #4141](https://github.com/qualcomm/aimet/issues/4141) — original bug report with code context.
