-
description: 'Analisa possíveis impactos de um requisito.'
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Analise o impacto do requisito informado.

Considere:

- contexto do requisito;
- Epic e iniciativas relacionadas;
- specifications existentes;
- código;
- testes;
- dependências conhecidas.

Classifique os resultados como:

- impacto direto;
- impacto potencial;
- item relacionado;
- possível conflito;
- dúvida.

Não crie ou altere links de dependência automaticamente.
Nao implemente codigo nem aprove documentos nesta atividade.

Requisito: use a demanda informada pelo usuario. Se nao estiver disponivel,
solicite-a antes de prosseguir.

---
### Contrato de Saida (Workflow Contract)

Ao finalizar sua acao, você deve produzir um bloco de status no final do documento que esta sendo gerado (ex: `analysis.md` ou output do chat), seguindo este formato:

```markdown
### SDD Workflow State
- workflow: impact
- status: completed
- inputs:
  - specification: approved
- outputs:
  - impact.md
- result:
  - impacted_components: []
  - risks: []
  - unresolved_questions: []
  - out_of_scope: []
- gate:
  - status: ready_for_analysis
  - requires_approval: true
```