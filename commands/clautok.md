---
name: clautok
description: Assistir, baixar e analisar qualquer video - YouTube, TikTok, gravacao ou arquivo local.
argument-hint: <link ou arquivo> <pergunta>
---
# ClauTok
1. Separe fonte + pergunta em `$ARGUMENTS`. Sem pergunta, use `Resuma com timestamps e descreva a tela`.
2. Extraia timestamps -> --at.
3. Rode `python3 scripts/clautok.py analyze "<fonte>" --question "<pergunta>" --at <seg>`
4. Leia PACK.md, olhe frames, responda com MM:SS, visao + audio, sem inventar.
