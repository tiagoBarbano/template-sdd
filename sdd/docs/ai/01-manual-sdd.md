# Manual de Uso do SDD

Este manual explica como conduzir uma demanda usando o processo Specification
Driven Development (SDD) deste repositorio, desde a definicao do requisito ate a
abertura do Pull Request.

O SDD evita que uma implementacao dependa de suposicoes: primeiro se confirma o
comportamento esperado, depois se planeja a solucao, implementa, testa e registra
a rastreabilidade.

## Quando usar

Use o fluxo para funcionalidades novas, mudancas de comportamento, correcoes que
envolvam regra funcional e alteracoes que cruzem componentes ou sistemas. Para
uma mudanca puramente mecanica e de baixo risco, mantenha a analise proporcional,
mas ainda confira a especificacao, os padroes e os testes relevantes.

## Antes de comecar

1. Identifique o sistema e a demanda: historia, card, documento, defeito ou
   comportamento a alterar.
2. Leia `docs/ai/00-instructions.md` e
   `docs/ai/specification-driven-development.md`.
3. Leia `docs/workspace/workspace-context.md` para entender os projetos e suas
   responsabilidades. Use como contexto, nunca como substituto de requisitos
   funcionais aprovados.
4. Abra a especificacao pelo indice em `docs/specifications/README.md` e leia os
   documentos relacionados ao fluxo. Para mudanca existente, leia tambem a
   rastreabilidade e os riscos/lacunas.
5. Leia os padroes tecnicos aplicaveis em `docs/standards/`, em especial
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

No inicio de cada demanda, crie `docs/plan/sdd-runs/<run-id>.json` conforme o
contrato em [Registro de Execucao SDD](sdd-execution-record.md), validado pelo
schema canonico [sdd-run.schema.json](sdd-run.schema.json).
O arquivo versionado e a fonte SDD para etapa, status e evidencias. Nao inclua
Jira keys, copias de historias ou status do Jira. Para PR e deploy, registre
links/dados confirmados manualmente; nao consulte APIs externas.

Sempre que uma etapa mudar de estado, atualize a etapa correspondente, o
`updatedAt` do registro e acrescente a transicao em `history`. Registre
`approver`, data e evidencia somente depois da aprovacao humana explicita. Se
pedirem ajustes ou houver bloqueio/falha, registre o motivo e nao avance a
proxima etapa. Use um `run-id` slug unico derivado de projeto/demanda/data, nunca
uma Jira key. Inicialize nove etapas como `not_started`; no primeiro commit de
trabalho, registre a transicao inicial em `history`. O registro e commitado com
os artefatos da demanda.

Antes de alterar um run existente, abra a versao oficial no VS Code e execute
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
   `docs/ai/prd-writer.md`. Ele transforma as fontes em rascunho de specification;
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

Crie o documento de analise antes de alterar codigo. O processo base indica
`docs/plan/analysis.md`; neste repositorio, onde ha varios sistemas e analises
paralelas, use um nome qualificado pelo sistema/feature, seguindo os exemplos em
`docs/plan/` (por exemplo, `docs/plan/<sistema>-<feature>-analysis.md`).
Referencie a especificacao que esta sendo analisada.

Registre objetivo, requisitos funcionais e nao funcionais, regras, fluxos,
pre-condicoes, pos-condicoes, validacoes, restricoes, dependencias, integracoes,
riscos, ambiguidades e perguntas abertas. Separe fatos comprovados de
interpretacoes e decisoes ainda pendentes.

**Gate:** cada criterio de aceite esta entendido? As perguntas que impedem uma
decisao estao resolvidas? Nesta etapa nao se implementa codigo.
Vincule a analise ao run e registre sua aprovacao somente apos a confirmacao
humana exigida pelo owner da demanda.

### 3. Planejar a implementacao

Crie o plano tecnico em `docs/plan/implementation-plan.md` ou em um arquivo com
nome qualificado, pareado com a analise. Indique componentes e fronteiras
afetados, alteracoes previstas, contratos, dados, integracoes e estrategia de
testes. Explique decisoes arquiteturais relevantes e liste o que fica fora do
escopo.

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
acordo com a fronteira exercitada e `docs/standards/05-testing.md`.
Execute os testes focados primeiro e depois os gates de qualidade aplicaveis ao
modulo. Registre o que foi executado e qualquer verificacao bloqueada.
Atualize `testing` no run; marque `completed` somente com os resultados/evidencias
exigidos. Falhas impeditivas ficam `blocked` com motivo e nao avancam para review.

Um teste que apenas confirma o comportamento atual nao aprova por si so uma
regra funcional. Testes com dependencias externas simuladas tambem nao
comprovam, isoladamente, compatibilidade com o contrato ou ambiente real.

### 6. Atualizar rastreabilidade e checklist

Atualize `traceability.md` da especificacao para relacionar requisito/criterio,
implementacao e teste. Se algum item nao se aplicar ou permanecer sem cobertura,
explique o motivo e registre a lacuna; nao marque como concluido sem evidencia.

Preencha o checklist da entrega, incluindo Definition of Done e verificacoes
especificas do sistema. A rastreabilidade e o checklist complementam os testes,
nao os substituem. Atualize `traceability` no run para `in_progress` e depois
`completed`, anexando matriz/checklist ou justificando itens nao aplicaveis.

### 7. Revisao pre-PR

Revise a mudanca com `docs/standards/06-definition-of-done.md` e
`docs/standards/07-code-review.md`. Confirme escopo, seguranca, arquitetura,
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

## Artefatos e localizacao

| Artefato | Para que serve | Localizacao usual |
|---|---|---|
| Especificacao/PRD | Comportamento esperado e criterios aprovados | `docs/specifications/<sistema>/` ou fonte de produto vinculada |
| Analise | Requisitos, cenarios, impactos, riscos e perguntas | `docs/plan/<sistema>-<feature>-analysis.md` |
| Plano tecnico | Componentes e estrategia de implementacao e testes | `docs/plan/<sistema>-<feature>-implementation-plan.md` |
| Codigo e testes | Realizacao e evidencia dos criterios | Modulo do sistema em `src/` |
| Rastreabilidade | Liga requisito, codigo e teste | `docs/specifications/<sistema>/traceability.md` |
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
| Criar specification a partir de requisito bruto | Papel **PRD Writer** de `docs/ai/prd-writer.md` | Preparar specification funcional; nao aprova nem implementa; aguardar confirmacao do owner. |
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

**Analise, sem implementar:**

> Use o processo SDD deste repositorio para analisar [demanda] no sistema
> [sistema]. Leia a fonte [caminho/link] e a especificacao atual
> [caminho]. Confirme o estado da especificacao, identifique conflitos,
> ambiguidades, riscos e perguntas. Produza a analise no local convencionado.
> Nao altere codigo nem avance para implementacao.

**PRD Writer, quando nao ha specification aprovada:**

> Atue conforme `docs/ai/prd-writer.md`. Analise as fontes fornecidas e crie ou
> atualize a specification funcional em `docs/specifications/<sistema>/`.
> Registre `specification.in_progress` durante a redacao e `awaiting_approval`
> ao submeter para aprovacao. Nao invente requisitos, nao implemente nem registre
> aprovacao; vincule o artefato ao run [run-id] e pare para decisao humana.

**Plano, depois de validar a analise:**

> Com base na especificacao [caminho] e na analise aprovada [caminho], produza o
> plano tecnico SDD. Mapeie cada criterio para componentes e testes, declare o
> que fica fora do escopo e sinalize qualquer requisito sem decisao. Nao altere
> codigo.

**Implementacao, depois de aprovar o plano:**

> Implemente apenas a especificacao [caminho] e o plano validado [caminho].
> Cubra os criterios com testes, atualize a rastreabilidade e execute os testes
> focados. Se encontrar uma regra ambigua ou uma mudanca de escopo necessaria,
> pare e reporte em vez de presumir.

**Revisao/validacao:**

> Compare a implementacao com a especificacao [caminho], o plano [caminho], a
> rastreabilidade e os padroes do repositorio. Liste primeiro lacunas, riscos e
> criterios sem evidencia; nao considere comportamento de baseline como aceite
> funcional. Atualize o registro SDD [run-id] apenas com resultados observados;
> nao invente aprovacao nem status de PR/deploy.

**Reversa, para documentar o comportamento existente:**

> Use o padrao do **SDD Reverse Agent** para a funcionalidade [funcionalidade],
> no run [run-id]. Recupere somente o comportamento `as-is` a partir de codigo,
> testes e documentacao; classifique observacoes/inferencias/conflitos e vincule
> evidencias. Marque `specification.awaiting_approval` para revisao de fidelidade
> humana e pare. Nao use PRD Writer para inferir comportamento futuro, nao
> implemente e nao avance para Analysis/Implementation sem specification `to-be`
> aprovada quando a demanda for alterar comportamento.

## SDD Workbench

O SDD Workbench e um recurso de navegacao no VS Code para consultar a ficha de
contexto, specifications, analises e execucoes SDD. A execucao do processo
mantem os estados; o Workbench apenas le e exibe os registros, sem aprovar ou
alterar status. A ficha de contexto nao e enviada automaticamente ao modelo.
Consulte a [especificacao do SDD Workbench](../specifications/sdd-workbench/INDEX.md)
e seu [README de uso](../../sdd-workbench/README.md). O acompanhamento de runs
depende da implementacao da V3; ate la, mantenha o JSON versionado mesmo sem
visualizacao na extensao.

## Exemplo deste repositorio

A especificacao do [Gerador e Orquestra](../specifications/sboot-auto-cota-gerador-orquestra/README.md)
esta identificada como baseline tecnica experimental. Ela documenta codigo e
testes observados e lista riscos e lacunas. Para alterar um desses fluxos, o
primeiro passo e obter validacao funcional dos pontos pendentes e atualizar os
criterios aprovados; nao e correto tratar automaticamente `AC-GO-*` da baseline
como aceite de negocio.

## Referencias

- [Processo SDD](specification-driven-development.md)
- [PRD Writer](prd-writer.md)
- [Indice de especificacoes](../specifications/README.md)
- [Definition of Done](../standards/06-definition-of-done.md)
- [Code Review](../standards/07-code-review.md)