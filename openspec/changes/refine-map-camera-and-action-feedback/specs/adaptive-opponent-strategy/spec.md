# Spec Delta

## Purpose

Define o limite de cartas na mão do oponente para que suas compras automatizadas respeitem a capacidade já aplicada ao jogador.

## ADDED Requirements

### Requirement: Respeitar o limite de sete cartas em todas as compras
O sistema SHALL impedir compras do oponente quando sua mão tiver sete cartas e limitar toda compra obrigatória ou estratégica à capacidade restante.

#### Scenario: Compra obrigatória com a mão cheia
- **GIVEN** o oponente inicia o turno com sete cartas na mão
- **WHEN** a regra de compra obrigatória é avaliada
- **THEN** nenhuma carta é comprada, nenhuma energia é gasta e o restante das ações do turno pode prosseguir

#### Scenario: Compras estratégicas alcançam o limite
- **GIVEN** o oponente tem menos de sete cartas e possui compras estratégicas pendentes
- **WHEN** uma compra elevar a mão a sete cartas
- **THEN** as compras pendentes restantes são ignoradas sem gastar energia ou exceder sete cartas
