# Bilingual Subtitles Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a local tool that generates original-language plus Chinese `.srt` subtitles for videos in this workspace, skips already processed inputs, and validates outputs before completion.

**Architecture:** A Python CLI coordinates input discovery, manifest-based idempotence, transcription, translation, and SRT rendering. Intermediate JSON artifacts are stored so repeated runs can skip finished videos or resume from partial work.

**Tech Stack:** Python 3.11, pytest, ffmpeg, OpenAI-compatible DeepSeek API, local transcription backend

---

### Task 1: Project Skeleton And Skip Logic

**Files:**
- Create: `D:\workspace\translate\subtitle_agent\__init__.py`
- Create: `D:\workspace\translate\subtitle_agent\config.py`
- Create: `D:\workspace\translate\subtitle_agent\pipeline.py`
- Create: `D:\workspace\translate\tests\test_pipeline.py`

- [ ] **Step 1: Write the failing test**

```python
def test_should_skip_when_manifest_matches_source_hash(tmp_path):
    ...
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_pipeline.py -v`
Expected: FAIL because `subtitle_agent.pipeline` does not exist yet.

- [ ] **Step 3: Write minimal implementation**

```python
def should_skip_job(...):
    ...
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_pipeline.py -v`
Expected: PASS

### Task 2: Subtitle Rendering

**Files:**
- Create: `D:\workspace\translate\subtitle_agent\subtitles.py`
- Create: `D:\workspace\translate\tests\test_subtitles.py`

- [ ] **Step 1: Write the failing test**

```python
def test_render_srt_formats_bilingual_entries():
    ...
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_subtitles.py -v`
Expected: FAIL because `render_srt` does not exist.

- [ ] **Step 3: Write minimal implementation**

```python
def render_srt(...):
    ...
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_subtitles.py -v`
Expected: PASS

### Task 3: Transcription And Translation Pipeline

**Files:**
- Create: `D:\workspace\translate\subtitle_agent\transcription.py`
- Create: `D:\workspace\translate\subtitle_agent\translation.py`
- Create: `D:\workspace\translate\subtitle_agent\cli.py`
- Create: `D:\workspace\translate\tests\test_translation.py`

- [ ] **Step 1: Write the failing test**

```python
def test_batch_segments_limits_items_and_characters():
    ...
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_translation.py -v`
Expected: FAIL because batching helpers do not exist.

- [ ] **Step 3: Write minimal implementation**

```python
def batch_segments(...):
    ...
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_translation.py -v`
Expected: PASS

### Task 4: End-To-End Verification

**Files:**
- Modify: `D:\workspace\translate\subtitle_agent\cli.py`
- Modify: `D:\workspace\translate\subtitle_agent\pipeline.py`

- [ ] **Step 1: Run the CLI against `NPJS-090.mp4`**

Run: `python -m subtitle_agent.cli --input D:\workspace\translate\NPJS-090.mp4`
Expected: JSON/text output showing progress and generated subtitle path.

- [ ] **Step 2: Re-run to verify skip logic**

Run: `python -m subtitle_agent.cli --input D:\workspace\translate\NPJS-090.mp4`
Expected: reports skip because output already exists and manifest matches source hash.

- [ ] **Step 3: Sample-check the subtitle file**

Run: `python - <<'PY'`
from pathlib import Path
path = Path(r"D:\workspace\translate\output\NPJS-090\NPJS-090.bilingual.srt")
print(path.exists())
print(path.read_text(encoding="utf-8")[:1000])
PY`
Expected: `True` and bilingual cue content
