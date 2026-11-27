-
description: Prepara o plano de implementação derivado da Specification.
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Prepare um plano de implementação para a Specification informada.

Confirme o perfil do run antes de iniciar. Se o perfil for `lightweight`, nao produza plano: essa etapa so pode ser dispensada pelo Orchestrator com motivo e evidencia. No perfil `full`, use a Specification aprovada como fonte normativa dos requisitos e a Analysis correspondente como mapa de impactos, estado atual e evidencias. Nao copie nem crie requisitos na Analysis.

Grave o plano em
`docs/domains/<dominio>/<feature>/implementation-plan.md`, conforme
o processo local. Se a Specification ou a Analysis exigida estiver ausente, nao
invente informacoes: informe o bloqueio e as perguntas pendentes.

Confirme a aprovacao humana de specification e analysis no run correspondente.
Submeta o plano como `implementationPlan.awaiting_approval` e pare para
aprovacao humana. Nao inicie `planValidation` enquanto o plano nao estiver
`approved`; a validacao e uma etapa posterior, com aprovacao propria.

Considere:

- arquitetura existente;
- alternativas tecnicas viaveis e trade-offs relevantes, com justificativa da
	opcao proposta;
- arquivos e componentes afetados;
- padrões do projeto;
- testes necessários;
- riscos;
- riscos, limites, modos de falha e mitigacoes tecnicas, incluindo pendencias e
	responsaveis;
- ordem de implementação.

Não implemente nem altere código ou testes nesta etapa.

Specification ou requisito: use o artefato informado pelo usuario. Se estiver
ausente, solicite-o e nao invente informacoes.

---
### Contrato de Saida (Workflow Contract)

Ao finalizar sua acao, você deve produzir um bloco de status no final do documento que esta sendo gerado (ex: `plan.md`) ou no output do chat, seguindo este formato:

```markdown
### SDD Workflow State
- workflow: plan
- status: completed
- inputs:
  - specification: approved
  - analysis: completed
- outputs:
  - plan.md
- result:
  - impacted_components: []
  - risks: []
  - unresolved_questions: []
  - out_of_scope: []
- gate:
  - status: ready_for_validation
  - requires_approval: true
```