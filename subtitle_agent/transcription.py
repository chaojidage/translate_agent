from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from faster_whisper import WhisperModel

from subtitle_agent.translation import Segment


@dataclass(frozen=True)
class TranscriptionResult:
    language: str
    segments: list[Segment]


def transcribe_video(
    source_path: Path,
    model_name: str = "small",
    device: str = "cpu",
    compute_type: str = "int8",
) -> TranscriptionResult:
    model = WhisperModel(model_name, device=device, compute_type=compute_type)
    raw_segments, info = model.transcribe(
        str(source_path),
        beam_size=1,
        best_of=1,
        vad_filter=True,
        word_timestamps=False,
        condition_on_previous_text=False,
    )
    segments = [
        Segment(
            index=index,
            start=float(segment.start),
            end=float(segment.end),
            text=segment.text.strip(),
        )
        for index, segment in enumerate(raw_segments)
        if segment.text.strip()
    ]
    return TranscriptionResult(language=info.language or "unknown", segments=segments)
