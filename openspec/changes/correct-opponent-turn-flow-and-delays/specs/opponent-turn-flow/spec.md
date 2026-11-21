# Spec Delta

## Purpose

Define a ordem correta entre posicionamento dos feiticeiros, contagem de turnos e início da ação do oponente.

## ADDED Requirements

### Requirement: Posicionamentos não contam como turnos
O sistema SHALL tratar as etapas de posicionamento das feiticeiras como preparação da partida e não como turnos do jogador ou do oponente.

#### Scenario: Jogador posiciona sua feiticeira
- **WHEN** o jogador confirma uma posição válida para sua feiticeira
- **THEN** a partida distribui as mãos iniciais sem alterar o turno para um turno do oponente

#### Scenario: Oponente posiciona seu feiticeiro
- **WHEN** a preparação inicial posiciona o feiticeiro do oponente na célula exibida como `15,3`
- **THEN** o sistema não cria ou incrementa um turno para essa etapa

### Requirement: Primeiro turno real pertence ao jogador
O sistema SHALL iniciar o turno `1` do jogador somente após os dois feiticeiros terem sido posicionados.

#### Scenario: Ambos os feiticeiros estão posicionados
- **WHEN** a preparação termina
- **THEN** o contador passa a mostrar `1`, o foco retorna à interface do jogador e o turno do jogador fica ativo

### Requirement: Oponente inicia após fim do turno do jogador
O sistema SHALL entrar no turno do oponente apenas quando o jogador confirmar o fim de seu turno.

#### Scenario: Encerrar turno `1`
- **WHEN** o turno `1` do jogador seleciona e confirma `Fim Turno`
- **THEN** o contador avança para `2` e o turno do oponente começa

#### Scenario: Turnos posteriores
- **WHEN** um turno do oponente termina
- **THEN** o contador avança para o próximo turno do jogador e o foco normal do jogador é restaurado

#### Scenario: Restaurar seleção do turno do jogador
- **WHEN** o turno do oponente termina
- **THEN** o seletor retorna à célula da feiticeira do jogador
