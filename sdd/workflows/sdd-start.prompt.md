---
description: 'Inicia ou retoma o processo SDD para um requisito.'
---

Leia e aplique as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md),
incluindo standards, evidencias e validacao de candidatos do run.

Inicie ou retome o processo SDD para o requisito informado.

O requisito pode vir de um documento, PDF, card do Jira ou conteúdo fornecido pelo usuário. Considere somente fontes realmente acessíveis e informe quando não puder ler um arquivo ou consultar o Jira. Jira pode ser fonte de requisitos; não copie IDs/status/histórias para o registro SDD.

Antes de iniciar ou retomar, consulte `sdd/config.json`. Se
`sddWorkbench.enabled` estiver `false`, nao crie nem atualize um run, nao use
tools/comandos Workbench e acompanhe gates e pendencias na conversa. Se estiver
`true` (ou o arquivo estiver ausente), siga o fluxo de registro abaixo. A chave
nao desativa o processo SDD. JSON invalido ou chave ausente/invalida deve ser
reportado antes de qualquer operacao de registro (a ausencia do arquivo inteiro
mantem o padrao habilitado).

Para iniciar uma demanda nova ou retomar uma execução com o Workbench habilitado:

1. Leia `sdd/core/lifecycle.md`, `sdd/core/governance.md` e `sdd/agents/prd-writer.md`.
2. Crie ou retome `docs/plan/sdd-runs/<run-id>.json`. Se o run-id não foi fornecido, gere um identificador slug único com projeto, demanda e data; nunca use Jira key. Em run novo, inicialize as nove etapas como `not_started` e registre no `history` a primeira transição para `specification.in_progress`.
3. Antes de alterar um run existente, abra a versão atual e execute **SDD Workbench: Validate SDD Run Candidate** pela Command Palette ou pelo menu de contexto do JSON. Se falhar, pare e peça um checkpoint válido; não reordene nem repare o histórico por inferência. Prepare alterações em um candidato separado, com basename `<run-id>.json`, abra-o no VS Code e execute o mesmo comando. Só substitua o registro oficial após sucesso. Se falhar, preserve o original e descarte o candidato. O comando não salva nem corrige arquivos.
4. Localize a specification funcional relacionada e confirme se está aprovada e cobre a demanda.
5. Se o pedido for explicitamente recuperar o comportamento atual, delegue ao `SDD Reverse Agent` antes do PRD Writer. Produza baseline `as-is`, vincule evidências ao run, marque `specification.awaiting_approval` para revisão de fidelidade e pare. Após confirmação humana, registre `approved` com `reason` indicando aprovação somente de fidelidade; isso não aprova comportamento futuro nem autoriza implementação.
6. Para comportamento desejado sem specification aprovada/suficiente, use o papel **PRD Writer** de `sdd/agents/prd-writer.md`: `in_progress` durante redação, `awaiting_approval` ao submeter e pause até aprovação humana. Nunca derive requisito `to-be` apenas de código/testes.
7. Se existir specification funcional aprovada e suficiente, reutilize-a; não invoque PRD Writer nem Reverse Agent sem necessidade.
8. Somente após specification `to-be` aprovada e suficiente, delegue Analysis ao `SDD Analysis Agent`, informando run-id e fontes disponíveis.
	Aguarde aprovacao da analise antes de planejar; aguarde
	`implementationPlan.approved` antes de iniciar `planValidation` e
	`planValidation.approved` antes de implementar.
9. Atualize run/history em transições observadas, informe o próximo passo e não implemente código automaticamente.

Se já existir uma execução/análise, confirme que corresponde à mesma demanda e às fontes atuais antes de reutilizar ou atualizar. Não sobrescreva registros de outra demanda. A aprovação é sempre humana; não infira `approved` pela existência de arquivos.

Requisito: use a demanda informada pelo usuario. Se nao estiver disponivel,
solicite-a antes de prosseguir.

Run ID existente (se Workbench habilitado): use o identificador informado pelo
usuario. Se nao houver, crie um run conforme o processo SDD.