# Spec Delta

## Purpose

Define a repetição das teclas de navegação e a margem usada pela câmera para acompanhar o seletor no campo maior que o viewport.

## ADDED Requirements

### Requirement: Repetir movimento enquanto WASD estiver pressionado
O sistema SHALL processar um movimento imediatamente ao pressionar `W`, `A`, `S` ou `D` e repetir o movimento a cada 7 frames enquanto a tecla continuar pressionada, em qualquer área de navegação ativa.

#### Scenario: Movimento inicial imediato
- **GIVEN** uma área de navegação está em foco
- **WHEN** o jogador pressiona uma tecla `W`, `A`, `S` ou `D`
- **THEN** um movimento é processado imediatamente pela área em foco

#### Scenario: Repetição durante a pressão contínua
- **GIVEN** uma tecla de movimento permanece pressionada após o movimento inicial
- **WHEN** 7 frames de jogo passam desde o movimento anterior
- **THEN** o sistema processa um novo movimento pela área de navegação em foco

#### Scenario: Interromper repetição ao soltar a tecla
- **GIVEN** uma tecla de movimento foi mantida pressionada
- **WHEN** o jogador solta essa tecla
- **THEN** o sistema não processa movimentos repetidos dessa tecla nos frames seguintes

### Requirement: Manter margem de três células para o seletor
O sistema SHALL iniciar a rolagem da câmera quando a célula selecionada estiver a três células ou menos da borda visível do viewport, preservando a visibilidade do seletor e os limites lógicos do mapa.

#### Scenario: Seletor entra na margem do viewport
- **GIVEN** o seletor está no mapa e se aproxima a três células de uma borda visível
- **WHEN** a navegação move o seletor para dentro dessa margem
- **THEN** a câmera rola somente o necessário para manter a margem de três células sempre que os limites do mapa e o tamanho do viewport permitirem

#### Scenario: Margem limitada pela borda do mapa
- **GIVEN** o seletor está próximo a uma borda lógica do campo
- **WHEN** a margem de três células não pode ser mantida sem ultrapassar o mapa
- **THEN** a câmera permanece dentro dos limites do campo e mantém a célula selecionada visível

#### Scenario: Viewport menor que a margem solicitada
- **GIVEN** o viewport não comporta três células de margem em cada lado
- **WHEN** a câmera acompanha a seleção
- **THEN** a câmera mantém a célula visível e usa o deslocamento máximo permitido pelo viewport e pelo mapa
