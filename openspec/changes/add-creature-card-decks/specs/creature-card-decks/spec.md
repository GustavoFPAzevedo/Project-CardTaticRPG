# Spec Delta

## Purpose

Define as cartas de criatura e o comportamento dos baralhos da batalha, incluindo compra reutilizável e distribuição das mãos após o posicionamento inicial.

## ADDED Requirements

### Requirement: Catálogo de criaturas
O sistema SHALL disponibilizar os doze perfis de criatura com nome, HP, ataque, defesa e movimento correspondentes aos valores abaixo.

#### Scenario: Perfis disponíveis com seus atributos
- **WHEN** os perfis de criatura são usados para criar cartas
- **THEN** os atributos de cada perfil são:
  - E1: HP 6, ataque 2, defesa 0, movimento 3
  - C1: HP 5, ataque 2, defesa 0, movimento 3
  - A1: HP 4, ataque 1, defesa 0, movimento 2
  - F1: HP 5, ataque 3, defesa 0, movimento 4
  - E2: HP 3, ataque 2, defesa 0, movimento 5
  - C2: HP 4, ataque 2, defesa 0, movimento 4
  - A2: HP 3, ataque 0, defesa 0, movimento 4
  - F2: HP 5, ataque 2, defesa 0, movimento 4
  - E3: HP 6, ataque 2, defesa 0, movimento 0
  - C3: HP 4, ataque 2, defesa 0, movimento 3
  - A3: HP 3, ataque 1, defesa 0, movimento 2
  - F3: HP 5, ataque 1, defesa 0, movimento 4

### Requirement: Baralhos independentes
O sistema SHALL criar um baralho para cada lado, com duas cópias de cada perfil, e embaralhar cada baralho.

#### Scenario: Composição e ordem dos baralhos
- **WHEN** os baralhos do jogador e do oponente são inicializados
- **THEN** cada baralho contém 24 cartas, exatamente duas de cada um dos doze perfis, em ordem embaralhada, sem compartilhar a mesma pilha de cartas com o outro lado

### Requirement: Compra compartilhada de cartas
O sistema SHALL oferecer o mesmo comportamento de compra para adicionar cartas de qualquer baralho à mão correspondente.

#### Scenario: Compra do topo da pilha
- **WHEN** uma carta é comprada de um baralho não vazio
- **THEN** a carta do topo é removida desse baralho e adicionada à mão correspondente

#### Scenario: Compra de baralho vazio
- **WHEN** uma carta é solicitada de um baralho vazio
- **THEN** nenhuma carta é adicionada à mão e nenhuma carta é removida

### Requirement: Distribuição das mãos iniciais
O sistema SHALL distribuir quatro cartas de cada baralho após a confirmação da posição inicial da feiticeira.

#### Scenario: Posicionamento confirmado
- **WHEN** o jogador confirma uma posição válida da feiticeira
- **THEN** a partida inicia e quatro cartas são compradas para cada mão, removidas dos respectivos baralhos, sem consumir energia da compra manual do jogador

#### Scenario: Antes da confirmação do posicionamento
- **WHEN** a partida ainda está no estado de posicionamento
- **THEN** nenhuma carta da mão inicial é distribuída

### Requirement: Exibição das cartas do jogador
O sistema SHALL exibir o nome e os atributos HP, ataque, defesa e movimento de cada carta na mão revelada do jogador.

#### Scenario: Cartas visíveis na mão do jogador
- **WHEN** a mão do jogador é desenhada
- **THEN** cada carta exibe seu nome e os valores de HP, ataque, defesa e movimento

#### Scenario: Cartas do oponente ocultas
- **WHEN** a mão do oponente é desenhada com as cartas não reveladas
- **THEN** os nomes e atributos das cartas não são exibidos
