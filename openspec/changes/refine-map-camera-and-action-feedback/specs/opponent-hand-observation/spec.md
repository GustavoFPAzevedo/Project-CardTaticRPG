# Spec Delta

## Purpose

Define a apresentação da mão do oponente sem expor o conteúdo de suas cartas durante as ações automatizadas.

## ADDED Requirements

### Requirement: Manter as cartas do oponente viradas para baixo
O sistema SHALL ocultar faces, nomes e atributos das cartas da mão do oponente durante todo o turno dele, inclusive quando a mão é exibida para acompanhar uma ação.

#### Scenario: Exibir a mão durante uma ação automatizada
- **GIVEN** uma compra ou invocação do oponente está sendo apresentada
- **WHEN** a mão do oponente é desenhada
- **THEN** cada carta mostra somente seu verso, sem texto ou atributos da face

#### Scenario: Manter a mão oculta fora de ações observáveis
- **GIVEN** nenhuma ação do oponente está sendo apresentada
- **WHEN** a interface é desenhada fora do turno do jogador
- **THEN** a mão não revela faces nem conteúdo de cartas

### Requirement: Destacar a carta escolhida sem revelar sua face
O sistema SHALL manter identificável a carta selecionada pelo oponente através de um contorno visual sobre seu verso.

#### Scenario: O oponente escolhe uma carta para invocar
- **GIVEN** uma carta da mão do oponente foi selecionada para invocação
- **WHEN** a escolha é apresentada
- **THEN** o verso da carta recebe o contorno de seleção e continua sem texto ou atributos
