# Instrucoes compartilhadas do workspace

Este arquivo e o ponto de entrada comum para assistentes de IA. As definicoes
compartilhadas ficam em `sdd/core/`, `sdd/agents/` e `sdd/workflows/`; nao
duplique nem substitua seu conteudo nos arquivos especificos de cada ferramenta.

## Leitura obrigatoria

Antes de analisar ou alterar o projeto:

1. Leia `sdd/docs/ai/00-instructions.md` e
   `sdd/core/lifecycle.md`.
2. Leia os standards aplicaveis em `sdd/standards/`, incluindo o protocolo
   de interacao e os criterios gerais de DoD e code review.
3. Leia `docs/workspace/workspace-context.md`. Se nao existir, inicialize-o
   a partir de `sdd/templates/workspace-context.md`.
4. Consulte `docs/domains/README.md` e a specification pertinente em
   `docs/domains/<dominio>/<feature>/specification.md`.
   Requisitos aprovados prevalecem sobre comportamento inferido do codigo.
5. Confirme os gates da etapa SDD antes de planejar ou implementar. Nao presuma
   aprovacoes, evidencias, decisoes humanas ou timestamps.

Se um documento obrigatorio ou uma fonte necessaria nao estiver acessivel,
informe o bloqueio e nao substitua sua leitura por memoria ou suposicoes.

## Diretorio exclusivo para aplicacoes

Cada aplicacao deve ser construida dentro de seu proprio diretorio de projeto,
conforme o caminho registrado em `docs/workspace/workspace-context.md` ou
definido na demanda aprovada. Nao espalhe arquivos da aplicacao na raiz
compartilhada do workspace nem dentro do diretorio de outro projeto.

Antes de criar ou implementar uma aplicacao, confirme o diretorio-alvo. Se o
caminho estiver definido e ainda nao existir, crie o diretorio antes de gerar
os arquivos da aplicacao. Se o destino nao estiver definido ou houver conflito
com uma estrutura existente, solicite esclarecimento antes de criar ou mover
arquivos. Configuracoes realmente compartilhadas do workspace podem permanecer
na raiz.

Fontes recebidas (PDFs, imagens, documentos ou requisitos brutos) ficam
inicialmente em `docs/input/inbox/` ou em `docs/input/<dominio>/<feature>/` se
classificadas. Preserve-as durante a triagem e mova os originais usados para
`docs/domains/<dominio>/<feature>/sources/`, referenciando-os na specification.

## Chave do SDD Workbench

Antes de qualquer operacao de registro, leia `sdd/config.json`:

- `sddWorkbench.enabled: true`: use as ferramentas SDD Workbench para criar,
  consultar, validar e persistir registros.
- `sddWorkbench.enabled: false`: nao use ferramentas nem comandos do Workbench
  e nao crie ou atualize `docs/plan/sdd-runs/`. Continue o processo SDD e seus
  gates, comunicando etapas e pendencias na conversa; nao mantenha um registro
  alternativo manual.
- Se o arquivo nao existir, considere o Workbench habilitado para preservar o
  comportamento padrao. Se o JSON estiver invalido ou a chave nao for booleana,
  informe o erro e nao inicie operacoes de registro ate a configuracao ser
  corrigida.

Esta chave controla somente o uso do Workbench pelos agentes; nao desativa a
extensao do VS Code. O processo SDD, suas aprovacoes humanas e seus standards
continuam obrigatorios em qualquer estado.

## Registros de execucao SDD

Quando `sddWorkbench.enabled` estiver `true`, ao criar ou atualizar
`docs/plan/sdd-runs/<run-id>.json`, siga
`sdd/core/governance.md` e use as ferramentas SDD Workbench
disponiveis para criar, consultar, validar e persistir o registro. Prefira as
operacoes incrementais; em caso de conflito, consulte novamente e reavalie.
Nunca edite o registro manualmente nem invente dados para satisfazer validacoes.

Se as ferramentas necessarias nao estiverem disponiveis nesta ferramenta ou
sessao, pare a operacao de registro e reporte o bloqueio. Uma ferramenta visual
de validacao e somente leitura e nao substitui a persistencia pelo Workbench.
Quando a chave estiver `false`, nao se aplica o fluxo de registro descrito
acima: siga os gates sem criar ou alterar o arquivo de run.

## Regras para adaptadores

Os arquivos de configuracao do Copilot, Claude, Cline, Continue e OpenCode devem
apenas encaminhar para este arquivo e para as definicoes canonicas em `sdd/`.
Mantenha nomes, papeis e parametros especificos de cada ferramenta somente
quando necessarios para descoberta e invocacao; nao copie instrucoes completas.
