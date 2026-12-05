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
destino, lista assistentes e stacks com descrições (aceita números, nomes ou
`todos`), mostra um resumo do que será instalado e só grava após confirmação.
Entradas inválidas são reperguntadas; cancelar não grava nada.

Flags de `init`/`update`:

| Flag | Descrição |
|------|-----------|
| `-a, --assistant <lista>` | assistentes separados por vírgula (`copilot`, `claude`, `opencode`, `codex`, `cline`, `continue`) |
| `-s, --stack <lista>` | stacks separados por vírgula (`java`, `python`, `frontend`, `messaging`, `cache`) |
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