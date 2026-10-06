---
description: Prepara o plano de implementação derivado da Specification.
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Prepare um plano de implementação para a Specification informada.

Use a análise SDD correspondente como entrada e grave o plano em `docs/plan/implementation-plan.md`, conforme o processo do projeto. Se a análise ou a Specification estiver ausente, não invente informações: informe o bloqueio e as perguntas pendentes.

Confirme a aprovacao humana de specification e analysis no run correspondente.
Submeta o plano como `implementationPlan.awaiting_approval` e pare para
aprovacao humana. Nao inicie `planValidation` enquanto o plano nao estiver
`approved`; a validacao e uma etapa posterior, com aprovacao propria.

Considere:

- arquitetura existente;
- arquivos e componentes afetados;
- padrões do projeto;
- testes necessários;
- riscos;
- ordem de implementação.

Não implemente nem altere código ou testes nesta etapa.

Specification ou requisito: use o artefato informado pelo usuario. Se estiver
ausente, solicite-o e nao invente informacoes.