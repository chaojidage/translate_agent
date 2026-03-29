from subtitle_agent.cli import parse_args


def test_parse_args_leaves_translation_model_unset_when_not_provided(monkeypatch) -> None:
    monkeypatch.setattr(
        "sys.argv",
        ["subtitle-agent", "--input", "sample.mp4"],
    )

    args = parse_args()

    assert args.translation_model is None
