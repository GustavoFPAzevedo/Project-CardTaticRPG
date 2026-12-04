# Spec Delta

## Purpose

Define as dimensões menores do campo e o controle de zoom disponível durante o turno principal do jogador.

## ADDED Requirements

### Requirement: Usar um campo de 20 por 20 células
O sistema SHALL manter um campo lógico com exatamente 20 linhas e 20 colunas, preservando células quadradas e uniformes após redimensionamento da janela.

#### Scenario: Iniciar uma partida
- **WHEN** o mapa é criado
- **THEN** ele contém 400 células organizadas em 20 linhas e 20 colunas

#### Scenario: Redimensionar a janela
- **GIVEN** a janela é redimensionada
- **WHEN** as células são redesenhadas
- **THEN** cada célula permanece quadrada e mantém o mesmo tamanho das demais

### Requirement: Ajustar o zoom durante o turno principal do jogador
O sistema SHALL oferecer três níveis de tamanho de célula, selecionados pelas teclas `1`, `2` e `3` durante o estado principal do turno do jogador.

#### Scenario: Selecionar os três níveis de zoom
- **GIVEN** o turno principal do jogador está ativo
- **WHEN** o jogador pressiona `1`, `2` ou `3`
- **THEN** o tamanho do lado da célula passa, respectivamente, a 100%, 150% ou 200% do tamanho-base atual

#### Scenario: Manter o zoom selecionado ao redimensionar a janela
- **GIVEN** o jogador selecionou um nível de zoom
- **WHEN** a janela muda de tamanho
- **THEN** o nível permanece selecionado e as células continuam quadradas e uniformes

### Requirement: Restringir o controle de zoom ao turno principal
O sistema SHALL ignorar as teclas de zoom fora do estado principal do turno do jogador.

#### Scenario: Pressionar teclas de zoom em outra fase
- **GIVEN** a partida está no posicionamento inicial, posicionamento de invocação, turno do oponente ou fase de batalha
- **WHEN** o jogador pressiona `1`, `2` ou `3`
- **THEN** o tamanho do mapa e o nível de zoom não mudam
