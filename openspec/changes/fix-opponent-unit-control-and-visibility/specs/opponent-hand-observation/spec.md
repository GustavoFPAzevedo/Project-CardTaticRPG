# Spec Delta

## Purpose

Permite acompanhar visualmente as compras automatizadas do oponente e identificar qual carta ele está prestes a invocar. A mão volta a ficar oculta quando não participa da ação automatizada em andamento.

## ADDED Requirements

### Requirement: Revelar a mão durante compras do oponente
O sistema SHALL mostrar as cartas da mão do oponente com suas faces reveladas enquanto uma ação automatizada de compra estiver sendo preparada e observada.

#### Scenario: O oponente compra uma carta
- **GIVEN** o oponente está prestes a comprar ou acabou de comprar uma carta do próprio baralho
- **WHEN** a ação de compra é mostrada ao jogador
- **THEN** a mão do oponente fica visível e suas cartas exibem as faces durante a ação

### Requirement: Destacar a carta escolhida para invocação
O sistema SHALL revelar a mão do oponente e destacar a carta selecionada enquanto prepara uma ação automatizada de invocação.

#### Scenario: O oponente seleciona uma carta para jogar
- **GIVEN** o oponente escolheu uma carta de invocação da própria mão
- **WHEN** a ação de invocação é apresentada antes de posicionar a carta no campo
- **THEN** a mão fica visível e a carta escolhida recebe o destaque de seleção

### Requirement: Ocultar a mão fora das ações observáveis
O sistema SHALL ocultar novamente as faces da mão do oponente quando nenhuma compra ou seleção de carta para invocação estiver sendo apresentada.

#### Scenario: A ação automatizada não envolve cartas da mão
- **GIVEN** a ação do oponente em andamento não é compra nem seleção de carta para invocação
- **WHEN** a interface é desenhada
- **THEN** a mão do oponente não é revelada

#### Scenario: O oponente termina suas ações
- **GIVEN** as ações automatizadas do oponente terminaram
- **WHEN** começa a fase de batalha ou o turno do jogador
- **THEN** a mão do oponente fica oculta
