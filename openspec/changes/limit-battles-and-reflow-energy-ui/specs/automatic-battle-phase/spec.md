# Spec Delta

## Purpose

Define quais invocações podem iniciar combates automáticos em cada fase e permitir que os alvos adversários sejam escolhidos novamente enquanto permanecerem no campo.

## ADDED Requirements

### Requirement: Limitar ataques das invocações do dono do turno
O sistema SHALL permitir que cada invocação pertencente ao dono do turno inicie no máximo uma batalha em cada fase.

#### Scenario: Atacante sobrevivente não inicia outra batalha
- **GIVEN** uma invocação do dono do turno participou como atacante e sobreviveu
- **WHEN** a fase procura as próximas invocações do dono do turno para atacar
- **THEN** essa invocação não inicia outra batalha nessa fase

#### Scenario: Cada atacante elegível pode agir uma vez
- **GIVEN** duas invocações do dono do turno têm alvos válidos
- **WHEN** a fase processa os ataques em ordem de campo
- **THEN** cada uma pode iniciar uma batalha, sem que qualquer atacante inicie uma segunda

### Requirement: Permitir alvos em batalhas repetidas
O sistema SHALL permitir que uma invocação adversária seja alvo de mais de uma batalha na mesma fase enquanto permanecer no campo.

#### Scenario: Alvo sobrevivente enfrenta outro atacante
- **GIVEN** uma invocação adversária sobreviveu a uma batalha
- **WHEN** outra invocação do dono do turno adjacente inicia uma batalha contra ela
- **THEN** o alvo pode participar novamente e executar o contra-ataque correspondente se sobreviver ao ataque inicial

#### Scenario: Contra-ataque integra cada batalha
- **GIVEN** um alvo adversário sobrevive aos ataques iniciais de batalhas distintas
- **WHEN** resolve cada uma dessas batalhas
- **THEN** o alvo pode contra-atacar em cada batalha como parte do respectivo combate
