# Spec Delta

## Purpose

Padroniza o limite e a recuperação de energia dos dois lados e mantém a estratégia de gastos do oponente consistente quando ele acumular 11 ou 12 energias.

## ADDED Requirements

### Requirement: Limitar a energia de cada lado a doze
O jogador e o oponente SHALL ter capacidade máxima de 12 energias, e a interface SHALL representar essa capacidade integralmente.

#### Scenario: Indicadores de energia
- **WHEN** a energia máxima dos contadores é exibida
- **THEN** cada lado pode visualizar os 12 indicadores correspondentes à sua capacidade

#### Scenario: Energia não ultrapassa a capacidade
- **WHEN** a energia recebida excederia 12
- **THEN** o contador permanece em 12

### Requirement: Recuperar seis energias por turno
Nas transições de turno em que o jogo já concede recuperação, o dono do novo turno SHALL receber 6 energias, limitado à capacidade máxima de 12. A energia inicial da partida permanece inalterada.

#### Scenario: Recuperação sem atingir o limite
- **WHEN** começa um turno que concede recuperação e o lado ativo tem pelo menos 6 espaços até o máximo
- **THEN** o contador aumenta em 6

#### Scenario: Recuperação limitada ao máximo
- **WHEN** começa um turno que concede recuperação e o lado ativo tem menos de 6 espaços até o máximo
- **THEN** o contador termina em 12

#### Scenario: Energia inicial da partida
- **WHEN** a partida termina o posicionamento inicial e inicia o primeiro turno do jogador
- **THEN** a energia inicial existente é preservada sem aplicar uma recuperação adicional

### Requirement: Preservar o orçamento de energia da IA com onze ou doze energias
Quando o oponente começar seu turno com 11 ou 12 energias, ele SHALL usar a mesma faixa, pesos e regra de limite do orçamento que usa ao começar com 9 ou 10; o orçamento sorteado não pode exceder a energia disponível.

#### Scenario: Orçamento alto neutro
- **WHEN** o oponente neutro começa o turno com 11 ou 12 energias
- **THEN** sorteia o orçamento na faixa de 5 a 9, com os pesos atuais de 20% por resultado

#### Scenario: Orçamento alto defensivo
- **WHEN** o oponente defensivo começa o turno com 11 ou 12 energias
- **THEN** sorteia o orçamento de 4 a 7 com os pesos atuais de 20%, 20%, 30% e 30%

#### Scenario: Orçamento alto ofensivo
- **WHEN** o oponente ofensivo começa o turno com 11 ou 12 energias
- **THEN** sorteia o orçamento de 6 a 10, com os pesos atuais de 20% por resultado
