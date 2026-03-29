from subtitle_agent.subtitles import Cue, render_srt


def test_render_srt_formats_bilingual_entries() -> None:
    cues = [
        Cue(start=0.0, end=2.5, original="Hello there.", chinese="你好。"),
        Cue(start=2.5, end=5.0, original="General Kenobi.", chinese="肯诺比将军。"),
    ]

    text = render_srt(cues)

    assert "1\n00:00:00,000 --> 00:00:02,500\nHello there.\n你好。" in text
    assert "2\n00:00:02,500 --> 00:00:05,000\nGeneral Kenobi.\n肯诺比将军。" in text
    assert text.endswith("\n")
