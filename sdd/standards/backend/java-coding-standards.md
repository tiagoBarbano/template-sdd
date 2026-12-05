# Padrões de Código

Este documento define os padrões mínimos de implementação para aplicações Java 21+ com Spring Boot 4.

O objetivo é garantir legibilidade, consistência e manutenção sustentável em produção.

---

## 1. Princípios

Todo código deve priorizar:

- simplicidade;
- legibilidade;
- baixo acoplamento;
- alta coesão;
- previsibilidade;
- testabilidade.

Evite abstrações prematuras e complexidade desnecessária.

---

## 2. Convenções Gerais

Utilizar:

- Java 21+
- nomes claros e sem abreviações ambíguas;
- métodos pequenos e focados;
- classes com responsabilidade única;
- imutabilidade quando possível;
- `final` para dependências e variáveis não reatribuídas.

Evitar:

- classes utilitárias gigantes;
- métodos com múltiplas responsabilidades;
- efeitos colaterais ocultos;
- acoplamento entre camadas.

---

## 3. Estrutura de Código

Seguir organização **feature-first** definida em arquitetura.

- Cada feature deve conter suas camadas internas (controller, service, repository, domain, dto, integration).
- Componentes compartilhados devem permanecer fora da feature (ex.: config, exception, telemetry).
- Dependências entre features devem ser minimizadas e explícitas.

Responsabilidades por camada:

- Controller: entrada/saída HTTP e validação de contrato.
- Service: regras de negócio e orquestração.
- Repository: persistência.
- Integration: chamadas externas.

Nunca colocar regra de negócio em Controller.

---

## 4. Injeção de Dependências

Utilizar apenas injeção por construtor. Quando existir um contrato de interface conforme os critérios de [project-structure.md](../architecture/project-structure.md#8-regras-de-dependência), injetar a interface em vez da implementação concreta.

Não criar interfaces redundantes apenas para espelhar cada classe ou facilitar mocks. A interface deve representar um contrato independente ou uma fronteira com possibilidade real de variação/substituição.

Não utilizar injeção por campo.

---

## 5. DTOs e Entidades

- Nunca expor entidade JPA em API.
- Usar DTOs para contratos de entrada e saída.
- Preferir `record` para DTOs quando aplicável.
- Entidades devem representar domínio e invariantes.

---

## 6. Tratamento de Erros

- Utilizar exceções específicas.
- Centralizar tratamento em `@RestControllerAdvice`.
- Padronizar respostas de erro com `ProblemDetail`.
- Nunca expor stack trace para cliente.

---

## 7. Logging e Observabilidade

- Preferir logs estruturados.
- Incluir `traceId` e `correlationId` quando disponíveis.
- Não registrar dados sensíveis.
- Evitar logs redundantes em alto volume.

---

## 8. Qualidade de Código

Antes de abrir PR:

- remover código morto;
- remover TODO temporário sem tratativa;
- remover logs de depuração;
- garantir ausência de credenciais hardcoded;
- garantir nomes claros e consistentes.

---

## 9. Comentários

Comentários devem ser raros e úteis.

Comentar apenas quando a intenção de negócio ou técnica não estiver óbvia no código.

---

## 10. Checklist Rápido

- [ ] Código simples e legível
- [ ] Responsabilidade única por classe
- [ ] Sem regra de negócio em Controller
- [ ] Sem acesso a banco fora de Repository
- [ ] Erros tratados com `ProblemDetail`
- [ ] Logs sem dados sensíveis
- [ ] Pronto para testes
