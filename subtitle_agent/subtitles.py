from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Cue:
    start: float
    end: float
    original: str
    chinese: str


def _format_timestamp(seconds: float) -> str:
    total_milliseconds = round(seconds * 1000)
    hours, rem = divmod(total_milliseconds, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def render_srt(cues: Iterable[Cue]) -> str:
    blocks = []
    for index, cue in enumerate(cues, start=1):
        blocks.append(
            "\n".join(
                [
                    str(index),
                    f"{_format_timestamp(cue.start)} --> {_format_timestamp(cue.end)}",
                    cue.original.strip(),
                    cue.chinese.strip(),
                ]
            )
        )
    return "\n\n".join(blocks) + "\n"


def sample_cues(cues: list[Cue], limit: int = 3) -> list[dict[str, str]]:
    sampled = cues[:limit]
    return [
        {"original": cue.original, "chinese": cue.chinese, "start": _format_timestamp(cue.start)}
        for cue in sampled
    ]
