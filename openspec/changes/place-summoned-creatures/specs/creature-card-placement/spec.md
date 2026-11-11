# Spec Delta

## Purpose

Define como o jogador posiciona uma carta de invocação no campo, incluindo seleção, alcance, cancelamento e indicação visual das células válidas nas fases de posicionamento.

## ADDED Requirements

### Requirement: Início do posicionamento de invocação
O sistema SHALL iniciar o posicionamento quando o jogador confirmar uma carta de invocação selecionada na mão.

#### Scenario: Selecionar uma carta para posicionar
- **WHEN** o jogador pressiona `Enter` com uma carta de invocação da própria mão selecionada durante a partida
- **THEN** o sistema entra na fase de posicionamento dessa carta, que permanece na mão até uma colocação válida

### Requirement: Alcance e validade da posição da invocação
O sistema SHALL permitir escolher apenas células livres e válidas do mapa nos oito espaços ao redor da feiticeira, excluindo a célula ocupada por ela.

#### Scenario: Célula válida ao redor da feiticeira
- **WHEN** a célula escolhida está a até uma linha e uma coluna de distância da feiticeira, sem estar na mesma posição
- **THEN** a célula pode ser confirmada se estiver dentro dos limites do mapa, for terreno livre e não estiver ocupada por outra carta

#### Scenario: Célula fora do alcance ou indisponível
- **WHEN** a célula escolhida está fora dos oito espaços ao redor, coincide com a feiticeira, está fora do mapa, não é terreno livre ou já está ocupada
- **THEN** a célula não pode ser confirmada e a carta permanece na mão

### Requirement: Confirmação da colocação
O sistema SHALL colocar a carta confirmada em uma célula válida e remover a carta da mão do jogador.

#### Scenario: Colocar uma invocação
- **WHEN** o jogador pressiona `Enter` com uma célula válida selecionada
- **THEN** a carta deixa a mão, ocupa a célula e é desenhada no campo com nome, HP, ataque, defesa e movimento

### Requirement: Cancelamento do posicionamento
O sistema SHALL permitir cancelar a fase de posicionamento de uma invocação sem consumir a carta.

#### Scenario: Cancelar com Escape
- **WHEN** o jogador pressiona `Esc` durante o posicionamento de uma invocação
- **THEN** o sistema retorna à partida sem ocupar uma célula e mantém a carta na mão

### Requirement: Destaque de células válidas
O sistema SHALL distinguir visualmente todas as células válidas da fase de posicionamento atual em relação à cor usual do terreno.

#### Scenario: Posicionamento inicial da feiticeira
- **WHEN** o jogador está na fase de posicionamento inicial da feiticeira
- **THEN** as células válidas dessa fase, nas duas últimas linhas e sem ocupação ou terreno inválido, são destacadas

#### Scenario: Posicionamento de uma invocação
- **WHEN** o jogador está na fase de posicionamento de uma invocação
- **THEN** são destacadas apenas as células válidas dentro do alcance da feiticeira, excluindo sua célula e as células ocupadas ou de terreno inválido
