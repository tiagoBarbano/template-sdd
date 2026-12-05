# Critérios de Qualidade — Java

> **Stack:** Java 21+, Spring Boot 4, Spring MVC
> **Aplica-se a:** todo código backend Java deste kit.
> **Base:** [definition-of-done.md](./definition-of-done.md) e
> [code-review.md](./code-review.md).

Este arquivo **não substitui** os critérios genéricos — apenas os complementa com
o que é específico de Java/Spring. Um item só está satisfeito quando o critério
genérico correspondente **e** o critério específico abaixo forem atendidos.

---

## Recursos modernos da linguagem

Sempre utilizar recursos modernos quando agregarem simplicidade.

Priorizar:

- `record` para DTOs e valores imutáveis;
- pattern matching;
- switch expressions;
- Text Blocks;
- sealed classes;
- Virtual Threads para operações bloqueantes;
- imutabilidade por padrão;
- `final` em referências quando adequado.

Evitar código legado quando existir alternativa mais simples.

---

## Persistência e ORM

Ao usar JPA/Hibernate:

- nunca retornar entidades JPA diretamente na camada HTTP;
- evitar `LazyLoading` acidental fora da transação;
- usar `JOIN FETCH` ou `EntityGraph` para eliminar consultas N+1;
- marcar consultas somente-leitura com `readOnly = true`;
- manter o escopo de transação mínimo e nunca iniciar transação no Controller.

---

## Contratos HTTP

Ao usar Spring MVC:

- usar Bean Validation (`@Valid`, constraints) nos DTOs de entrada;
- centralizar erros em `ControllerAdvice` com `ProblemDetail`;
- não expor stack traces nem entidades de persistência na resposta;
- mapear status HTTP conforme o standard de API da stack.

---

## Concorrência

- usar Virtual Threads para operações bloqueantes;
- evitar `ExecutorService` desnecessário;
- evitar sincronizações desnecessárias;
- propagar contexto corretamente entre threads.

---

## Como estender para outras stacks

Este arquivo é o modelo de *override* por stack. Para uma nova stack, crie
`<stack>-additions.md` na mesma pasta (`python-additions.md`,
`typescript-additions.md`) seguindo esta estrutura:

1. Bloco de metadados com **Stack** e **Aplica-se a**.
2. Referência explícita aos documentos genéricos que ele complementa.
3. Somente critérios que dependam da stack — nada que já esteja no genérico.
