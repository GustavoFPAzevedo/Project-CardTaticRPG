# Spec Delta

## Purpose

Define como o seletor navega pelo mapa durante os modos de posicionamento, inclusive quando células bloqueadas interrompem o avanço direto na direção escolhida.

## ADDED Requirements

### Requirement: Navegar até a célula elegível mais próxima
Durante qualquer modo de posicionamento no mapa, o sistema SHALL mover o seletor na direção pressionada até a primeira célula elegível, ignorando células intermediárias que não atendam às regras do modo atual.

#### Scenario: Saltar uma célula bloqueada
- **GIVEN** o seletor está em uma célula e a célula adjacente na direção pressionada está bloqueada
- **WHEN** o jogador pressiona a tecla correspondente à direção
- **THEN** o seletor avança até a primeira célula elegível além do bloqueio nessa mesma linha ou coluna

#### Scenario: Saltar células bloqueadas consecutivas
- **GIVEN** há uma ou mais células bloqueadas consecutivas na direção pressionada, seguidas por uma célula elegível
- **WHEN** o jogador pressiona a tecla correspondente à direção
- **THEN** o seletor passa diretamente para a primeira célula elegível e não seleciona nenhuma célula bloqueada

#### Scenario: Nenhuma célula elegível adiante
- **GIVEN** não há célula elegível entre a posição atual e a borda do mapa na direção pressionada
- **WHEN** o jogador pressiona a tecla correspondente à direção
- **THEN** o seletor permanece na posição atual

### Requirement: Preservar a elegibilidade específica do modo
O sistema SHALL determinar a célula elegível usando as regras do modo de posicionamento ativo, sem tornar selecionáveis células fora do alcance ou inválidas.

#### Scenario: Navegação no posicionamento inicial
- **GIVEN** o posicionamento inicial da feiticeira está ativo e há células bloqueadas na direção pressionada
- **WHEN** o jogador pressiona uma tecla de direção
- **THEN** o seletor para na primeira célula livre de campo que esteja nas duas últimas linhas do mapa, ou permanece onde está se não houver uma

#### Scenario: Navegação no posicionamento de invocação
- **GIVEN** o posicionamento de uma invocação está ativo e há células bloqueadas na direção pressionada
- **WHEN** o jogador pressiona uma tecla de direção
- **THEN** o seletor para na primeira célula livre dentro dos oito espaços ao redor da feiticeira, excluindo a célula da feiticeira, ou permanece onde está se não houver uma

#### Scenario: Navegação no movimento de uma carta
- **GIVEN** a escolha de destino de uma carta em movimento está ativa e há células bloqueadas na direção pressionada
- **WHEN** o jogador pressiona uma tecla de direção
- **THEN** o seletor para na primeira célula que seja destino alcançável conforme o movimento da carta, ou permanece onde está se não houver uma
