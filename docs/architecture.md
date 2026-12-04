# Arquitetura
```
Usuario pergunta -> Hook detecta video -> Skill ClauTok
-> scripts/clautok.py analyze
  -> yt-dlp baixa + legendas (ou copia arquivo local)
  -> ffprobe duracao
  -> legendas? usa legenda : ffmpeg extrai audio -> Whisper local/API
  -> ffmpeg extrai frames (base + denso no timestamp + contact-sheet)
  -> gera PACK.md + metadata.json
-> Claude/Codex le PACK.md + olha frames -> responde com MM:SS
```
Pastas: .agents (agentes), .claude-plugin (Claude), .codex-plugin (Codex), skills (cerebro), hooks (deteccao), tests (pytest), docs, .github (CI).
