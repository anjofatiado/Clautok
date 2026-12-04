# Instalacao
## Claude Code
```bash
cp -r clautok ~/.claude/plugins/clautok
/plugin marketplace add ./clautok
/plugin install clautok
```
## Codex
Codex usa `.codex-plugin/plugin.json` como manifesto obrigatorio, so esse arquivo la dentro. Skills e hooks ficam na raiz. Aponte o Codex para esta pasta como plugin.
## Setup automatico
```bash
python3 scripts/setup.py
python3 scripts/clautok.py setup-check
```
Instala ffmpeg, yt-dlp, faster-whisper + openai. Se ffmpeg faltar, mostra brew / apt / winget.
