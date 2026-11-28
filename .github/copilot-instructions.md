# Instrucoes do GitHub Copilot

Leia e siga as [instrucoes compartilhadas do workspace](../AGENTS.md) antes de
analisar ou alterar o projeto. As definicoes canonicas do processo e dos gates
estao em `sdd/core/`; papeis e workflows ficam em `sdd/agents/` e
`sdd/workflows/`. Os standards estao em `sdd/standards/`.

Use os agentes e prompts deste diretorio para invocar os fluxos SDD. Nao copie
para eles as instrucoes completas: mantenha-os como adaptadores para os papeis
canonicos. Para criar ou atualizar registros SDD, use as ferramentas SDD
Workbench; se nao estiverem disponiveis, reporte o bloqueio e nao grave os
registros manualmente. Confira `sdd/config.json` antes de qualquer operacao de
registro; com `sddWorkbench.enabled: false`, nao use o Workbench nem mantenha
arquivos de run.
