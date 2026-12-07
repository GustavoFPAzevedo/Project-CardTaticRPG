# Spec Delta

## Purpose

Esta capacidade permite ao jogador ajustar o volume geral dos efeitos sonoros durante a sessão, mantendo um único nível de volume em todos os menus e na partida.

## ADDED Requirements

### Requirement: Audio settings provide five global volume levels
As configurações SHALL oferecer um controle de volume geral com exatamente cinco níveis: 100%, 75%, 50%, 25% e 0%. Ao iniciar uma nova execução do jogo, o nível SHALL ser 100%.

#### Scenario: Configurações começam no nível padrão
- **WHEN** o jogador abre as configurações pela primeira vez em uma execução
- **THEN** o controle exibe 100% como nível atual e oferece também 75%, 50%, 25% e 0%

### Requirement: Volume changes apply to all sound effects immediately
O nível selecionado SHALL ser aplicado imediatamente e uniformemente a todos os efeitos sonoros do jogo, considerando 100% como o volume original de cada efeito e 0% como mudo.

#### Scenario: Jogador ajusta o volume
- **WHEN** o jogador altera o nível do controle para 75%, 50%, 25% ou 0%
- **THEN** todos os efeitos sonoros passam imediatamente a usar o nível escolhido, e em 0% nenhum efeito é audível

### Requirement: Volume remains consistent throughout the current session
O nível escolhido SHALL permanecer ativo ao alternar entre menu inicial, configurações, menu pop-up e partida, sem ser persistido entre execuções do jogo.

#### Scenario: Jogador retorna a uma tela após ajustar o volume
- **WHEN** o jogador ajusta o volume e navega para outra tela na mesma execução
- **THEN** o controle continua exibindo o nível escolhido

#### Scenario: Jogador inicia outra execução
- **WHEN** o jogo é fechado e iniciado novamente
- **THEN** o volume geral volta a 100%
