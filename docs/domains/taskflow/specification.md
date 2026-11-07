# TaskFlow – Gerenciador de Tarefas Kanban

## Visão Geral
TaskFlow é um gerenciador de tarefas inspirado no estilo Kanban, onde usuários podem organizar atividades em *workspaces*, *boards*, *lists* e *cards*. O objetivo é oferecer uma interface moderna, responsiva e baseada em componentes, mantendo a experiência de usuário consistente com o wireframe enviado.

## Escopo (to‑be)
O sistema atende às seguintes áreas de negócio:
1. **Autenticação** – (só em fase futura) usuários autenticados.
2. **Workspaces** – criação, edição e exclusão de workspaces.
3. **Boards (Quadros)** – múltiplos boards por workspace, com nome, descrição e cor.
4. **Lists** – listas Kanban dentro de um board. Existe um conjunto de listas padrão.
5. **Cards (Tarefas)** – criação, edição, exclusão, movimentação e reordenação de cards dentro de listas.
6. **Dashboard** – indicadores agregados por workspace.
7. **Relatórios** – visualização de métricas de produtividade.

Todos os recursos descritos acima são *stateless* na API, sendo gerenciados pelo backend via REST.

## Ator(s)
- **Usuário** – pessoa que cria e interage com as tarefas. A aplicação supõe que o usuário esteja autenticado, mas a implementação de auth será entregue na próxima fase.

## Requisitos de Negócio
1. Um card pertence a apenas uma lista.
2. Uma lista pertence a apenas um board.
3. Um board pertence a apenas um workspace.
4. O card deve registrar seu histórico de movimentação.
5. A ordem de cards e listas deve ser persistida.
6. O card pode ter estado *Atrasado* se a data limite for passada.
7. Exclusões devem respeitar regras de integridade referencial.

## Regras de Negócio (exemplo)
- Ao mover um card de uma lista para outra, a *posicão* do card na lista de destino deve ser a última.
- Ao criar um board, a cor deve ser única dentro do workspace.
- Um workspace pode conter até 100 boards.

## Modelo de Dados (simplificado)
```mermaid
erDiagram
    USER ||--o{ WORKSPACE : owns
    WORKSPACE ||--o{ BOARD : contains
    BOARD ||--o{ LIST : contains
    LIST ||--o{ CARD : contains
    CARD }o--|| USER : responsible
    CARD }o--|| TAG : tags
```
Cada entidade possui os atributos típicos de um domínio de gerenciamento de tarefas (id, nome, descrição, timestamps, etc.).

## API Contract (OpenAPI v3 – exemplo)
```yaml
openapi: 3.0.3
info:
  title: TaskFlow API
  version: 1.0.0
servers:
  - url: /api/v1
components:
  schemas:
    WorkspaceDto:
      type: object
      properties:
        id:
          type: string
        name:
          type: string
        description:
          type: string
        createdAt:
          type: string
          format: date-time
paths:
  /workspaces:
    get:
      summary: List all workspaces
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/WorkspaceDto'
    post:
      summary: Create a new workspace
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                name:
                  type: string
                description:
                  type: string
      responses:
        '201':
          description: Created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/WorkspaceDto'
```
> **Nota:** O contrato completo será desenvolvido na fase de especificação. Este trecho demonstra o estilo e a estrutura esperada.

## Próximos Passos
1. Finalizar a especificação de domínio (regras, modelos, casos de uso).
2. Criar diagramas de casos de uso e sequências (se necessário).
3. Aprovar a spec e iniciar a fase de design de arquitetura e UI.
4. Produzir artefatos de integração (mock APIs, contratos OpenAPI) para garantir a qualidade do contrato.

---
**Observação**: A autenticação está omitida nesta fase. Todos os endpoints são considerados públicos e a responsabilidade de proteger recursos será tratada em fase posterior.
