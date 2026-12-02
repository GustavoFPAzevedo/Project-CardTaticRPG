# Spec Delta

## Purpose

Define a separação visual e temporal entre o ataque inicial e o contra-ataque durante a fase automática de batalha.

## ADDED Requirements

### Requirement: Aguardar antes do contra-ataque
O sistema SHALL aplicar o ataque inicial primeiro e, se o alvo sobreviver, aguardar aproximadamente 0,5 segundo antes de aplicar o contra-ataque.

#### Scenario: Alvo sobrevive ao ataque inicial
- **GIVEN** a preparação de 1 segundo da batalha foi concluída e o alvo sobrevive ao ataque inicial
- **WHEN** o ataque inicial reduz o HP do alvo
- **THEN** o seletor permanece no alvo e o contra-ataque só é aplicado após 30 frames a 60 FPS

#### Scenario: Alvo é eliminado pelo ataque inicial
- **GIVEN** o ataque inicial reduz o HP do alvo a zero
- **WHEN** o dano inicial é aplicado
- **THEN** o alvo é eliminado sem contra-atacar e a fase segue para a observação normal do resultado

#### Scenario: Observar o resultado completo
- **GIVEN** o ataque inicial e, quando aplicável, o contra-ataque foram resolvidos
- **WHEN** o combate termina
- **THEN** o sistema mantém a observação de 1 segundo antes da próxima batalha ou transição de turno
