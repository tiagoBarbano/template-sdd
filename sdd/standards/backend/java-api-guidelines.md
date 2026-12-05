# Padrões de API REST e Spring MVC

Este documento define as diretrizes obrigatórias para o desenvolvimento de APIs REST utilizando **Java 21+**, **Spring Boot 4** e **Spring MVC**.

O objetivo é garantir APIs consistentes, previsíveis, seguras, performáticas e de fácil evolução.

---

## 1. Princípios

Toda API deve ser:

- RESTful;
- consistente;
- idempotente quando aplicável;
- versionada;
- segura;
- observável;
- bem documentada;
- compatível com OpenAPI.

Evite criar APIs orientadas a ações.

Priorize recursos.

---

## 2. Design REST

### Recursos

As URIs representam recursos.

Utilize substantivos no plural.

✅ Correto

```
/api/v1/customers

/api/v1/orders

/api/v1/payment-methods
```

❌ Evitar

```
/api/v1/getCustomers

/api/v1/createCustomer

/api/v1/processOrder
```

---

### Versionamento

Toda API deve possuir versão explícita.

```
/api/v1/customers
```

Evite alterar contratos existentes.

Prefira criar novas versões.

---

### Kebab Case

Utilizar sempre:

```
payment-methods

credit-cards

customer-addresses
```

Nunca utilizar:

```
payment_methods

PaymentMethods

paymentMethods
```

---

### Hierarquia

Utilizar no máximo dois níveis.

Exemplo:

```
/customers/{id}/addresses

/orders/{id}/items
```

Evitar:

```
/orders/{id}/items/{itemId}/discounts/{discountId}
```

---

## 3. Verbos HTTP

| Método | Uso |
|---------|-----|
| GET | Consulta |
| POST | Criação |
| PUT | Atualização completa |
| PATCH | Atualização parcial |
| DELETE | Remoção |

Sempre respeitar a semântica HTTP.

---

## 4. Status HTTP

Utilizar corretamente.

| Código | Quando utilizar |
|---------|-----------------|
| 200 | Consulta |
| 201 | Recurso criado |
| 202 | Processamento assíncrono |
| 204 | Operação sem conteúdo |
| 400 | Requisição inválida |
| 401 | Não autenticado |
| 403 | Sem autorização |
| 404 | Recurso inexistente |
| 409 | Conflito |
| 422 | Violação de regra de negócio |
| 429 | Limite excedido |
| 500 | Erro inesperado |

Nunca retornar:

```
HTTP 200

{
   "success": false
}
```

para representar erro.

---

## 5. Controllers

Controllers devem apenas:

- receber requisições;
- validar entrada;
- chamar Services;
- retornar Responses.

Nunca conter:

- regras de negócio;
- acesso ao banco;
- chamadas HTTP;
- cálculos;
- manipulação de entidades.

---

## 6. DTOs

Toda comunicação deve utilizar DTOs.

Nunca expor entidades JPA.

Preferir obrigatoriamente:

```java
public record CustomerResponse(
    Long id,
    String name,
    String email
) {}
```

---

### Convenção

Requests

```
CreateCustomerRequest

UpdateCustomerRequest
```

Responses

```
CustomerResponse

CustomerSummaryResponse
```

---

### JSON

Utilizar:

```
camelCase
```

Exemplo

```json
{
  "customerName": "João",
  "birthDate": "1990-01-10"
}
```

---

## 7. Bean Validation

Toda validação de contrato deve utilizar Bean Validation.

Exemplo:

```java
public record CreateCustomerRequest(

        @NotBlank
        @Size(max = 100)
        String name,

        @Email
        String email,

        @Past
        LocalDate birthDate

) {}
```

Sempre utilizar:

```java
@Valid
```

nos Controllers.

---

## 8. ProblemDetail (RFC 7807)

Toda resposta de erro deve utilizar:

```
ProblemDetail
```

Nunca retornar estruturas próprias para erros.

---

### ControllerAdvice

Centralizar tratamento de exceções.

Utilizar:

```
@RestControllerAdvice
```

Toda exceção deve possuir:

- status;
- title;
- detail;
- timestamp;
- traceId (quando disponível).

---

## 9. Paginação

Toda consulta potencialmente grande deve utilizar:

```
Pageable
```

Exemplo:

```java
@GetMapping
public Page<CustomerResponse> list(
        @PageableDefault(size = 20)
        Pageable pageable
)
```

Nunca utilizar:

```
findAll()
```

em grandes volumes.

---

## 10. Ordenação

Permitir ordenação utilizando:

```
Sort
```

Definir ordenação padrão sempre que possível.

---

## 11. Filtros

Filtros devem utilizar Query Parameters.

Exemplo:

```
GET /customers?status=ACTIVE&city=SP
```

Evitar filtros no Path.

---

## 12. Idempotência

Operações críticas devem suportar:

```
X-Idempotency-Key
```

Exemplos:

- pagamentos;
- emissão de documentos;
- criação de pedidos;
- processamento financeiro.

---

## 13. Segurança

Nunca enviar dados sensíveis:

- Query Parameters;
- Path Variables;
- URLs.

Sempre utilizar:

- HTTPS;
- Authorization Header;
- Tokens.

---

### CORS

Nunca utilizar:

```java
allowedOrigins("*")
```

em produção.

Restringir explicitamente as origens.

---

## 14. OpenAPI

Toda API deve ser documentada.

Utilizar:

- SpringDoc OpenAPI
- Swagger UI

Preferir documentação simples.

Evitar excesso de anotações.

---

## 15. Headers

Sempre considerar:

- Authorization
- CorrelationId
- TraceId
- Accept
- Content-Type

Operações críticas devem aceitar:

```
X-Idempotency-Key
```

---

## 16. Observabilidade

Toda requisição deve possuir:

- CorrelationId;
- TraceId;
- logs estruturados;
- métricas;
- tracing distribuído.

Nunca perder contexto entre chamadas.

---

## 17. Performance

Sempre avaliar:

- paginação;
- payload;
- compressão;
- serialização;
- consultas ao banco.

Evitar payloads muito grandes.

Utilizar DTOs específicos para cada endpoint.

---

## 18. Assincronismo

Quando uma operação não puder ser concluída rapidamente, preferir processamento assíncrono.

Retornar:

```
HTTP 202 Accepted
```

quando apropriado.

Evitar manter conexões HTTP abertas por longos períodos.

---

## 19. Boas Práticas

Sempre:

- utilizar records;
- utilizar ResponseEntity quando necessário;
- validar entrada;
- utilizar ProblemDetail;
- manter Controllers pequenos;
- retornar status HTTP corretos;
- documentar APIs públicas;
- utilizar DTOs;
- preservar compatibilidade entre versões.

---

## 20. O que evitar

Nunca:

- retornar Entity JPA;
- colocar regras de negócio no Controller;
- capturar Exception genericamente sem necessidade;
- utilizar HTTP 200 para representar erro;
- utilizar Query Parameters para informações sensíveis;
- criar endpoints orientados a verbos;
- utilizar `findAll()` para grandes volumes;
- criar contratos inconsistentes entre endpoints.

---

## 21. Checklist para Pull Request

### Design

- [ ] URI segue padrão REST
- [ ] Recursos utilizam substantivos no plural
- [ ] URI utiliza kebab-case
- [ ] Versionamento definido

### Controller

- [ ] Sem regras de negócio
- [ ] Apenas delegação para Service
- [ ] Utiliza DTOs

### DTOs

- [ ] Utiliza records
- [ ] Nenhuma Entity exposta
- [ ] JSON em camelCase

### Validação

- [ ] Bean Validation utilizada
- [ ] `@Valid` presente
- [ ] Mensagens consistentes

### HTTP

- [ ] Status corretos
- [ ] POST retorna 201
- [ ] DELETE retorna 204
- [ ] PUT/PATCH seguem semântica correta

### Erros

- [ ] Utiliza ProblemDetail
- [ ] ControllerAdvice centralizado
- [ ] TraceId disponível

### Performance

- [ ] Paginação aplicada
- [ ] Ordenação disponível
- [ ] Payload otimizado

### Segurança

- [ ] Dados sensíveis não aparecem na URL
- [ ] CORS configurado corretamente
- [ ] Endpoint protegido

### Observabilidade

- [ ] Logs estruturados
- [ ] CorrelationId
- [ ] TraceId

---

## 22. Regras para o GitHub Copilot

Ao gerar APIs REST, siga obrigatoriamente estas diretrizes:

- Utilize Java 21+ e Spring Boot 4.
- Desenvolva APIs RESTful seguindo boas práticas HTTP.
- Utilize substantivos no plural e URIs em kebab-case.
- Versione todas as APIs (`/api/v1/...`).
- Utilize `record` para Requests e Responses.
- Nunca exponha entidades JPA diretamente.
- Utilize Bean Validation em todos os DTOs de entrada.
- Utilize `@Valid` nos Controllers.
- Centralize erros com `@RestControllerAdvice`.
- Utilize `ProblemDetail` (RFC 7807) para todas as respostas de erro.
- Retorne os códigos HTTP apropriados para cada operação.
- Utilize `Pageable` em consultas que possam crescer indefinidamente.
- Documente APIs com SpringDoc OpenAPI.
- Utilize `ResponseEntity` quando houver necessidade de controlar status ou cabeçalhos.
- Preserve `TraceId`, `CorrelationId` e demais cabeçalhos de observabilidade.
- Suporte `X-Idempotency-Key` em operações críticas.
- Gere Controllers enxutos, Services coesos e APIs consistentes, seguras e preparadas para produção.