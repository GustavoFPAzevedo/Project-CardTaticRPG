# Spec Delta

## Purpose

Define os controles visíveis e o estado de seleção necessários para alternar explicitamente entre o turno do jogador e o turno do oponente.

## ADDED Requirements

### Requirement: Disponibilizar fim de turno ao lado da mão
O sistema SHALL mostrar uma opção de fim de turno à direita da mão do jogador durante o turno do jogador.

#### Scenario: Selecionar fim de turno
- **WHEN** o jogador navega até a opção à direita da mão e confirma
- **THEN** o turno do jogador termina e inicia o turno do oponente

#### Scenario: Bloquear fim de turno fora do turno do jogador
- **WHEN** o turno do oponente está ativo
- **THEN** a opção de fim de turno não pode ser confirmada nem selecionada

### Requirement: Exibir contador global de turnos
O sistema SHALL exibir um contador no topo central da tela e incrementar uma unidade a cada troca de turno.

#### Scenario: Contador inicial
- **WHEN** o posicionamento inicial da feiticeira confirma a partida
- **THEN** o contador inicia em `1` e representa o turno atual do jogador

#### Scenario: Avançar para o turno do oponente
- **WHEN** o jogador confirma o fim do turno
- **THEN** o contador aumenta em uma unidade e representa o turno atual do oponente

#### Scenario: Avançar para o próximo turno do jogador
- **WHEN** o turno do oponente termina
- **THEN** o contador aumenta em uma unidade e representa o próximo turno do jogador

### Requirement: Manter o contador sempre visível
O sistema SHALL manter o contador de turnos visível independentemente da visibilidade dos painéis da mão e do baralho.

#### Scenario: Alternar a UI durante a partida
- **WHEN** o jogador alterna os painéis da UI com `Tab`
- **THEN** o contador permanece visível no topo central

### Requirement: Restringir a seleção ao turno ativo
O sistema SHALL tornar os elementos do turno do oponente não selecionáveis pelo jogador e permitir apenas a seleção definida pelo script durante o turno do oponente.

#### Scenario: Retomar o turno do jogador
- **WHEN** o turno do oponente termina
- **THEN** a seleção retorna a um elemento válido da UI ou do mapa e a navegação normal do jogador é retomada
