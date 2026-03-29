# Harness Thinking

## Definition

In this project, "harness" means the engineering guardrails around the pipeline, not only the unit tests. The goal is to make repeated runs understandable, debuggable, and safe.

## Core Ideas

### Source identity

Each job is tied to a source-file hash. This makes skip logic meaningful and prevents accidental reuse of stale outputs.

### Idempotent reruns

If the manifest and final subtitle file already match the current source hash, the pipeline can skip work instead of recomputing everything.

### Intermediate artifacts

The pipeline persists `segments.original.json` and `segments.translated.json`. These files make debugging much easier because they let you inspect what happened before the final SRT render.

### Focused validation

The project does not try to prove subtitle quality automatically. Instead, it validates the parts software can own well: ordering, non-empty content, stable formatting, and expected output files.

### Replaceable dependencies

The translation stage is intentionally abstracted behind a provider boundary. External APIs change frequently; the pipeline should not need a structural rewrite every time the backend changes.

## Why It Matters

Without a harness mindset, media pipelines become fragile: reruns are expensive, bugs are hard to inspect, and "it worked once" becomes the only confidence signal. Harnesses turn ad-hoc automation into maintainable tooling.
