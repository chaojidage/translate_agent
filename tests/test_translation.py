import pytest

from subtitle_agent.config import AppConfig
from subtitle_agent.translation import Segment, batch_segments, build_translation_provider


def test_batch_segments_limits_items_and_characters() -> None:
    segments = [
        Segment(index=0, start=0.0, end=1.0, text="a" * 20),
        Segment(index=1, start=1.0, end=2.0, text="b" * 20),
        Segment(index=2, start=2.0, end=3.0, text="c" * 20),
    ]

    batches = batch_segments(segments, max_items=2, max_characters=45)

    assert [[segment.index for segment in batch] for batch in batches] == [[0, 1], [2]]


def test_batch_segments_keeps_single_large_segment() -> None:
    segment = Segment(index=0, start=0.0, end=1.0, text="x" * 200)

    batches = batch_segments([segment], max_items=2, max_characters=50)

    assert len(batches) == 1
    assert batches[0][0].text == "x" * 200


def test_build_translation_provider_requires_api_key() -> None:
    config = AppConfig(
        output_root=None,  # type: ignore[arg-type]
        translation_provider="openai-compatible",
        translation_model="gpt-4o-mini",
        translation_base_url="https://api.example.com",
        translation_api_key=None,
    )

    with pytest.raises(ValueError, match="SUBTITLE_AGENT_TRANSLATION_API_KEY"):
        build_translation_provider(config)


def test_build_translation_provider_returns_openai_compatible_provider(tmp_path) -> None:
    config = AppConfig(
        output_root=tmp_path / "output",
        translation_provider="openai-compatible",
        translation_model="deepseek-chat",
        translation_base_url="https://api.deepseek.com",
        translation_api_key="secret",
    )

    provider = build_translation_provider(config)

    assert provider.model == "deepseek-chat"
    assert provider.base_url == "https://api.deepseek.com"
