---
name: clautok
description: Fazer o Claude assistir a qualquer video - YouTube, TikTok, gravacao ou arquivo local - baixando, extraindo frames e transcrevendo (legendas ou Whisper). Use quando usuario colar link/arquivo de video ou perguntar sobre video.
---
# ClauTok Skill
Sempre rode script, leia PACK e OLHE frames antes de responder. Nunca responda so pelo titulo.
1. Detectar fonte: URL (yt-dlp) ou arquivo local (.mp4/.mov/.mkv/.webm/.mp3/.wav).
2. Extrair timestamps: 30s->30, 0:30->30, 1:20->80.
3. Rodar: `python3 scripts/clautok.py analyze "<fonte>" --question "<pergunta>" --at <segundos>`
Script faz: baixa, tenta legendas (yt-dlp --write-subs --write-auto-subs), se nao houver legenda extrai audio e usa Whisper (local sem chave ou API com OPENAI_API_KEY), extrai frames (base + denso no timestamp + contact-sheet), gera PACK.md.
4. Ler PACK.md + olhar frames (contact-sheet + focus) + transcript.txt.
5. Responder em portugues com MM:SS, visao + audio, sem inventar.
Whisper: local padrao sem chave/gratis; API precisa OPENAI_API_KEY. Legendas primeiro.
Regras: nunca remover marca d'agua TikTok, nunca repostar como seu.
postar como seu.
