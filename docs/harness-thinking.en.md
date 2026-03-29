# Harness Thinking

GitHub supports Mermaid diagrams in Markdown, so this document uses a diagram to show how the pipeline stays reliable across reruns and failures.

## Harness Model

```mermaid
flowchart TD
    Source[Source Video] --> Hash[Source Hash]
    Hash --> Skip{Manifest Matches?}
    Skip -- Yes --> Reuse[Skip Existing Job]
    Skip -- No --> Transcribe[Transcribe Video]
    Transcribe --> Original[segments.original.json]
    Original --> Translate[Translate Segments]
    Translate --> Translated[segments.translated.json]
    Translated --> Render[Render Bilingual SRT]
    Render --> Subtitle[video.bilingual.srt]
    Subtitle --> Validate[Format and Output Checks]
    Validate --> Manifest[manifest.json]
    Manifest --> NextRun[Safer Next Run]
```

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

The project does not try to prove subtitle quality automatically. Instead, it validates the parts software can own well:

- ordering
- non-empty content
- stable formatting
- expected output files

### Replaceable dependencies

The translation stage is intentionally abstracted behind a provider boundary. External APIs change frequently; the pipeline should not need a structural rewrite every time the backend changes.

## Why It Matters

Without a harness mindset, media pipelines become fragile: reruns are expensive, bugs are hard to inspect, and "it worked once" becomes the only confidence signal. Harnesses turn ad-hoc automation into maintainable tooling.
