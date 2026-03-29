from __future__ import annotations

import argparse
import json
from pathlib import Path

from subtitle_agent.config import load_config
from subtitle_agent.pipeline import build_job, write_manifest
from subtitle_agent.subtitles import Cue, render_srt, sample_cues
from subtitle_agent.transcription import transcribe_video
from subtitle_agent.translation import build_translation_provider


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate bilingual subtitles for a video file.")
    parser.add_argument("--input", required=True, help="Path to the source video")
    parser.add_argument("--output-root", default="output", help="Directory for generated artifacts")
    parser.add_argument("--model", default="small", help="Whisper model name")
    parser.add_argument("--device", default="cpu", help="Transcription device")
    parser.add_argument("--compute-type", default="int8", help="Transcription compute type")
    parser.add_argument("--translation-model", default=None, help="Override the translation model name")
    parser.add_argument("--parallelism", type=int, default=4, help="Parallel translation requests")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source_path = Path(args.input).resolve()
    config = load_config(output_root=args.output_root)

    job = build_job(source_path, config.output_root)
    if job.output_dir.exists() and job.subtitle_path.exists() and job.manifest_path.exists():
        from subtitle_agent.pipeline import should_skip_job

        if should_skip_job(job):
            print(json.dumps({"status": "skipped", "subtitle_path": str(job.subtitle_path)}, ensure_ascii=False))
            return

    job.output_dir.mkdir(parents=True, exist_ok=True)
    transcription = transcribe_video(
        source_path,
        model_name=args.model,
        device=args.device,
        compute_type=args.compute_type,
    )
    (job.output_dir / "segments.original.json").write_text(
        json.dumps(
            [
                {
                    "index": segment.index,
                    "start": segment.start,
                    "end": segment.end,
                    "text": segment.text,
                }
                for segment in transcription.segments
            ],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    provider = build_translation_provider(config)
    if hasattr(provider, "parallelism"):
        provider.parallelism = args.parallelism
    if hasattr(provider, "model") and args.translation_model:
        provider.model = args.translation_model
    translations = provider.translate(transcription.segments)
    (job.output_dir / "segments.translated.json").write_text(
        json.dumps(
            [{"index": index, "chinese": chinese} for index, chinese in sorted(translations.items())],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    cues = [
        Cue(
            start=segment.start,
            end=segment.end,
            original=segment.text,
            chinese=translations[segment.index],
        )
        for segment in transcription.segments
    ]
    job.subtitle_path.write_text(render_srt(cues), encoding="utf-8")
    write_manifest(job, language=transcription.language, cue_count=len(cues))

    print(
        json.dumps(
            {
                "status": "completed",
                "subtitle_path": str(job.subtitle_path),
                "language": transcription.language,
                "cue_count": len(cues),
                "samples": sample_cues(cues),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
