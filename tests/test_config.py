from pathlib import Path

from subtitle_agent.config import load_config


def test_load_config_uses_public_defaults(monkeypatch) -> None:
    monkeypatch.delenv("SUBTITLE_AGENT_OUTPUT_ROOT", raising=False)
    monkeypatch.delenv("SUBTITLE_AGENT_TRANSLATION_PROVIDER", raising=False)
    monkeypatch.delenv("SUBTITLE_AGENT_TRANSLATION_MODEL", raising=False)
    monkeypatch.delenv("SUBTITLE_AGENT_TRANSLATION_BASE_URL", raising=False)
    monkeypatch.delenv("SUBTITLE_AGENT_TRANSLATION_API_KEY", raising=False)

    config = load_config()

    assert config.output_root == Path("output").resolve()
    assert config.translation_provider == "openai-compatible"
    assert config.translation_model == "gpt-4o-mini"
    assert config.translation_base_url is None
    assert config.translation_api_key is None


def test_load_config_reads_environment(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.setenv("SUBTITLE_AGENT_OUTPUT_ROOT", str(tmp_path / "artifacts"))
    monkeypatch.setenv("SUBTITLE_AGENT_TRANSLATION_PROVIDER", "openai-compatible")
    monkeypatch.setenv("SUBTITLE_AGENT_TRANSLATION_MODEL", "deepseek-chat")
    monkeypatch.setenv("SUBTITLE_AGENT_TRANSLATION_BASE_URL", "https://api.deepseek.com")
    monkeypatch.setenv("SUBTITLE_AGENT_TRANSLATION_API_KEY", "secret")

    config = load_config()

    assert config.output_root == (tmp_path / "artifacts").resolve()
    assert config.translation_provider == "openai-compatible"
    assert config.translation_model == "deepseek-chat"
    assert config.translation_base_url == "https://api.deepseek.com"
    assert config.translation_api_key == "secret"
