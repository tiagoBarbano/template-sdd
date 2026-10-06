# Specification Driven Development (SDD)

## Objetivo

Toda funcionalidade deve ser desenvolvida seguindo um processo orientado por especificação.

A especificação funcional é a única fonte de verdade para os requisitos de negócio.

Nunca implemente uma funcionalidade diretamente a partir de um pedido do usuário sem antes analisar sua especificação.

## Registro da Execução

Cada demanda deve possuir um registro SDD versionado em
`docs/plan/sdd-runs/<run-id>.json`, conforme o contrato da
[execucao SDD](04-sdd-execution-record.md).
A execucao SDD e responsavel por atualizar etapas, estados, aprovadores, datas e
evidencias durante o fluxo. Ferramentas consumidoras podem le-lo em modo somente
leitura, mas nao definem o processo nem aprovam/alteram estados.

Crie o registro ao iniciar a analise e atualize-o em cada transicao. Nunca marque
uma aprovacao sem confirmacao explicita do aprovador, nem declare `deployed` sem
ambiente, versao e evidencia. Se nao puder persistir a transicao, reporte a falha
e nao declare o estado como registrado.

---

# Documentos de Entrada

Antes de iniciar qualquer implementação, leia obrigatoriamente:

- `docs/ai/00-instructions.md`
- `docs/standards/*`
- `docs/specifications/<sistema>/*`
- `docs/specifications/*`

Caso exista conflito entre documentação e código existente, informe antes de prosseguir.

---

# Fluxo de Desenvolvimento

## Inicio e controle da execucao

Ao iniciar uma demanda, crie `docs/plan/sdd-runs/<run-id>.json` conforme a
[documentacao canonica do registro SDD](04-sdd-execution-record.md). O
registro versionado e a fonte SDD dos status e evidencias; a execucao/agente
responsavel atualiza o registro a cada transicao. Ferramentas de acompanhamento
sao consumidoras opcionais em modo somente leitura.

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
	**PRD Writer** definido em `docs/ai/02-prd-writer.md` para criar ou atualizar a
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

Compreender completamente a especificação.

Gerar:

```

docs/plan/analysis.md

```

O documento deve conter:

- objetivo;
- requisitos funcionais;
- requisitos não funcionais;
- regras de negócio;
- fluxos principais;
- fluxos alternativos;
- pré-condições;
- pós-condições;
- validações;
- restrições;
- dependências;
- integrações;
- riscos;
- ambiguidades;
- dúvidas para o cliente.

Não implemente código nesta etapa.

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

docs/plan/implementation-plan.md

```

O plano deve conter:

- arquitetura proposta;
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

Compare o plano com a especificação.

Confirme que:

- todos os requisitos estão cobertos;
- nenhuma funcionalidade extra será implementada;
- nenhuma regra de negócio foi omitida.

Caso exista qualquer inconsistência, interrompa a implementação.

Ao concluir a comparacao, vincule a evidencia e marque
`planValidation.awaiting_approval`; somente a confirmacao humana autoriza
`planValidation.approved`.

---

## Etapa 4 — Implementação

Implemente apenas o que está previsto em:

- specification.md
- analysis.md
- implementation-plan.md

Sempre seguir os padrões definidos em `docs/standards/`.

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

traceability.md

```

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
`docs/ai/04-sdd-execution-record.md`.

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
[Manual de Uso do SDD](01-manual-sdd.md).