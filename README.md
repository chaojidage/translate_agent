# Subtitle Agent

[English](./README.md) | [Chinese / 简体中文](./README.zh-CN.md)

[![CI](https://github.com/chaojidage/translate_agent/actions/workflows/ci.yml/badge.svg)](https://github.com/chaojidage/translate_agent/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)

Generate bilingual subtitle files from local videos with a local transcription step and a pluggable translation backend.

## What It Does

- Transcribes a local video into timestamped source-language segments
- Translates those segments into Simplified Chinese through an OpenAI-compatible provider
- Renders a bilingual `.srt` subtitle file
- Persists manifest and intermediate JSON artifacts for repeatable runs

## Requirements

- Python 3.11+
- `ffmpeg` available on your system `PATH`
- An API key for an OpenAI-compatible translation endpoint

## Install

```powershell
python -m pip install -e .
```

## Configure

Copy `.env.example` into your preferred environment loader, or export the variables directly:

```powershell
$env:SUBTITLE_AGENT_TRANSLATION_PROVIDER="openai-compatible"
$env:SUBTITLE_AGENT_TRANSLATION_BASE_URL="https://api.deepseek.com"
$env:SUBTITLE_AGENT_TRANSLATION_API_KEY="your_api_key_here"
$env:SUBTITLE_AGENT_TRANSLATION_MODEL="deepseek-chat"
```

## Run

```powershell
python -m subtitle_agent.cli --input D:\path\to\video.mp4
```

Generated files are written under `output/<video-stem>/` by default:

- `<video-stem>.bilingual.srt`
- `manifest.json`
- `segments.original.json`
- `segments.translated.json`

## Repository Boundary

This repository is source-only. Raw media and generated outputs are intentionally excluded from version control. In the original workspace they were moved to `D:\workspace\translate-media`.

## Documentation

- [Chinese README](./README.zh-CN.md)
- [Architecture (EN)](./docs/architecture.en.md)
- [Architecture (ZH)](./docs/architecture.zh-CN.md)
- [Spec Process (EN)](./docs/spec-process.en.md)
- [Spec Process (ZH)](./docs/spec-process.zh-CN.md)
- [Harness Thinking (EN)](./docs/harness-thinking.en.md)
- [Harness Thinking (ZH)](./docs/harness-thinking.zh-CN.md)
