# Instrucoes obrigatorias para todos os agentes

Os caminhos abaixo sao relativos a raiz deste workspace. A documentacao
canonica fica em `sdd/docs/`, nao em `docs/` nem em outro repositorio.

Antes de responder ou editar:

1. Leia [instrucoes gerais](../sdd/docs/ai/00-instructions.md).
2. Leia o [processo SDD](../sdd/docs/ai/03-specification-driven-development.md).
3. Leia os standards aplicaveis em `sdd/docs/standards/`.
4. Leia o [contexto do workspace](../sdd/docs/workspace/workspace-context.md)
	 e a specification correspondente em `sdd/docs/specifications/`.
5. Confirme os gates da etapa SDD antes de executar a atividade.

## Gate de aderencia aos standards

Leia e aplique o [gate canonico compartilhado](../sdd/docs/ai/00-instructions.md#gate-de-aderencia-aos-standards).
Ele exige standards/secoes, verificacoes concretas, matriz de evidencias,
excecoes humanas delimitadas e revisao independente em toda entrega.

Ao registrar execucoes em `docs/plan/sdd-runs/<run-id>.json`, prefira as
operacoes incrementais do SDD Workbench; nunca crie, edite ou grave manualmente
arquivos nessa pasta:

1. Para criar, use `sddWorkbench_createRun` com os fatos conhecidos da
	especificacao, timestamps reais, ator, evidencias, estado inicial e um UUID v4
	`operationId`. Nao inclua aprovacao sem decisao humana explicita.
2. Para consultar, use `sddWorkbench_getRun`; por padrao ele retorna resumo e
	revisao SHA-256 dos bytes oficiais. Solicite `includeHistory: true` somente
	quando precisar auditar eventos anteriores.
3. Para cada mudanca, use `sddWorkbench_transitionRun` com a revisao retornada
	pela consulta, o delta factual da etapa e um novo UUID v4 `operationId`. Em
	caso de conflito, consulte novamente e reavalie; nao repita com revisao antiga.
4. Em retry da mesma operacao, mantenha o mesmo `operationId` e payload sem
	alteracoes. Nunca invente timestamps, atores, aprovacoes ou evidencias.
5. Se as ferramentas incrementais nao estiverem disponiveis, a compatibilidade
	legada e `sddWorkbench_saveRun`: leia o registro oficial completo (se existir),
	valide a candidata com `sddWorkbench_validateRunCandidate`, compare a historia
	append-only e passe `runData` completo e o objeto oficial exato como
	`expectedOriginal` (`null` somente para criacao). Se qualquer ferramenta
	necessaria estiver indisponivel, reporte o bloqueio; nunca grave manualmente.

Se qualquer tool necessaria nao estiver disponivel, pare e reporte o bloqueio;
nao grave o arquivo manualmente. O comando visual **SDD Workbench: Validate SDD
Run Candidate**, disponivel pela Command Palette ou pelo menu de contexto JSON,
continua como alternativa para validacao manual por uma pessoa no editor; ele e
somente leitura e nao substitui a comparacao do agente nem a persistencia pela
tool. Nunca invente aprovacoes, evidencias ou timestamps para fazer um validador
passar.