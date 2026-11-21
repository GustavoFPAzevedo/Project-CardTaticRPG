# Spec Delta

## Purpose

Define o tempo de preparação e observação aplicado a cada ação scriptada realizada pelo oponente.

## ADDED Requirements

### Requirement: Preparar ação antes de executá-la
O sistema SHALL mover o seletor para o alvo da ação e aguardar 1 segundo antes de alterar mão, baralho ou campo.

#### Scenario: Preparar posicionamento da carta à esquerda
- **WHEN** o primeiro turno do oponente inicia a primeira ação
- **THEN** o seletor move-se para a carta mais à esquerda da mão ou para o destino à esquerda do feiticeiro conforme a etapa atual e nenhuma alteração ocorre durante o primeiro segundo

#### Scenario: Preparar compra
- **WHEN** o oponente inicia a compra no primeiro turno
- **THEN** o seletor move-se para o topo do baralho do oponente e nenhuma carta é removida durante o primeiro segundo

#### Scenario: Preparar posicionamento à direita
- **WHEN** o oponente inicia o posicionamento da carta comprada
- **THEN** o seletor move-se para a célula imediatamente à direita do feiticeiro e nenhuma carta é colocada durante o primeiro segundo

### Requirement: Observar ação após executá-la
O sistema SHALL manter o seletor no mesmo alvo por 1 segundo após a ação ser concluída.

#### Scenario: Após posicionar carta à esquerda
- **WHEN** a carta mais à esquerda passa da mão para a célula esquerda
- **THEN** o seletor permanece nessa célula por pelo menos 1 segundo antes da próxima ação

#### Scenario: Após comprar carta
- **WHEN** uma carta sai do topo do baralho
- **THEN** o seletor permanece no baralho ou na carta comprada por pelo menos 1 segundo antes do próximo posicionamento

#### Scenario: Após posicionar carta à direita
- **WHEN** a carta comprada ocupa a célula direita
- **THEN** o seletor permanece nessa célula por pelo menos 1 segundo antes do turno ser encerrado

### Requirement: Aplicar tempos a todas as ações do oponente
O sistema SHALL usar a mesma janela de 1 segundo antes e depois para toda ação scriptada do oponente.

#### Scenario: Primeiro turno com todas as ações
- **WHEN** o primeiro turno executa feiticeiro, carta à esquerda, compra e carta à direita
- **THEN** cada ação distinta possui 1 segundo de preparação e 1 segundo de observação no alvo

#### Scenario: Turno futuro sem ação
- **WHEN** um turno futuro do oponente não possui carta ou ação adicional
- **THEN** o sistema aguarda aproximadamente 1 segundo antes e 1 segundo depois de confirmar que não ocorrerá alteração antes de retornar ao jogador
