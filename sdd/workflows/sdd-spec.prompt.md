-
description: 'Cria ou atualiza uma Specification seguindo o SDD existente.'
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Trabalhe na Specification do requisito informado.

Antes de produzir a Specification:

1. consulte `sdd/core/lifecycle.md` e `sdd/core/governance.md`;
2. consulte o harness SDD, os standards relevantes e specifications relacionadas;
3. confirme o `run-id` e o estado de `specification` no registro SDD;
4. se a entrada for requisito bruto e ainda nao houver specification funcional aprovada, use primeiro o papel PRD Writer de `sdd/agents/prd-writer.md`; registre `in_progress` durante a redacao, `awaiting_approval` ao submeter e pare para aprovacao humana;
5. se ja houver specification funcional aprovada, produza/atualize somente o documento SDD solicitado dentro desse escopo;
6. considere contexto e impactos conhecidos e identifique ambiguidades.

Não invente regras de negócio.

Nao marque aprovacoes sem decisao humana explicita. Atualize o run e seu historico somente com transicoes observadas. O Workbench apenas acompanha o registro.

Não altere o harness SDD.

Não implemente código.

Requisito: use a demanda informada pelo usuario. Se nao estiver disponivel,
solicite-a antes de prosseguir.

---
### Contrato de Saida (Workflow Contract)

Ao finalizar sua acao, você deve produzir um bloco de status no final do documento que esta sendo gerado (ex: `specification.md`) ou no output do chat, seguindo este formato:

```markdown
### SDD Workflow State
- workflow: spec
- status: completed
- inputs:
  - specification: draft
  - workspace_context: available
- outputs:
  - specification.md
- result:
  - impacted_components: []
  - risks: []
  - unresolved_questions: []
  - out_of_scope: []
- gate:
  - status: ready_for_analysis
  - requires_approval: true
```