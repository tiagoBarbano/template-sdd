# Processo SDD

Este README apresenta o fluxo de **Specification-Driven Development (SDD)**.
O processo organiza uma demanda desde a definição do comportamento esperado
até a revisão e, quando aplicável, a implantação.

## Estrutura

- `sdd/core/`: princípios, ciclo de vida, governança, manual e gates.
- `sdd/agents/`: papéis canônicos compartilhados entre assistentes; cada um
  está detalhado em [`sdd/agents/README.md`](sdd/agents/README.md).
- `sdd/workflows/`: prompts e fluxos canônicos de trabalho.
- `sdd/standards/`: standards técnicos reutilizáveis do kit SDD.
- `sdd/templates/`: modelos para inicializar documentos do workspace e os
  artefatos de cada etapa (specification, analysis, plano, rastreabilidade,
  revisão independente e esqueleto de run).
- `sdd/schemas/`: contrato estrutural da specification e do registro de
  execução, com os validadores `validate_specification.py` e
  `validate_run.py` e fixtures de regressão.
- `sdd/scripts/`: verificador de consistência do kit
  (`check_consistency.py`).
- `sdd-kit/`: CLI (`sdd`) que instala este kit em um projeto escolhendo
  assistente, stack e pasta de destino.
- `sdd/adapters/`: mapa dos pontos de entrada específicos de cada ferramenta.
- `sdd/docs/ai/`: índices e instruções de entrada para assistentes.
- `sdd/discovery-manager/`: pacote PDRF (Product Discovery & Refinement
  Framework) — agentes, arquitetura, governança e templates do processo de
  Product Discovery conduzido por um Discovery Manager, a montante da
  specification.
- `docs/input/inbox/`: fontes recebidas ainda sem domínio/feature identificados.
- `docs/workspace/`: contexto específico do workspace.
- `docs/input/<dominio>/<feature>/`: fontes temporárias já classificadas.
- `docs/domains/<dominio>/<feature>/`: specification, análise, plano,
  rastreabilidade, fontes originais e revisões da feature. Consulte
  `docs/domains/README.md`.
- `docs/plan/sdd-runs/`: registros de execução SDD (JSON versionado por
  entrega).

As configurações descobertas automaticamente continuam em seus caminhos
nativos na raiz (`.github/`, `.clinerules/`, `.continue/`, `.opencode/` e
`CLAUDE.md`); elas encaminham para o conteúdo compartilhado acima.

## Instalação em projetos

Além de usar este repositório diretamente como template de workspace, é
possível instalar o kit em um projeto existente com o CLI `sdd-kit`:

```bash
python3 sdd-kit/sdd_kit init ./meu-projeto --assistant copilot --stack java
```

O instalador possui um modo guiado (`python3 sdd-kit/sdd_kit wizard`) e
também aceita flags: seleciona assistente e stack, preserva edições locais e
registra a instalação em `.sdd/manifest.json` (que habilita `sdd update`).
Detalhes em [`sdd-kit/README.md`](sdd-kit/README.md).

## Princípios

- A specification funcional aprovada é a fonte de verdade dos requisitos.
- Código e testes ajudam a entender o comportamento atual, mas não substituem
  requisitos aprovados.
- Nenhuma aprovação pode ser presumida: gates exigem confirmação humana e
  evidências registradas.
- Mudanças de escopo ou decisões pendentes devem ser resolvidas nos artefatos
  SDD antes de avançar.

## Início da demanda

Antes da primeira demanda, inicialize o contexto em
`docs/workspace/workspace-context.md` copiando o
[template de contexto](sdd/templates/workspace-context.md) e preenchendo os
projetos e responsabilidades do workspace.

1. Identifique a demanda, suas fontes e os responsáveis pelas decisões.
2. Consulte o [manual do SDD](sdd/core/manual.md), o
  [processo detalhado](sdd/core/lifecycle.md) e
  os padrões técnicos aplicáveis em `sdd/standards/`.
3. Crie um registro em `docs/plan/sdd-runs/<run-id>.json`, seguindo o
   [contrato do registro](sdd/core/governance.md) e validando com
   `python3 sdd/schemas/validate_run.py <run.json>`. Não presuma aprovações.
4. Receba as fontes ainda não triadas em `docs/input/inbox/` (ou em
  `docs/input/<dominio>/<feature>/` se já classificadas). Após a triagem,
  preserve os originais utilizados em
  `docs/domains/<dominio>/<feature>/sources/` e referencie-os na specification.
5. Defina a rota da specification:
  - Reutilize uma specification aprovada e suficiente, com evidência da
    aprovação.
  - Para requisito bruto ou specification ausente/desatualizada, elabore uma
    specification e aguarde aprovação funcional.
  - Para documentar o comportamento existente, registre uma baseline
    `as-is`; sua aprovação confirma fidelidade, não define comportamento futuro
    nem autoriza implementação.

## Etapas e gates

1. **Specification:** confirme o comportamento esperado e os critérios de
  aceite. Aguarde aprovação funcional quando houver specification nova ou
  alterada.
2. **Analysis:** mapeie critérios aprovados para áreas afetadas, estado atual
  com evidências, impactos, riscos e dúvidas; não replique requisitos nem
  implemente nesta etapa.
3. **Implementation Plan:** defina componentes, alterações e testes previstos.
4. **Plan Validation:** confira cobertura dos requisitos, ausência de escopo
  extra e nenhuma regra omitida. A implementação só começa após aprovação do
  plano e da validação.
5. **Implementation:** implemente apenas o escopo aprovado.
6. **Testing:** execute testes definidos para os critérios de aceite e registre
  resultados e evidências.
7. **Traceability:** relacione requisitos, implementação e testes; atualize o
  checklist aplicável.
8. **Code Review:** registre o resultado da revisão humana observada; revisão
  local não equivale à aprovação do PR.
9. **Deployment:** registre ambiente, versão e evidência confirmados. Merge não
  comprova implantação; use `not_applicable` apenas com justificativa e
  aprovação registradas.

## Registro e encerramento

O run é a fonte de status e evidências da execução. Atualize o estado da etapa,
`updatedAt` e o histórico em cada transição. Registre aprovador somente após
confirmação explícita. Bloqueios, falhas e solicitações de mudança precisam de
motivo; não avance enquanto um gate estiver pendente.

## Referências do processo

- [Manual de uso do SDD](sdd/core/manual.md)
- [Specification Driven Development](sdd/core/lifecycle.md)
- [Contrato do registro de execução](sdd/core/governance.md)
- [Guia dos agentes](sdd/agents/README.md)
- [Orientações do PRD Writer](sdd/agents/sdd-prd-writer.md)

## Registros de execução

Cada entrega delimitada tem um registro versionado em
`docs/plan/sdd-runs/<run-id>.json`, mantido pelos próprios agentes do kit:

- contrato e semântica: [`sdd/core/governance.md`](sdd/core/governance.md);
- schema JSON: [`sdd/schemas/sdd-run.schema.json`](sdd/schemas/sdd-run.schema.json);
- controle no dia a dia: `python3 sdd/scripts/control.py`
  (`new`, `start`, `set`, `request`, `gate`, `artifact`, `status`) — aplica a máquina
  de estados e os gates em código, com o fluxo de aprovação mediado por
  `request` + confirmação humana;
- validador: `python3 sdd/schemas/validate_run.py <run.json>`;
- enforcement local sem CI: copie
  [`sdd/scripts/hooks/pre-commit`](sdd/scripts/hooks/pre-commit) para
  `.git/hooks/pre-commit` (e `chmod +x`) para validar os runs e a
  consistência do kit antes de cada commit;
- esqueleto para iniciar um run:
  [`sdd/templates/run-skeleton.json`](sdd/templates/run-skeleton.json).

Não há plugin nem chave de configuração: o registro é criado no início da
entrega, atualizado a cada transição e comitado junto com os artefatos.

## Uso com assistentes de IA

As definições completas e compartilhadas de agentes e prompts ficam em
`sdd/agents/` e `sdd/workflows/`. Edite esses arquivos como fonte
canônica. O arquivo `AGENTS.md` é o ponto de entrada compartilhado das
instruções; os arquivos de cada ferramenta são adaptadores pequenos que
encaminham para ele e para o conteúdo canônico. Evite duplicar regras entre
assistentes. O guia [`sdd/agents/README.md`](sdd/agents/README.md) descreve
cada agente: quando usar, entradas, regras e resultado.

### GitHub Copilot

- As instruções iniciais ficam em `.github/copilot-instructions.md`; os agentes
  e prompts adaptadores ficam em `.github/agents/` e `.github/prompts/`.
- Agentes aparecem no seletor do chat e podem ser chamados pelo nome; os
  adaptadores Copilot ficam em `.github/agents/`.
- Prompts aparecem na lista de prompts ou ao digitar `/`; os adaptadores ficam
  em `.github/prompts/`.

Os adaptadores apontam para o conteúdo em `sdd/agents/` e `sdd/workflows/`;
ao alterar uma definição ou prompt, atualize ali a fonte canônica. Se mudar
nome, descrição ou parâmetros usados para descoberta, atualize também o
adaptador correspondente.

### Claude Code

- As instruções compartilhadas são carregadas por `CLAUDE.md`, que importa
  `AGENTS.md`.
- Os papéis e prompts SDD devem ser consultados em `sdd/agents/` e
  `sdd/workflows/`.

### Cline

- As regras do workspace ficam em `.clinerules/` e encaminham para `AGENTS.md`.
- Consulte os papéis e workflows canônicos em `sdd/agents/` e `sdd/workflows/`.

### Continue

- As regras persistentes ficam em `.continue/rules/` e encaminham para
  `AGENTS.md`.
- Consulte os papéis e workflows canônicos em `sdd/agents/` e `sdd/workflows/`.

### Codex

- `AGENTS.md` é o ponto de entrada sempre ativo (instalado com o núcleo do
  kit); os workflows ficam disponíveis como skills em `.agents/skills/`, no
  padrão aberto de agent skills, instaladas pela seleção `codex` no CLI
  (invocação explícita com `$sdd-start`, por exemplo).
- Consulte o estado da integração em `sdd/adapters/codex/README.md` e as
  definições canônicas em `sdd/`.

### OpenCode

- Agentes e skills adaptadores ficam em `.opencode/agents/` e `.opencode/skills/`.
- Consulte as instruções de integração em `sdd/adapters/opencode/README.md` e
  as definições canônicas em `sdd/agents/` e `sdd/workflows/`.

### Limite comum

Os registros de execução são arquivos JSON mantidos diretamente pelos agentes,
sem extensão ou plugin. Se uma ferramenta ou sessão não permitir criar ou
atualizar arquivos no repositório, reporte o bloqueio em vez de simular o
registro. Os adaptadores de instruções apenas encaminham para o conteúdo
compartilhado.

## Verificação automática

Antes de propor alterações no kit, rode localmente:

```bash
python3 sdd/scripts/check_consistency.py
```

O verificador checa H1 único, saltos de nível, links internos, frontmatter de
agents e workflows, nomenclatura kebab-case, a estrutura de `quality/`, os
schemas de run, a versão em [`sdd/VERSION`](sdd/VERSION) e o
[changelog](CHANGELOG.md) (detalhes em
[`sdd/scripts/README.md`](sdd/scripts/README.md)). O CI
([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) executa este
verificador e os testes de regressão dos validadores de
[specifications](sdd/schemas/README.md) e de [runs](sdd/schemas/validate_run.py).