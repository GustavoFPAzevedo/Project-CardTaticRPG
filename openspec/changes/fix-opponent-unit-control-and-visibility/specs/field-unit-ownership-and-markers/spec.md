# Spec Delta

## Purpose

Define quais unidades o jogador pode movimentar e como a equipe de cada combatente é identificada visualmente no campo. Isso mantém o controle de movimento alinhado com a propriedade das unidades e torna os lados distinguíveis durante a partida.

## ADDED Requirements

### Requirement: Restringir o movimento do jogador às próprias unidades
O sistema SHALL permitir que o jogador inicie e confirme movimento somente para uma invocação registrada como pertencente ao jogador.

#### Scenario: Tentar iniciar movimento com unidade do oponente
- **GIVEN** uma invocação pertencente ao oponente está no campo
- **WHEN** o jogador seleciona a célula da unidade e confirma
- **THEN** o movimento não começa, a unidade permanece na célula e nenhuma energia é gasta

#### Scenario: Confirmar movimento apenas para unidade própria
- **GIVEN** uma unidade do oponente foi fornecida como origem de uma confirmação de movimento
- **WHEN** o sistema valida o movimento do jogador
- **THEN** rejeita a confirmação sem alterar o campo nem consumir energia

### Requirement: Identificar a equipe das unidades no campo
O sistema SHALL desenhar um contorno quadrado sem preenchimento na célula ocupada por cada invocação, usando verde RGB (0, 255, 0) para unidades do jogador e vermelho RGB (255, 0, 0) para unidades do oponente.

#### Scenario: Desenhar contorno para unidade do jogador
- **GIVEN** uma invocação pertencente ao jogador ocupa uma célula visível
- **WHEN** o campo é desenhado
- **THEN** a célula recebe um contorno verde sem preenchimento

#### Scenario: Desenhar contorno para unidade do oponente
- **GIVEN** uma invocação pertencente ao oponente ocupa uma célula visível
- **WHEN** o campo é desenhado
- **THEN** a célula recebe um contorno vermelho sem preenchimento

#### Scenario: Atualizar o contorno após movimento ou eliminação
- **GIVEN** uma unidade muda de célula ou deixa o campo
- **WHEN** o campo é desenhado novamente
- **THEN** o contorno aparece somente na célula atualmente ocupada pela unidade, se ela ainda estiver no campo
