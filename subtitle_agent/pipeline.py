from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Job:
    source_path: Path
    output_dir: Path
    subtitle_path: Path
    manifest_path: Path
    source_hash: str


def _hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_job(source_path: Path, output_root: Path) -> Job:
    source_hash = _hash_file(source_path)
    output_dir = output_root / source_path.stem
    subtitle_path = output_dir / f"{source_path.stem}.bilingual.srt"
    manifest_path = output_dir / "manifest.json"
    return Job(
        source_path=source_path,
        output_dir=output_dir,
        subtitle_path=subtitle_path,
        manifest_path=manifest_path,
        source_hash=source_hash,
    )


def should_skip_job(job: Job) -> bool:
    if not job.subtitle_path.exists() or not job.manifest_path.exists():
        return False

    try:
        manifest = json.loads(job.manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return False

    return manifest.get("source_hash") == job.source_hash and manifest.get("subtitle_path") == str(job.subtitle_path)


def write_manifest(job: Job, language: str, cue_count: int) -> None:
    payload = {
        "source_path": str(job.source_path),
        "source_hash": job.source_hash,
        "subtitle_path": str(job.subtitle_path),
        "language": language,
        "cue_count": cue_count,
    }
    job.manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
