# Spec Delta

## Purpose

Define como eventos de foco dos atores e das ações mantêm no viewport a região relevante do campo, independentemente da seleção da HUD.

## ADDED Requirements

### Requirement: Centralizar o campo na região da ação
O sistema SHALL encaminhar solicitações de foco de seleções e ações do campo por um observador central, para que o desenho centralize a região ativa antes de apresentá-la.

#### Scenario: Selecionar uma célula do mapa
- **GIVEN** a seleção do jogador muda para uma célula do campo
- **WHEN** o mapa é desenhado novamente
- **THEN** a câmera acompanha a região selecionada sem alterar o foco independente da HUD

#### Scenario: Ação de uma unidade do jogador ou do oponente
- **GIVEN** uma unidade do campo está prestes a invocar, avançar ou se mover
- **WHEN** a ação começa
- **THEN** a câmera centraliza a região da unidade antes de apresentá-la

### Requirement: Focar o atacante durante combates
O sistema SHALL centralizar a câmera na região do atacante antes de cada ataque inicial ou contra-ataque.

#### Scenario: Iniciar um ataque
- **GIVEN** uma batalha tem um atacante válido
- **WHEN** o ataque começa
- **THEN** a câmera centraliza a região do atacante antes de aplicar o dano

#### Scenario: Iniciar um contra-ataque
- **GIVEN** o alvo sobreviveu e vai contra-atacar
- **WHEN** o contra-ataque começa
- **THEN** a câmera centraliza a região do novo atacante antes de aplicar o dano

### Requirement: Centralizar ações junto às bordas do mapa
O sistema SHALL permitir que a câmera centralize uma região de borda exibindo espaço vazio fora do grid, sem ampliar os limites lógicos do campo.

#### Scenario: Focar uma região na borda
- **GIVEN** a ação ocorre junto a uma borda do mapa
- **WHEN** a câmera centraliza essa região
- **THEN** o viewport mostra áreas vazias além da borda e mantém as 20×20 células lógicas inalteradas

### Requirement: Focar a feiticeira do jogador após a preparação inicial
O sistema SHALL manter a câmera centralizada na posição da feiticeira do jogador quando a HUD recebe o foco após a colocação dos feiticeiros.

#### Scenario: Concluir o posicionamento inicial
- **GIVEN** ambos os feiticeiros foram colocados e a HUD está focada
- **WHEN** o mapa é desenhado
- **THEN** a câmera mostra a região da feiticeira do jogador, sem seguir a posição inicial do oponente
