# Instruções do GitHub Copilot

Leia e siga as [instruções compartilhadas do workspace](../AGENTS.md) antes de
analisar ou alterar o projeto. As definições canônicas do processo e dos gates
estão em `sdd/core/`; papéis e workflows ficam em `sdd/agents/` e
`sdd/workflows/`. Os standards estão em `sdd/standards/`.

Use os agentes e prompts deste diretório para invocar os fluxos SDD. Não copie
para eles as instruções completas: mantenha-os como adaptadores para os papéis
canônicos. Para criar ou atualizar registros SDD, mantenha diretamente o JSON
`docs/plan/sdd-runs/<run-id>.json` conforme `sdd/core/governance.md` e valide
com `python3 sdd/schemas/validate_run.py` após cada alteração.
