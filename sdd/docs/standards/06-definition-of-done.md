# Definition of Done (DoD)
## Java 21+ • Spring Boot 4 • Spring MVC

Este documento define os critérios mínimos para que uma funcionalidade seja considerada concluída e apta para implantação em produção.

Todo código desenvolvido deve atender aos requisitos abaixo antes da abertura de um Pull Request.

---

# Objetivo

Garantir que todas as entregas sejam:

- corretas;
- seguras;
- performáticas;
- escaláveis;
- observáveis;
- testáveis;
- consistentes;
- simples de manter.

Nenhuma funcionalidade é considerada pronta apenas porque "funciona".

Ela deve estar preparada para operar em ambiente produtivo.

---

# Arquitetura

A implementação deve respeitar integralmente a arquitetura definida no projeto.

Verificar:

- Separação entre Controller, Service, Repository e Integration.
- Responsabilidade única (SRP).
- SOLID.
- Clean Architecture (quando aplicável).
- Baixo acoplamento.
- Alta coesão.
- Dependências entre camadas corretas.
- Código alinhado aos documentos presentes na pasta `docs/`.

Não adicionar regras de negócio em Controllers.

Não adicionar acesso a banco fora da camada Repository.

---

# API REST

Toda API deve possuir:

- verbos HTTP corretos;
- status HTTP corretos;
- nomenclatura REST consistente;
- DTOs de entrada e saída;
- validação de entrada;
- documentação quando aplicável;
- tratamento consistente de erros.

Nunca retornar entidades JPA diretamente.

Preferir `record` para DTOs.

---

# Regras de Negócio

Toda regra implementada deve:

- estar centralizada na camada Service;
- possuir baixo acoplamento;
- ser facilmente testável;
- evitar duplicação;
- possuir nomes claros.

---

# Persistência

Toda alteração em banco deve considerar:

- índices necessários;
- consultas otimizadas;
- ausência de consultas N+1;
- Lazy Loading adequado;
- JOIN FETCH quando necessário;
- EntityGraph quando apropriado;
- transações mínimas;
- impacto de performance.

---

# Transações

Verificar:

- uso correto de `@Transactional`;
- `readOnly = true` quando aplicável;
- escopo mínimo da transação;
- isolamento adequado.

Nunca utilizar transações na camada Controller.

---

# Concorrência

Como padrão do projeto:

- Virtual Threads para operações bloqueantes;
- evitar ExecutorService desnecessário;
- evitar sincronizações desnecessárias;
- evitar condições de corrida;
- propagar contexto corretamente;
- cancelar operações quando necessário.

---

# Performance

Antes da conclusão da tarefa verificar:

- criação desnecessária de objetos;
- serializações desnecessárias;
- streams inadequadas;
- boxing/unboxing;
- consultas repetidas;
- algoritmos ineficientes;
- loops desnecessários;
- uso excessivo de memória.

Toda solução deve considerar:

- CPU;
- memória;
- latência.

---

# Segurança

Toda funcionalidade deve garantir:

- validação de entrada;
- proteção contra SQL Injection;
- autorização correta;
- autenticação correta;
- não exposição de dados sensíveis;
- logs sem informações pessoais;
- tratamento seguro de erros.

Nunca expor stack traces ao consumidor da API.

---

# Observabilidade

Toda funcionalidade deve possuir:

- logs estruturados;
- CorrelationId;
- TraceId;
- tratamento consistente de exceções;
- métricas quando relevante;
- tracing quando aplicável.

A operação da funcionalidade deve ser facilmente acompanhada em produção.

---

# Tratamento de Exceções

Toda exceção deve:

- possuir significado claro;
- utilizar exceções específicas;
- gerar respostas padronizadas;
- utilizar ProblemDetail quando aplicável;
- ser tratada via `@ControllerAdvice`.

Evitar:

```java
catch (Exception e)
```

sem justificativa técnica.

---

# Java Moderno

Sempre utilizar recursos modernos quando agregarem simplicidade.

Priorizar:

- records;
- pattern matching;
- switch expressions;
- Text Blocks;
- sealed classes;
- Virtual Threads;
- imutabilidade;
- final.

Evitar código legado quando existir alternativa mais simples.

---

# Legibilidade

Todo código deve possuir:

- nomes claros;
- métodos pequenos;
- classes coesas;
- baixo nível de aninhamento;
- pouca complexidade ciclomática.

Comentários apenas quando agregarem contexto.

O código deve ser autoexplicativo.

---

# Testes

Toda funcionalidade deve possuir testes compatíveis com sua complexidade.

Sempre verificar:

- testes unitários;
- testes de integração;
- cenários de erro;
- edge cases;
- cobertura das regras de negócio.

Novas regras de negócio devem possuir testes correspondentes.

---

# Operação em Produção

Toda funcionalidade deve considerar:

- timeout;
- retry;
- circuit breaker quando necessário;
- idempotência;
- concorrência;
- escalabilidade;
- consumo de memória;
- consumo de CPU;
- observabilidade.

---

# Qualidade do Código

Antes da abertura do Pull Request verificar:

- código compilando sem erros;
- sem warnings relevantes;
- sem código morto;
- sem comentários temporários;
- sem TODOs esquecidos;
- sem logs de debug;
- sem credenciais hardcoded;
- sem código duplicado.

---

# Documentação

Quando aplicável:

- atualizar documentação técnica;
- atualizar diagramas;
- atualizar contratos da API;
- atualizar exemplos;
- atualizar changelog.

Toda alteração arquitetural deve ser documentada.

---

# Revisão

Antes do Pull Request confirmar:

- código revisado pelo próprio autor;
- análise de impacto realizada;
- padrões do projeto respeitados;
- documentos da pasta `docs/` seguidos;
- sem débito técnico introduzido sem justificativa.

---

# Critérios para Considerar uma Tarefa Concluída

Uma tarefa somente pode ser considerada **Done** quando:

- ✅ Implementação concluída
- ✅ Regras de negócio validadas
- ✅ Código compilando
- ✅ Testes passando
- ✅ Cobertura adequada
- ✅ Sem bugs conhecidos
- ✅ Sem código comentado
- ✅ Sem TODO pendente
- ✅ Sem credenciais hardcoded
- ✅ Performance analisada
- ✅ Segurança revisada
- ✅ Observabilidade implementada
- ✅ Documentação atualizada quando necessária
- ✅ Arquitetura respeitada
- ✅ Padrões definidos na pasta `docs/` seguidos
- ✅ Pronto para produção

---

# Critérios de Bloqueio

A funcionalidade **não pode** ser considerada concluída caso exista qualquer um dos itens abaixo:

- 🔴 Erros de compilação
- 🔴 Testes falhando
- 🔴 Bugs conhecidos sem aceite formal
- 🔴 Vulnerabilidades de segurança
- 🔴 Violação da arquitetura
- 🔴 Código duplicado sem justificativa
- 🔴 Ausência de tratamento de erros
- 🔴 Ausência de validações obrigatórias
- 🔴 Logs contendo dados sensíveis
- 🔴 Performance incompatível com o requisito
- 🔴 Alterações não documentadas quando exigido

---

# Resultado Esperado

Uma funcionalidade somente é considerada **Done** quando atende integralmente aos critérios deste documento e pode ser implantada em produção com segurança, previsibilidade e facilidade de manutenção.

**Definição final:**

> "Código pronto para produção, testado, observável, seguro, performático, documentado e aderente aos padrões arquiteturais do projeto."