---
name: develop-next-app
description: Desenvolve aplicações e funcionalidades Next.js seguindo o SDD, os padrões frontend e as skills existentes.
agent: SDD Frontend Developer Agent
argument-hint: Informe projeto, diretório, specification aprovada, run ID, escopo e restrições.
---
Siga o prompt canônico em [sdd/docs/ai/prompts/sdd-develop-next-app.prompt.md](../../sdd/docs/ai/prompts/sdd-develop-next-app.prompt.md).

* **Projeto:** ${input:projectName:Nome do projeto}
* **Diretório:** ${input:projectDirectory:Diretório do projeto}
* **Specification:** ${input:specification:Caminho da specification aprovada}
* **Run ID:** ${input:runId:Identificador do registro SDD existente}
* **Escopo:** ${input:scope:Funcionalidades previstas no plano aprovado}
* **Restrições:** ${input:constraints:Restrições adicionais}
