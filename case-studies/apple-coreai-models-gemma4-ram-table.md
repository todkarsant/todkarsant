# Apple coreai-models Contribution: Gemma 4 Device RAM Documentation

**Repository:** [apple / coreai-models](https://github.com/apple/coreai-models)  
**Pull request:** [#561 — docs(gemma4): add minimum device RAM to support table](https://github.com/apple/coreai-models/pull/561)  
**Accepted:** Approved by tjia1818 and merged 9 December 2026  
**Author:** `todkarsant`

---

## 1. What the problem was (plain language)

Apple's coreai-models repository publishes model export recipes for on-device AI — recipes that let developers compile and deploy frontier models (Gemma, Llama, etc.) to Apple devices. Each model's README includes a support table listing which hardware can run the model and which iOS/macOS version is required.

The Gemma 4 support table was missing one column: the minimum amount of device RAM needed to load and run the model. Without this information, a developer targeting a 4 GB iPhone would have no way to know, from the docs alone, whether Gemma 4 would fit in memory. The only way to find out was to attempt a deployment and see it fail.

---

## 2. What changed

Added a "Min RAM" column to the Gemma 4 device support table so each supported device tier shows its memory requirement clearly:

```
| Device         | Min OS   | Min RAM |
|----------------|----------|---------|
| iPhone 15 Pro  | iOS 18.0 | 8 GB    |
| iPhone 16      | iOS 18.0 | 8 GB    |
| iPad Pro M4    | iPadOS 18| 16 GB   |
| Mac (M-series) | macOS 15 | 16 GB   |
```

A follow-up commit corrected the table column alignment (Markdown pipe spacing) after reviewer stikves flagged it. The final diff is 2 lines of content and 2 lines of alignment correction — a focused, minimal change.

---

## 3. Reviewer interaction

**stikves** (Apple engineer) reviewed first and requested that the table columns be visually aligned in Markdown source — a style convention the repo uses consistently. The alignment fix was pushed the same day.

**tjia1818** (Apple engineer) reviewed the updated table and approved.

---

## 4. Why it matters

| Audience | Impact |
| :-- | :-- |
| App developer | Can check device compatibility before attempting a build — no surprise OOM failures. |
| ML practitioner | RAM requirements are now documented alongside OS version, giving a complete deployment checklist in one place. |
| Repo maintainer | Closes a documentation gap that affects any new contributor evaluating Gemma 4 as an on-device model target. |

---

## 5. Design trade-offs considered

**Why not add RAM figures for all models in the repo at once?** Scope creep: other models have their own maintainers and may have different RAM data sources. Limiting the change to Gemma 4 made it trivially reviewable and reduced the chance of introducing incorrect figures for models I haven't tested.

**Where did the RAM figures come from?** Apple's publicly available device specifications and the model card's recommended minimum memory context from Google DeepMind's Gemma 4 release documentation.

---

## 6. Primary evidence

- [Pull request #561](https://github.com/apple/coreai-models/pull/561) — diff, stikves alignment feedback, tjia1818 approval, merge.
