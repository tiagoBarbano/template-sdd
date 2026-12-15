# Changelog

Todas as alterações relevantes deste kit são documentadas neste arquivo.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
e o kit adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).
A versão atual está em [`sdd/VERSION`](sdd/VERSION); o verificador
[`sdd/scripts/check_consistency.py`](sdd/scripts/check_consistency.py) garante
que a última entrada do changelog corresponda à versão do kit.

## [1.2.0] - 2026-12-14

### Adicionado

- `sdd/discovery-manager/`: pacote PDRF (Product Discovery & Refinement
  Framework) com o processo de Product Discovery conduzido por um Discovery
  Manager — 11 agentes (orquestrador, intake, problema, negócio, evidências,
  hipóteses, solução, técnica, DQF, revisão crítica e refinamento de stories),
  arquitetura/fluxo e governança, matriz de permissões de ferramentas e
  templates de saída. Registrado em `sdd/docs/ai/instructions.md` e no
  `README.md` da raiz; incluído no núcleo do instalador `sdd-kit` (sempre
  presente em `init`/`update`). Os nomes de arquivos em `agents/` seguem o
  padrão kebab-case do kit (sem prefixo numérico); a ordem do fluxo está no
  README do pacote.
- Agente standalone `sdd-discovery-manager` (Product Discovery Manager —
  PDRF): ponto de entrada dos assistentes do kit para conduzir o processo de
  Product Discovery do intake à decisão do Product Owner, orquestrando os
  papéis do pacote `sdd/discovery-manager/`; com forwarders nos adaptadores de
  Copilot (`.github/agents/`) e OpenCode (`.opencode/agents/`) e registro em
  `sdd/agents/README.md` (novo grupo "Discovery standalone") e
  `sdd/docs/ai/instructions.md`; segue o envelope comum de resultado em
  `sdd/schemas/agent-result.schema.json`.

## [1.1.0] - 2026-12-05

### Adicionado

- `sdd/docs/security-process.md`: processo de segurança de software no SDD —
  atividades de segurança por etapa do lifecycle, agentes de apoio, política
  de achados/severidade/bloqueio, evidência e rastreabilidade, cadência e
  limitações; referenciado em `sdd/docs/ai/instructions.md` e
  `sdd/agents/README.md`.
- Agente standalone `sdd-dast` (Dynamic Application Security Testing):
  avaliação de segurança de aplicações e APIs em execução por testes
  dinâmicos controlados, com autorização explícita de escopo, padrão
  passivo e somente-leitura, evidências reproduzíveis e achados `DAST-001+`;
  com forwarders nos adaptadores e registro em `sdd/docs/ai/instructions.md`.
- Cinco agentes standalone de avaliação sob demanda (`type: standalone`,
  somente-leitura, sem depender do orquestrador): `sdd-security`,
  `sdd-vulnerability`, `sdd-lgpd`, `sdd-integration-contract` e
  `sdd-quality-audit`; com forwarders nos adaptadores de Copilot
  (`.github/agents/`) e OpenCode (`.opencode/agents/`) e registro em
  `sdd/docs/ai/instructions.md`.
- Mais cinco agentes standalone de avaliação sob demanda, no mesmo padrão:
  `sdd-reliability-resilience` (disponibilidade, backup, failover, RTO/RPO),
  `sdd-observability-operations` (logs, métricas, tracing, alertas, runbooks),
  `sdd-performance-scalability` (gargalos, banco, latência, capacidade),
  `sdd-data-governance` (ownership, qualidade, linhagem, retenção) e
  `sdd-license-compliance` (licenças, notices, procedência); com forwarders
  nos adaptadores e registro em `sdd/docs/ai/instructions.md`.
- `sdd/schemas/agent-result.schema.json`: envelope mínimo comum aos
  relatórios dos agentes standalone.
- `sdd-kit/`: CLI (`sdd`) que instala o kit em um projeto escolhendo
  assistente de IA, stack e pasta de destino. Comandos `wizard`, `init`,
  `update`, `list` e `validate`; o `wizard` guia a instalação passo a passo
  para quem não quer usar flags; manifesto `.sdd/manifest.json` preserva
  edições locais em reinstalações; poda links órfãos dos standards após
  filtragem por stack; testes unitários executados no CI.
- Flags `--root` e `--skip-release-checks` em
  `sdd/scripts/check_consistency.py`, usadas pelo `sdd validate` em
  destinos instalados.
- `sdd/scripts/control.py`: controle determinístico do registro de execução
  (`new`, `start`, `set`, `request`, `gate`, `artifact` e `status`). Aplica em código a
  máquina de estados, os gates de aprovação e o histórico append-only de
  `sdd/core/governance.md`, validando o resultado com `validate_run.py`
  antes de gravar — agentes deixam de reler o contrato a cada transição.
  O fluxo de aprovação é interativo: `request` registra o gate como
  `awaiting_approval` (quando documental) e imprime o critério para o humano
  revisar; o agente só aciona `gate` após confirmação explícita na conversa.
  O CLI expõe o mesmo controle via `sdd run` (delegação para o mesmo
  script); testes em `sdd-kit/tests/test_control.py`.
- Rota `lightweight` operável ponta a ponta via `control.py`: `new
  --workflow lightweight --approver ... --evidence ...` importa a
  specification pré-aprovada; `artifact` vincula artefatos (ex.: a
  specification existente) ao run; as etapas dispensáveis
  (`analysis`, `implementationPlan`, `planValidation`, `traceability`)
  saem por `set <etapa> not_applicable --reason ... --evidence ...`
  (exigidos), enquanto `implementation`, `testing` e `codeReview`
  permanecem obrigatórios.
- `sdd/scripts/hooks/pre-commit`: enforcement local opcional que valida os
  runs staged (`validate_run.py`) e a consistência do kit antes de cada
  commit — funciona sem GitHub Actions/CI remoto; repositórios sem o kit
  instalado são ignorados. Testes em `sdd-kit/tests/test_hooks.py`.
- Adaptador Codex completado: skills dos workflows em `.agents/skills/`
  (padrão aberto de agent skills, mesmo formato `SKILL.md` dos skills do
  OpenCode), instaladas pela seleção `codex` no CLI; `AGENTS.md` continua
  sendo o ponto de entrada sempre ativo. Estado da integração documentado em
  `sdd/adapters/codex/README.md`.
- Marcadores de rastreabilidade: convenção `SDD:` para ligar código e testes
  aos IDs da specification (seção `Marcadores de Rastreabilidade` em
  `sdd/core/lifecycle.md`), adotada pelos agents de implementação/validação,
  pelos workflows de desenvolvimento e pelo checklist de code review;
  verificador `sdd/scripts/check_traceability.py` (cruza marcadores com a
  specification, reprova IDs desconhecidos e cobertura faltante de
  `REQ-###`/`AC-###` e imprime a semente da matriz), com testes em
  `sdd-kit/tests/test_traceability.py`.

### Alterado

- `sdd/agents/sdd-prd-writer.md` dividido (1379 → 825 linhas): o papel
  canônico permanece no arquivo e o guia de redação seção a seção da
  specification foi extraído para `sdd/docs/specification-writing-guide.md`,
  eliminando a duplicação do esqueleto de 20 seções (agora referenciado via
  `sdd/templates/specification.md` e `sdd/schemas/specification.schema.md`).
  Os exemplos do guia passaram a usar os identificadores do contrato do kit
  (`REQ-###` em vez de `RF-###`), alinhados a
  `sdd/schemas/specification.schema.md`.
- Renomeado `sdd/agents/prd-writer.md` para `sdd/agents/sdd-prd-writer.md`
  (e o forwarder OpenCode para `.opencode/agents/sdd-prd-writer.md`),
  seguindo o padrão `sdd-*` dos demais papéis do kit; todas as referências
  foram atualizadas.

## [1.0.0] - 2026-12-05

Primeira versão totalmente padronizada do kit: nomenclatura em inglês
(kebab-case), templates de artefatos, schema executável de specification,
consistência estrutural verificada e CI.

### Adicionado

- Templates de artefatos em `sdd/templates/`: specification, analysis,
  implementation-plan, traceability, independent-review, workspace-context e
  `run-skeleton.json`, com índice de etapas no README da pasta.
- Schema normativo `sdd/schemas/specification.schema.md` e validador
  operacional `sdd/schemas/validate_specification.py`.
- Schema do registro de execução `sdd/schemas/sdd-run.schema.json`, validador
  `sdd/schemas/validate_run.py` e fixture de regressão
  `sdd/schemas/testdata/minimal-valid-run.json`.
- Fixture de regressão do validador em
  `sdd/schemas/testdata/minimal-valid-specification.md`.
- Verificador de consistência `sdd/scripts/check_consistency.py` (H1 único,
  saltos de nível, links internos, frontmatter, nomenclatura, `quality/`
  genérico, schemas de run, versão e changelog) e o workflow de CI
  `.github/workflows/ci.yml`.
- `sdd/VERSION` e este changelog.
- README-índice por categoria em `sdd/standards/` e `sdd/adapters/`, com as
  convenções canônicas de nomenclatura documentadas em
  `sdd/standards/README.md`.

### Alterado

- **Renomeação de 27 arquivos** para inglês em kebab-case, sem prefixos
  numéricos, com atualização de referências em todo o kit.
- **`quality/` genérico**: `definition-of-done.md` e `code-review.md` valem
  para qualquer stack; `java-additions.md` complementa (não substitui).
- `standards/ai/instructions.md` → `standards/ai/engineering-principles.md`,
  distinguindo-o do ponto de entrada `docs/ai/instructions.md`.
- Workflow `sdd-spec-reverse` consolidado: um único H1, passos operacionais
  comprimidos e regras de run/evidência canônicas no agente
  `sdd/agents/sdd-spec-reverse.agent.md`.
- **H1 único por arquivo** e sem saltos de nível em todo o kit (agents, core,
  workflows, standards, templates e docs), com títulos derivados do
  frontmatter nos agents.
- **Acentuação normalizada** na prosa do kit e dos adaptadores, com revisão de
  ambiguidades (`esta`, `analise`, `continua` etc.) preservando os usos
  corretos.
- `sdd/agents/prd-writer.md` recebeu frontmatter YAML (`name`, `description`),
  alinhando-o aos demais agents canônicos.
- Workflows `sdd-clarify`, `sdd-impact`, `sdd-plan`, `sdd-spec`, `sdd-start`
  e `sdd-publish-confluence` receberam título H1.

### Removido

- **SDD Workbench**: o kit não depende mais de extensão, plugin ou binário.
  Os agentes mantêm o registro de execução
  (`docs/plan/sdd-runs/<run-id>.json`) diretamente, validando com
  `sdd/schemas/validate_run.py`; removidos também `plugin/`
  (`sdd-workbench-0.11.0.vsix`), `sdd/config.json` e a chave
  `sddWorkbench.enabled` de todo o kit.
- `*.vsix` passa a ser ignorado pelo git.

### Corrigido

- Referências dos adaptadores ao caminho antigo
  `sdd/docs/ai/00-instructions.md` → `sdd/docs/ai/instructions.md`.
- Links internos quebrados: verificação automatizada garante zero violações.
- Arquivos gerados pelo Python (`__pycache__/`, `*.pyc`) ignorados pelo git.
