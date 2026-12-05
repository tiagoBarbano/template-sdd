# Quality Standards

Documentos de qualidade e gates de entrega.

Os documentos genéricos valem para **qualquer linguagem ou stack**. Os arquivos
`<stack>-additions.md` complementam os genéricos com critérios específicos de
linguagem, framework e runtime — nunca os substituem.

## Genéricos (aplicáveis a qualquer stack)

Ordem de leitura recomendada:

- [definition-of-done.md](./definition-of-done.md) — Definition of Done (DoD)
- [code-review.md](./code-review.md) — Pré-Code Review
- [messaging-checklist.md](./messaging-checklist.md) — Checklist de Qualidade de Mensageria

## Complementos por stack

- [java-additions.md](./java-additions.md) — Java 21+, Spring Boot 4, Spring MVC

Para criar um complemento de nova stack, siga a estrutura descrita na seção
"How to extend" de [java-additions.md](./java-additions.md).

## Nota

Os critérios gerais de gate continuam definidos em `sdd/core/quality-gates.md`.
Quando não existir `<stack>-additions.md` para a stack do projeto, aplique
somente os documentos genéricos acima e registre na matriz de evidências que não
havia complemento específico aplicável.
