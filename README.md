![alt text](sdd/image.png)

# Processo SDD

Este README apresenta o fluxo de **Specification-Driven Development (SDD)**.
O processo organiza uma demanda desde a definição do comportamento esperado
até a revisão e, quando aplicável, a implantação.

## Princípios

- A specification funcional aprovada é a fonte de verdade dos requisitos.
- Código e testes ajudam a entender o comportamento atual, mas não substituem
  requisitos aprovados.
- Nenhuma aprovação pode ser presumida: gates exigem confirmação humana e
  evidências registradas.
- Mudanças de escopo ou decisões pendentes devem ser resolvidas nos artefatos
  SDD antes de avançar.

## Início da demanda

1. Identifique a demanda, suas fontes e os responsáveis pelas decisões.
2. Consulte o [manual do SDD](docs/ai/01-manual-sdd.md), o
  [processo detalhado](docs/ai/03-specification-driven-development.md) e os
  padrões técnicos aplicáveis em `docs/standards/`.
3. Crie um registro em `docs/plan/sdd-runs/<run-id>.json`, seguindo o
  [contrato do registro](docs/ai/04-sdd-execution-record.md) e o
  [schema JSON](docs/ai/sdd-run.schema.json). Use um identificador único, sem
  Jira key, e atualize o histórico a cada transição.
4. Defina a rota da specification:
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
2. **Analysis:** registre requisitos, cenários, impactos, riscos e dúvidas; não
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

- [Manual de uso do SDD](docs/ai/01-manual-sdd.md)
- [Specification Driven Development](docs/ai/03-specification-driven-development.md)
- [Contrato do registro de execução](docs/ai/04-sdd-execution-record.md)
- [Orientações do PRD Writer](docs/ai/02-prd-writer.md)

## SDD Workbench
Instale o plugin para controlar os passos do sdd: sdd-workbench-0.8.0.vsix

## Uso com assistentes de IA

As definições completas e compartilhadas de agentes e prompts ficam em
`docs/ai/agents/` e `docs/ai/prompts/`. Edite esses arquivos como fonte
canônica. Os arquivos em `.github/` e `.claude/` são adaptadores pequenos para
que cada ferramenta descubra e invoque os mesmos papéis e fluxos; mantenha seus
nomes, descrições e parâmetros alinhados com as definições canônicas.

### GitHub Copilot

- As instruções iniciais ficam em `.github/copilot-instructions.md`.
- Agentes aparecem no seletor do chat e podem ser chamados pelo nome; as
  entradas no formato Claude ficam em `.claude/agents/`, reconhecido pelo VS
  Code e pelo Claude Code.
- Prompts aparecem na lista de prompts ou ao digitar `/`; os adaptadores ficam
  em `.github/prompts/`.

### Claude Code

- As instruções iniciais são carregadas por `CLAUDE.md`, que importa
  `.github/copilot-instructions.md`.
- Subagentes ficam em `.claude/agents/` e podem ser mencionados pelo nome ou
  delegados pelo Claude.
- Prompts reutilizáveis ficam em `.claude/commands/` e são invocados como
  comandos `/nome-do-comando`.

Em ambos os assistentes, os adaptadores apontam para o conteúdo em `docs/ai/`;
ao alterar uma definição ou prompt, atualize ali a fonte canônica. Se mudar
nome, descrição ou parâmetros usados para descoberta, atualize também o
adaptador correspondente.