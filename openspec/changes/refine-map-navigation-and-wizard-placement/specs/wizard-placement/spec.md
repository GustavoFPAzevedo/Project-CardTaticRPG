# Spec Delta

## Purpose

Define a região do campo onde a feiticeira pode ser posicionada no início de uma partida e onde a seleção começa.

## ADDED Requirements

### Requirement: Restringir o posicionamento inicial à zona central inferior
O sistema SHALL aceitar a posição inicial da feiticeira somente nas quatro linhas inferiores e nas dez colunas centrais do campo 30×30, desde que a célula seja de campo e esteja desocupada.

#### Scenario: Confirmar uma célula dentro da zona válida
- **GIVEN** o posicionamento inicial está ativo e uma célula livre de campo nas linhas 27–30 e colunas 11–20 está selecionada
- **WHEN** o jogador pressiona `Enter`
- **THEN** a feiticeira é registrada nessa célula e a partida prossegue

#### Scenario: Recusar células fora da zona válida
- **GIVEN** o posicionamento inicial está ativo
- **WHEN** o jogador tenta selecionar ou confirmar uma célula fora das linhas 27–30 ou colunas 11–20
- **THEN** a célula não é aceita e o posicionamento inicial continua ativo

#### Scenario: Recusar terreno inválido ou célula ocupada na zona
- **GIVEN** uma célula dentro da zona central inferior contém terreno inválido ou está ocupada
- **WHEN** o jogador tenta confirmar essa célula
- **THEN** a feiticeira não é posicionada e a fase inicial continua ativa

### Requirement: Iniciar seleção no primeiro ponto da zona
O sistema SHALL iniciar a seleção na primeira célula válida da zona de posicionamento, percorrendo linhas de cima para baixo e colunas da esquerda para a direita.

#### Scenario: Nova partida com campo livre
- **GIVEN** uma nova partida começa com o campo livre
- **WHEN** o posicionamento inicial é exibido
- **THEN** a seleção começa na primeira célula da zona: linha 27, coluna 11 na numeração exibida
