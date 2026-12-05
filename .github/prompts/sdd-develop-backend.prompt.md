---
name: develop-backend
description: Desenvolve backend Java e Spring Boot seguindo um plano SDD aprovado, os standards e os gates de qualidade.
agent: SDD Implementation Agent
argument-hint: Informe projeto, diretório, specification aprovada, run ID, escopo e restrições.
---
Leia e aplique as [instruções obrigatórias do workspace](../copilot-instructions.md).
Siga o [prompt canônico de backend](../../sdd/workflows/sdd-develop-backend.prompt.md).

* **Projeto:** ${input:projectName:Nome do projeto}
* **Diretório:** ${input:projectDirectory:Diretório do projeto}
* **Specification:** ${input:specification:Caminho da specification aprovada}
* **Run ID:** ${input:runId:Identificador do registro SDD existente}
* **Escopo:** ${input:scope:Funcionalidades previstas no plano aprovado}
* **Restrições:** ${input:constraints:Restrições e exceções aprovadas}