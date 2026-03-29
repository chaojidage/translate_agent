# Open Source Release Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Convert this local subtitle tool into a public MIT-licensed repository that is directly runnable, media-free, bilingual in documentation, and ready for GitHub publication.

**Architecture:** Keep the current CLI-driven subtitle pipeline, but replace machine-specific configuration with package-level settings and a pluggable translation provider interface. Move media outside the repository boundary, add reproducible packaging metadata, and document both usage and design in Chinese and English.

**Tech Stack:** Python 3.11, pytest, faster-whisper, OpenAI-compatible APIs, ffmpeg, git

---

### Task 1: Establish Public Repository Boundaries

**Files:**
- Create: `D:\workspace\translate\.gitignore`
- Create: `D:\workspace\translate\LICENSE`
- Modify: `D:\workspace\translate\docs\superpowers\status\2026-03-29-bilingual-subtitles-progress.md`
- Move out of repo: `D:\workspace\translate\NPJS-090.mp4`
- Move out of repo: `D:\workspace\translate\input\NPJS-192.mp4`
- Move out of repo: `D:\workspace\translate\output`

- [ ] **Step 1: Create the media archive directory**

```powershell
New-Item -ItemType Directory -Force D:\workspace\translate-media
New-Item -ItemType Directory -Force D:\workspace\translate-media\raw
New-Item -ItemType Directory -Force D:\workspace\translate-media\generated
```

- [ ] **Step 2: Move raw video assets outside the repository**

```powershell
Move-Item -LiteralPath D:\workspace\translate\NPJS-090.mp4 -Destination D:\workspace\translate-media\raw\NPJS-090.mp4
Move-Item -LiteralPath D:\workspace\translate\input\NPJS-192.mp4 -Destination D:\workspace\translate-media\raw\NPJS-192.mp4
```

- [ ] **Step 3: Move generated outputs outside the repository**

```powershell
Move-Item -LiteralPath D:\workspace\translate\output -Destination D:\workspace\translate-media\generated\output
```

- [ ] **Step 4: Add ignore rules for media, outputs, caches, and secrets**

```gitignore
__pycache__/
.pytest_cache/
.venv/
*.pyc
*.pyo
*.pyd
*.mp4
*.mp3
*.wav
input/
output/
.env
.env.*
```

- [ ] **Step 5: Add MIT license text**

```text
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
```

- [ ] **Step 6: Record the media relocation in status notes**

```markdown
## Open-source preparation

- moved raw media to `D:\workspace\translate-media\raw`
- moved generated outputs to `D:\workspace\translate-media\generated`
- reserved repository contents for source code, tests, and docs only
```

### Task 2: Make Packaging And Configuration Public-Safe

**Files:**
- Modify: `D:\workspace\translate\pyproject.toml`
- Modify: `D:\workspace\translate\subtitle_agent\config.py`
- Modify: `D:\workspace\translate\subtitle_agent\cli.py`
- Modify: `D:\workspace\translate\subtitle_agent\pipeline.py`
- Create: `D:\workspace\translate\.env.example`

- [ ] **Step 1: Add package metadata and dependencies**

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "subtitle-agent"
version = "0.1.0"
description = "Generate bilingual subtitles from local video files."
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
  "faster-whisper>=1.1.0",
  "openai>=1.0.0",
]

[project.scripts]
subtitle-agent = "subtitle_agent.cli:main"
```

- [ ] **Step 2: Replace machine-specific ffmpeg configuration with environment-driven settings**

```python
@dataclass(frozen=True)
class AppConfig:
    output_root: Path
    translation_provider: str
    translation_model: str
    translation_base_url: str | None
    translation_api_key: str | None
```

- [ ] **Step 3: Add configuration loader with sensible defaults**

```python
def load_config(output_root: str | None = None) -> AppConfig:
    return AppConfig(
        output_root=Path(output_root or os.environ.get("SUBTITLE_AGENT_OUTPUT_ROOT", "output")).resolve(),
        translation_provider=os.environ.get("SUBTITLE_AGENT_TRANSLATION_PROVIDER", "openai-compatible"),
        translation_model=os.environ.get("SUBTITLE_AGENT_TRANSLATION_MODEL", "deepseek-chat"),
        translation_base_url=os.environ.get("SUBTITLE_AGENT_TRANSLATION_BASE_URL"),
        translation_api_key=os.environ.get("SUBTITLE_AGENT_TRANSLATION_API_KEY"),
    )
```

- [ ] **Step 4: Update the CLI to consume shared configuration**

```python
config = load_config(output_root=args.output_root)
job = build_job(source_path, config.output_root)
```

- [ ] **Step 5: Add an example environment file**

```dotenv
SUBTITLE_AGENT_TRANSLATION_PROVIDER=openai-compatible
SUBTITLE_AGENT_TRANSLATION_BASE_URL=https://api.deepseek.com
SUBTITLE_AGENT_TRANSLATION_API_KEY=your_api_key_here
SUBTITLE_AGENT_TRANSLATION_MODEL=deepseek-chat
SUBTITLE_AGENT_OUTPUT_ROOT=output
```

### Task 3: Introduce Pluggable Translation Providers

**Files:**
- Modify: `D:\workspace\translate\subtitle_agent\translation.py`
- Create: `D:\workspace\translate\subtitle_agent\providers.py`
- Modify: `D:\workspace\translate\tests\test_translation.py`

- [ ] **Step 1: Add provider protocol and shared request model**

```python
class TranslationProvider(Protocol):
    def translate(self, segments: list[Segment]) -> dict[int, str]:
        ...
```

- [ ] **Step 2: Implement an OpenAI-compatible provider**

```python
@dataclass
class OpenAICompatibleProvider:
    api_key: str
    model: str
    base_url: str | None = None
```

- [ ] **Step 3: Add provider factory logic**

```python
def build_translation_provider(config: AppConfig) -> TranslationProvider:
    if config.translation_provider == "openai-compatible":
        if not config.translation_api_key:
            raise ValueError("SUBTITLE_AGENT_TRANSLATION_API_KEY is required.")
        return OpenAICompatibleProvider(
            api_key=config.translation_api_key,
            model=config.translation_model,
            base_url=config.translation_base_url,
        )
    raise ValueError(f"Unsupported translation provider: {config.translation_provider}")
```

- [ ] **Step 4: Refactor pipeline calls to use the provider interface**

```python
provider = build_translation_provider(config)
translations = provider.translate(transcription.segments)
```

- [ ] **Step 5: Add tests for batching, provider validation, and factory behavior**

```python
def test_build_translation_provider_requires_api_key():
    ...

def test_batch_segments_limits_items_and_characters():
    ...
```

### Task 4: Write Public-Facing Bilingual Documentation

**Files:**
- Create: `D:\workspace\translate\README.md`
- Create: `D:\workspace\translate\docs\architecture.zh-CN.md`
- Create: `D:\workspace\translate\docs\architecture.en.md`
- Create: `D:\workspace\translate\docs\spec-process.zh-CN.md`
- Create: `D:\workspace\translate\docs\spec-process.en.md`
- Create: `D:\workspace\translate\docs\harness-thinking.zh-CN.md`
- Create: `D:\workspace\translate\docs\harness-thinking.en.md`

- [ ] **Step 1: Write a bilingual README with quick start**

```markdown
# Subtitle Agent / 双语字幕生成工具

## English
- what it does
- prerequisites
- install
- configure environment
- run the CLI

## 中文
- 项目介绍
- 环境要求
- 安装方法
- 配置环境变量
- 运行命令
```

- [ ] **Step 2: Write the Chinese architecture document**

```markdown
# 架构说明

- CLI 入口
- 转录模块
- 翻译 Provider 抽象
- SRT 渲染
- Manifest 与幂等
```

- [ ] **Step 3: Write the English architecture document**

```markdown
# Architecture

- CLI entry point
- transcription stage
- provider abstraction
- subtitle rendering
- manifest-driven idempotence
```

- [ ] **Step 4: Write the Chinese and English spec-process docs**

```markdown
# Spec Process

idea -> design doc -> implementation plan -> code -> verification
```

- [ ] **Step 5: Write the Chinese and English harness-thinking docs**

```markdown
# Harness Thinking

- reproducibility
- skip logic
- intermediate artifacts
- focused validation
- testable boundaries
```

### Task 5: Prepare GitHub Publication Workflow

**Files:**
- Create: `D:\workspace\translate\.git\...`
- Modify: `D:\workspace\translate\README.md`

- [ ] **Step 1: Initialize the git repository**

```powershell
git init
git branch -M main
```

- [ ] **Step 2: Inspect tracked content before the first commit**

```powershell
git status --short
```

Expected: only source code, tests, docs, metadata, and no raw media/output artifacts.

- [ ] **Step 3: Create the first public commit**

```powershell
git add .
git commit -m "feat: prepare public open source release"
```

- [ ] **Step 4: Add the GitHub remote once the target repository exists**

```powershell
git remote add origin <github-repo-url>
```

- [ ] **Step 5: Push if credentials are available in the current environment**

```powershell
git push -u origin main
```

Expected: success if GitHub authentication is already configured on this machine.

### Task 6: Verify The Public Release Locally

**Files:**
- Modify: `D:\workspace\translate\tests\test_pipeline.py`
- Modify: `D:\workspace\translate\tests\test_subtitles.py`
- Modify: `D:\workspace\translate\tests\test_translation.py`

- [ ] **Step 1: Run the automated test suite**

```powershell
python -m pytest -q
```

Expected: all tests pass.

- [ ] **Step 2: Verify the CLI help output**

```powershell
python -m subtitle_agent.cli --help
```

Expected: shows public-safe flags and descriptions.

- [ ] **Step 3: Build the package metadata**

```powershell
python -m pip install -e .
```

Expected: editable install succeeds with declared dependencies.

- [ ] **Step 4: Review the public tree one more time**

```powershell
Get-ChildItem -Force
```

Expected: repository root contains code, docs, tests, metadata, and no raw media.
