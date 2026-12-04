# Spec Delta

## Purpose

Torna movimentos, escolhas e ataques perceptíveis por áudio e destaca visualmente as unidades envolvidas em cada combate, de forma consistente com a equipe proprietária.

## ADDED Requirements

### Requirement: Sinalizar cada célula percorrida
O sistema SHALL reproduzir `assets/SFX/move_Tic.wav` uma vez para cada célula percorrida com sucesso pelo seletor ou por uma unidade em campo.

#### Scenario: O seletor percorre uma célula
- **GIVEN** uma entrada válida move o seletor para uma nova célula
- **WHEN** a posição do seletor é atualizada
- **THEN** o som de movimento é reproduzido uma vez para essa célula

#### Scenario: Uma unidade percorre várias células
- **GIVEN** uma ação válida move uma unidade por mais de uma célula
- **WHEN** o movimento é executado
- **THEN** o som de movimento é reproduzido uma vez por célula percorrida

#### Scenario: O movimento não altera posição
- **GIVEN** uma entrada de movimento não encontra uma posição válida
- **WHEN** a posição permanece inalterada
- **THEN** nenhum som de movimento é reproduzido

### Requirement: Sinalizar uma seleção confirmada
O sistema SHALL reproduzir `assets/SFX/select_Tic.wav` uma vez quando `Enter` confirmar ou ativar com sucesso uma seleção, sem reproduzi-lo por mera navegação do seletor.

#### Scenario: Confirmar uma escolha válida
- **GIVEN** o jogador está focado em uma escolha ou ação válida
- **WHEN** pressiona `Enter` e a seleção é ativada
- **THEN** o som de seleção é reproduzido uma única vez

#### Scenario: Navegar ou confirmar uma ação inválida
- **GIVEN** o seletor muda de posição ou `Enter` não inicia uma ação válida
- **WHEN** a interface processa a entrada
- **THEN** nenhum som de seleção é reproduzido

### Requirement: Sinalizar cada ataque iniciado
O sistema SHALL reproduzir `assets/SFX/atk_Tic.wav` uma vez quando cada ataque ou contra-ataque válido começa a aplicar dano.

#### Scenario: Aplicar ataque inicial
- **GIVEN** um par válido de atacante e alvo foi preparado
- **WHEN** o ataque inicial começa a aplicar dano
- **THEN** o som de ataque é reproduzido uma única vez

#### Scenario: Aplicar contra-ataque
- **GIVEN** o alvo sobreviveu ao ataque inicial e pode contra-atacar
- **WHEN** o contra-ataque começa a aplicar dano
- **THEN** o som de ataque é reproduzido uma única vez para o contra-ataque

### Requirement: Destacar os combatentes em sequência
O sistema SHALL destacar primeiro o atacante e depois o alvo durante a apresentação do combate, usando a cor da equipe de cada unidade e mantendo cada destaque por metade do intervalo da ação correspondente.

#### Scenario: Apresentar um combate
- **GIVEN** um ataque válido tem atacante e alvo
- **WHEN** começa o intervalo de apresentação da ação
- **THEN** o atacante é destacado primeiro e o alvo em seguida, cada um por metade do intervalo e na cor de sua equipe

#### Scenario: Apresentar um contra-ataque
- **GIVEN** o alvo sobreviveu e inicia um contra-ataque válido
- **WHEN** começa o intervalo de apresentação do contra-ataque
- **THEN** o contra-atacante é destacado antes do alvo do contra-ataque, respeitando a duração e as cores definidas para cada unidade
