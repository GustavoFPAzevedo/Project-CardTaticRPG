# Proposal

## Why

As cartas de invocação já podem ser compradas e exibidas na mão, mas ainda não podem ser colocadas no campo. Uma fase própria de posicionamento permite invocar uma carta perto da feiticeira e deixa claras as células legais durante cada tipo de posicionamento.

## What Changes

- Ao pressionar `Enter` com uma carta de invocação da mão selecionada, iniciar a fase de posicionamento daquela carta.
- Permitir posicionar a invocação em uma das oito células ao redor da feiticeira (deslocamentos de linha e coluna entre -1 e +1, incluindo diagonais, mas excluindo a célula ocupada pela feiticeira), desde que esteja dentro do mapa, seja terreno livre e não esteja ocupada por outra carta.
- Usar `W`, `A`, `S` e `D` para navegar pelas células válidas e `Enter` para confirmar a colocação. A carta permanece na mão até a confirmação válida; ao confirmar, é removida da mão, ocupa a célula e mostra no campo seu nome, HP, ataque, defesa e movimento.
- Permitir cancelar a fase da invocação com `Esc`, retornando ao jogo sem remover a carta da mão.
- Destacar visualmente todas as células válidas, com uma cor diferente do terreno usual, durante qualquer fase de posicionamento: posicionamento inicial da feiticeira e posicionamento de invocação.
- Manter fora do escopo movimentar cartas já colocadas e implementar ações do oponente.

## Capabilities

### New Capabilities

- `creature-card-placement`: iniciar, confirmar ou cancelar o posicionamento de uma carta de invocação; validar e destacar suas células elegíveis; representar a carta colocada no campo.

### Modified Capabilities

Nenhuma.

## Impact

- `src/estados_interface.py` e `src/interface.py`: adicionar o estado de posicionamento de invocação, navegação, confirmação, cancelamento e transição de volta à partida.
- `src/elementos_interface.py`: manter a ocupação do campo consistente com as cartas posicionadas.
- `src/componentes_interface.py`: destacar células válidas nas fases de posicionamento e desenhar a invocação e seus atributos no campo.
- `tests/test_interface.py`: cobrir limites do alcance, células inválidas, destaque, confirmação, remoção da mão e cancelamento.
- `README.md`: documentar os controles para posicionar e cancelar a colocação de invocações.
