# Spec Delta

## Purpose

Define a recarga compartilhada dos contadores de energia quando cada lado inicia seu turno.

## ADDED Requirements

### Requirement: Recarregar energia ao iniciar turno
O sistema SHALL adicionar 5 energias ao contador do lado que inicia o turno.

#### Scenario: Jogador inicia novo turno
- **WHEN** uma fase de batalha do oponente termina e o próximo turno do jogador começa
- **THEN** o contador de energia do jogador aumenta em 5 sem ultrapassar 10

#### Scenario: Oponente inicia turno
- **WHEN** a fase de batalha do jogador termina e o turno do oponente começa
- **THEN** o contador de energia do oponente aumenta em 5 sem ultrapassar 10

### Requirement: Respeitar limite máximo de energia
O sistema SHALL limitar a energia atual de ambos os lados a 10.

#### Scenario: Energia abaixo do máximo
- **WHEN** o lado iniciando turno possui 3 energias
- **THEN** sua energia passa para 8

#### Scenario: Energia próxima do máximo
- **WHEN** o lado iniciando turno possui 7 energias
- **THEN** sua energia passa para 10 e não ultrapassa o limite

#### Scenario: Energia já no máximo
- **WHEN** o lado iniciando turno possui 10 energias
- **THEN** sua energia permanece em 10
