-
description: Publica uma documentação do SDD no Confluence.
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Publique a documentação informada no Confluence.

Antes de publicar:

1. identifique o documento;
2. consulte o SDD existente;
3. leia o [standard Confluence](../standards/10-confluence.md);
4. valide se o documento está pronto;
5. aplique as regras de publicação;
6. publique no Confluence;
7. apresente o resultado.

Não altere regras de negócio ou conteúdo funcional.

Documento: use o arquivo ou artefato indicado pelo usuario. Se nao estiver
disponivel, solicite-o antes de publicar.

---
### Contrato de Saida (Workflow Contract)

Ao finalizar sua acao, você deve produzir um bloco de status no final do documento que esta sendo gerado (ex: output do chat), seguindo este formato:

```markdown
### SDD Workflow State
- workflow: publish-confluence
- status: completed
- inputs:
  - specification: approved
  - traceability: completed
- outputs:
  - confluence_page_content
- result:
  - impacted_components: []
  - risks: []
  - unresolved_questions: []
  - out_of_scope: []
- gate:
  - status: completed
  - requires_approval: false
```