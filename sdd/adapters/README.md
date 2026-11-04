# Adaptadores por ferramenta

Esta pasta documenta como cada assistente chega ao conteudo canonico em
`sdd/agents/` e `sdd/workflows/`. Os arquivos de descoberta continuam nos
caminhos nativos exigidos pelas ferramentas; nao os mova para esta pasta.

| Assistente | Ponto de entrada nativo |
|---|---|
| GitHub Copilot | `.github/copilot-instructions.md`, `.github/agents/` e `.github/prompts/` |
| Claude Code | `CLAUDE.md` |
| Cline | `.clinerules/` |
| Continue | `.continue/rules/` |
| Codex | `AGENTS.md` |
| OpenCode | `.opencode/agents/` e `.opencode/skills/` |

Cada subpasta registra o estado e os arquivos de integracao daquela ferramenta.
