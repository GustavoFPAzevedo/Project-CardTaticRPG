# Spec Delta

## Purpose

Define as posições iniciais dos feiticeiros e a zona de posicionamento da feiticeira no campo reduzido.

## ADDED Requirements

### Requirement: Preservar a zona central inferior de posicionamento
O sistema SHALL permitir posicionar a feiticeira do jogador somente nas quatro linhas inferiores e nas dez colunas centrais do campo 20×20.

#### Scenario: Confirmar uma posição válida
- **GIVEN** uma célula livre de campo entre as linhas 17–20 e colunas 6–15 está selecionada
- **WHEN** o jogador confirma a posição
- **THEN** a feiticeira é colocada nessa célula

#### Scenario: Recusar uma posição fora da zona
- **GIVEN** uma célula fora das linhas 17–20 ou das colunas 6–15 está selecionada
- **WHEN** o jogador tenta confirmá-la
- **THEN** a posição é recusada e a etapa inicial continua ativa

#### Scenario: Começar na primeira célula da zona
- **WHEN** uma nova partida inicia o posicionamento da feiticeira
- **THEN** a seleção começa na primeira célula válida da zona, linha 17 e coluna 6

### Requirement: Posicionar o feiticeiro oponente no alto do campo
O sistema SHALL posicionar o feiticeiro oponente na linha 3, coluna 10 do campo 20×20.

#### Scenario: Colocar o feiticeiro oponente
- **WHEN** o jogador confirma a posição inicial da feiticeira
- **THEN** o feiticeiro oponente é colocado na linha 3, coluna 10, sem ocupar a zona inicial do jogador
