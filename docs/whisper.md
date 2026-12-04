# Whisper - precisa de chave?
Nao no modo local (padrao).
| Modo | Chave? | Custo | Privacidade |
| Local faster-whisper | Nao | Gratis | Audio fica no PC |
| OpenAI Whisper API | Sim OPENAI_API_KEY | ~$0,006/min | Audio vai para OpenAI |
Ordem: legenda -> se CLAUTOK_WHISPER_MODE=api + chave usa API -> senao local.
Chave em https://platform.openai.com/api-keys (so se quiser API).
```bash
export CLAUTOK_WHISPER_MODE=local
export CLAUTOK_WHISPER_MODE=api
export OPENAI_API_KEY=sk-...
```
