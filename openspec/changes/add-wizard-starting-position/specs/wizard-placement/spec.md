# Spec Delta

## Purpose

Define o posicionamento inicial obrigatório da feiticeira e a transição para a partida, garantindo que a escolha seja feita dentro do mapa antes de qualquer ação normal do jogo.

## ADDED Requirements

### Requirement: Posicionamento inicial precede as ações da partida
O sistema MUST iniciar em uma fase de posicionamento e bloquear ações normais da partida até que uma posição inicial válida seja confirmada.

#### Scenario: A partida começa aguardando posicionamento
- **WHEN** uma nova partida é iniciada
- **THEN** o sistema permite somente navegar pelo mapa e confirmar uma posição

#### Scenario: Ações normais são bloqueadas durante o posicionamento
- **GIVEN** a posição inicial ainda não foi confirmada
- **WHEN** o jogador pressiona uma tecla associada a outra ação da partida
- **THEN** essa ação não é executada e a fase de posicionamento continua ativa

### Requirement: Navegação de posicionamento permanece em células válidas
Durante o posicionamento, o sistema MUST permitir mover a seleção com `W`, `A`, `S` e `D` somente para células de campo válidas, livres, dentro dos limites do mapa e localizadas em uma das duas últimas linhas.

#### Scenario: Navegar para uma célula adjacente válida
- **GIVEN** o posicionamento está ativo e uma célula válida está selecionada
- **WHEN** o jogador pressiona `W`, `A`, `S` ou `D` em direção a outra célula válida adjacente
- **THEN** a seleção passa para essa célula

#### Scenario: Movimento tentado para uma das três linhas superiores
- **GIVEN** o posicionamento está ativo e a célula selecionada está na linha superior da área válida
- **WHEN** o jogador pressiona `W` em direção a uma das três linhas superiores do mapa
- **THEN** a seleção permanece na célula atual

#### Scenario: Movimento tentado para fora do mapa
- **GIVEN** o posicionamento está ativo e a célula selecionada está na borda do mapa
- **WHEN** o jogador pressiona `W`, `A`, `S` ou `D` em direção a uma posição fora do mapa
- **THEN** a seleção permanece na célula atual

### Requirement: Confirmar a posição inicial inicia a partida
O sistema MUST aceitar `Enter` somente quando uma célula válida estiver selecionada, registrar essa célula como posição inicial da feiticeira e então liberar as ações normais da partida.

#### Scenario: Confirmar uma célula válida
- **GIVEN** o posicionamento está ativo e uma célula válida está selecionada
- **WHEN** o jogador pressiona `Enter`
- **THEN** a célula é registrada como posição inicial da feiticeira, ela fica visível nessa célula e as ações normais da partida são liberadas
