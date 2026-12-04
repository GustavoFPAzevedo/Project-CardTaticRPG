# Spec Delta

## Purpose

Coordena a cadência das entradas e das ações automáticas da partida em um único fluxo temporal, preservando a sequência atual e permitindo sincronizar feedback com as ações.

## ADDED Requirements

### Requirement: Centralizar os intervalos entre ações
O sistema SHALL controlar os intervalos que regulam repetição de movimento, ações do oponente e fases de batalha por um scheduler central, mantendo a cadência atual a 60 FPS.

#### Scenario: Repetir movimento do seletor
- **GIVEN** o jogador move o seletor ou mantém uma tecla de movimento pressionada
- **WHEN** os intervalos de entrada são processados
- **THEN** o movimento normal usa 12 frames, a repetição rápida começa após 60 frames sem outra entrada e repete a cada 7 frames

#### Scenario: Processar ações do oponente
- **GIVEN** o oponente tem uma ação automatizada a executar
- **WHEN** a ação é preparada e executada
- **THEN** o intervalo de preparação e o intervalo de observação continuam cada um com 60 frames

#### Scenario: Processar fases de batalha
- **GIVEN** uma batalha está em andamento
- **WHEN** o ataque, a observação ou o contra-ataque aguardam sua transição
- **THEN** os intervalos atuais de 60 frames são preservados e o contra-ataque aguarda 30 frames

### Requirement: Executar cada transição agendada uma única vez
O sistema SHALL executar cada ação ou transição agendada uma única vez quando seu intervalo terminar, sem bloquear o processamento normal da partida enquanto aguarda.

#### Scenario: Intervalo de ação termina
- **GIVEN** uma ação aguarda o término de seu intervalo
- **WHEN** o scheduler alcança o frame previsto
- **THEN** a ação pendente é executada uma vez e a partida continua processando entradas e desenho normalmente

#### Scenario: Intervalo ainda não terminou
- **GIVEN** uma ação está agendada e seu intervalo ainda não terminou
- **WHEN** a partida processa outro frame
- **THEN** a ação não é executada antecipadamente nem repetida
