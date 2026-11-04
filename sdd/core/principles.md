# Principios do SDD

- A specification funcional aprovada e a fonte de verdade dos requisitos.
- Codigo, testes e baselines `as-is` evidenciam o comportamento atual; nao
  aprovam comportamento futuro.
- Nenhuma aprovacao humana pode ser presumida.
- Resolva decisoes de escopo e conflitos antes de avancar para a etapa seguinte.
- Siga os standards aplicaveis mesmo quando o registro do Workbench estiver
  desabilitado.

## Precedencia

Em caso de conflito, use esta ordem e reporte divergencias antes de implementar:

1. Specification funcional aprovada.
2. Arquitetura aprovada.
3. Standards tecnicos aplicaveis.
4. Codigo e testes como evidencias do estado atual.
