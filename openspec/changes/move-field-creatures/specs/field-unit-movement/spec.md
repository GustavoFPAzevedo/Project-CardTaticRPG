# Spec Delta

## Purpose

Define como cartas com movimento são selecionadas, deslocadas e confirmadas no campo, respeitando o alcance, obstáculos, energia disponível e cancelamento pelo jogador.

## ADDED Requirements

### Requirement: Iniciar o movimento de uma carta do campo
O sistema SHALL iniciar a escolha de destino quando o jogador confirmar uma carta em campo com movimento maior que zero e energia suficiente, reutilizando a fase de posicionamento existente sem criar um novo estado.

#### Scenario: Selecionar uma carta móvel
- **WHEN** o jogador pressiona `Enter` com uma carta móvel selecionada no campo e pelo menos 1 energia disponível
- **THEN** o sistema inicia a escolha de destino, mantém a carta na origem e não consome energia

#### Scenario: Energia insuficiente ou movimento zero
- **WHEN** o jogador tenta iniciar o movimento sem energia ou com uma carta cujo movimento é zero
- **THEN** a fase de movimento não é iniciada e nenhuma energia é consumida

### Requirement: Calcular destinos alcançáveis e destacar células válidas
O sistema SHALL calcular destinos em terreno livre e desocupado cuja distância de movimento seja no máximo o atributo da carta, custando 1 por passo ortogonal e 2 por diagonal, e SHALL destacar esses destinos no mapa. A célula da feiticeira também SHALL bloquear o trajeto e não poderá ser destino.

#### Scenario: Alcance ortogonal e diagonal
- **WHEN** uma carta com 2 de movimento avalia destinos no campo
- **THEN** destinos a até 2 passos ortogonais ou a 1 passo diagonal podem ser válidos, e destinos que exijam mais movimento não são destacados

#### Scenario: Terreno ou carta bloqueia um trajeto
- **WHEN** todo trajeto possível até um destino atravessa terreno que não é livre ou uma célula ocupada por carta
- **THEN** esse destino não é válido nem destacado

#### Scenario: Célula da feiticeira
- **WHEN** um trajeto passa pela célula ocupada pela feiticeira ou ela é avaliada como destino
- **THEN** o trajeto é bloqueado e a célula não é destacada

#### Scenario: Diagonal junto a obstáculos
- **WHEN** o trajeto considerado contém um passo diagonal cujo destino está livre
- **THEN** o passo diagonal é permitido se ao menos um dos dois vizinhos ortogonais que formam o canto estiver livre, e é bloqueado se ambos estiverem bloqueados

### Requirement: Confirmar movimento e cobrar energia
O sistema SHALL mover a mesma carta para um destino válido e consumir exatamente 1 energia somente após a confirmação válida do jogador.

#### Scenario: Confirmar um destino válido
- **WHEN** o jogador pressiona `Enter` sobre um destino válido durante a escolha de movimento
- **THEN** a carta deixa sua célula de origem, ocupa o destino e o jogador perde 1 energia

#### Scenario: Confirmar destino inválido
- **WHEN** o jogador pressiona `Enter` sobre uma célula inválida ou não alcançável
- **THEN** a carta permanece na origem, o jogador não perde energia e a escolha de destino continua ativa

### Requirement: Cancelar escolha de destino
O sistema SHALL permitir cancelar a escolha de destino sem mover a carta ou consumir energia.

#### Scenario: Cancelar com Escape
- **WHEN** o jogador pressiona `Esc` durante a escolha de destino
- **THEN** o sistema retorna à fase principal, mantém a carta na origem e preserva a energia disponível
