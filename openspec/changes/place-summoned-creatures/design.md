# Design

## Context

Consulte [proposal.md](./proposal.md) para a motivação e [specs/creature-card-placement/spec.md](./specs/creature-card-placement/spec.md) para os requisitos. A interface já mantém a posição da feiticeira, uma lista de cartas da mão selecionáveis e os estados de posicionamento inicial e partida. O mapa representa ocupação com `grid_cartas`, atualmente uma lista de strings, e `ComponenteMapa` desenha as células e a marca da feiticeira, mas não destaca o conjunto de células elegíveis nem desenha invocações.

## Goals / Non-Goals

**Goals:**
- Modelar o posicionamento temporário de uma invocação como um estado separado da partida.
- Usar uma única representação de ocupação do mapa que permita validar células e desenhar os atributos da invocação colocada.
- Calcular e destacar as células elegíveis de acordo com o estado de posicionamento atual.
- Preservar a carta na mão tanto enquanto a fase estiver ativa quanto após cancelá-la.

**Non-Goals:**
- Implementar movimentação, combate ou ações da IA para invocações já posicionadas.
- Alterar regras de compra ou atributos das cartas.

## Decisions

### Estado dedicado à colocação

Adicionar um estado de posicionamento de invocação que mantenha a referência da carta selecionada enquanto a fase estiver ativa. Em `EstadoPartida`, `Enter` sobre uma carta de invocação inicia esse estado; `W`, `A`, `S` e `D` navegam pelo mapa; `Enter` confirma somente uma célula válida; e `Esc` retorna à partida sem alterar a carta ou o mapa. A confirmação válida registra a invocação no mapa, remove-a da mão e retorna à partida. A posição selecionada volta para a carta quando o jogador cancela.

Alternativa considerada: implementar toda a interação diretamente em `EstadoPartida`. Rejeitada porque criaria ramificações de entrada e efeitos de posicionamento dependentes do estado dentro do comportamento normal da partida.

### Validação do mapa

Calcular as células válidas para invocação usando deslocamentos de linha e coluna no intervalo `[-1, +1]`, excluindo `(0, 0)`. Além do alcance, exigir coordenadas dentro do mapa, terreno `campo`, ausência de outra carta e diferença da posição da feiticeira. As diagonais são válidas. A fase inicial da feiticeira conserva seu critério existente: terreno livre nas duas últimas linhas.

Alternativa considerada: usar distância Manhattan e excluir as diagonais. Rejeitada porque o intervalo de coordenadas acordado descreve o quadrado 3×3 ao redor da feiticeira.

### Ocupação e apresentação da invocação

Generalizar o conteúdo de `grid_cartas` para aceitar a invocação posicionada, mantendo os valores vazios e strings usados como ocupação existentes. Guardar o próprio objeto de invocação na célula, em vez de somente seu nome, para que o mapa possa consultar e desenhar nome, HP, ataque, defesa e movimento sem duplicar os atributos.

Alternativa considerada: guardar só o nome no mapa e manter um segundo registro de cartas posicionadas. Rejeitada porque duplicaria a ocupação e poderia deixar o texto exibido divergente do objeto da carta.

### Destaque de células

Calcular o conjunto de células válidas a partir do estado atual e passá-lo ao componente do mapa para desenhar uma indicação de cor diferente do terreno. No posicionamento inicial, o conjunto vem das regras existentes da feiticeira; no posicionamento de invocação, vem do alcance e da ocupação atual. Manter a indicação da célula selecionada distinguível do destaque de validade.

Alternativa considerada: colorir apenas a célula atualmente selecionada. Rejeitada porque não mostraria ao jogador todas as opções válidas, como solicitado.

### Texto dentro das células

Desenhar no campo os mesmos cinco dados apresentados na mão, usando uma apresentação compacta dimensionada à célula. Não adicionar sprite, dependência ou novo componente de interface apenas para esse texto.

## Risks / Trade-offs

- [O mapa usa coordenadas e ocupação em estruturas paralelas] → Calcular o índice da célula a partir de linha e coluna em um único ponto e testar bordas, alcance e colisões.
- [A invocação deve ser retirada da mão somente depois da confirmação] → Manter a referência no estado de posicionamento e testar cancelamento, confirmação válida e confirmação inválida.
- [Os cinco campos podem não caber em células pequenas] → Dimensionar o texto ao retângulo da célula e verificar o desenho em testes com a resolução de referência.
- [O destaque de células poderia conflitar com o contorno da seleção] → Usar cores/estilos distintos e testar tanto células válidas quanto a seleção atual.
