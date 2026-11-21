# Spec Delta

## Purpose

Define a fase automática que resolve ataques e contra-ataques entre invocações adjacentes ao encerrar um turno.

## ADDED Requirements

### Requirement: Renomear fim de turno e iniciar batalha
O sistema SHALL substituir a opção atual de fim de turno por `Batalhar` e iniciar uma fase automática ao confirmá-la.

#### Scenario: Jogador confirma Batalhar
- **WHEN** o jogador seleciona `Batalhar` e confirma durante o turno do jogador
- **THEN** o sistema entra na fase de batalha para as invocações do jogador e não inicia o turno do oponente antes da fase terminar

#### Scenario: Oponente encerra turno
- **WHEN** a fase scriptada do turno do oponente termina
- **THEN** o sistema inicia uma fase de batalha para as invocações do oponente

### Requirement: Encontrar alvos adjacentes
O sistema SHALL considerar apenas invocações adversárias nas quatro células laterais horizontais ou verticais como alvos válidos.

#### Scenario: Apenas lado adjacente é válido
- **WHEN** uma invocação tem adversários em células laterais e também em células diagonais
- **THEN** apenas os adversários laterais são incluídos como alvos válidos

#### Scenario: Nenhum alvo válido
- **WHEN** uma invocação não tem invocação adversária adjacente
- **THEN** essa invocação não realiza ataque nem contra-ataque

### Requirement: Sortear alvo entre múltiplos alvos válidos
O sistema SHALL numerar todos os alvos válidos e escolher aleatoriamente um deles para iniciar uma batalha.

#### Scenario: Dois ou mais alvos válidos
- **WHEN** uma invocação possui mais de um alvo lateral adversário
- **THEN** os alvos recebem números distintos e um deles é escolhido aleatoriamente

### Requirement: Resolver ataque e contra-ataque
O sistema SHALL aplicar dano ao HP atual usando ataque do atacante e defesa do receptor.

#### Scenario: Aplicar defesa ao ataque
- **WHEN** uma batalha começa e o atacante aplica seu ataque
- **THEN** o HP atual do receptor diminui pelo máximo entre zero e `ataque do atacante - defesa do receptor`

#### Scenario: Contra-ataque após ataque válido
- **WHEN** o receptor ainda possui HP maior que zero após o ataque inicial
- **THEN** o receptor aplica seu próprio ataque ao atacante usando a defesa do atacante

#### Scenario: Receptor eliminado no ataque inicial
- **WHEN** o HP atual do receptor chega a zero ou menos no ataque inicial
- **THEN** o receptor é eliminado imediatamente e não realiza contra-ataque

### Requirement: Eliminar invocações sem vida
O sistema SHALL remover do campo toda invocação que chegar a 0 de HP atual.

#### Scenario: Atacante também é eliminado pelo contra-ataque
- **WHEN** o contra-ataque reduz o HP atual do atacante a zero
- **THEN** o atacante é eliminado após concluir o contra-ataque

#### Scenario: Atualizar campo após eliminação
- **WHEN** uma invocação é eliminada
- **THEN** sua célula fica livre e a invocação deixa de participar das ações seguintes da fase

### Requirement: Usar delays automáticos na batalha
O sistema SHALL aplicar 1 segundo de preparação e 1 segundo de observação a cada ação automática da fase de batalha.

#### Scenario: Preparar ataque
- **WHEN** uma batalha é preparada
- **THEN** o seletor move-se para o atacante ou alvo observado e nenhuma alteração de HP ocorre durante 1 segundo

#### Scenario: Observar resultado
- **WHEN** o ataque ou contra-ataque termina
- **THEN** o seletor permanece no alvo observado por 1 segundo antes da próxima batalha ou mudança de turno
