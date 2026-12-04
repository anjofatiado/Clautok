# Claude vs Codex - manifestos
- Claude Code: `.claude-plugin/plugin.json` e o manifesto, so ele la dentro. Componentes em commands/, skills/, agents/, hooks/.
- Codex: `.codex-plugin/plugin.json` e o manifesto obrigatorio, so ele la dentro. Skills em skills/, hooks em hooks/, .mcp.json e .app.json na raiz.
- Portavel: `plugin.json` na raiz com `extensions.com.openai` e opcional `.codex-plugin/plugin.json` como fallback.
Este repo tem os tres, por isso funciona nos dois.
