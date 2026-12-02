# Spec Delta

## Purpose

Define como o oponente identifica combatentes do jogador como alvos e escolhe células de avanço alcançáveis, sem ignorar obstáculos ou as regras de movimento do campo.

## ADDED Requirements

### Requirement: Identificar o combatente do jogador mais próximo
O observador SHALL identificar, para cada invocação oponente escolhida para avançar, o combatente do jogador mais próximo, incluindo a feiticeira, usando a distância calculada pelas regras de movimento do campo.

#### Scenario: Comparar combatentes por distância de movimento
- **GIVEN** uma invocação do oponente foi selecionada para avançar
- **WHEN** o observador compara os combatentes do jogador no campo
- **THEN** identifica o combatente com menor custo de movimento alcançável a partir da invocação selecionada, incluindo a feiticeira e considerando terreno e bloqueios

#### Scenario: Escolher entre feiticeira e combatente mais próximo
- **GIVEN** a estratégia atual definiu as probabilidades de alvo
- **WHEN** o oponente escolhe um alvo para avançar
- **THEN** escolhe a feiticeira ou o combatente mais próximo, incluindo a feiticeira caso ela também seja o mais próximo, com estas probabilidades: neutra 25%/75%, defensiva 10%/90% e ofensiva 35%/65%

### Requirement: Avançar em direção a uma célula de ataque
O observador SHALL escolher uma célula livre alcançável no movimento atual que minimize a distância restante até uma célula livre adjacente por lado ao alvo, permitindo progresso parcial quando o alvo não puder ser alcançado em um único movimento.

#### Scenario: Avançar parcialmente quando o movimento é insuficiente
- **GIVEN** existe ao menos uma célula livre adjacente por lado ao alvo, mas nenhuma delas pode ser alcançada neste movimento
- **WHEN** há uma célula livre alcançável que reduz o menor custo de rota até essas células de ataque
- **THEN** a invocação move para a célula alcançável que deixa a menor distância restante até uma célula de ataque, mesmo sem ficar adjacente ao alvo neste movimento

#### Scenario: Alcançar uma célula de ataque neste movimento
- **GIVEN** uma ou mais células livres adjacentes por lado ao alvo estão dentro do alcance de movimento
- **WHEN** o observador calcula um avanço para a invocação
- **THEN** retorna uma célula adjacente alcançável que minimiza a distância restante ao alvo

#### Scenario: Todas as células adjacentes ao alvo estão bloqueadas
- **GIVEN** as quatro células adjacentes por lado ao alvo estão ocupadas ou são terreno inválido
- **WHEN** o observador calcula um avanço para a invocação
- **THEN** informa que não há avanço legal e o oponente não move a invocação nem gasta energia nesse avanço

#### Scenario: Nenhum movimento legal aproxima a invocação
- **GIVEN** existe uma célula de ataque livre, mas o movimento atual não alcança essa célula
- **WHEN** não há célula livre alcançável que reduza a distância restante até uma célula de ataque
- **THEN** informa que não há avanço legal e o oponente não move a invocação nem gasta energia nesse avanço

### Requirement: Escolher a invocação que requer menos avanços
O sistema SHALL priorizar a invocação oponente que precisa de menos ações de movimento para alcançar uma célula adjacente ao alvo escolhido.

#### Scenario: Escolher entre invocações aptas a avançar
- **GIVEN** mais de uma invocação oponente pode avançar em direção ao alvo escolhido
- **WHEN** o oponente seleciona qual invocação mover
- **THEN** escolhe a que requer menos ações de movimento até uma célula adjacente válida, selecionando aleatoriamente entre as empatadas

### Requirement: Manter e descartar observações no turno correto
O sistema SHALL manter os alvos observados durante o turno do oponente e descartar essas informações quando sua etapa de ações termina.

#### Scenario: Revalidar destino após mudanças no campo
- **GIVEN** um alvo observado continua selecionado durante o turno
- **WHEN** outra ação altera o campo antes do próximo avanço
- **THEN** o observador conserva o alvo escolhido, mas recalcula ou revalida o destino contra o estado atual do campo

#### Scenario: Descartar observações ao encerrar o turno
- **WHEN** o oponente encerra sua etapa de ações
- **THEN** descarta alvos e destinos observados para que não sejam reutilizados no turno seguinte
