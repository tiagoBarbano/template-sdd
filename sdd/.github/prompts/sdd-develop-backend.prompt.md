---
name: develop-backend
description: Implementa backend Java e Spring Boot com plano SDD aprovado, standards e testes.
agent: SDD Implementation Agent
argument-hint: Informe projeto, diretorio, specification aprovada, run ID, escopo e restricoes.
---
Siga o [prompt canonico](../../docs/ai/prompts/sdd-develop-backend.prompt.md).

* **Projeto:** ${input:projectName:Nome do projeto}
* **Diretorio:** ${input:projectDirectory:Diretorio do projeto}
* **Specification:** ${input:specification:Caminho da specification aprovada}
* **Run ID:** ${input:runId:Identificador do registro SDD existente}
* **Escopo:** ${input:scope:Funcionalidades previstas no plano aprovado}
* **Restricoes:** ${input:constraints:Restricoes e excecoes aprovadas}