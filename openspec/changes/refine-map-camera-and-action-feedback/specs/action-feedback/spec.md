# Spec Delta

## Purpose

Define como navegação e ações válidas do jogador e do oponente produzem feedback sonoro sem confundir controles de turno com ações de jogo.

## ADDED Requirements

### Requirement: Sinalizar movimento do seletor na HUD
O sistema SHALL reproduzir o som de movimento uma vez após cada mudança bem-sucedida do seletor no mapa ou entre elementos navegáveis da HUD.

#### Scenario: Navegar entre elementos da HUD
- **GIVEN** a HUD está em foco e a navegação move o seletor para outro elemento
- **WHEN** a nova seleção é aplicada
- **THEN** o som de movimento é reproduzido uma vez

#### Scenario: Movimento do seletor sem destino
- **GIVEN** uma entrada de movimento não encontra outro elemento navegável
- **WHEN** a seleção permanece inalterada
- **THEN** nenhum som de movimento é reproduzido

### Requirement: Associar seleção a ações explícitas
O sistema SHALL reproduzir o som de seleção uma vez no início de cada ação válida confirmada pelo jogador ou pelo oponente, sem inferir ações a partir de mudanças genéricas de estado.

#### Scenario: Ação válida do jogador
- **GIVEN** o jogador confirma uma ação válida
- **WHEN** a ação começa a ser executada
- **THEN** o som de seleção é reproduzido uma vez

#### Scenario: Ação confirmada do oponente
- **GIVEN** o oponente inicia uma compra, invocação ou avanço válido
- **WHEN** a ação começa a ser executada
- **THEN** o som de seleção é reproduzido uma vez, além do som de movimento por célula nos avanços

#### Scenario: Declaração ou transição da fase de batalha
- **GIVEN** o jogador inicia uma batalha ou o jogo avança entre fases de batalha
- **WHEN** a declaração ou transição ocorre
- **THEN** nenhum som de seleção ou movimento é reproduzido por esses eventos

### Requirement: Preservar o som de cada ataque
O sistema SHALL reproduzir o som de ataque uma vez quando cada ataque ou contra-ataque válido começa a aplicar dano.

#### Scenario: Ataque ou contra-ataque começa
- **GIVEN** um combatente tem um ataque válido preparado
- **WHEN** o ataque começa a aplicar dano
- **THEN** o som de ataque é reproduzido uma vez, sem sons de seleção ou movimento causados por transições da batalha
