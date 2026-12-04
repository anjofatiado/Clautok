import pathlib
ROOT=pathlib.Path(__file__).parent.parent
REQUIRED=[".agents",".claude-plugin",".codex-plugin",".github","docs","hooks","skills","tests","commands","scripts"]
def test_required_folders():
    for d in REQUIRED:
        assert (ROOT/d).exists(), f"falta pasta {d}"
def test_required_files():
    for f in [".claude-plugin/plugin.json",".codex-plugin/plugin.json","skills/clautok/SKILL.md","scripts/clautok.py","scripts/setup.py","docs/README.md","hooks/hooks.json",".agents/video-analyst.md"]:
        assert (ROOT/f).exists(), f"falta arquivo {f}"
