# Processo SDD

Este README apresenta o fluxo de **Specification-Driven Development (SDD)**.
O processo organiza uma demanda desde a definição do comportamento esperado
até a revisão e, quando aplicável, a implantação.

## Estrutura

- `sdd/core/`: principios, ciclo de vida, governanca, manual e gates.
- `sdd/agents/`: papeis canonicos compartilhados entre assistentes.
- `sdd/workflows/`: prompts e fluxos canonicos de trabalho.
- `sdd/standards/`: standards técnicos reutilizáveis do kit SDD.
- `sdd/templates/`: modelos para inicializar documentos do workspace.
- `sdd/schemas/`: documentacao sobre schemas e contratos operacionais.
- `sdd/adapters/`: mapa dos pontos de entrada especificos de cada ferramenta.
- `sdd/docs/ai/`: índices e instruções de entrada para assistentes.
- `plugin/`: pacote instalável do SDD Workbench para VS Code.
- `docs/input/inbox/`: fontes recebidas ainda sem domínio/feature identificados.
- `docs/workspace/`: contexto específico do workspace.
- `docs/input/<dominio>/<feature>/`: fontes temporárias já classificadas.
- `docs/domains/<dominio>/<feature>/`: specification, análise, plano,
  rastreabilidade, fontes originais e revisões da feature. Consulte
  `docs/domains/README.md`.
- `docs/plan/sdd-runs/`: registros de execução SDD operados pelo Workbench.

As configuracoes descobertas automaticamente continuam em seus caminhos
nativos na raiz (`.github/`, `.clinerules/`, `.continue/`, `.opencode/` e
`CLAUDE.md`); elas encaminham para o conteudo compartilhado acima.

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
3. Consulte `sdd/config.json`. Se `sddWorkbench.enabled` estiver `true`, crie
  um registro em `docs/plan/sdd-runs/<run-id>.json`, seguindo o
  [contrato do registro](sdd/core/governance.md) e o fluxo de transições do
  Workbench. Se estiver `false`, nao crie nem atualize um run; acompanhe os
  gates na conversa. Em ambos os casos, nao presuma aprovacoes.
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

Com o Workbench habilitado, o run é a fonte de status e evidências da execução.
Atualize o estado da etapa, `updatedAt` e o histórico em cada transição.
Registre aprovador somente após confirmação explícita. Com o Workbench
desabilitado, acompanhe as etapas na conversa, sem persistir um run. Em ambos
os casos, bloqueios, falhas e solicitações de mudança precisam de motivo; não
avance enquanto um gate estiver pendente.

## Referências do processo

- [Manual de uso do SDD](sdd/core/manual.md)
- [Specification Driven Development](sdd/core/lifecycle.md)
- [Contrato do registro de execução](sdd/core/governance.md)
- [Orientações do PRD Writer](sdd/agents/prd-writer.md)

## SDD Workbench
Instale o [SDD Workbench 0.11.0](plugin/sdd-workbench-0.11.0.vsix) para
consultar runs e usar as ferramentas do Copilot. As views sao somente leitura;
as ferramentas nao aprovam etapas nem inferem evidencias.

O uso do Workbench pelos agentes pode ser ligado ou desligado em
`sdd/config.json`, pela chave `sddWorkbench.enabled`:

- `true`: agentes usam o Workbench para operar os registros SDD.
- `false`: agentes nao usam as tools/comandos e nao criam nem atualizam
  `docs/plan/sdd-runs/`; continuam seguindo o processo e os gates na conversa,
  sem persistencia do run. A extensao do VS Code continua instalada e ativa.

O arquivo do template vem com a chave habilitada (`true`). Se o arquivo nao
existir, o comportamento padrao tambem e habilitado; JSON invalido ou chave nao
booleana deve ser corrigido antes de operar registros.

Para desligar, altere o valor para `false`:

```json
{
  "sddWorkbench": {
    "enabled": false
  }
}
```

## Uso com assistentes de IA

As definições completas e compartilhadas de agentes e prompts ficam em
`sdd/agents/` e `sdd/workflows/`. Edite esses arquivos como fonte
canônica. O arquivo `AGENTS.md` é o ponto de entrada compartilhado das
instruções; os arquivos de cada ferramenta são adaptadores pequenos que
encaminham para ele e para o conteúdo canônico. Evite duplicar regras entre
assistentes.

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
- Os papeis e prompts SDD devem ser consultados em `sdd/agents/` e
  `sdd/workflows/`.

### Cline

- As regras do workspace ficam em `.clinerules/` e encaminham para `AGENTS.md`.
- Consulte os papeis e workflows canônicos em `sdd/agents/` e `sdd/workflows/`.

### Continue

- As regras persistentes ficam em `.continue/rules/` e encaminham para
  `AGENTS.md`.
- Consulte os papeis e workflows canônicos em `sdd/agents/` e `sdd/workflows/`.

### Codex

- `AGENTS.md` é o ponto de entrada; os adaptadores específicos ainda não foram
  adicionados. Consulte os papéis e workflows compartilhados em `sdd/`.

### OpenCode

- Agentes e skills adaptadores ficam em `.opencode/agents/` e `.opencode/skills/`.
- Consulte as instruções de integração em `sdd/adapters/opencode/README.md` e
  as definições canônicas em `sdd/agents/` e `sdd/workflows/`.

### Limite comum

Quando a chave estiver habilitada, o fluxo de registro SDD depende das
ferramentas SDD Workbench para persistir execuções. Se a integração necessária
não estiver disponível no assistente ou na sessão, não edite os registros
manualmente: reporte o bloqueio. Os adaptadores de instruções não instalam nem
substituem essa integração.