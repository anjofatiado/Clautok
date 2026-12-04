# ClauTok v3 - Claude + Codex assistem video de verdade

> Baixa, extrai frames e transcreve qualquer video - YouTube, TikTok, gravacao de tela ou arquivo local - e entrega PACK.md para o Claude / Codex responder como se tivesse assistido.

Funciona com: YouTube, TikTok (original, com marca d'agua - nunca remove), gravacao de tela, arquivo local.

## Pastas deste repo
```
.agents/         agentes + regras (AGENTS.md, video-analyst)
.claude-plugin/  manifesto Claude Code (plugin.json)
.codex-plugin/  manifesto Codex (plugin.json)
.github/        CI, release, templates
docs/           instalacao, uso, whisper, arquitetura
hooks/          detecta video no prompt (UserPromptSubmit)
skills/         skills/clautok/SKILL.md (cerebro)
tests/          pytest - estrutura, manifests, parser VTT
commands/       /clautok, /clautok-analisar, /clautok-pergunta, /clautok-resumir
scripts/        clautok.py + setup.py
```

## Instalacao rapida
```bash
cp -r clautok ~/.claude/plugins/clautok
# Claude Code:
/plugin marketplace add ./clautok
/plugin install clautok
# Codex: aponte para esta pasta como plugin (ve docs/codex-vs-claude.md)
python3 scripts/setup.py
python3 scripts/clautok.py setup-check
```

## Uso
```
/clautok https://www.youtube.com/watch?v=XXXX o que acontece aos 30 segundos?
/clautok https://www.tiktok.com/@fulano/video/123 resuma este video
/clautok ./gravacao.mp4 o que aparece na tela em 1:20?
```

## Whisper - precisa de chave?
Nao no modo local (padrao, gratis, sem chave). So precisa de OPENAI_API_KEY se quiser modo API (mais rapido, ~$0,006/min). Detalhes em docs/whisper.md

## Testes
```bash
pip install pytest
pytest tests/ -v
```
