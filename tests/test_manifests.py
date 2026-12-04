import pathlib, json
ROOT=pathlib.Path(__file__).parent.parent
def test_claude_manifest():
    d=json.loads((ROOT/".claude-plugin/plugin.json").read_text())
    assert d["name"]=="clautok"
    assert "version" in d
def test_codex_manifest():
    d=json.loads((ROOT/".codex-plugin/plugin.json").read_text())
    assert d["name"]=="clautok"
    assert "skills" in d
def test_portable_manifest():
    d=json.loads((ROOT/"plugin.json").read_text())
    assert d["name"]=="clautok"
