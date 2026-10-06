---
description: 'Cria ou atualiza uma Specification seguindo o SDD existente.'
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Trabalhe na Specification do requisito informado.

Antes de produzir a Specification:

1. consulte `docs/ai/03-specification-driven-development.md` e `docs/ai/04-sdd-execution-record.md`;
2. consulte o harness SDD, os standards relevantes e specifications relacionadas;
3. confirme o `run-id` e o estado de `specification` no registro SDD;
4. se a entrada for requisito bruto e ainda nao houver specification funcional aprovada, use primeiro o papel PRD Writer de `docs/ai/02-prd-writer.md`; registre `in_progress` durante a redacao, `awaiting_approval` ao submeter e pare para aprovacao humana;
5. se ja houver specification funcional aprovada, produza/atualize somente o documento SDD solicitado dentro desse escopo;
6. considere contexto e impactos conhecidos e identifique ambiguidades.

Não invente regras de negócio.

Nao marque aprovacoes sem decisao humana explicita. Atualize o run e seu historico somente com transicoes observadas. O Workbench apenas acompanha o registro.

Não altere o harness SDD.

Não implemente código.

Requisito: use a demanda informada pelo usuario. Se nao estiver disponivel,
solicite-a antes de prosseguir.