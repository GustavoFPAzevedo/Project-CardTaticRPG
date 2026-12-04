# Design

## Context

Consulte `proposal.md` e as specs para os comportamentos requeridos. O movimento do jogador começa ao confirmar uma entidade encontrada na célula selecionada; `_iniciar_posicionamento_movimento` e `_confirmar_movimento` verificam energia, alcance e ocupação, mas não verificam a equipe proprietária. O campo já mantém conjuntos separados de invocações do jogador e do oponente.

`ComponenteMapa` desenha as células e os atributos das unidades. `compGrafica` desenha sprites e a borda amarela da entidade selecionada, enquanto `ComponenteMaos` consegue revelar faces e mostrar a seleção da carta. Durante as ações automáticas, porém, `ui_visivel` fica falso e o desenho da mão adversária só ocorre junto aos painéis da UI.

## Goals / Non-Goals

**Goals:**

- Fazer a propriedade da unidade ser verificada nos limites de início e confirmação do movimento manual do jogador.
- Isolar o marcador de equipe em uma componente que possa trocar os quadrados atuais por assets desenhados via `compGrafica`.
- Apresentar a mão adversária e sua seleção sem reexibir os demais painéis do jogador durante o turno automatizado.
- Preservar os intervalos de preparação e observação já usados pelas ações do oponente.

**Non-Goals:**

- Alterar as regras de movimento, alcance, custo ou comportamento estratégico do oponente.
- Mudar o conteúdo ou a ordem das compras e invocações.
- Revelar permanentemente a mão do oponente ou introduzir assets gráficos nesta change.

## Decisions

- **Validar propriedade nas duas fronteiras do movimento:** usar os registros de invocações de cada lado para impedir que o jogador inicie o estado de movimento com uma unidade adversária e para rejeitar novamente uma origem adversária na confirmação. Validar só ao iniciar deixa chamadas diretas ou estado desatualizado capazes de mover a unidade; validar só ao confirmar ainda permite uma interação de seleção enganosa.
- **Manter o marcador fora do cálculo das regras do mapa:** criar uma componente responsável pelo contorno da equipe e fornecer a ela a equipe da unidade desenhada. No momento, ela usa um quadrado sem preenchimento em verde RGB (0, 255, 0) ou vermelho RGB (255, 0, 0); a separação da renderização permite substituir o desenho primitivo por assets via `compGrafica` quando eles forem adicionados. Alternativamente, colocar as cores diretamente no laço de `ComponenteMapa` seria mais curto, mas acoplaria esse componente de mapa à apresentação e dificultaria a substituição visual.
- **Controlar a mão revelada a partir da ação automatizada atual:** reutilizar a sequência temporal do estado de turno do oponente para revelar a mão durante compra e preparação de invocação, mantendo a carta selecionada em destaque. Renderizar o painel adversário de forma independente de `ui_visivel`, sem reexibir a mão ou o baralho do jogador. Fora dessas ações, ocultar as faces e ao encerrar o turno.
- **Preservar a seleção como fonte do destaque:** usar a seleção existente da entidade para a carta que será invocada, combinada com a renderização revelada da mão. Não introduzir um segundo mecanismo de seleção visual que possa divergir do estado de jogo.

## Risks / Trade-offs

- [Os conjuntos de propriedade e o conteúdo do mapa podem ficar inconsistentes] → Confirmar a equipe somente quando a entidade está registrada no conjunto correspondente e cobrir rejeição tanto na entrada interativa quanto na confirmação.
- [A ordem de desenho pode cobrir o contorno com dados da unidade ou com a seleção] → Desenhar o marcador junto da célula ocupada e validar na superfície de teste, incluindo o caso em que a unidade também está selecionada.
- [A revelação pode persistir após uma ação ou escapar para a fase de batalha] → Vincular a visibilidade à ação preparada no estado do turno e limpá-la ao trocar de ação e ao encerrar o turno.

## Migration Plan

Não há dados persistidos para migrar. A reversão consiste em retirar a validação de equipe e a componente de marcador e restaurar a apresentação anterior da mão adversária; nenhuma alteração de formato de dados é necessária.
