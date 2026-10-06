---
name: develop-backend
description: Desenvolve backend Java e Spring Boot seguindo um plano SDD aprovado, os standards e os gates de qualidade.
agent: SDD Implementation Agent
argument-hint: Informe projeto, diretorio, specification aprovada, run ID, escopo e restricoes.
---
Leia e aplique as [instrucoes obrigatorias do workspace](../copilot-instructions.md).
Siga o [prompt canonico de backend](../../sdd/docs/ai/prompts/sdd-develop-backend.prompt.md).

* **Projeto:** ${input:projectName:Nome do projeto}
* **Diretorio:** ${input:projectDirectory:Diretorio do projeto}
* **Specification:** ${input:specification:Caminho da specification aprovada}
* **Run ID:** ${input:runId:Identificador do registro SDD existente}
* **Escopo:** ${input:scope:Funcionalidades previstas no plano aprovado}
* **Restricoes:** ${input:constraints:Restricoes e excecoes aprovadas}