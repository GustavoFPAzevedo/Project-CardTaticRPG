# Proposta

## Por quê

As cartas de criatura já exibem um atributo de movimento, mas ainda não podem ser movimentadas pelo jogador depois de posicionadas no campo. Esta mudança permite usar esse atributo para reposicionar criaturas durante a partida, com alcance, obstáculos e custo de energia visíveis e previsíveis.

## O que muda

- Permitir iniciar uma movimentação ao selecionar no campo uma carta com movimento maior que zero e confirmar com `Enter`, desde que haja energia disponível.
- Reutilizar e generalizar o estado de posicionamento existente para escolher uma célula de destino, sem adicionar uma nova classe de estado.
- Calcular o alcance pelo movimento horizontal e vertical: cada passo ortogonal custa 1 e cada diagonal custa 2, respeitando o valor de movimento da carta.
- Destacar todos os destinos alcançáveis por pelo menos um trajeto livre; terreno inválido, cartas e a célula ocupada pela feiticeira bloqueiam o trajeto e não podem ser destinos.
- Confirmar o destino com `Enter`, movendo a carta selecionada e gastando 1 energia apenas após uma confirmação válida.
- Permitir cancelar com `Esc` sem alterar a posição da carta nem gastar energia.

## Capabilities

### Novas capabilities

- `field-unit-movement`: alcance, bloqueio de trajeto, seleção de destinos, confirmação, cancelamento e custo de energia ao mover cartas com movimento no campo.

### Capabilities modificadas

Nenhuma.

## Impacto

- Generalização do estado de posicionamento existente e integração dos comandos de movimento em `src/estados_interface.py` e `src/interface.py`.
- Cálculo de alcance e células destacadas no mapa, considerando terreno, ocupação e o caminho entre origem e destino.
- Atualização de `grid_cartas` ao mover a entidade sem criar cópias da carta.
- Testes de interface para alcance Manhattan, bloqueios, seleção de destino, cancelamento e cobrança de energia.
