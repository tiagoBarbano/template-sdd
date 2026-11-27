-
description: Identifica e organiza ambiguidades e decisões pendentes.
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Analise o requisito informado e conduza a clarificação.

Identifique:

1. ambiguidades;
2. regras de negócio ausentes;
3. critérios de aceitação insuficientes;
4. decisões pendentes;
5. perguntas para o responsável pelo requisito.

Não invente respostas.
Nao implemente codigo nem infira aprovacoes a partir de esclarecimentos parciais.

Produza perguntas objetivas e explique por que cada uma é necessária.

Requisito: use a demanda informada pelo usuario. Se nao estiver disponivel,
solicite-a antes de prosseguir.

---
### Contrato de Saida (Workflow Contract)

Ao finalizar sua acao, você deve produzir um bloco de status no final do documento que esta sendo gerado (ex: `analysis.md`) ou no output do chat, seguindo este formato:

```markdown
### SDD Workflow State
- workflow: clarify
- status: completed
- inputs:
  - specification: draft
  - workspace_context: available
- outputs:
  - clarifications.md
- result:
  - impacted_components: []
  - risks: []
  - unresolved_questions: []
  - out_of_scope: []
- gate:
  - status: ready_for_spec
  - requires_approval: true
```