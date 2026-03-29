# Architecture

GitHub supports Mermaid diagrams in Markdown, so this document uses diagrams plus short text instead of prose alone.

## System Overview

```mermaid
flowchart LR
    User[User CLI Input] --> CLI[subtitle_agent.cli]
    CLI --> Config[subtitle_agent.config]
    CLI --> Pipeline[subtitle_agent.pipeline]
    Pipeline --> Hash[Source Hash + Job Paths]
    CLI --> Transcription[subtitle_agent.transcription]
    Transcription --> Segments[Timestamped Segments]
    CLI --> Provider[Translation Provider]
    Provider --> Translated[Translated Segments]
    CLI --> Subtitles[subtitle_agent.subtitles]
    Segments --> Subtitles
    Translated --> Subtitles
    Subtitles --> SRT[Bilingual SRT]
    Pipeline --> Manifest[manifest.json]
    CLI --> Samples[Sample Cues]
```

The repository is a CLI-first subtitle pipeline. The CLI coordinates configuration, job construction, transcription, translation, subtitle rendering, and final reporting.

## Runtime Flow

```mermaid
sequenceDiagram
    participant U as User
    participant C as CLI
    participant P as Pipeline
    participant T as Transcription
    participant R as Translation Provider
    participant S as Subtitle Renderer

    U->>C: Run with --input <video>
    C->>P: build_job(source_path, output_root)
    P-->>C: job metadata + target paths
    C->>P: should_skip_job(job)
    alt existing manifest matches source hash
        P-->>C: skip
        C-->>U: skipped result
    else not processed yet
        C->>T: transcribe_video(source_path)
        T-->>C: language + segments
        C->>R: translate(segments)
        R-->>C: translated text by segment index
        C->>S: render_srt(cues)
        S-->>C: .srt content
        C->>P: write_manifest(job, language, cue_count)
        C-->>U: completed result + sample cues
    end
```

## Module Boundaries

### `subtitle_agent.cli`

Owns orchestration and user-facing output. It should stay thin: parse arguments, call the pipeline stages, and report structured results.

### `subtitle_agent.config`

Loads public-safe runtime configuration from environment variables and CLI overrides. This is where machine-specific behavior was intentionally removed.

### `subtitle_agent.pipeline`

Defines job identity:

- source file hash
- output directory
- subtitle target path
- manifest path
- skip logic

This is the harness boundary for reproducibility.

### `subtitle_agent.transcription`

Wraps `faster-whisper` and converts model output into internal `Segment` objects with stable indexes and timestamps.

### `subtitle_agent.translation`

Provides:

- segment batching
- translation provider abstraction
- default OpenAI-compatible provider

This is the main extension point for future backends.

### `subtitle_agent.subtitles`

Turns original text plus translated text into bilingual SRT output and exposes sampling helpers for lightweight result inspection.

## Artifact Model

```mermaid
flowchart TD
    Video[Input Video]
    Original[segments.original.json]
    Translated[segments.translated.json]
    Subtitle[video.bilingual.srt]
    Manifest[manifest.json]

    Video --> Original
    Original --> Translated
    Original --> Subtitle
    Translated --> Subtitle
    Video --> Manifest
    Subtitle --> Manifest
```

The persisted artifacts are part of the design, not leftovers. They make reruns cheaper and debugging much easier.

## Why This Shape Works

- The CLI is simple to run and easy to document.
- The manifest-based pipeline makes reruns idempotent.
- Translation is isolated behind a provider boundary.
- Intermediate artifacts make failures inspectable.
- The repository stays source-only while the runtime still produces useful outputs locally.
