# Specification Driven Development (SDD)

## Objetivo

Toda funcionalidade deve ser desenvolvida seguindo um processo orientado por especificação.

A especificação funcional é a única fonte de verdade para os requisitos de negócio.

Nunca implemente uma funcionalidade diretamente a partir de um pedido do usuário sem antes analisar sua especificação.

O perfil padrao e `full`. Use `workflow: "lightweight"` somente para correcoes
localizadas elegiveis segundo o Manual SDD, vinculadas a uma specification
aprovada existente. Analysis, Implementation Plan, Plan Validation e
Traceability podem ser dispensadas explicitamente; implementacao, testes,
revisao independente, revisao humana do PR e registro de deploy continuam
obrigatorios conforme aplicavel.

## Registro da Execução

Quando `sddWorkbench.enabled` estiver `true` em `sdd/config.json`, cada demanda
deve possuir um registro SDD versionado em
`docs/plan/sdd-runs/<run-id>.json`, conforme o contrato da
[execucao SDD](governance.md). Se estiver `false`, nao crie nem
atualize registros; siga o processo e os gates sem persistencia de run.
A execucao SDD e responsavel por atualizar etapas, estados, aprovadores, datas e
evidencias durante o fluxo. Ferramentas podem validar e persistir transicoes
explicitamente solicitadas, mas nao definem o processo nem inferem aprovacoes.

Com o registro habilitado, crie-o ao iniciar a analise e atualize-o em cada
transicao. Nunca marque uma aprovacao sem confirmacao explicita do aprovador,
nem declare `deployed` sem ambiente, versao e evidencia. Se nao puder persistir
a transicao, reporte a falha e nao declare o estado como registrado.

---

# Documentos de Entrada

Antes de iniciar qualquer implementação, leia obrigatoriamente:

- `sdd/docs/ai/00-instructions.md`
- `sdd/standards/*`
- `docs/domains/<dominio>/<feature>/specification.md`
- `docs/domains/<dominio>/<feature>/sources/*` quando houver fontes anexas

Caso exista conflito entre documentação e código existente, informe antes de prosseguir.

---

## Rotas de Execução

O framework suporta três rotas de execucao baseadas na complexidade e risco da demanda:

- **L1 — Quick Change:** Mudanças de baixo risco e baixo impacto (ex: correções de texto, UI simples, ajustes de configuração). O fluxo e simplificado para acelerar a entrega sem comprometer a seguranca.
- **L2 — Standard Feature:** Funcionalidades padrao de negocio. Segue o fluxo completo de SDD para garantir analise de impacto, planejamento e rastreabilidade.
- **L3 — Complex:** Mudanças arquiteturais, integrações complexas, novas tecnologias ou funcionalidades com alto impacto de risco. Requer o fluxo completo de SDD com revisoes ampliadas e documentos de decisao (ADRs) adicionais.

A selecao da rota deve ser feita na triagem inicial. Se durante a `Analysis` (L1/L2) for identificado um risco arquitetural ou de seguranca nao previsto, a demanda deve ser escalada para a rota L3.

---

# Fluxo de Desenvolvimento

## Inicio e controle da execucao

Antes de iniciar uma demanda, consulte `sdd/config.json`. Quando
`sddWorkbench.enabled` estiver `true`, crie
`docs/plan/sdd-runs/<run-id>.json` conforme a
[documentacao canonica do registro SDD](governance.md). O registro
versionado e a fonte SDD dos status e evidencias; a execucao/agente responsavel
atualiza o registro a cada transicao. As views do Workbench sao somente leitura;
as ferramentas guardadas podem validar, consultar, criar e registrar transicoes
explicitamente solicitadas. Elas nao definem o processo nem inferem aprovacoes,
evidencias ou timestamps. Quando `enabled` estiver `false`, nao crie nem altere
o registro, nao use ferramentas do Workbench e acompanhe os gates na conversa.

Nao inclua Jira IDs, historias, status ou dados sincronizados. Nenhuma aprovacao
pode ser inferida: registre aprovador, data e evidencia somente apos confirmacao
humana. Se uma transicao nao puder ser salva, informe a falha e nao declare o
estado como persistido.

## Etapa 0 — Specification

Antes da analise, localize a specification funcional da demanda e verifique se
esta aprovada e atual. Siga uma das duas rotas:

1. **Specification aprovada e suficiente:** vincule-a ao run. Registre como
	`approved` somente se houver evidencia de aprovacao; nao deduza pelo nome,
	conteudo ou existencia do arquivo. Nao acione o PRD Writer sem necessidade.
2. **Requisito bruto, specification ausente ou desatualizada:** acione o papel
	**PRD Writer** definido em `sdd/agents/prd-writer.md` para criar ou atualizar a
	specification funcional. O PRD Writer produz um rascunho, nao aprova nem
	implementa. Registre `specification.in_progress` durante a elaboracao,
	`awaiting_approval` ao submeter e `approved` somente apos confirmacao humana.

Se a solicitacao for explicitamente reconstruir/documentar o comportamento
implementado, acione **SDD Reverse Agent** antes dessas rotas. Ele produz uma
baseline `as-is`, classificada por evidencias, e submete-a a revisao de
fidelidade (`awaiting_approval`). Essa revisao nao define comportamento futuro.
Nao acione PRD Writer a partir de codigo/testes isolados e nao avance para uma
implementacao desejada enquanto nao houver fonte funcional/decisao de Produto e
specification `to-be` aprovada. O PRD Writer entra somente quando essa fonte de
produto estiver disponivel.

Se a fidelidade da baseline for confirmada, registre `specification.approved`
com `reason` deixando claro que e aprovacao de fidelidade `as-is`, nao aprovacao
funcional `to-be`. Isso encerra apenas a recuperacao documental. Implementacao
continua bloqueada ate existir uma specification funcional `to-be` aprovada.

Se a alteracao for somente tecnica, mas a specification funcional aprovada
continuar suficiente, nao reescreva a specification; registre a justificativa
no run/analise e prossiga para analise apos confirmar o gate. O **SDD
Specification Agent** pode estruturar/atualizar documentos SDD tecnicos, mas nao
substitui o PRD Writer quando falta definir o que o produto deve fazer.

## Etapa 1 — Análise

Objetivo:

Mapear como os criterios da specification funcional aprovada se relacionam com
o sistema existente. A specification e a fonte normativa unica para
comportamento esperado, regras de negocio e criterios de aceite; a analise nao
os duplica nem acrescenta requisitos.

Gerar:

```

docs/domains/<dominio>/<feature>/analysis.md

```

O documento deve conter, conforme aplicavel:

- referencia a specification aprovada e IDs dos criterios pertinentes;
- mapa de criterios para areas, componentes, contratos e integracoes afetados;
- comportamento atual relevante, com evidencias verificaveis em codigo, testes
	ou documentacao;
- impactos tecnicos, dependencias, restricoes e riscos com evidencia;
- alternativas tecnicas relevantes que precisam de avaliacao no plano, sem
	escolher arquitetura nesta etapa;
- lacunas, conflitos ou decisoes pendentes, indicando quem deve resolve-los.

Separe fatos observados de interpretacoes. Se a analise revelar comportamento
esperado ausente, contraditorio ou ambiguo, registre a questao e interrompa a
etapa dependente. Atualize a specification somente apos decisao do responsavel
funcional e nova aprovacao; nao resolva a lacuna introduzindo um requisito na
analise.

Não implemente código nesta etapa.

Gate: os criterios aprovados estao mapeados para as areas afetadas? Os fatos do
estado atual tem evidencia? Riscos, conflitos e decisoes pendentes estao
explicitos, sem requisito funcional novo ou duplicado?

Apos Specification estar aprovada e vinculada, marque `analysis` como
`in_progress`. Ao concluir a analise, vincule o documento e atualize a etapa
para `awaiting_approval`; somente uma confirmacao humana permite marcar
`approved`.

---

## Etapa 2 — Planejamento

Objetivo:

Transformar a análise em um plano técnico.

Gerar:

```

docs/domains/<dominio>/<feature>/implementation-plan.md

```

O plano deve conter:

- arquitetura proposta em nivel suficiente para explicar componentes, fronteiras,
	fluxos de dados e integracoes afetados;
- alternativas tecnicas viaveis consideradas e justificativa da opcao escolhida,
	incluindo trade-offs relevantes de complexidade, custo, desempenho,
	escalabilidade e operacao;
- riscos tecnicos, modos de falha e limites conhecidos, com mitigacoes, controles
	ou decisoes pendentes e seus responsaveis, incluindo seguranca e escalabilidade
	quando aplicaveis;
- componentes envolvidos;
- classes novas;
- classes alteradas;
- endpoints;
- DTOs;
- entidades;
- serviços;
- repositórios;
- integrações;
- eventos;
- alterações de banco;
- estratégia de testes.

Justifique decisões arquiteturais relevantes.
Avalie as alternativas quando houver mais de uma opcao tecnica viavel. Se uma
restricao aprovada determinar a solucao ou nao houver alternativa real, registre
essa justificativa. Nao invente metricas, riscos ou mitigacoes; registre
incertezas e bloqueie a aprovacao do plano quando uma lacuna critica impedir a
avaliacao. Mantenha requisitos funcionais e decisoes aprovadas na Specification;
nao promova uma preferencia tecnica a requisito de produto.

Registre a specification e a analise como artefatos vinculados. Marque
`implementationPlan` como `awaiting_approval` ao submeter o plano e aguarde a
aprovacao humana do responsavel tecnico. Somente depois de
`implementationPlan.approved`, inicie `planValidation.in_progress`.
Aprovacao do plano nao substitui a aprovacao da validacao nem autoriza implementar.

---

## Etapa 3 — Validação

Pre-condicao: `implementationPlan.approved`. Mantenha `planValidation` como
`not_started` enquanto o plano aguarda aprovacao. Ao iniciar a comparacao,
registre `planValidation.in_progress`.

Compare o plano com a especificação e com o mapa de impactos da análise. Use a
especificação para validar o comportamento e os critérios; use a análise para
confirmar que as áreas afetadas e os fatos do estado atual foram considerados.

Confirme que:

- todos os requisitos estão cobertos;
- nenhuma funcionalidade extra será implementada;
- nenhuma regra de negócio foi omitida;
- alternativas tecnicas e trade-offs relevantes foram considerados, ou sua
	nao aplicabilidade foi justificada;
- riscos, limites e mitigacoes tecnicas relevantes estao registrados, com
	lacunas e responsaveis explicitados.

Caso exista qualquer inconsistência, interrompa a implementação.

Ao concluir a comparacao, vincule a evidencia e marque
`planValidation.awaiting_approval`; somente a confirmacao humana autoriza
`planValidation.approved`.

---

## Etapa 4 — Implementação

Implemente apenas o que está previsto em:

- `docs/domains/<dominio>/<feature>/specification.md`
- `docs/domains/<dominio>/<feature>/implementation-plan.md`

A specification define o comportamento esperado. A análise fornece contexto
dos impactos e evidências do estado atual; não é uma fonte adicional de
requisitos. Se o plano ou a análise divergirem da specification, interrompa e
resolva a divergência antes de implementar.

Sempre seguir os padrões definidos em `sdd/standards/`.

Reutilize componentes existentes sempre que possível.

Evite alterações fora do escopo.

Marque `implementation` como `in_progress` somente depois dos gates documentais
necessarios estarem `approved`; marque `completed` quando o escopo aprovado
estiver implementado e a evidencia de codigo estiver vinculada.

---

## Etapa 5 — Testes

Implemente os testes necessários para validar a funcionalidade.

Sempre considerar:

- testes unitários;
- testes de integração;
- cenários de erro;
- edge cases.

Todo requisito funcional deve possuir pelo menos um teste correspondente.

Registre `testing` como `in_progress` durante a execucao e `completed` somente
quando os testes requeridos tiverem resultado documentado. Falha, bloqueio ou
verificacao indisponivel devem permanecer explicitos no registro e na evidencia.

---

## Etapa 6 — Rastreabilidade

Atualize:

```

docs/domains/<dominio>/<feature>/traceability.md

```

Armazene fontes originais utilizadas em
`docs/domains/<dominio>/<feature>/sources/`; a caixa de entrada
`docs/input/inbox/` é apenas para triagem.

Relacionando:

- requisito;
- implementação;
- testes.

Exemplo:

| Requisito | Código | Testes |
|-----------|--------|---------|
| REQ-001 | CustomerService | CustomerServiceTest |

Atualize `traceability` no run para `in_progress`; marque `completed` quando a
matriz estiver atualizada e o checklist preenchido, com referencias/evidencias
ou justificativas para itens nao aplicaveis.

---

## Etapa 7 — Revisão

Antes da revisao local, delegue revisao independente ao SDD Review Agent em uma
sessao nova, sem historico ou conclusoes do implementador. Forneca somente a
specification, o diff, os testes e os standards relevantes. Registre o relatorio
como evidencia; ele nao substitui a aprovacao humana do PR nem define
`codeReview.approved`.

Execute uma revisão utilizando:

- Definition of Done
- Code Review

Verifique:

- arquitetura;
- performance;
- segurança;
- observabilidade;
- testes;
- aderência aos padrões.

Esta revisao local/pre-PR nao equivale a aprovacao humana do Pull Request; ainda
nao marque `codeReview.approved`.

## Etapa 8 — Checklist e Pull Request

Preencha o checklist da entrega com os critérios de Definition of Done e as
verificações específicas do sistema. Abra o Pull Request somente depois de
conferir a especificação, o plano, os testes e a rastreabilidade. No PR, informe
os documentos relacionados, os testes executados e as pendências ou riscos
conhecidos.

Registre o estado de `codeReview` e a referencia do PR no run somente apos
observar a revisao humana. Nao consulte o provedor do PR nem trate merge como
implantacao.

Ao abrir/submeter o PR para revisao, marque `codeReview` como `in_progress` e
vincule o PR. Registre `approved` ou `changes_requested` somente conforme a
revisao humana observada; `changes_requested` exige motivo e evidencia.

## Etapa 9 — Implantação

Apos a revisao e os gates de entrega, a pessoa responsavel registra `deployment`
como `ready`, `in_progress`, `deployed`, `failed` ou `blocked`, conforme a
execucao real. Marque `deployed` somente com ambiente, versao, data e evidencia
de implantacao confirmada. O merge do PR, isoladamente, nao comprova deploy.

Ao alterar qualquer estado, atualize `updatedAt` e acrescente um evento
cronologico ao `history` do registro. A lista de estados permitidos, regras por
etapa, aprovadores e campos obrigatorios esta definida em
`sdd/core/governance.md`.

Se implantacao estiver fora do escopo, use `not_applicable` somente com
aprovador, motivo e evidencia; nunca declare `deployed` nesse caso.

---

## Critérios para Finalização

Uma funcionalidade somente pode ser considerada concluída quando:

- todos os requisitos foram implementados;
- nenhum requisito extra foi adicionado;
- todos os testes passaram;
- a arquitetura foi respeitada;
- o Definition of Done foi atendido;
- a revisão foi concluída;
- o checklist da entrega foi preenchido;
- o Pull Request registra evidências e pendências;
- a implantacao foi registrada como `deployed` com ambiente, versao e evidencia
	ou como `not_applicable` com aprovador, motivo e evidencia.

Caso qualquer um desses critérios não seja atendido, informe explicitamente antes de finalizar.

Para instruções operacionais, exemplos e prompts, consulte o
[Manual de Uso do SDD](manual.md).

---

## Matriz de Aplicabilidade

A matriz abaixo define quais documentos e gates sao obrigatorios, simplificados
ou condicionais para cada rota de execucao:

| Artefato / Gate | L1 — Quick Change | L2 — Standard Feature | L3 — Complex |
| :--- | :--- | :--- | :--- |
| **Specification** | Obrigatorio (Simplificado) | Obrigatorio | Obrigatorio (Detalhado) |
| **Analysis** | Opcional | Obrigatorio | Obrigatorio (Detalhado) |
| **Implementation Plan** | Opcional | Obrigatorio | Obrigatorio |
| **Architecture / ADR** | N/A | Conforme Necessidade | Obrigatorio (se aplicavel) |
| **Risk Assessment** | Minimal | Obrigatorio | Obrigatorio (Detalhado) |
| **Test Plan** | Obrigatorio | Obrigatorio | Obrigatorio |
| **Traceability** | Simplificado | Obrigatorio | Completo |
| **Code Review** | Obrigatorio | Obrigatorio | Obrigatorio |
| **Security Review** | Condicional | Condicional | Obrigatorio (se aplicavel) |
| **Deployment Evidence** | Condicional | Condicional | Obrigatorio (se aplicavel) |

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