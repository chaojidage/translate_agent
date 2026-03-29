import hashlib
import json
from pathlib import Path

import pytest

from subtitle_agent.pipeline import build_job, should_skip_job


def _write_video(path: Path, content: bytes) -> str:
    path.write_bytes(content)
    return hashlib.sha256(content).hexdigest()


def test_should_skip_when_manifest_matches_source_hash(tmp_path: Path) -> None:
    source = tmp_path / "sample.mp4"
    source_hash = _write_video(source, b"video")
    job = build_job(source, tmp_path / "output")

    job.output_dir.mkdir(parents=True)
    job.subtitle_path.write_text("1\n00:00:00,000 --> 00:00:01,000\nhello\n你好\n", encoding="utf-8")
    job.manifest_path.write_text(
        json.dumps({"source_hash": source_hash, "subtitle_path": str(job.subtitle_path)}),
        encoding="utf-8",
    )

    assert should_skip_job(job) is True


def test_should_not_skip_when_manifest_hash_differs(tmp_path: Path) -> None:
    source = tmp_path / "sample.mp4"
    _write_video(source, b"video")
    job = build_job(source, tmp_path / "output")

    job.output_dir.mkdir(parents=True)
    job.subtitle_path.write_text("subtitle", encoding="utf-8")
    job.manifest_path.write_text(
        json.dumps({"source_hash": "wrong", "subtitle_path": str(job.subtitle_path)}),
        encoding="utf-8",
    )

    assert should_skip_job(job) is False


def test_build_job_uses_video_stem_for_output_names(tmp_path: Path) -> None:
    source = tmp_path / "episode.one.mp4"
    _write_video(source, b"video")

    job = build_job(source, tmp_path / "output")

    assert job.output_dir == tmp_path / "output" / "episode.one"
    assert job.subtitle_path == job.output_dir / "episode.one.bilingual.srt"
    assert job.manifest_path == job.output_dir / "manifest.json"
