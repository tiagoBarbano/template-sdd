# Estratégia e Padrões de Testes

Este documento define as diretrizes obrigatórias para desenvolvimento de testes automatizados em aplicações **Java 21+**, **Spring Boot 4** e **Spring MVC**.

O objetivo é garantir um código confiável, seguro, de fácil manutenção e preparado para evolução contínua.

---

## 1. Princípios

Todo código novo deve possuir testes automatizados compatíveis com sua complexidade.

Os testes devem ser:

- rápidos;
- determinísticos;
- independentes;
- legíveis;
- fáceis de manter;
- executáveis em qualquer ambiente.

Código de teste possui a mesma importância do código de produção.

---

## 2. Estratégia de Testes

O projeto segue a Pirâmide de Testes.

```
            End-to-End
          (Poucos testes)

         Integration Tests

          Slice Tests

          Unit Tests
       (Maioria dos testes)
```

Distribuição recomendada:

- 70% Testes Unitários
- 20% Testes de Integração
- 10% End-to-End

Priorize testes rápidos.

---

## 3. Tipos de Teste

### Testes Unitários

Validam:

- regras de negócio;
- cálculos;
- validações;
- domínio;
- casos de uso.

Não acessam:

- banco;
- rede;
- filesystem;
- contexto Spring.

Ferramentas:

- JUnit 5
- Mockito
- AssertJ

---

### Slice Tests

Utilizar para testar partes específicas do Spring.

Exemplos:

- `@WebMvcTest`
- `@DataJpaTest`
- `@JsonTest`
- `@RestClientTest`

Evitar subir o contexto completo da aplicação.

---

### Testes de Integração

Validam integração entre componentes reais.

Exemplos:

- banco;
- filas;
- Redis;
- APIs externas simuladas;
- Flyway;
- JPA.

Utilizar:

- `@SpringBootTest`
- Testcontainers

---

### End-to-End

Executar apenas fluxos críticos.

Exemplos:

- autenticação;
- pagamento;
- emissão;
- contratação;
- cancelamento.

Evitar grande quantidade de testes E2E.

---

## 4. Convenções

### Nome dos testes

Utilizar nomes descritivos.

Preferencialmente:

```
deveRetornarCliente_quandoIdExistir()

deveLancarExcecao_quandoEmailDuplicado()

deveAtualizarEndereco_quandoDadosForemValidos()
```

Evitar:

```
test1()

teste()

executa()

valida()
```

---

### Estrutura

Todo teste deve seguir:

```
Given

When

Then
```

ou

```
Arrange

Act

Assert
```

Exemplo:

```java
@Test
void deveCalcularDesconto_quandoClienteForVip() {

    // Given

    var customer = CustomerFixture.vip();

    // When

    var result = service.calculate(customer);

    // Then

    assertThat(result).isEqualTo(BigDecimal.TEN);

}
```

---

## 5. Testes Unitários

Utilizar:

- JUnit 5
- Mockito
- AssertJ

Exemplo:

```java
@ExtendWith(MockitoExtension.class)
class CustomerServiceTest {

    @Mock
    CustomerRepository repository;

    @InjectMocks
    CustomerService service;

}
```

---

### Mocks

Mockar apenas dependências externas.

Nunca mockar:

- objetos simples;
- records;
- DTOs;
- entidades.

Preferir objetos reais sempre que possível.

---

### Verificações

Utilizar:

```java
assertThat(...)
```

Evitar:

```java
assertEquals(...)
```

quando AssertJ fornecer uma alternativa mais expressiva.

---

## 6. Fixtures

Evitar criar objetos repetidamente.

Centralizar objetos de teste.

Exemplo:

```
CustomerFixture

OrderFixture

PolicyFixture
```

Evitar duplicação de dados.

---

## 7. Testes Web

Utilizar:

```
@WebMvcTest
```

Validar:

- rotas;
- serialização;
- desserialização;
- Bean Validation;
- códigos HTTP;
- ProblemDetail.

Não subir:

```
@SpringBootTest
```

quando apenas a Controller estiver sendo testada.

---

## 8. Testes de Persistência

Utilizar:

```
@DataJpaTest
```

em conjunto com:

```
Testcontainers
```

Nunca utilizar:

```
H2
```

para validar comportamento de PostgreSQL ou MySQL.

Utilizar sempre o mesmo banco utilizado em produção.

---

### Flyway

Os testes devem executar as migrações reais.

Nunca criar schema manualmente.

---

## 9. Testcontainers

Toda integração com infraestrutura deve utilizar Testcontainers quando possível.

Exemplos:

- PostgreSQL
- MySQL
- MongoDB
- Redis
- Kafka
- RabbitMQ

Evitar dependências externas compartilhadas.

---

## 10. APIs Externas

Nunca depender de serviços externos durante os testes.

Utilizar:

- WireMock
- MockWebServer
- Testcontainers quando disponível

Os testes devem ser reproduzíveis offline.

---

## 11. Testes Assíncronos

Nunca utilizar:

```java
Thread.sleep(...)
```

Utilizar:

```
Awaitility
```

Exemplo:

```java
Awaitility.await()
    .atMost(Duration.ofSeconds(3))
    .untilAsserted(() -> {
        assertThat(repository.existsById(id)).isTrue();
    });
```

---

## 12. Virtual Threads

Quando utilizar Virtual Threads, validar:

- concorrência;
- cancelamento;
- timeout;
- propagação de contexto;
- tratamento de exceções.

Evitar depender da ordem de execução.

---

## 13. Cobertura

Cobertura é um indicador, não um objetivo.

Priorizar cobertura sobre:

- regras de negócio;
- validações;
- fluxos críticos;
- cenários de erro.

Não escrever testes apenas para aumentar percentual.

---

## 14. Casos de Teste

Todo caso de uso deve validar:

- cenário de sucesso;
- cenário inválido;
- exceções;
- limites;
- valores nulos;
- listas vazias;
- concorrência quando aplicável.

---

## 15. Performance

Evitar:

- inicializar contexto Spring desnecessariamente;
- acessar banco em testes unitários;
- arquivos temporários;
- chamadas HTTP reais.

Os testes devem executar rapidamente.

---

## 16. Isolamento

Cada teste deve ser independente.

Nunca depender:

- da ordem de execução;
- de outro teste;
- de dados persistidos anteriormente.

Cada teste deve preparar seu próprio cenário.

---

## 17. Banco de Dados

Nunca reutilizar dados entre testes.

Cada teste deve:

- preparar os dados;
- executar;
- validar;
- limpar automaticamente quando necessário.

---

## 18. Assertions

Preferir AssertJ.

Exemplo:

```java
assertThat(customer)
        .isNotNull()
        .extracting(Customer::name)
        .isEqualTo("Maria");
```

As assertions devem ser expressivas.

---

## 19. Boas Práticas

Sempre:

- testar comportamento;
- evitar testar implementação;
- manter testes pequenos;
- utilizar fixtures;
- utilizar builders;
- manter nomes descritivos;
- validar mensagens de erro quando fizer sentido;
- remover código duplicado.

---

## 20. O que evitar

Nunca:

- utilizar Thread.sleep();
- depender de horário do sistema sem controle;
- depender da ordem dos testes;
- mockar tudo indiscriminadamente;
- utilizar banco compartilhado;
- acessar APIs externas reais;
- utilizar H2 para validar PostgreSQL;
- criar testes excessivamente longos;
- escrever testes frágeis.

---

## 21. Checklist para Pull Request

### Estrutura

- [ ] Nome do teste descreve claramente o comportamento
- [ ] Estrutura Given / When / Then
- [ ] Código limpo e legível

### Unitários

- [ ] Sem acesso ao banco
- [ ] Sem acesso à rede
- [ ] Dependências mockadas corretamente
- [ ] AssertJ utilizado

### Web

- [ ] Utiliza `@WebMvcTest`
- [ ] Valida HTTP Status
- [ ] Valida ProblemDetail
- [ ] Valida Bean Validation

### Persistência

- [ ] Utiliza Testcontainers
- [ ] Utiliza banco real
- [ ] Executa Flyway

### Assíncrono

- [ ] Não utiliza Thread.sleep()
- [ ] Utiliza Awaitility
- [ ] Testa timeout quando necessário

### Geral

- [ ] Testes independentes
- [ ] Testes determinísticos
- [ ] Cenários de erro cobertos
- [ ] Casos de borda considerados

---

## 22. Regras para o GitHub Copilot

Ao gerar testes, siga obrigatoriamente estas diretrizes:

- Utilize JUnit 5, Mockito e AssertJ.
- Prefira testes unitários para regras de negócio.
- Utilize `@WebMvcTest` para Controllers.
- Utilize `@DataJpaTest` para Repositories.
- Utilize `@SpringBootTest` apenas quando realmente necessário.
- Utilize Testcontainers para integração com banco de dados e infraestrutura.
- Nunca utilize H2 para substituir PostgreSQL ou MySQL.
- Nunca utilize `Thread.sleep()`; utilize Awaitility para testes assíncronos.
- Utilize Fixtures ou Builders para criação de dados de teste.
- Escreva testes independentes, determinísticos e de fácil leitura.
- Teste comportamento, não detalhes de implementação.
- Cubra cenários de sucesso, erro, validação, limites e concorrência quando aplicável.
- Gere testes preparados para produção e fáceis de manter.