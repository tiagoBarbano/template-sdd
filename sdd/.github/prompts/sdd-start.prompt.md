---
name: sdd-start
description: Inicia ou retoma o processo SDD para um requisito.
agent: SDD Orchestrator
argument-hint: Informe o requisito e, se houver, o run-id existente.
---
Siga o fluxo do prompt canônico em [docs/ai/prompts/sdd-start.prompt.md](../../docs/ai/prompts/sdd-start.prompt.md). Requisito: ${input:requirement:Informe a Story, requisito ou necessidade}. Run ID existente (se houver): ${input:runId:Informe o run-id ou deixe vazio para criar um}. Reutilize um run somente após confirmar que corresponde à mesma demanda.