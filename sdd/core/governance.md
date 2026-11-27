# Governança do Registro de Execução SDD

## Objetivo

Definir como o processo SDD registra o andamento de uma entrega, da specification
a implantacao. Este contrato pertence ao processo SDD e e independente de editor,
extensao, Jira, provedor Git, CI/CD ou ambiente de deploy.

A execucao SDD e responsavel por criar e atualizar o registro. Ferramentas como
o SDD Workbench podem validar e persistir transicoes explicitamente solicitadas,
mas nao definem o contrato nem inferem aprovacao, estado ou evidencia.

O registro e obrigatorio quando `sddWorkbench.enabled` estiver `true` em
`sdd/config.json`. Quando a chave estiver `false`, nao crie nem atualize arquivos
de run e nao mantenha um substituto manual; o processo, seus gates e as
aprovacoes humanas continuam obrigatorios, mas o estado sera acompanhado na
conversa e nao tera persistencia versionada. A configuracao controla o uso do
Workbench pelos agentes, nao a instalacao ou ativacao da extensao do VS Code.

## Local e identificador

Quando o registro estiver habilitado pela configuracao, cada entrega delimitada
tem um arquivo versionado em:

```text
docs/plan/sdd-runs/<run-id>.json
```

`run-id` e estavel, unico no repositorio, composto por slug lowercase com
segmentos alfanumericos separados por hifens, e igual ao nome do arquivo sem
`.json`. Gere-o a partir de projeto/entrega/data; nao use Jira key ou ID externo.

Com o registro habilitado, crie-o ao iniciar o trabalho de specification, antes
de executar uma etapa, e comite-o com os artefatos da entrega. Ao retomar uma
demanda, reutilize o mesmo run somente se projeto, escopo e fontes forem os
mesmos; caso contrario, crie nova execucao.

## Contrato JSON

Este documento e a fonte normativa do contrato, incluindo semantica e
transicoes. O schema JSON operacional e mantido e empacotado pelo SDD Workbench
no projeto da extensao, em `schemas/sdd-run.schema.json`; a validacao de
transicoes e gates tambem e
implementada pelas tools do Workbench. Este documento define a semantica que
essas implementacoes devem respeitar.

Campos obrigatorios na raiz:

- `schemaVersion`: inteiro `1`;
- `workflow`: opcional; `full` quando omitido por compatibilidade ou `lightweight`;
- `runId`: identificador que corresponde ao nome do arquivo;
- `title`: nome curto e legivel da entrega;
- `project`: nome do diretorio de projeto no workspace, nunca uma key Jira;
- `createdAt` e `updatedAt`: datas RFC 3339;
- `artifacts`: referencias locais/PR da execucao, sem payload externo;
- `stages`: estado atual de cada etapa definida abaixo;
- `history`: eventos append-only de cada transicao.

`artifacts` aceita opcionalmente `specification`, `independentReview`, `analysis`,
`implementationPlan`, `traceability`, `checklist` e `pullRequest`. Os seis
primeiros sao caminhos Markdown relativos e confinados ao workspace;
`pullRequest` e somente uma URL `http`/`https` informada manualmente, sem
consulta remota.

Cada etapa exige `status`; quando diferente de `not_started`, exige tambem
`updatedAt`. Conforme o estado, pode registrar `approver`, `reason`,
`environment`, `version` e `evidence`.

## Etapas

Na ordem do processo:

1. `specification`
2. `analysis`
3. `implementationPlan`
4. `planValidation`
5. `implementation`
6. `testing`
7. `traceability`
8. `codeReview`
9. `deployment`

Estados permitidos:

| Etapas | Estados |
|---|---|
| `specification`, `analysis`, `implementationPlan`, `planValidation` | `not_started`, `in_progress`, `awaiting_approval`, `approved`, `changes_requested`, `blocked` |
| `implementation`, `testing`, `traceability` | `not_started`, `in_progress`, `completed`, `blocked` |
| `codeReview` | `not_started`, `in_progress`, `approved`, `changes_requested`, `blocked` |
| `deployment` | `not_started`, `ready`, `in_progress`, `deployed`, `failed`, `blocked`, `not_applicable` |

Runs sem `workflow` sao interpretados como `full`. No perfil `full`, somente
`deployment` aceita `not_applicable`. No perfil `lightweight`, esse estado pode
ser usado tambem em `analysis`, `implementationPlan`, `planValidation` e
`traceability`; cada dispensa exige `updatedAt`, motivo, evidencia nao vazia e
um evento correspondente no historico. `specification` deve estar `approved`
antes de iniciar um run leve. `implementation`, `testing` e `codeReview` nunca
podem ser dispensados.

## Gates de aprovacao

- `specification`: specification nova/alterada aguarda aprovacao humana funcional.
  Uma specification preexistente pode ser registrada como aprovada somente com
  evidencia verificavel da aprovacao.
- `analysis`: validar que fontes, requisitos, evidencias, incertezas e impactos
  estao completos antes do planejamento.
- `implementationPlan`: registrar o plano e submetê-lo ao responsavel tecnico.
- `planValidation`: conferir cobertura da specification, ausencia de escopo extra
  e nenhuma regra omitida. Implementacao so pode iniciar quando
  `implementationPlan` e `planValidation` estiverem `approved`.
- `implementation`: `completed` exige evidencia de codigo dentro do escopo
  aprovado.
- `testing`: `completed` exige resultados/evidencias dos testes requeridos.
- `traceability`: `completed` exige matriz atualizada e checklist preenchido, ou
  justificativas para itens nao aplicaveis.
- `codeReview`: a execucao registra o resultado humano observado no PR e a
  referencia como evidencia. Nao inferir review por existir link ou merge.
- `deployment`: `deployed` exige ambiente, versao, data e evidencia confirmados
  pela pessoa responsavel. Merge de PR nao comprova implantacao.

Nenhum agente pode atribuir aprovador, data ou aprovacao sem confirmacao humana.
Uma aprovacao registra `approver`, `updatedAt` e evidencia. `changes_requested`,
`blocked` e `failed` exigem `reason`.

O perfil leve so e elegivel conforme os criterios do Manual SDD: correcao local
que restaura uma specification aprovada ou mudanca mecanica sem alteracao de
comportamento; sem mudanca de regra, contrato, dados persistidos, autorizacao,
seguranca, integracao ou arquitetura. Ao sair desses limites, interrompa e
retome o perfil `full`. O perfil reduz documentos e gates, mas nao dispensa
standards aplicaveis, implementacao, testes, revisao independente ou PR.

A revisao independente pre-PR deve ocorrer em contexto novo, recebendo a
specification, o diff, os testes e os standards relevantes, sem o historico ou
as conclusoes do implementador. Salve o relatorio em
`docs/domains/<dominio>/<feature>/reviews/<run-id>-independent-review.md` e
vincule o caminho relativo ao workspace em `artifacts.independentReview`. Se o
harness nao oferecer contexto novo, declare
a limitacao e nao apresente a revisao como independente. O relatorio nao aprova
o PR. `codeReview` continua representando somente a revisao humana observada no
PR.

## Specification, PRD Writer e reversa

Antes de Analysis, escolha a rota apropriada:

- **Specification funcional aprovada e suficiente:** vincule-a ao run e prossiga
  para Analysis. Nao reescreva nem invoque PRD Writer sem necessidade.
- **Requisito bruto, specification ausente/desatualizada ou mudanca de produto:**
  use o papel PRD Writer de `sdd/agents/prd-writer.md`. Marque
  `specification.in_progress` durante a elaboracao e `awaiting_approval` ao
  submeter. Pare ate aprovacao funcional humana.
- **Pedido para descobrir o que o sistema faz hoje:** use SDD Reverse Agent para
  produzir baseline `as-is`, com classificacoes e evidencias. A revisao humana
  valida fidelidade, nao comportamento desejado. Nao use PRD Writer para inferir
  regra `to-be` a partir de codigo/testes. Para uma mudanca futura, obtenha fonte
  ou decisao funcional e produza/aprove uma specification `to-be` antes da
  implementacao.

Uma baseline reversa pode encerrar a atividade de documentacao quando sua
fidelidade for aprovada, registrando `reason` como aprovacao `as-is`. Isso nao
libera implementacao de mudanca funcional.

## Transicoes e historico

- Todas as etapas iniciam em `not_started`; a primeira transicao e
  `specification -> in_progress`, a menos que uma specification aprovada
  preexistente seja importada com evidencia e transicao auditada.
- Cada mudanca de estado atualiza o objeto da etapa, `updatedAt` raiz e adiciona
  exatamente um evento ao final de `history`.
- Cada evento contem `at`, `stage`, `from`, `to`, `actor` e `evidence`; `reason`
  e obrigatorio em mudancas solicitadas, bloqueios, falhas e invalidacoes.
- O evento inicial da etapa `specification` registra `workflow` como `full` ou
  `lightweight`; nenhum evento posterior pode alterar esse perfil. Registros
  legados sem esse campo sao interpretados como `full`.
- Eventos usam RFC 3339 e ordem estritamente crescente. `from` deve coincidir com
  o estado anterior; o ultimo evento da etapa deve coincidir com seu estado atual;
  o ultimo evento global deve coincidir com `updatedAt` raiz.
- A etapa seguinte nao pode sair de `not_started` antes de o gate anterior ser
  terminal: Analysis apos Specification; Implementation Plan apos Analysis;
  Plan Validation apos Implementation Plan; Implementation apos ambos os gates
  do plano; Testing apos Implementation; Traceability apos Testing; Code Review
  apos Traceability; Deployment apos Code Review. No perfil leve, cada etapa
  dispensada deve transicionar para `not_applicable`, na ordem normal, antes da
  etapa seguinte.
- Ao invalidar evidencia por retrabalho, reabra etapas downstream em ordem
  reversa, registrando `not_started`, motivo e eventos antes de reabrir a etapa
  upstream. Deploy `deployed`/`not_applicable` e terminal; nova entrega exige
  novo run.

Transicoes permitidas por grupo:

| Grupo | Transicoes |
|---|---|
| Documentais (`specification`, `analysis`, `implementationPlan`, `planValidation`) | `not_started -> in_progress/blocked`; somente `specification` aceita `not_started -> approved` com evidencia preexistente; no perfil leve, `analysis`, `implementationPlan` e `planValidation` aceitam `not_started -> not_applicable` com motivo/evidencia; demais transicoes documentais existentes |
| Trabalho (`implementation`, `testing`, `traceability`) | `not_started -> in_progress/blocked`; `in_progress -> completed/blocked`; no perfil leve, somente `traceability` aceita `not_started -> not_applicable` com motivo/evidencia; transicoes de retomada/invalidation permanecem como definidas acima |
| Revisao (`codeReview`) | `not_started -> in_progress/blocked`; `in_progress -> approved/changes_requested/blocked`; `changes_requested/blocked -> in_progress`; `approved -> changes_requested/blocked` com motivo; pode ir a `not_started` por invalidacao com motivo |
| Implantacao (`deployment`) | `not_started -> ready/blocked/not_applicable`; `ready -> in_progress/blocked/not_applicable`; `in_progress -> deployed/failed/blocked`; `failed/blocked -> in_progress`; `deployed/not_applicable` sao terminais |

## Derivacoes

- `currentStage`: primeira etapa nao terminal; `null` quando todas forem
  terminais. Valor derivado, nao armazenado.
- `overallStatus`, por prioridade: `blocked`; `changes_requested`;
  `awaiting_approval`; `failed`; `completed` se deploy for `deployed` ou
  `not_applicable` aprovado; `not_started` se todas as etapas estiverem nesse
  estado; caso contrario `in_progress`. Valor derivado, nao armazenado.
- progresso: etapas terminais sobre nove, arredondado para percentual inteiro.
  Terminais: `approved`, `completed`, `deployed` e `not_applicable` com motivo e
  evidencia; em `deployment`, `not_applicable` tambem exige aprovador.

## Limites

O run nao recebe Jira IDs/historias/status nem dados sincronizados. Links de PR,
testes e deploy sao evidencias manuais; sem integracao remota. Registros nao
devem conter secrets, credenciais, dados pessoais ou copias de requisitos
externos. Ferramentas nao inferem estados por Git, arquivos, PR, CI/CD ou
ambientes. As views do Workbench sao somente leitura; ferramentas guardadas
podem persistir apenas transicoes explicitamente solicitadas e validadas pelo
contrato.

---

## Escalamento de Rota

Se durante a **Etapa 1 — Análise**, for detectado um risco arquitetural,
de seguranca ou uma dependecia complexa nao prevista na triagem inicial, a
demanda deve ser escalada para a rota **L3 — Complex**.

O agente deve:
1. Identificar o risco/complexidade;
2. Documentar o motivo no `analysis.md`;
3. Solicitar a aprovacao do responsavel para escalonamento;
4. Seguir o fluxo de L3 a partir do ponto atual.