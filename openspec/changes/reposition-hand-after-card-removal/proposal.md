# Proposta

## Por quê

Quando uma carta sai de uma mão, as cartas restantes podem manter as posições anteriores e deixar lacunas ou espaçamento incompatível com a quantidade atual. Recalcular a disposição após cada remoção mantém a mão visualmente organizada sem alterar a quantidade de cartas.

## O que muda

- Recalcular a posição e o espaçamento das cartas restantes na mão afetada sempre que uma carta for removida, independentemente do motivo.
- Usar a quantidade atual de cartas e os limites da mão para distribuir as cartas restantes.
- Preservar a ordem e a quantidade das cartas; não comprar cartas para repor uma remoção.

## Capabilities

### Novas capabilities

- `hand-card-layout`: disposição automática das cartas restantes de uma mão de acordo com sua quantidade atual.

### Capabilities modificadas

Nenhuma.

## Impacto

- Atualização do fluxo de remoção e dos métodos de disposição das mãos em `src/interface.py`.
- Testes de interface para remoção e redistribuição das cartas restantes.
