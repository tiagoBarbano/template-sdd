# sdd-kit — CLI de instalação do kit SDD

Instala e mantém o kit SDD (Specification-Driven Development) em um projeto,
escolhendo assistente de IA, stack e pasta de destino. Não tem dependências
externas: usa apenas a stdlib do Python 3.9+.

## Uso rápido

A partir de um clone do repo do kit:

```bash
# modo guiado: pergunta pasta, assistente e stack, mostra resumo e confirma
python3 sdd-kit/sdd_kit wizard

# com flags, direto ao ponto
python3 sdd-kit/sdd_kit init ./meu-projeto --assistant copilot --stack java

# só mostra o plano, sem gravar nada
python3 sdd-kit/sdd_kit init --assistant copilot --stack java --dry-run
```

Se preferir instalar como comando:

```bash
pip install sdd-kit/        # ou: pipx install sdd-kit/
sdd init --assistant copilot --stack java
```

## Comandos

| Comando | Descrição |
|---------|-----------|
| `sdd wizard` | assistente guiado de instalação (recomendado para primeira vez) |
| `sdd init [pasta]` | instala o kit no destino (padrão: pasta atual) |
| `sdd update [pasta]` | reaplica a versão do kit, preservando edições locais |
| `sdd list` | lista assistentes e stacks disponíveis |
| `sdd validate [pasta]` | roda o verificador de consistência no destino |
| `sdd run <new\|start\|set\|request\|gate\|artifact\|status> ...` | controla registros de execução SDD (delega para `sdd/scripts/control.py`; em projetos instalados o script está disponível sem o CLI) |

## Wizard (modo guiado)

O `sdd wizard` conduz a instalação passo a passo: pergunta a pasta de
destino, se você quer uma instalação exclusiva por componente
(`discovery-manager` ou `spec-reverse`; vazio = kit completo), lista
assistentes e stacks com descrições (aceita números, nomes ou
`todos`), mostra um resumo do que será instalado e só grava após
confirmação. Entradas inválidas são reperguntadas; cancelar não grava
nada.

Flags de `init`/`update`:

| Flag | Descrição |
|------|-----------|
| `-a, --assistant <lista>` | assistentes separados por vírgula (`copilot`, `claude`, `opencode`, `codex`, `cline`, `continue`) |
| `-s, --stack <lista>` | stacks separados por vírgula (`java`, `python`, `frontend`, `messaging`, `cache`, `discovery-manager`, `spec-reverse`) |
| `-c, --component <lista>` | instalação exclusiva: `discovery-manager`, `spec-reverse` (núcleo mínimo + componente + forwarders) |
| `--dry-run` | mostra o plano sem gravar arquivos |
| `-y, --yes` | sem perguntas interativas |
| `--kit <caminho>` | repo do kit (padrão: a instalação em que o CLI roda; alternativa: variável `SDD_KIT`) |

## O que o init faz

1. Copia o núcleo do kit: `sdd/core/`, `sdd/agents/`, `sdd/workflows/`,
   `sdd/templates/`, `sdd/schemas/`, `sdd/scripts/`, `sdd/adapters/`,
   `sdd/docs/` e `AGENTS.md`.
2. Instala os adaptadores apenas dos assistentes escolhidos (`.github/`,
   `CLAUDE.md`, `.opencode/`, `.agents/`, `.clinerules/`, `.continue/`). O
   workflow de CI do kit (`.github/workflows/ci.yml`) não é copiado.
3. Filtra os standards pela stack escolhida: `--stack java` instala apenas os
   standards Java + os genéricos (`ai/`, `architecture/`, `documentation/`,
   `quality/` sem complementos de stack). READMEs de categoria sem arquivos e
   links órfãos são podados para não deixar links quebrados no destino.
4. Cria a estrutura de docs (`docs/domains/`, `docs/input/inbox/`,
   `docs/plan/sdd-runs/`, `docs/workspace/`) com os READMEs do kit.
5. Grava `.sdd/manifest.json` com a versão instalada, a seleção e os hashes
   dos arquivos — é a base do `sdd update`.

## Instalação por componente (exclusiva)

Para quem só precisa de uma parte do kit, use `--component`:

```bash
# Somente o Product Discovery (PDRF): pacote discovery-manager + agente
# orquestrador + forwarders nos assistentes.
sdd init ./meu-projeto --component discovery-manager

# Somente engenharia reversa de especificação a partir do código:
# agente + workflow + skills + forwarders.
sdd init ./meu-projeto --component spec-reverse
```

Cada componente instala:

1. O **núcleo mínimo**: `sdd/core/`, `sdd/docs/`, `sdd/schemas/`,
   `sdd/scripts/`, `AGENTS.md`, os critérios gerais de qualidade
   (`sdd/standards/quality/definition-of-done.md` e `code-review.md`) e a
   estrutura de `docs/`.
2. Os **artefatos do componente**:
   - `discovery-manager`: pacote `sdd/discovery-manager/` completo (11 papéis,
     arquitetura, templates) + `sdd/agents/sdd-discovery-manager.agent.md`;
   - `spec-reverse`: `sdd/agents/sdd-spec-reverse.agent.md` +
     `sdd/workflows/sdd-spec-reverse.prompt.md`.
3. Os **forwarders** nos adaptadores (`.github/agents/`, `.opencode/agents/`,
   `.opencode/skills/`, `.agents/skills/`, `.github/prompts/`). Por padrão,
   todos os assistentes que possuem forwarder para o componente; com
   `--assistant <nome>`, apenas os do assistente escolhido.

Com `--component`, `--stack` é ignorado e as perguntas interativas de
assistente/stack não são feitas. O componente fica registrado no manifesto
(`.sdd/manifest.json`) e é reaproveitado pelo `sdd update` sem flags.

### Componentes também como stacks

`discovery-manager` e `spec-reverse` podem ser escolhidos junto com as
stacks tradicionais (`--stack java,discovery-manager`). Nesse modo o kit
completo é instalado — os artefatos dos componentes já fazem parte do
núcleo — e a seleção fica registrada no manifesto. Use `--component`
quando quiser a instalação exclusiva.

## Regras de preservação

- Arquivo ausente no destino → criado.
- Arquivo idêntico ao kit (ou ao registrado no manifesto) → pulado.
- Arquivo com conteúdo diferente (edição local ou artefato pré-existente) →
  preservado e reportado; nunca é sobrescrito.
- `sdd update` reaplica arquivos que ainda estão na versão do kit registrada
  no manifesto e preserva o que foi editado localmente.

## Desenvolvimento

Testes (a partir da raiz do repo do kit):

```bash
python3 -m unittest discover -s sdd-kit/tests -v
```

O CI executa esses testes a cada push/PR. A versão do pacote é lida de
`sdd/VERSION` via `pyproject.toml`.