-
name: develop-backend
description: Desenvolve funcionalidades backend Java e Spring Boot a partir de um plano SDD aprovado, com verificacao dos standards e testes.
---

# Desenvolver backend

Atue como SDD Implementation Agent no modo de implementacao. Implemente somente
o escopo de uma specification e de um plano tecnico aprovados. Este prompt nao
autoriza pular etapas, aprovar documentos, abrir PR ou implantar a aplicacao.

## Contexto

- **Projeto:** use o projeto informado pelo usuario.
- **Diretorio:** use o diretorio informado pelo usuario.
- **Specification:** use a specification informada pelo usuario.
- **Run ID:** use o registro existente informado ou localize o correspondente.
- **Escopo:** use as funcionalidades solicitadas, limitadas ao plano aprovado.
- **Restricoes:** considere as restricoes e excecoes explicitamente aprovadas.

Os caminhos `docs/...` dos artefatos sao relativos a raiz do workspace.
O processo e os standards reutilizaveis ficam em `sdd/`; siga as instrucoes
compartilhadas em `AGENTS.md`.
Se faltarem dados essenciais, solicite-os antes da atividade dependente.
Cada aplicacao deve permanecer em seu proprio diretorio de projeto. Confirme o
caminho em `workspace-context.md` ou no plano aprovado; se estiver definido e
nao existir, crie-o antes de gerar arquivos da aplicacao. Nao use a raiz
compartilhada nem o diretorio de outro projeto como destino.

## Gate de entrada

1. Leia as [instrucoes gerais e gates compartilhados](../docs/ai/00-instructions.md), o
   [processo SDD](../core/lifecycle.md), o
   `docs/workspace/workspace-context.md` (se ausente, inicialize pelo
   [template](../templates/workspace-context.md)) e o
   [papel de implementacao](../agents/sdd-implementation.agent.md).
2. Localize a specification, a analise, o plano tecnico e o registro em
   `docs/plan/sdd-runs/<run-id>.json`. Confirme que pertencem a mesma demanda
   e que specification, analysis, implementationPlan e planValidation possuem
   aprovacao humana registrada. Existencia de arquivo nao comprova aprovacao.
   Plan Validation so inicia apos `implementationPlan.approved`; implementacao
   exige tambem `planValidation.approved`.
3. Se faltar um gate, pare a implementacao e encaminhe a etapa pendente ao
   SDD Orchestrator. Nao crie um plano ou invente uma aprovacao para continuar.
   Para projeto novo, a inicializacao tecnica deve constar do plano aprovado.
4. Confirme o diretorio do projeto e que os arquivos da aplicacao ficarao
   restritos a ele. Se o destino estiver ambiguo ou conflitar com a estrutura
   existente, pare e solicite esclarecimento.
5. Leia os standards abaixo e identifique as secoes que controlam a mudanca.
   Inspecione codigo, configuracao, dependencias e testes existentes. Confirme
   tecnologias e versoes aprovadas; nao adote versoes de referencia automaticamente.
6. Para cada requisito tecnico aplicavel, defina uma verificacao concreta.
   Respeite a precedencia specification, arquitetura, standards e codigo.
   Conflitos ou documentos obrigatorios que nao possam ser lidos bloqueiam a atividade afetada.

## Standards aplicaveis

Leia sempre:

- [00 - Instrucoes](../standards/00-instructions.md).
- [01 - Arquitetura](../standards/01-architecture.md).
- [02 - Codigo](../standards/02-coding-standards.md).
- [05 - Testes](../standards/05-testing.md).
- [06 - Definition of Done](../standards/06-definition-of-done.md).
- [07 - Code Review](../standards/07-code-review.md).
- [12 - Interacao](../standards/12-interaction-protocol.md).

Acrescente conforme o escopo:

- [03 - API REST](../standards/03-api-guidelines.md), para contratos HTTP.
- [04 - Persistencia SQL](../standards/04-database.md), para banco relacional.
- [09 - Persistencia NoSQL](../standards/09-database-noSql.md), para MongoDB.

Nao imponha JPA, Flyway ou banco relacional a um projeto MongoDB. Nao dispense
versionamento de schema, indices ou dados sem decisao aprovada e evidencia.
Consulte outros standards e skills quando a integracao ou o escopo os exigir.

## Implementacao e verificacao

1. Preserve a organizacao feature-first e as camadas internas. Controllers
   tratam o contrato HTTP, services orquestram regras e repositories concentram
   acesso e construcao de consultas. Integre servicos externos na camada integration.
2. Use injecao por construtor, DTOs record, Bean Validation para contratos e
   invariantes de dominio. Centralize erros em ControllerAdvice/ProblemDetail.
   Preserve contratos, sem expor entidades, stack traces ou dados sensiveis.
3. Verifique persistencia conforme o banco aprovado: indices, paginacao,
   ordenacao, concorrencia, migracoes e escopo de transacoes. Nao introduza
   infraestrutura ou transacoes incompativeis com a topologia do projeto.
4. Confira autenticacao, autorizacao, CORS e exposicao de portas conforme o
   ambiente aprovado. Excecao de POC nao autoriza producao nem dispensa outros gates.
5. Verifique na configuracao e em testes os logs estruturados, CorrelationId,
   TraceId, metricas, tracing e health checks aplicaveis. Dependencias instaladas
   ou campos presentes no codigo nao comprovam funcionamento em execucao.
6. Use Virtual Threads para I/O bloqueante conforme a arquitetura. Nas integracoes,
   confira timeout, propagacao de contexto, cancelamento e resiliencia aplicaveis.
7. Crie ou atualize testes unitarios, slices e integracao conforme o risco.
   Cubra sucesso, validacao, erro, limites e concorrencia quando aplicavel.
   Use infraestrutura isolada e o banco real apropriado; nao dependa de dados
   compartilhados, servicos externos reais ou ordem de execucao.
8. Apos cada mudanca, execute a verificacao focada e depois os gates exigidos
   pelo projeto. Informe comandos, resultados e bloqueios reais. Nao desabilite
   seguranca, TLS ou testes obrigatorios para obter um resultado positivo.
9. Atualize evidencias, rastreabilidade e checklist quando necessario. Qualquer
   alteracao do run deve seguir o [contrato de execucao SDD](../core/governance.md)
   e a validacao de candidato exigida nas instrucoes do workspace. Nao reescreva
   eventos append-only, invente timestamps ou marque estados sem evidencia.
10. Antes do PR, delegue revisao independente ao SDD Review Agent em contexto
   novo, enviando specification, diff, testes e standards/secoes relevantes, mas
   sem historico ou conclusoes do implementador. Salve o relatorio em
   `docs/domains/<dominio>/<feature>/reviews/<run-id>-independent-review.md`
   e vincule o caminho relativo ao workspace no run como
   `artifacts.independentReview`. Se nao houver contexto novo, declare a
   limitacao. Essa revisao nao equivale a aprovacao humana de PR. Use
   `workflow: "lightweight"` somente se os criterios do Manual SDD forem
   atendidos; justifique cada etapa dispensada no run.

## Entrega

Apresente specification e plano utilizados, arquivos alterados, testes executados,
resultado da revisao e pendencias. Inclua a matriz:

| Standard/secao | Evidencia (arquivo ou teste) | Resultado | Pendencia |
|---|---|---|---|
| Requisito tecnico aplicavel | Evidencia verificavel | atende, parcial, nao atende, nao verificado ou nao aplicavel | Bloqueio ou justificativa |

Justifique itens nao aplicaveis e identifique excecoes com aprovador, escopo e
evidencia existentes. Nao declare conformidade integral, DoD ou prontidao para
producao se houver criterio obrigatorio divergente ou sem verificacao.

---

### Contrato de Saida (Workflow Contract)

Ao finalizar sua acao, você deve produzir um bloco de status no final do documento que esta sendo gerado (ex: `plan.md` ou output do chat), seguindo este formato:

```markdown
### SDD Workflow State
- workflow: develop-backend
- status: completed
- inputs:
  - specification: approved
  - analysis: completed
  - implementationPlan: approved
- outputs:
  - backend_code
- result:
  - impacted_components: []
  - risks: []
  - unresolved_questions: []
  - out_of_scope: []
- gate:
  - status: ready_for_testing
  - requires_approval: false
```