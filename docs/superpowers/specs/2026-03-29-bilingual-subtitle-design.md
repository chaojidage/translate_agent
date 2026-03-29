# Bilingual Subtitle Design

## Goal

Build a local pipeline that takes videos from this workspace, generates original-language plus Chinese subtitles, skips already processed videos, and performs a basic self-check before reporting results.

## Approach

Use a local transcription step to produce timestamped original-language segments, send segment batches to DeepSeek for Chinese translation, and emit a bilingual `.srt` file next to the source video or in an output directory. Persist intermediate artifacts so re-running the job is idempotent and can resume or skip completed work.

## Components

- `subtitle_agent/config.py`: runtime configuration and path helpers
- `subtitle_agent/pipeline.py`: discovery, skip logic, and orchestration
- `subtitle_agent/transcription.py`: audio extraction and transcription integration
- `subtitle_agent/translation.py`: DeepSeek translation batching
- `subtitle_agent/subtitles.py`: bilingual SRT rendering and validation helpers
- `tests/`: unit tests for skip logic, batching, and subtitle formatting

## Validation

- Skip when the final subtitle file and manifest exist for the same source hash
- Verify subtitle cue ordering and non-empty bilingual lines
- Sample a few cues from the generated output before reporting success
