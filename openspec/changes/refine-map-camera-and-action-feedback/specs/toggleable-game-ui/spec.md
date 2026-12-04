# Spec Delta

## Purpose

Define o retorno do foco à HUD quando ações de posicionamento do jogador terminam.

## ADDED Requirements

### Requirement: Retornar à HUD após posicionamentos do jogador
O sistema SHALL deixar a HUD visível e focada após o posicionamento inicial da feiticeira e após a confirmação de uma invocação do jogador.

#### Scenario: Concluir o posicionamento da feiticeira
- **GIVEN** o jogador confirma uma posição inicial válida
- **WHEN** a partida entra no turno principal
- **THEN** a HUD fica visível e focada, com a primeira carta da mão selecionada ou, se a mão estiver vazia, o baralho

#### Scenario: Concluir uma invocação
- **GIVEN** o jogador confirma uma célula válida para uma invocação
- **WHEN** a carta é colocada no campo
- **THEN** a HUD fica visível e focada, mantendo a carta previamente selecionada se ainda disponível ou selecionando a primeira carta restante, e o baralho se a mão estiver vazia
