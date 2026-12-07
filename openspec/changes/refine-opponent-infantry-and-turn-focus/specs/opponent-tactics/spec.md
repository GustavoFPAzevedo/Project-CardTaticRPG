# Spec Delta

## Purpose

Define as prioridades de deslocamento da infantaria do oponente e evita que unidades que já alcançaram uma posição de combate percam essa oportunidade ao serem movidas novamente no mesmo turno.

## ADDED Requirements

### Requirement: Priorizar o avanço de duas unidades da infantaria
Quando houver pelo menos duas unidades móveis na infantaria e o sorteio do turno alocar pelo menos duas ações de movimento, o oponente SHALL priorizar as duas primeiras ações de movimento para aproximar duas unidades distintas da infantaria da feiticeira do jogador, desde que existam movimentos legais que reduzam essa distância. Essa prioridade SHALL respeitar o orçamento de movimento sorteado.

#### Scenario: Duas unidades móveis e orçamento suficiente
- **WHEN** a infantaria contém pelo menos duas unidades móveis, há pelo menos duas ações de movimento alocadas e duas unidades podem legalmente reduzir a distância até a feiticeira do jogador
- **THEN** as duas primeiras ações de movimento do turno aproximam duas unidades distintas da infantaria da feiticeira

#### Scenario: Orçamento de movimento inferior a duas ações
- **WHEN** há pelo menos duas unidades na infantaria, mas o sorteio aloca menos de duas ações de movimento
- **THEN** o oponente usa somente as ações de movimento sorteadas e não aumenta o orçamento para cumprir a prioridade

#### Scenario: Menos de duas unidades móveis na infantaria
- **WHEN** a infantaria tem menos de duas unidades móveis
- **THEN** a prioridade de duas ações não é aplicada

### Requirement: Não mover novamente uma unidade que chegou à posição de combate
Se um movimento do oponente terminar em uma posição que permita à unidade participar de uma batalha válida contra uma unidade do jogador pelas regras de combate existentes, o oponente SHALL excluir essa unidade de outros movimentos até o fim do turno atual.

#### Scenario: Movimento termina em posição de combate
- **WHEN** uma unidade do oponente se move para uma posição com um alvo válido para batalha
- **THEN** movimentos restantes do mesmo turno escolhem outra unidade e a unidade posicionada permanece disponível para a fase de batalha

#### Scenario: Movimento não termina em posição de combate
- **WHEN** uma unidade se move sem alcançar uma posição com alvo válido para batalha
- **THEN** essa regra, por si só, não a exclui de movimentos posteriores no mesmo turno
