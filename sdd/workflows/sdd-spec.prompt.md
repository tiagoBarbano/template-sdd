---
description: 'Cria, atualiza ou revisa uma Specification seguindo o SDD existente.'
---

Siga o [papel canonico do SDD Specification Agent](../agents/sdd-specification.agent.md)
e as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md).

Execute somente a atividade de Specification solicitada, diretamente ou por
delegacao do SDD Orchestrator. Nao inicie etapas posteriores.

## Entrada

Use a demanda e as fontes informadas pelo usuario. Se faltarem, solicite-as.
Classifique a atividade como:

- **Criacao ou atualizacao:** aplique o papel PRD Writer para requisito bruto sem
  specification aprovada suficiente. Registre `in_progress` e, ao submeter o
  documento, `awaiting_approval`; pare para aprovacao humana.
- **Revisao:** avalie consistencia, completude, rastreabilidade e conformidade.
  Nao altere a specification sem autorizacao explicita.

## Execucao

1. Confirme o dominio, a feature e se a specification pertence a mesma demanda.
2. Consulte `sdd/core/lifecycle.md`, `sdd/core/governance.md`, as specifications
   relacionadas e os standards aplicaveis.
3. Respeite a configuracao de `sddWorkbench.enabled` e o estado real de
   `specification` no run correspondente.
4. Identifique ambiguidades e interrompa somente as atividades dependentes;
   nao invente requisitos nem converta esclarecimentos parciais em aprovacao.
5. Preserve as fontes, atualize somente os artefatos da demanda e nao implemente codigo.

## Saida

Apresente o caminho do artefato, as fontes usadas, as lacunas ou decisoes
pendentes e o estado real do gate. Uma specification submetida fica em
`awaiting_approval`; nao declare `approved` sem confirmacao humana explicita.
