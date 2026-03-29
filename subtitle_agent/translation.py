from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import Protocol

from openai import OpenAI

from subtitle_agent.config import AppConfig


@dataclass(frozen=True)
class Segment:
    index: int
    start: float
    end: float
    text: str


def batch_segments(
    segments: list[Segment], max_items: int = 30, max_characters: int = 4000
) -> list[list[Segment]]:
    batches: list[list[Segment]] = []
    current_batch: list[Segment] = []
    current_characters = 0

    for segment in segments:
        segment_length = len(segment.text)
        would_overflow = current_batch and (
            len(current_batch) >= max_items or current_characters + segment_length > max_characters
        )
        if would_overflow:
            batches.append(current_batch)
            current_batch = []
            current_characters = 0

        current_batch.append(segment)
        current_characters += segment_length

    if current_batch:
        batches.append(current_batch)

    return batches


class TranslationProvider(Protocol):
    model: str

    def translate(self, segments: list[Segment]) -> dict[int, str]:
        ...


@dataclass
class OpenAICompatibleProvider:
    api_key: str
    model: str
    base_url: str | None = None
    max_items: int = 24
    max_characters: int = 1800
    parallelism: int = 4

    def translate(self, segments: list[Segment]) -> dict[int, str]:
        client = OpenAI(api_key=self.api_key, base_url=self.base_url)
        batches = batch_segments(segments, max_items=self.max_items, max_characters=self.max_characters)

        def worker(batch: list[Segment]) -> list[dict[str, object]]:
            return _translate_batch(client, batch, model=self.model)

        translated: dict[int, str] = {}
        with ThreadPoolExecutor(max_workers=max(1, self.parallelism)) as executor:
            for result in executor.map(worker, batches):
                for item in result:
                    index = int(item["index"])
                    chinese = str(item["chinese"]).strip()
                    translated[index] = chinese

        missing = {segment.index for segment in segments} - set(translated)
        if missing:
            raise ValueError(f"Missing translated segments: {sorted(missing)[:10]}")
        return translated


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


def _parse_json_payload(payload: str) -> list[dict[str, object]]:
    text = payload.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        text = "\n".join(line for line in lines if not line.startswith("```")).strip()
    data = json.loads(text)
    if not isinstance(data, list):
        raise ValueError("Translation response must be a JSON list.")
    return data


def _translate_batch(
    client: OpenAI, batch: list[Segment], model: str = "deepseek-chat"
) -> list[dict[str, object]]:
    source_items = [{"index": segment.index, "text": segment.text} for segment in batch]
    prompt = (
        "You translate subtitle lines into Simplified Chinese.\n"
        "Return JSON only. Preserve order and indices.\n"
        "Input is a JSON array with fields index and text.\n"
        "Output must be a JSON array of objects with fields index and chinese.\n"
        "Do not add explanations, markdown, or code fences.\n"
        "Keep translations concise and subtitle-friendly."
    )
    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": json.dumps(source_items, ensure_ascii=False)},
        ],
    )
    payload = response.choices[0].message.content or "[]"
    return _parse_json_payload(payload)
