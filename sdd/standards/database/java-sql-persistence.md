# Banco de Dados, Persistência e Virtual Threads

Este documento define as diretrizes obrigatórias para modelagem de dados, persistência, JPA/Hibernate, Flyway, HikariCP e uso de Virtual Threads em aplicações Java 21+ com Spring Boot 4.

O objetivo é garantir uma camada de persistência **performática**, **escalável**, **segura** e **previsível** em ambientes de produção.

---

## 1. Princípios

Toda persistência deve priorizar:

- simplicidade;
- previsibilidade;
- baixa latência;
- consistência;
- escalabilidade;
- baixo consumo de recursos.

O banco de dados é normalmente o recurso mais caro da aplicação.

Evite:

- consultas desnecessárias;
- transações longas;
- carregamento excessivo de entidades;
- bloqueios prolongados;
- uso excessivo de memória.

---

## 2. Migrações de Banco (Flyway)

### Controle do Schema

O Hibernate **nunca** deve alterar automaticamente a estrutura do banco.

Sempre utilizar Flyway.

```yaml
spring:
  jpa:
    hibernate:
      ddl-auto: validate

  flyway:
    enabled: true
    baseline-on-migrate: true
    locations: classpath:db/migration
```

---

### Convenção

Nome dos scripts:

```
V1__create_customer.sql

V2__add_index_customer_email.sql

V3__create_policy_table.sql
```

Formato:

```
V<VERSAO>__<DESCRICAO>.sql
```

---

### Convenções SQL

Utilizar:

- snake_case
- constraints nomeadas
- foreign keys
- índices necessários

---

## 3. Modelagem

### Chaves Primárias

Preferir:

```java
@GeneratedValue(
    strategy = GenerationType.SEQUENCE,
    generator = "customer_seq"
)
```

Utilizar UUID apenas quando necessário para integração distribuída.

Evitar:

```java
GenerationType.IDENTITY
```

pois reduz a eficiência do JDBC Batch.

---

### Entidades

As entidades devem representar o domínio.

Devem conter:

- comportamento;
- invariantes;
- consistência.

Evitar entidades utilizadas apenas como DTO.

---

### Equals e HashCode

Implementar corretamente.

Nunca utilizar:

- coleções Lazy;
- atributos mutáveis.

Preferir utilizar a chave primária quando apropriado.

---

## 4. Relacionamentos

Todos os relacionamentos devem declarar explicitamente:

```java
fetch = FetchType.LAZY
```

Exemplo:

```java
@ManyToOne(fetch = FetchType.LAZY)
@JoinColumn(name = "customer_id")
private Customer customer;
```

Nunca depender do comportamento padrão.

Evitar:

```java
FetchType.EAGER
```

---

## 5. Open Session In View

Deve permanecer desabilitado.

```yaml
spring:
  jpa:
    open-in-view: false
```

Toda entidade deve ser carregada completamente dentro da camada Service.

Nunca depender de Lazy Loading na camada Controller.

---

## 6. Consultas

Prioridade:

1. Spring Data
2. JPQL
3. DTO Projection
4. Native Query (apenas quando necessário)

---

### DTO Projection

Sempre preferir DTOs para consultas de leitura.

```java
public record CustomerSummary(
        Long id,
        String name,
        String email
) {}
```

---

### Evitar N+1

Sempre revisar consultas.

Utilizar:

- JOIN FETCH
- EntityGraph
- DTO Projection

Nunca depender de Lazy Loading repetitivo.

---

### Paginação

Nunca utilizar:

```java
findAll()
```

em tabelas grandes.

Sempre utilizar:

- Pageable
- Slice
- Page

---

## 7. Índices

Toda coluna utilizada em:

- WHERE
- JOIN
- ORDER BY
- GROUP BY

deve possuir índice adequado.

Sempre avaliar:

```
EXPLAIN
```

antes de otimizar consultas.

---

## 8. Batch

Para grandes volumes:

Configurar Hibernate:

```properties
hibernate.jdbc.batch_size=100

hibernate.order_inserts=true

hibernate.order_updates=true
```

Preferir:

```
GenerationType.SEQUENCE
```

para permitir batching.

---

## 9. Flush

Evitar:

```java
entityManager.flush();
```

sem necessidade.

O Hibernate já realiza flush automaticamente.

---

## 10. Cascade

Nunca utilizar automaticamente:

```java
CascadeType.ALL
```

Selecionar apenas os cascades necessários.

Exemplo:

- PERSIST
- MERGE
- REMOVE

---

## 11. Lock

Preferir Lock Otimista.

```java
@Version
private Long version;
```

Utilizar Lock Pessimista apenas quando realmente necessário.

---

## 12. Soft Delete

Quando aplicável, preferir exclusão lógica.

Evitar remoção física de registros críticos.

---

## 13. Transações

As transações pertencem exclusivamente à camada Service.

Nunca utilizar:

```
@Transactional
```

em Controllers.

---

### Leitura

Sempre utilizar:

```java
@Transactional(readOnly = true)
```

para consultas.

Benefícios:

- reduz dirty checking;
- melhora performance;
- reduz locks.

---

### Escopo

As transações devem ser curtas.

Nunca executar dentro de uma transação:

- chamadas HTTP;
- RabbitMQ;
- Kafka;
- envio de e-mails;
- processamento pesado;
- leitura de arquivos.

---

## 14. Virtual Threads

O projeto utiliza Virtual Threads como padrão para operações bloqueantes.

Exemplos:

- JDBC;
- HTTP;
- Redis;
- RabbitMQ;
- Kafka.

---

### Importante

Virtual Threads **não substituem** o pool JDBC.

Mesmo com milhares de Virtual Threads, a aplicação continua limitada pelo número de conexões disponíveis.

---

## 15. HikariCP

O pool deve permanecer pequeno.

Exemplo:

```yaml
spring:
  datasource:
    hikari:
      maximum-pool-size: 15
      minimum-idle: 10
      connection-timeout: 3000
      idle-timeout: 300000
      max-lifetime: 1800000
```

Nunca aumentar o pool apenas porque existem milhares de Virtual Threads.

Mais conexões não significam maior throughput.

---

### Driver JDBC

Sempre utilizar drivers atualizados.

Drivers antigos podem provocar pinning das Carrier Threads.

---

## 16. Observabilidade

Toda aplicação deve permitir identificar:

- consultas lentas;
- quantidade de queries;
- tempo médio;
- conexões utilizadas;
- utilização do pool;
- locks;
- deadlocks.

Evitar habilitar SQL Logging em produção.

Preferir:

- Micrometer
- OpenTelemetry
- Prometheus

---

## 17. Cache

Avaliar cache para:

- consultas frequentes;
- dados de referência;
- configurações.

Nunca utilizar cache sem estratégia de invalidação.

---

## 18. Performance

Sempre revisar:

- consultas repetidas;
- N+1;
- criação excessiva de objetos;
- serializações desnecessárias;
- carregamento de entidades completas quando apenas poucos campos são necessários.

Sempre preferir consultas específicas ao invés de carregar grandes grafos de objetos.

---

## 19. Segurança

Nunca construir SQL por concatenação.

Sempre utilizar:

- Spring Data;
- JPQL parametrizada;
- Prepared Statements.

Nunca expor dados sensíveis em logs.

---

## 20. Checklist para Pull Request

### Banco

- [ ] Alterações realizadas via Flyway
- [ ] Scripts seguem padrão `V<N>__descricao.sql`
- [ ] snake_case utilizado
- [ ] Constraints revisadas
- [ ] Índices adicionados quando necessário

### Modelagem

- [ ] Relacionamentos utilizam `FetchType.LAZY`
- [ ] `CascadeType.ALL` evitado
- [ ] `@Version` utilizado quando necessário
- [ ] Entidades representam o domínio

### Consultas

- [ ] Não existe problema N+1
- [ ] DTO Projection utilizada quando possível
- [ ] Paginação aplicada
- [ ] Plano de execução (`EXPLAIN`) revisado para consultas críticas

### Transações

- [ ] `@Transactional(readOnly = true)` para consultas
- [ ] Escopo das transações é curto
- [ ] Nenhuma chamada HTTP ou I/O dentro de transações

### Performance

- [ ] Batch configurado quando necessário
- [ ] Sem `flush()` manual desnecessário
- [ ] Consultas revisadas
- [ ] Sem carregamento excessivo de entidades

### Virtual Threads

- [ ] Pool Hikari revisado
- [ ] Driver JDBC atualizado
- [ ] Connection Timeout configurado
- [ ] Nenhum bloqueio desnecessário

### Observabilidade

- [ ] Métricas disponíveis
- [ ] Tracing habilitado
- [ ] Logs estruturados
- [ ] Monitoramento do HikariCP

---

## 21. Regras para o GitHub Copilot

Ao gerar código relacionado à persistência, siga obrigatoriamente estas diretrizes:

- Utilize Spring Data JPA.
- Nunca utilize `ddl-auto=create` ou `update`.
- Sempre utilize Flyway para alterações de schema.
- Utilize `FetchType.LAZY` em todos os relacionamentos.
- Evite `CascadeType.ALL`, definindo apenas os cascades necessários.
- Prefira `GenerationType.SEQUENCE` para bancos relacionais.
- Nunca exponha entidades JPA diretamente nas APIs.
- Utilize DTO Projections para consultas de leitura sempre que possível.
- Evite consultas N+1 utilizando `JOIN FETCH`, `@EntityGraph` ou projeções.
- Utilize `@Transactional(readOnly = true)` para operações de leitura.
- Nunca execute chamadas HTTP ou outras operações de I/O dentro de transações.
- Mantenha o pool Hikari enxuto e corretamente configurado para uso com Virtual Threads.
- Utilize drivers JDBC atualizados para evitar pinning de Carrier Threads.
- Nunca concatene SQL manualmente; utilize consultas parametrizadas.
- Priorize código simples, performático, observável e alinhado às boas práticas de produção.