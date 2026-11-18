# Spec Delta

## Purpose

Define as dimensões do campo de batalha e como o mapa permanece navegável quando sua área lógica excede a janela, mantendo a célula selecionada visível.

## ADDED Requirements

### Requirement: Campo 30×30 com células quadradas
O sistema SHALL apresentar um campo com 30 linhas e 30 colunas, usando células quadradas de tamanho uniforme que correspondam a 110% da menor dimensão atual de célula na resolução de referência de 1366×768.

#### Scenario: Dimensão do campo e das células na resolução de referência
- **WHEN** o mapa é exibido em uma janela de 1366×768
- **THEN** o campo contém 30×30 células quadradas de aproximadamente 85×85 px

#### Scenario: Redimensionar a janela
- **WHEN** a janela é redimensionada
- **THEN** as células permanecem quadradas, uniformes e escaladas proporcionalmente à escala atual da interface

### Requirement: Manter o seletor visível pela rolagem do mapa
O sistema SHALL usar toda a janela como viewport do mapa e rolar a câmera quando o seletor se aproximar da borda visível, mantendo a célula selecionada dentro do viewport e limitando a câmera às bordas do campo.

#### Scenario: Navegar até a borda visível
- **GIVEN** a navegação por teclado move o seletor para fora da margem visível do viewport
- **WHEN** o seletor chega à borda visível
- **THEN** o mapa rola apenas o necessário para manter a célula selecionada visível

#### Scenario: Navegar até a borda lógica do campo
- **GIVEN** a câmera está junto a uma borda do campo
- **WHEN** o jogador tenta mover o seletor para fora das 30 linhas ou 30 colunas
- **THEN** o seletor e a câmera permanecem dentro dos limites do campo

#### Scenario: Mostrar a seleção inicial
- **GIVEN** uma partida começa com o seletor na célula inicial do posicionamento da feiticeira
- **WHEN** o mapa é exibido pela primeira vez
- **THEN** a câmera posiciona o viewport de modo que essa célula fique visível
