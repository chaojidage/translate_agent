from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    output_root: Path
    translation_provider: str
    translation_model: str
    translation_base_url: str | None
    translation_api_key: str | None


def load_config(output_root: str | None = None) -> AppConfig:
    resolved_output_root = Path(output_root or os.environ.get("SUBTITLE_AGENT_OUTPUT_ROOT", "output")).resolve()
    return AppConfig(
        output_root=resolved_output_root,
        translation_provider=os.environ.get("SUBTITLE_AGENT_TRANSLATION_PROVIDER", "openai-compatible"),
        translation_model=os.environ.get("SUBTITLE_AGENT_TRANSLATION_MODEL", "gpt-4o-mini"),
        translation_base_url=os.environ.get("SUBTITLE_AGENT_TRANSLATION_BASE_URL"),
        translation_api_key=os.environ.get("SUBTITLE_AGENT_TRANSLATION_API_KEY"),
    )
