# Uso
```
/clautok <link ou arquivo> <pergunta>
/clautok-analisar <link ou arquivo>
/clautok-pergunta <link ou arquivo> "pergunta com timestamp?"
/clautok-resumir <link ou arquivo>
```
Exemplos:
- `/clautok https://www.youtube.com/watch?v=XXXX o que acontece aos 30 segundos?`
- `/clautok ./gravacao.mp4 o que aparece em 1:20?`
- `python3 scripts/clautok.py analyze ./video.mp4 --question "resuma" --at 30`
Saida: `.clautok/<id>/PACK.md`, frames/, transcript.txt, metadata.json
