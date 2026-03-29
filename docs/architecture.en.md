# Architecture

## Overview

`subtitle_agent` is a small pipeline-oriented project. The CLI receives a video path, builds a job identity from the source file, transcribes speech into segments, translates those segments through a provider, and renders a bilingual SRT file.

## Modules

- `subtitle_agent.cli`
  Orchestrates the end-to-end workflow and writes final artifacts.
- `subtitle_agent.pipeline`
  Defines job metadata, output paths, source hashing, manifest writing, and skip logic.
- `subtitle_agent.transcription`
  Wraps `faster-whisper` and converts raw output into internal `Segment` objects.
- `subtitle_agent.translation`
  Owns batching, provider construction, and the default OpenAI-compatible translation implementation.
- `subtitle_agent.subtitles`
  Formats bilingual subtitle cues into `.srt` text and exposes lightweight sampling helpers.
- `subtitle_agent.config`
  Loads public-safe runtime configuration from environment variables and CLI-provided output roots.

## Data Flow

1. The CLI resolves the input video path and runtime configuration.
2. The pipeline hashes the source file and computes output locations.
3. If a matching manifest and subtitle file already exist, the job can be skipped.
4. The transcription stage emits timestamped source-language segments.
5. The translation provider batches and translates those segments.
6. The subtitle renderer emits a bilingual `.srt`.
7. The manifest captures the source hash, output path, language, and cue count.

## Extension Points

The main extension point is the translation provider boundary. Today the project ships with an OpenAI-compatible provider, which keeps the integration simple while allowing future providers to share the same segment-oriented interface.

## Public Release Constraints

The repository deliberately excludes raw media and generated outputs. This keeps the source tree small, avoids publishing large copyrighted files, and makes the repository boundary easy to understand.
