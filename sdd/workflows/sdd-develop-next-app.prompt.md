-
name: develop-next-app
description: Implementa frontend Next.js a partir de um plano SDD aprovado, com standards, testes e evidencias.
---

# Desenvolver aplicação Next.js

Atue como SDD Frontend Developer Agent no modo de implementacao. Implemente
somente o escopo aprovado; este prompt nao autoriza pular gates, aprovar
documentos, abrir PR ou implantar a aplicacao.

## Contexto

- **Projeto e diretorio:** use os informados pelo usuario.
- **Specification:** use a specification funcional aprovada informada.
- **Run ID:** use o registro existente informado ou localize o correspondente.
- **Escopo:** limite-se as funcionalidades do plano aprovado.
- **Restricoes:** considere somente decisoes e excecoes explicitamente aprovadas.

Cada aplicação deve permanecer em seu próprio diretório de projeto. Confirme o
caminho em `workspace-context.md` ou no plano aprovado; se estiver definido e
não existir, crie-o antes de gerar arquivos da aplicação. Não use a raiz
compartilhada nem o diretório de outro projeto como destino.

## Gate de entrada

1. Leia as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md),
	o [processo SDD](../core/lifecycle.md), o
	[contrato do run](../core/governance.md), o
	`docs/workspace/workspace-context.md` (se ausente, inicialize pelo
	[template](../templates/workspace-context.md)) e o
	[papel frontend](../agents/sdd-nextjs-developer.agent.md).
2. Confirme que specification, analise, plano e run correspondem a mesma demanda.
	Exija aprovacao humana registrada de `specification`, `analysis`,
	`implementationPlan` e `planValidation`. A validacao so inicia depois de
	`implementationPlan.approved`; a implementacao so inicia apos ambos os gates.
3. Se faltar um gate ou a entrada for apenas uma historia/requisito bruto,
	pare a implementacao e encaminhe a etapa pendente ao SDD Orchestrator.
	Nao crie documentos ou invente aprovacoes para continuar. Em projetos novos,
	a inicializacao tecnica deve constar do plano aprovado.
4. Leia o [standard frontend](../standards/08-frontend-nextjs-standard.md),
	os standards exigidos pelo gate compartilhado e o
	[standard Playwright](../standards/11-playwright.md) quando houver E2E.
	Inspecione codigo, configuracao e testes; confirme tecnologias e versoes
	aprovadas, sem adotar automaticamente versoes de referencia.
5. Identifique secoes aplicaveis e verificacoes concretas. Se faltar documento,
	decisao ou contrato necessario, pare a atividade dependente e informe o bloqueio.
6. Confirme que o diretório de destino é o exclusivo do projeto; se estiver
	ambíguo ou conflitar com a estrutura existente, solicite esclarecimento.

## Implementacao e verificacao

1. Preserve a arquitetura por features e seus contratos. Siga o standard 08
	para TypeScript, fronteiras Server/Client, formularios, validacao de dados
	externos, estado remoto e tratamento de erros acessivel ao usuario.
2. Cubra estados de carregamento, vazio, erro e sucesso. Confira responsividade,
	navegacao por teclado, foco, rotulos e mensagens nas telas/estados alterados.
	Scans automatizados nao comprovam sozinhos conformidade integral com WCAG.
3. Execute testes focados apos cada mudanca e depois os gates do projeto:
	typecheck, lint, testes, build e E2E quando aplicaveis. Declare o escopo de
	verificacao, comandos, resultados e testes nao executados, sem inventar evidencias.
4. Atualize rastreabilidade e checklist com evidencias atuais. Alteracoes de run
	seguem a validacao de candidatos das instrucoes gerais; nao reescreva historico,
	invente timestamps nem declare PR aprovado ou deploy realizado.
5. Antes do PR, delegue revisao independente ao SDD Review Agent em contexto
	novo, enviando specification, diff, testes e standards/secoes relevantes, sem
	historico ou conclusoes do implementador. Salve o relatorio em
	`docs/domains/<dominio>/<feature>/reviews/<run-id>-independent-review.md`
	e vincule o caminho relativo ao workspace no run como
	`artifacts.independentReview`; se nao houver contexto novo, declare a
	limitacao. Use `workflow: "lightweight"` somente se os criterios do Manual
	SDD forem atendidos e justifique cada etapa dispensada. A revisao do agente
	nao aprova o PR.

## Entrega

Apresente specification e plano utilizados, arquivos alterados, verificacoes e
resultado da revisao. Inclua a matriz de standards/evidencias do gate compartilhado.
Declare excecoes aprovadas e pendencias; nao declare DoD ou prontidao para
producao quando houver criterio obrigatorio divergente ou nao verificado.

---

### Contrato de Saida (Workflow Contract)

Ao finalizar sua acao, você deve produzir um bloco de status no final do documento que esta sendo gerado (ex: `plan.md` ou output do chat), seguindo este formato:

```markdown
### SDD Workflow State
- workflow: develop-next-app
- status: completed
- inputs:
  - specification: approved
  - analysis: completed
  - implementationPlan: approved
- outputs:
  - nextjs_code
- result:
  - impacted_components: []
  - risks: []
  - unresolved_questions: []
  - out_of_scope: []
- gate:
  - status: ready_for_testing
  - requires_approval: false
```
