# Spec Delta

## Purpose

Define como a câmera acompanha a navegação no mapa, mantendo a célula selecionada centralizada e o foco consistente durante mudanças de viewport.

## ADDED Requirements

### Requirement: Centralizar imediatamente a célula selecionada
O sistema SHALL centralizar a câmera na célula do mapa sempre que o seletor mudar de posição, sem interpolação ou atraso.

#### Scenario: Mover o seletor pelo mapa
- **GIVEN** o seletor está em uma célula do mapa
- **WHEN** uma entrada válida move o seletor para outra célula
- **THEN** a câmera centraliza imediatamente a nova célula selecionada

#### Scenario: Selecionar uma célula na borda
- **GIVEN** a célula selecionada está junto a uma borda do mapa
- **WHEN** a câmera centraliza essa célula
- **THEN** a célula fica centralizada e as áreas fora do grid aparecem vazias, sem criar células jogáveis adicionais

### Requirement: Preservar o foco atual em mudanças de viewport
O sistema SHALL manter a câmera ancorada na última célula focada quando o mapa for redimensionado ou seu zoom mudar.

#### Scenario: Alterar o zoom após mover o seletor
- **GIVEN** o seletor está centralizado em uma célula do mapa
- **WHEN** o nível de zoom muda
- **THEN** a câmera reaplica o foco à mesma célula selecionada

#### Scenario: Redimensionar a janela após focar uma ação
- **GIVEN** a câmera está focada na célula de uma ação do campo
- **WHEN** a janela é redimensionada
- **THEN** a câmera reaplica o foco à mesma célula, centralizando-a no viewport atualizado
