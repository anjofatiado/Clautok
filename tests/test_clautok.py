import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "scripts"))
from clautok import fmt, fmt_file, parse_vtt
def test_fmt():
    assert fmt(30)=="00:30"
    assert fmt(80)=="01:20"
    assert fmt(3661)=="01:01:01"
def test_fmt_file():
    assert fmt_file(65)=="01m05s"
def test_parse_vtt(tmp_path):
    vtt=tmp_path/"a.vtt"
    vtt.write_text("WEBVTT\n\n00:00:03.000 --> 00:00:05.000\nOla mundo\n\n00:00:06.000 --> 00:00:08.000\nSegundo trecho\n", encoding="utf-8")
    out=parse_vtt(vtt)
    assert "Ola mundo" in out
    assert "[00:00:03]" in out
