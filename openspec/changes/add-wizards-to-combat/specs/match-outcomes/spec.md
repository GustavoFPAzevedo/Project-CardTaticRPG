# Spec Delta

## Purpose

Define como a eliminação de um feiticeiro determina o resultado da partida e como o jogo apresenta e mantém esse resultado terminal.

## ADDED Requirements

### Requirement: Definir o resultado pela eliminação de um feiticeiro
O sistema SHALL encerrar a partida em derrota quando o feiticeiro do jogador for eliminado e em vitória quando o feiticeiro do oponente for eliminado.

#### Scenario: Feiticeira do jogador é eliminada
- **GIVEN** a feiticeira do jogador chega a 0 HP e deixa o campo
- **WHEN** sua eliminação é processada
- **THEN** o estado da partida passa para derrota

#### Scenario: Feiticeiro do oponente é eliminado
- **GIVEN** o feiticeiro do oponente chega a 0 HP e deixa o campo
- **WHEN** sua eliminação é processada
- **THEN** o estado da partida passa para vitória

### Requirement: Apresentar e preservar um resultado terminal
O sistema SHALL exibir o resultado da partida e impedir ações de jogo, batalhas e avanços de turno após entrar em vitória ou derrota.

#### Scenario: Partida termina em vitória
- **WHEN** a partida entra no estado de vitória
- **THEN** a interface exibe “Vitória” e entradas de jogo ou avanço de frames não alteram a partida

#### Scenario: Partida termina em derrota
- **WHEN** a partida entra no estado de derrota
- **THEN** a interface exibe “Derrota” e entradas de jogo ou avanço de frames não alteram a partida
