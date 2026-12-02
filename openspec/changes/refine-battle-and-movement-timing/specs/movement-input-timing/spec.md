# Spec Delta

## Purpose

Define a cadência das mudanças de posição do seletor e a repetição acelerada de teclas de movimento mantidas pressionadas.

## ADDED Requirements

### Requirement: Aplicar intervalo entre movimentos do seletor
O sistema SHALL aguardar 12 frames após cada mudança bem-sucedida de posição antes de aceitar outro movimento, exceto quando o modo rápido estiver ativo; entradas durante o intervalo são ignoradas, não enfileiradas.

#### Scenario: Primeiro movimento sem intervalo pendente
- **GIVEN** nenhuma mudança de posição ocorreu nos últimos 12 frames
- **WHEN** o jogador pressiona uma tecla de movimento que leva o seletor a uma nova posição
- **THEN** o movimento é processado imediatamente e inicia o intervalo de 12 frames

#### Scenario: Nova entrada durante o intervalo normal
- **GIVEN** o seletor mudou de posição há menos de 12 frames e o modo rápido não está ativo
- **WHEN** o jogador envia outra entrada de movimento, mesmo após soltar a tecla anterior
- **THEN** a entrada é ignorada e nenhum movimento fica pendente para execução posterior

#### Scenario: Movimento após o intervalo
- **GIVEN** pelo menos 12 frames passaram desde a última mudança de posição
- **WHEN** o jogador envia uma entrada de movimento válida
- **THEN** o seletor muda de posição imediatamente

### Requirement: Acelerar movimento após pressão contínua
O sistema SHALL repetir o movimento a cada 7 frames após uma tecla de movimento permanecer pressionada por 60 frames consecutivos sem outra entrada de teclado.

#### Scenario: Ativar repetição rápida
- **GIVEN** uma tecla de movimento permanece pressionada por 60 frames sem outra entrada de teclado
- **WHEN** o período de pressão contínua termina
- **THEN** as repetições seguintes usam a cadência atual de 7 frames até a tecla ser solta ou outra entrada ocorrer

#### Scenario: Reiniciar contagem por outra entrada
- **GIVEN** uma ou mais teclas de movimento permanecem pressionadas
- **WHEN** outra entrada de teclado ocorre
- **THEN** o modo rápido é interrompido e as teclas ainda pressionadas só o reativam após mais 60 frames sem outra entrada

#### Scenario: Parar repetição ao soltar tecla
- **GIVEN** uma tecla de movimento está sendo repetida
- **WHEN** o jogador solta essa tecla
- **THEN** essa tecla não produz mais movimentos até ser pressionada novamente
