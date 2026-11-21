# Spec Delta

## Purpose

Define o ciclo mínimo do oponente scriptado, desde seu posicionamento inicial até suas ações fixas e a passagem para o turno do jogador.

## ADDED Requirements

### Requirement: Posicionar o feiticeiro do oponente após a escolha do jogador
O sistema SHALL iniciar uma etapa scriptada do oponente logo após confirmar o posicionamento da feiticeira do jogador.

#### Scenario: Primeira etapa do oponente
- **WHEN** o jogador confirma uma posição válida para sua feiticeira
- **THEN** o sistema entra no turno do oponente e posiciona a feiticeira do oponente na célula exibida como `15,3`

### Requirement: Executar o script do primeiro turno do oponente
O sistema SHALL executar uma única sequência fixa durante o primeiro turno do oponente.

#### Scenario: Posicionar a carta mais à esquerda
- **WHEN** o primeiro turno do oponente começa e a mão do oponente não está vazia
- **THEN** o sistema seleciona a carta mais à esquerda da mão e a posiciona na célula imediatamente à esquerda da feiticeira do oponente, desde que essa célula seja válida e livre

#### Scenario: Comprar e posicionar uma carta
- **WHEN** a ação anterior termina
- **THEN** o sistema compra uma carta do topo do baralho aleatorizado do oponente e a posiciona na célula imediatamente à direita da feiticeira do oponente, desde que essa célula seja válida e livre

#### Scenario: Encerrar o primeiro turno
- **WHEN** todas as ações válidas da sequência foram realizadas
- **THEN** o sistema encerra o turno do oponente e ativa o turno do jogador

### Requirement: Executar turnos futuros do oponente
O sistema SHALL aguardar aproximadamente um segundo em todos os turnos futuros do oponente e então encerrá-los sem ações novas.

#### Scenario: Futuro turno sem ações scriptadas
- **WHEN** o oponente entra em um turno após seu primeiro turno
- **THEN** o sistema aguarda cerca de um segundo e retorna o controle ao jogador sem mover cartas, comprar cartas ou realizar outras ações

### Requirement: Bloquear entradas durante o turno do oponente
O sistema SHALL rejeitar entradas de movimento e ações do jogador enquanto o turno do oponente está ativo.

#### Scenario: Jogador tenta agir durante o turno do oponente
- **WHEN** uma tecla de movimento, confirmação, Tab ou fim de turno é processada durante o turno do oponente
- **THEN** o sistema não altera seleção, estado, energia, mão, baralho ou mapa

### Requirement: Observar as ações do oponente no campo
O sistema SHALL mover a seleção para o alvo visível de cada ação do oponente e manter esse alvo visível pela câmera.

#### Scenario: Selecionar o feiticeiro ou destino scriptado
- **WHEN** o oponente inicia uma ação sobre uma carta ou célula
- **THEN** o seletor passa para o alvo correspondente e a câmera acompanha a seleção pela mesma lógica usada pelas ações do jogador
