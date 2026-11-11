# Spec Delta

## Purpose

Define como as cartas de uma mão são redistribuídas visualmente quando sua quantidade muda por uma remoção, mantendo a disposição coerente com as cartas que permanecem.

## ADDED Requirements

### Requirement: Recalcular a disposição após remover uma carta
O sistema SHALL recalcular a posição e o espaçamento das cartas restantes na mão afetada após qualquer remoção, usando a quantidade atual e preservando a ordem. A remoção não SHALL comprar cartas para repor a mão.

#### Scenario: Remoção de uma carta da mão do jogador
- **WHEN** uma carta é removida da mão do jogador
- **THEN** as cartas restantes são reposicionadas e espaçadas de acordo com a quantidade atual da mão

#### Scenario: Remoção de uma carta da mão do oponente
- **WHEN** uma carta é removida da mão do oponente
- **THEN** as cartas restantes dessa mão são reposicionadas de acordo com sua quantidade atual

#### Scenario: Remoção da última carta
- **WHEN** a última carta é removida de uma mão
- **THEN** a mão fica vazia e nenhuma carta removida continua sendo apresentada como parte dela
