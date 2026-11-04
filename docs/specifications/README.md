# Índice de Specifications

Armazene as specifications funcionais em subdiretórios por sistema ou domínio:

```text
docs/specifications/<sistema>/<feature>.md
```

Antes de criar uma nova, procure documentos relacionados e atualize a
Specification existente quando ela cobrir a mesma funcionalidade. Registre no
documento seu estado e a evidência de aprovação funcional. Somente uma
Specification aprovada pode definir o comportamento esperado para implementação.

Baselines `as-is` devem ser identificadas como documentação do comportamento
observado e aprovadas apenas quanto à fidelidade; não autorizam mudanças de
comportamento. Para mudar o produto, obtenha uma Specification `to-be` aprovada.

O diretório `docs/input/` pode receber fontes ainda não triadas. Elas não são
Specifications aprovadas nem autorizam implementação até serem analisadas e
formalizadas pelo processo SDD.
