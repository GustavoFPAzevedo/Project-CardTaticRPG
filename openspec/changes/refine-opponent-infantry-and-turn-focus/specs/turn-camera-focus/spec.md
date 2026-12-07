# Spec Delta

## Purpose

Mantém a câmera orientada para o lado ativo ao iniciar cada turno, centralizando o feiticeiro correspondente sem depender da última região observada no turno anterior.

## ADDED Requirements

### Requirement: Centralizar a câmera no feiticeiro do dono do turno
No começo de cada turno, o sistema SHALL centralizar a câmera no feiticeiro pertencente ao dono do turno, usando o observador de foco da câmera.

#### Scenario: Primeiro turno do jogador
- **WHEN** o posicionamento inicial termina e começa o primeiro turno do jogador
- **THEN** a câmera centraliza na feiticeira do jogador

#### Scenario: Turno do oponente
- **WHEN** começa um turno do oponente
- **THEN** a câmera centraliza no feiticeiro do oponente

#### Scenario: Turno subsequente do jogador
- **WHEN** a fase de batalha do oponente termina e começa um novo turno do jogador
- **THEN** a câmera centraliza na feiticeira do jogador
