# Spec Delta

## Purpose

Define uma apresentação compacta e responsiva dos indicadores de energia para que todos caibam no painel correspondente sem ultrapassar seus limites.

## ADDED Requirements

### Requirement: Organizar indicadores de energia em duas linhas
O sistema SHALL exibir os dez indicadores de cada contador em duas linhas de cinco, contidas no respectivo painel.

#### Scenario: Renderizar dez indicadores
- **WHEN** um contador com máximo de dez energias é desenhado
- **THEN** seus indicadores são exibidos em duas linhas com cinco indicadores por linha

#### Scenario: Ajustar a apresentação ao tamanho da tela
- **WHEN** a interface desenha os indicadores em uma tela de tamanho suportado
- **THEN** as duas linhas permanecem dentro dos limites do painel de energia

#### Scenario: Preservar quantidade e estado da energia
- **WHEN** os indicadores são reorganizados
- **THEN** cada indicador continua representando o mesmo ponto da energia atual, sem alterar o valor ou o máximo do contador
