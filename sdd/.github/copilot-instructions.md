# Instrucoes obrigatorias do repositorio SDD

Os caminhos `docs/...` sao relativos a raiz deste repositorio. Quando ele estiver
em `sdd/` dentro de um workspace maior, use `sdd/docs/...`.

Antes de responder ou editar:

1. Leia as [instrucoes gerais](../docs/ai/00-instructions.md), incluindo o
	[gate compartilhado de standards](../docs/ai/00-instructions.md#gate-de-aderencia-aos-standards)
	e a [validacao de runs](../docs/ai/00-instructions.md#validacao-do-registro-sdd).
2. Leia o [processo SDD](../docs/ai/03-specification-driven-development.md).
3. Leia os standards aplicaveis em `docs/standards/`.
4. Leia o [contexto do workspace](../docs/workspace/workspace-context.md) e a
	specification correspondente em `docs/specifications/`.
5. Confirme os gates da etapa antes de executar a atividade.

Para frontend, aplique o [standard 08](../docs/standards/08-frontend-nextjs-standard.md).
Confirme tecnologias e versoes aprovadas; referencias do standard nao definem
automaticamente as dependencias do projeto.

Agentes e prompts canonicos ficam em `docs/ai/agents/` e `docs/ai/prompts/`.
Os adaptadores `.github/` e `.claude/` apontam para essas fontes, sem duplicar
gates. Exija o gate compartilhado e a matriz de evidencias em toda delegacao.