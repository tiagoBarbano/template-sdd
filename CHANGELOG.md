# Changelog

Todas as alterações relevantes deste kit são documentadas neste arquivo.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
e o kit adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).
A versão atual está em [`sdd/VERSION`](sdd/VERSION); o verificador
[`sdd/scripts/check_consistency.py`](sdd/scripts/check_consistency.py) garante
que a última entrada do changelog corresponda à versão do kit.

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
