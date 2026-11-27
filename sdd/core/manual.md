# Manual SDD

Este manual explica como conduzir uma demanda usando o processo Specification
Driven Development (SDD) deste repositorio, desde a definicao do requisito ate a
abertura do Pull Request.

O SDD evita que uma implementacao dependa de suposicoes: primeiro se confirma o
comportamento esperado, depois se planeja a solucao, implementa, testa e registra
a rastreabilidade.

## Quando usar

Use o perfil `full` para funcionalidades novas, mudancas de requisitos ou
comportamento, alteracoes de contrato e mudancas que cruzem componentes ou
sistemas. O perfil `lightweight` pode ser usado somente para uma correcao
localizada de baixo risco que restaure comportamento definido por specification
aprovada ou para uma alteracao puramente mecanica sem mudanca de comportamento.

Para ser elegivel ao perfil `lightweight`, a mudanca deve ficar em um componente
e nao alterar regra de negocio, API/contrato, esquema ou dados persistidos,
autorizacao, seguranca, integracao ou arquitetura. Deve haver teste relevante que
verifique a correcao. Se algum criterio falhar ou surgir escopo novo, pare e
retome o perfil `full` antes de ampliar a implementacao.

No perfil leve, vincule a specification aprovada existente. Mantenha obrigatorios
implementacao, testes, revisao independente e revisao humana do PR. Analysis,
Implementation Plan, Plan Validation e Traceability podem ser dispensados com
`not_applicable`, motivo e evidencia. Standards e Definition of Done continuam
aplicaveis ao escopo; o perfil reduz artefatos e gates, nao requisitos de
qualidade. Nao use essa rota para criar/alterar requisitos nem contornar
aprovacoes pendentes.

## Antes de comecar

1. Identifique o sistema e a demanda: historia, card, documento, defeito ou
   comportamento a alterar.
2. Leia `sdd/docs/ai/00-instructions.md` e
   `sdd/core/lifecycle.md`.
3. Leia `docs/workspace/workspace-context.md` para entender os projetos e suas
   responsabilidades. Se o arquivo ainda nao existir, inicialize-o a partir de
   `sdd/templates/workspace-context.md`. Use-o como contexto,
   nunca como substituto de requisitos funcionais aprovados.
4. Abra `docs/domains/<dominio>/<feature>/specification.md` e leia os
   documentos relacionados no mesmo diretorio. Para mudanca existente, leia
   tambem a rastreabilidade, as fontes preservadas em `sources/` e os
   riscos/lacunas.
5. Leia os padroes tecnicos aplicaveis em `sdd/standards/`, em especial
   arquitetura, codigo, testes, Definition of Done e Code Review.
6. Localize o codigo e os testes que controlam o comportamento. A documentacao
   orienta o trabalho; codigo e testes ajudam a entender o estado atual, mas nao
   substituem requisito aprovado.

### Confirme a autoridade da especificacao

Antes de planejar, confira o estado declarado no documento:

- **Validado/aprovado:** pode orientar implementacao dentro do escopo aprovado.
- **Baseline tecnica:** descreve comportamento encontrado em codigo e testes;
  nao e aceite de negocio nem autorizacao para mudar comportamento.
- **Pendente/inferido:** exige confirmacao do owner indicado antes de ser tratado
  como regra.

Se nao houver especificacao, se o estado nao autorizar a mudanca ou se houver
conflito entre requisito, arquitetura, padroes e codigo, registre a divergencia
 e pare antes de implementar. Peca a decisao ao responsavel apropriado. Nao
converta silenciosamente um comportamento observado em requisito.

## Fluxo passo a passo

### Controle da execucao

Consulte `sdd/config.json` antes de iniciar. Se
`sddWorkbench.enabled` estiver `true`, crie
`docs/plan/sdd-runs/<run-id>.json` conforme o contrato em
[Registro de Execucao SDD](governance.md), operado e validado
pelas tools do SDD Workbench. O arquivo versionado e a fonte SDD para etapa,
status e evidencias. Nao inclua Jira keys, copias de historias ou status do
Jira. Para PR e deploy, registre links/dados confirmados manualmente; nao
consulte APIs externas.

Se `enabled` estiver `false`, nao crie nem atualize arquivos de run e nao use
tools ou comandos do Workbench. Continue os gates e acompanhe as etapas na
conversa, sem registro alternativo manual. A chave nao desativa o processo SDD
nem a extensao do VS Code. Se o arquivo estiver ausente, considere o Workbench
habilitado; se estiver invalido ou sem um booleano em `sddWorkbench.enabled`,
reporte o erro e nao inicie operacoes de registro.

Com o Workbench habilitado, sempre que uma etapa mudar de estado, atualize a
etapa correspondente, o `updatedAt` do registro e acrescente a transicao em
`history`. Registre `approver`, data e evidencia somente depois da aprovacao
humana explicita. Se pedirem ajustes ou houver bloqueio/falha, registre o motivo
e nao avance a proxima etapa. Use um `run-id` slug unico derivado de
projeto/demanda/data, nunca uma Jira key. Inicialize nove etapas como
`not_started`; no primeiro commit de trabalho, registre a transicao inicial em
`history`. O registro e commitado com os artefatos da demanda. Com o Workbench
desabilitado, acompanhe as mesmas decisoes e gates na conversa, sem criar um run.

Antes de alterar um run existente com o Workbench habilitado, abra a versao oficial no VS Code e execute
**SDD Workbench: Validate SDD Run Candidate** pela Command Palette ou pelo menu
de contexto do JSON. Se ja estiver invalida, pare e solicite um checkpoint
valido; nao reordene nem reescreva o historico append-only. Prepare a alteracao
em um candidato separado cujo nome seja `<run-id>.json`, abra-o no VS Code e
execute o mesmo comando antes de substituir o original. Se a validacao falhar,
preserve o original, descarte o candidato e reporte o erro. O comando e somente
leitura: nao corrige dados nem infere aprovacoes, evidencias ou timestamps.

### 1. Especificar o resultado esperado

Descreva o que a pessoa usuaria ou sistema precisa obter, os cenarios de sucesso
e erro, as regras, restricoes e criterios de aceite observaveis. Mantenha a
especificacao funcional independente de decisoes tecnicas, a menos que sejam
restricoes existentes que precisem ser preservadas.

Primeiro escolha a rota:

- Se a solicitacao pedir para descobrir/documentar o que o sistema faz hoje,
   acione **SDD Reverse Agent**. Ele produz baseline `as-is` com evidencias e
   submete-a a revisao de fidelidade; isso nao define comportamento futuro nem
   autoriza implementacao. Se depois for pedida mudanca, obtenha fonte/decisao
   funcional e so entao acione PRD Writer para produzir a specification `to-be`.
- Se a entrada for uma solicitacao bruta, ou nao houver specification funcional
   aprovada/atual, acione o papel **PRD Writer** conforme
   `sdd/agents/prd-writer.md`. Ele transforma as fontes em rascunho de specification;
   nao aprova nem implementa. Atualize uma specification existente quando a
   funcionalidade ja estiver documentada, sem criar fonte duplicada.
- Se existir specification aprovada e suficiente, reutilize-a e nao rode o PRD
   Writer de novo. Se for uma mudanca so tecnica, registre por que a specification
   funcional continua cobrindo a demanda.

Depois, solicite aprovacao ao responsavel funcional. No run, use
`specification.in_progress` durante a elaboracao, `awaiting_approval` ao submeter
e `approved` somente apos decisao humana explicita. O papel PRD Writer nao pode
atribuir aprovador ou aprovacao por conta propria.

**Gate:** os criterios de aceite estao claros e foram confirmados por quem pode
decidir o comportamento? Se nao, registre as perguntas e aguarde a resposta.
Registre a specification vinculada e mantenha o gate `awaiting_approval` ate a
confirmacao; nao atribua aprovador ou data por inferencia.

### 2. Produzir a analise

Crie o documento de analise antes de alterar codigo em
`docs/domains/<dominio>/<feature>/analysis.md`, junto da specification da
feature.
Referencie a specification funcional aprovada e os IDs dos criterios
pertinentes. A specification e a fonte normativa unica para comportamento,
regras de negocio e criterios de aceite; nao copie esses conteudos para a
analise.

A analise descreve como os requisitos aprovados se relacionam com o sistema
existente. Registre, conforme aplicavel:

- areas, componentes, contratos e integracoes afetados por cada criterio;
- comportamento atual relevante, com referencias verificaveis a codigo, testes
   ou documentacao;
- impactos tecnicos, dependencias, restricoes e riscos;
- lacunas, conflitos ou decisoes pendentes, indicando quem deve resolve-los.

Use uma matriz de impacto para manter a ligacao sem duplicar requisitos:

| Criterio da specification | Area afetada | Estado atual e evidencia | Impacto ou risco |
|---|---|---|---|
| [ID do criterio] | [componente/contrato] | [fato e referencia] | [impacto tecnico] |

Separe fatos observados de interpretacoes. Se a analise revelar comportamento
esperado ausente, contraditorio ou ambiguo, registre a questao e pare a etapa
dependente. Atualize a specification somente apos decisao do responsavel
funcional e nova aprovacao; nao resolva a lacuna introduzindo requisito na
analise. Nesta etapa nao se implementa codigo.

**Gate:** os criterios aprovados estao mapeados para as areas afetadas? Os fatos
do estado atual tem evidencia? Riscos, conflitos e decisoes pendentes estao
explicitos, sem requisito funcional novo ou duplicado? Vincule a analise ao run
e registre sua aprovacao somente apos a confirmacao humana exigida pelo owner da
demanda.

### 3. Planejar a implementacao

Crie o plano tecnico em
`docs/domains/<dominio>/<feature>/implementation-plan.md`, pareado
com a analise. Use a specification para os requisitos
e a analise para os impactos e evidencias do estado atual. Indique componentes
e fronteiras afetados, alteracoes previstas, contratos, dados, integracoes e
estrategia de testes. Explique decisoes arquiteturais relevantes e liste o que
fica fora do escopo.

**Gate de validacao:** compare plano e especificacao. Confirme que todos os
criterios estao cobertos e que nao foram adicionadas funcionalidades nem regras
nao aprovadas. Se houver lacuna ou conflito, ajuste os documentos e valide de
novo antes de codificar.
Mantenha specification, analise e plano com estados/gates independentes; a
implementacao so inicia quando os gates obrigatorios estiverem `approved`.
Registre `implementationPlan.awaiting_approval` e aguarde aprovacao humana do
plano. Mantenha `planValidation.not_started` ate `implementationPlan.approved`.
Depois inicie `planValidation.in_progress`, conclua a comparacao e submeta
`planValidation.awaiting_approval`. Somente a confirmacao humana permite
`planValidation.approved`, com aprovador, data e evidencia. Uma lacuna bloqueia
a validacao; a aprovacao do plano sozinha nao autoriza implementar.

### 4. Implementar dentro do escopo

Implemente somente o comportamento aprovado e descrito pela especificacao e
plano validados. Siga arquitetura e padroes do sistema, reutilize componentes
adequados e evite refatoracoes sem relacao com a demanda. Se durante o trabalho
surgir uma decisao nova, pare nesse ponto: atualize analise/plano e obtenha a
validacao necessaria antes de ampliar o escopo.
Atualize `implementation.status` para `in_progress` ao iniciar e `completed`
quando o codigo previsto estiver pronto para validacao. Persista cada transicao
no run; se houver bloqueio, registre o motivo.

### 5. Testar cada criterio

Associe cada criterio de aceite a um ou mais testes. Cubra sucesso, erros e
casos limite relevantes; escolha testes unitarios, slice, integracao ou E2E de
acordo com a fronteira exercitada e `sdd/standards/05-testing.md`.
Execute os testes focados primeiro e depois os gates de qualidade aplicaveis ao
modulo. Registre o que foi executado e qualquer verificacao bloqueada.
Atualize `testing` no run; marque `completed` somente com os resultados/evidencias
exigidos. Falhas impeditivas ficam `blocked` com motivo e nao avancam para review.

Um teste que apenas confirma o comportamento atual nao aprova por si so uma
regra funcional. Testes com dependencias externas simuladas tambem nao
comprovam, isoladamente, compatibilidade com o contrato ou ambiente real.

### 6. Atualizar rastreabilidade e checklist

Atualize a matriz em
`docs/domains/<dominio>/<feature>/traceability.md` para relacionar
requisito/criterio, implementacao e teste. Se algum item nao se aplicar ou
permanecer sem cobertura, explique o motivo e registre a lacuna; nao marque como
concluido sem evidencia.

Preencha o checklist da entrega, incluindo Definition of Done e verificacoes
especificas do sistema. A rastreabilidade e o checklist complementam os testes,
nao os substituem. Atualize `traceability` no run para `in_progress` e depois
`completed`, anexando matriz/checklist ou justificando itens nao aplicaveis.

### 7. Revisao pre-PR

Delegue primeiro uma revisao independente ao SDD Review Agent em uma sessao
nova. Passe somente a specification, o diff, os testes e os standards
relevantes; nao compartilhe o historico, raciocinio ou conclusoes do
implementador. Salve o relatorio em
`docs/domains/<dominio>/<feature>/reviews/<run-id>-independent-review.md` e
vincule-o em `artifacts.independentReview`. Se o harness nao oferecer contexto novo, declare
a limitacao; nao apresente uma revisao no mesmo contexto como independente. O
agente nao altera codigo nem aprova o PR.

Revise a mudanca com `sdd/standards/06-definition-of-done.md` e
`sdd/standards/07-code-review.md`. Confirme escopo, seguranca, arquitetura,
observabilidade, testes e documentacao. Esta revisao local/pre-PR nao equivale a
aprovacao humana do Pull Request; ainda nao marque `codeReview.approved`.

### 8. Checklist, PR e code review

Preencha o checklist da entrega, incluindo DoD e verificacoes especificas do
sistema. Abra o PR com links para specification, analise, plano, run, testes e
pendencias. Ao abrir/submeter o PR para revisao, marque `codeReview` como
`in_progress`. Registre `approved` ou `changes_requested` somente conforme a
revisao humana observada; `changes_requested` exige motivo e evidencia. O
Workbench nao consulta nem altera o PR.

### 9. Implantar e encerrar

Registre `deployment` como `ready` quando os gates anteriores estiverem
aprovados e `in_progress` durante a implantacao. So use `deployed` depois de
confirmar ambiente, versao e evidencia com a pessoa responsavel. Falha/bloqueio
fica registrado com motivo. Merge do PR nao e evidencia suficiente de deploy.
Se implantacao estiver fora do escopo, use `not_applicable` somente com
aprovador, motivo e evidencia; nunca declare `deployed` nesse caso.

## Diagnóstico e Status do Ambiente

O comando `/sdd-status` e as ferramentas de diagnostico permitem verificar a prontidade do ambiente para o processo SDD.

O sistema avalia os seguintes itens:

- **Configuracao:** Verifica se `sddWorkbench.enabled` esta definido em `sdd/config.json`.
- **Contexto:** Verifica se `docs/workspace/workspace-context.md` foi inicializado e preenchido.
- **Estado do Git:** Verifica se o diretorio de trabalho esta limpo.
- **Agentes e Ferramentas:** Identifica se os adaptadores e agentes configurados estao acessiveis.
- **Workbench:** Verifica se o plugin do SDD Workbench esta ativo e funcional.
- **Persistencia:** Confirma se o sistema de registro de runs (JSON) e as tools de validacao estao operacionais.

### Status de Prontitude

O diagnostico retorna um dos seguintes estados:

- **READY:** Todos os requisitos e ferramentas para o processo SDD estao configurados e operacionais.
- **DEGRADED:** O processo SDD e possivel, mas algumas ferramentas (ex: Workbench) estao ausentes. O processo deve ser seguido manualmente.
- **BLOCKED:** Requisitos criticos (como contexto do workspace ou arquivos core) estao faltando. O processo nao pode prosseguir ate que os itens sejam corrigidos.
- **NOT_CONFIGURED:** O arquivo `sdd/config.json` ou a estrutura base do template nao foram encontrados.

Use `/sdd-status` para validar o ambiente antes de iniciar uma nova demanda.

## Artefatos e localizacao

| Artefato | Para que serve | Localizacao usual |
|---|---|---|
| Especificacao/PRD | Comportamento esperado e criterios aprovados | `docs/domains/<dominio>/<feature>/specification.md` |
| Analise | Requisitos, cenarios, impactos, riscos e perguntas | `docs/domains/<dominio>/<feature>/analysis.md` |
| Plano tecnico | Componentes e estrategia de implementacao e testes | `docs/domains/<dominio>/<feature>/implementation-plan.md` |
| Codigo e testes | Realizacao e evidencia dos criterios | Modulo do sistema em `src/` |
| Rastreabilidade | Liga requisito, codigo e teste | `docs/domains/<dominio>/<feature>/traceability.md` |
| Checklist e PR | Evidencia de DoD, revisao e entrega | Checklist da demanda e Pull Request |
| Registro da execucao | Status por etapa, aprovacao, datas, historico e evidencias | `docs/plan/sdd-runs/<run-id>.json` |

Os nomes qualificados evitam colisao entre sistemas. Preserve convencoes
existentes no sistema e adicione links entre artefatos para manter a navegacao.

## Usando os agentes SDD no VS Code

Quando os agentes especializados estiverem disponiveis, selecione o **SDD
Orchestrator** como ponto de entrada para uma demanda completa. Informe o
sistema, a fonte do requisito, o estado/aprovacao da especificacao e a mudanca
esperada. O orquestrador pode encaminhar partes delimitadas aos agentes de
analise, contexto, impacto, especificacao, implementacao, revisao e validacao.

Mantenha as etapas separadas e aprove os gates antes de avancar. Em particular,
nao solicite implementacao enquanto requisito e plano nao estiverem validados.
Agentes especialistas nao substituem aprovacao de Produto, owners tecnicos ou
execucao dos testes.

### Qual agente usar em cada etapa

O **SDD Orchestrator** coordena uma demanda completa. Também e possivel chamar
um especialista diretamente quando a tarefa estiver delimitada. Use a matriz
abaixo como roteamento; os gates de aprovacao continuam valendo mesmo quando o
Orchestrator coordena o fluxo.

| Etapa do SDD | Agente recomendado | Como usar |
|---|---|---|
| Definir/entender o requisito | **SDD Context Agent**; **SDD Analysis Agent** quando a entrada for story, Jira, PDF ou documento | Consolidar requisito, fonte, contexto e duvidas; nao presumir regra ausente. |
| Recuperar comportamento atual | **SDD Reverse Agent** | Registrar baseline `as-is` com evidencias no run; aprovar apenas fidelidade, nunca inferir requisito `to-be` ou liberar implementacao. |
| Analisar impactos | **SDD Impact Agent** | Identificar impactos funcionais, tecnicos e de especificacao, riscos e lacunas. |
| Criar specification a partir de requisito bruto | Papel **PRD Writer** de `sdd/agents/prd-writer.md` | Preparar specification funcional; nao aprova nem implementa; aguardar confirmacao do owner. |
| Atualizar specification tecnica existente | **SDD Specification Agent** | Atualizar documento SDD dentro dos requisitos aprovados; nao redefinir regra de negocio. |
| Produzir o plano tecnico | **SDD Orchestrator**, com apoio do **SDD Impact Agent** | Nao ha agente dedicado a plano no catalogo atual. Pedir ao Orchestrator para gerar o plano com base na analise e nos impactos e revisar com a equipe antes do gate. |
| Validar especificacao e plano antes do codigo | **SDD Validation Agent** | Conferir rastreabilidade e cobertura requisito-specification-plano-evidencia; resolver lacunas antes de liberar implementacao. A aprovacao funcional continua sendo do owner. |
| Implementar e cobrir com testes | **SDD Implementation Agent** | Implementar somente a especificacao e o plano aprovados; executar os testes focados e reportar verificacoes que nao puder executar. |
| Revisar a implementacao | **SDD Review Agent** | Revisar aderencia a specification, padroes, arquitetura e testes; corrigir ou encaminhar achados antes do PR. |
| Validar rastreabilidade final | **SDD Validation Agent** | Confirmar ligacao entre requisito, especificacao, codigo, testes e evidencias finais. |

Casos condicionais: use **SDD Reverse Agent** para recuperar uma baseline `as-is`
a partir de codigo/testes quando ela estiver ausente ou desatualizada; ela requer
revisao de fidelidade. Para mudar comportamento, produza depois uma specification
`to-be` aprovada a partir de fonte funcional. Para implementacao
React/Next.js/TypeScript, use **SDD Frontend Developer Agent** depois da
aprovacao da especificacao e do plano. Use **SDD Jira Workflow Agent** somente
quando a demanda pedir explicitamente uma inspecao ou mudanca de status no Jira,
e **SDD Confluence Publisher** quando pedir publicacao no Confluence. Esses
agentes nao substituem etapas do fluxo.

### Prompts de partida
Informe somente a demanda ou o objetivo da etapa. Identifique os artefatos e o
run existentes, consulte as instrucoes aplicaveis e use as tools do SDD
Workbench para registrar o trabalho. Pergunte apenas quando faltar uma decisao
ou informacao que nao possa ser obtida nos documentos do projeto.

**Etapa 0 — Confirmar, criar ou atualizar uma specification funcional:**

> SDD Orchestrator: prepare ou atualize a Specification funcional para
> [sistema/feature]. Reutilize uma Specification aprovada e suficiente, se
> existir; caso contrario, assuma o papel PRD Writer e submeta o rascunho para
> aprovacao funcional. Nao implemente.

**Etapa 1 — Analisar uma demanda, sem implementar:**

> Analise [demanda] conforme a Etapa 1 do processo e produza o mapa de impactos
> e evidencias. Nao implemente nem crie requisitos.

**Etapa 2 — Produzir o plano, depois das aprovacoes necessarias:**

> Produza o plano de implementacao conforme a Etapa 2 do processo e submeta-o
> para aprovacao. Nao implemente.

**Etapa 3 — Validar o plano antes da implementacao:**

> Valide o plano conforme a Etapa 3 do processo e registre o resultado. Nao
> implemente nem aprove sem decisao humana.

**Etapa 4 — Implementar uma demanda pelo perfil `full`:**

> Implemente a demanda conforme a Specification aprovada, o plano validado e os
> standards do projeto. Se surgir divergencia ou escopo novo, pare e consulte o
> responsavel.

**Etapa 5 — Executar testes e registrar resultados:**

> Execute os testes previstos para a demanda e registre comandos, resultados e
> bloqueios conforme a Etapa 5. Nao declare cobertura sem evidencia.

**Etapa 6 — Atualizar rastreabilidade e checklist:**

> Atualize a rastreabilidade e o checklist da entrega conforme a Etapa 6,
> vinculando as evidencias e justificando lacunas ou itens nao aplicaveis.

**Rota condicional — Fazer uma pequena correcao pelo perfil `lightweight`:**

> Avalie se a correcao e elegivel ao perfil `lightweight` e siga os criterios e
> gates definidos no processo. Se nao for elegivel ou surgir escopo novo, use o
> perfil `full`.

**Etapa 7 — Revisar a implementacao:**

> Revise a implementacao conforme a Etapa 7 do processo e registre os achados.
> Faca a revisao independente em uma sessao nova; nao aprove o PR.

**Etapa 8 — Completar o checklist e abrir o PR:**

> Complete o checklist e prepare o PR conforme a Etapa 8 do processo. Registre
> somente resultados de revisao humana que estejam confirmados.

**Etapa 9 — Registrar o deployment:**

> Registre o deployment confirmado conforme a Etapa 9 do processo. Nao infira
> deploy por merge ou CI.

**Rota condicional — Reversa, para documentar o comportamento existente:**

> Documente o comportamento atual de [funcionalidade] conforme a rota Reverse.
> Vincule evidencias e submeta a baseline para revisao humana de fidelidade;
> nao implemente nem infira comportamento futuro.

## SDD Workbench

O SDD Workbench e uma extensao do VS Code para navegar por documentos e
acompanhar execucoes registradas em
`docs/plan/sdd-runs/<run-id>.json`. A view **Runs** e somente leitura: exibe o
perfil, estados, aprovacoes, evidencias, artefatos e historico persistidos. As
ferramentas guardadas do Copilot podem validar candidatos e consultar, criar ou
registrar transicoes no run; `Save SDD Run` permanece disponivel para
compatibilidade durante a migracao. Essas ferramentas aplicam o contrato e os
gates do run, mas nao aprovam etapas, inventam evidencias nem substituem a
confirmacao humana. Registre no run apenas transicoes e fatos observados.

O comando **Prepare SDD Phase Instructions** prepara contexto da fase para
revisao no Chat, sem alterar o run nem enviar a tarefa automaticamente. A ficha
de contexto do workspace nao e anexada automaticamente aos pedidos enviados ao
modelo. Consulte a secao [SDD Workbench](../../README.md#sdd-workbench) do
README do template para instalacao e limites atuais da extensao. O JSON
versionado continua sendo o registro da execucao;
nao condicione o processo a uma versao especifica do Workbench.

## Exemplo deste repositorio
Use o [indice de dominios e features](../../docs/domains/README.md) para localizar
documentos. Verifique o estado e a evidencia de aprovacao antes de tratar uma
specification como fonte de comportamento esperado.

## Referencias

- [Processo SDD](lifecycle.md)
- [PRD Writer](../agents/prd-writer.md)
- [Indice de dominios e features](../../docs/domains/README.md)
- [Definition of Done](../standards/06-definition-of-done.md)
- [Code Review](../standards/07-code-review.md)