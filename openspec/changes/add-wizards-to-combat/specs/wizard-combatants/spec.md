# Spec Delta

## Purpose

Define como os feiticeiros ocupam o campo como combatentes, participam das batalhas e recebem dano seguindo as regras das invocações.

## ADDED Requirements

### Requirement: Manter atributos de combate fixos para os feiticeiros
O sistema SHALL manter cada feiticeiro em campo com 20 pontos de vida máximos e atuais, movimento 0, ataque 0 e defesa 0.

#### Scenario: Feiticeiros entram no campo
- **WHEN** o posicionamento inicial de ambos os feiticeiros é concluído
- **THEN** cada um ocupa sua célula de campo com 20 HP, movimento 0, ataque 0 e defesa 0

### Requirement: Incluir feiticeiros nas batalhas
O sistema SHALL permitir que feiticeiros participem das batalhas como atacantes e alvos segundo as regras de alcance e seleção já aplicadas às invocações.

#### Scenario: Invocação ataca feiticeiro adjacente
- **GIVEN** uma invocação está adjacente ao feiticeiro oponente
- **WHEN** a fase de batalha seleciona um alvo para essa invocação
- **THEN** o feiticeiro pode ser selecionado e recebe dano conforme ataque e defesa

#### Scenario: Feiticeiro inicia uma batalha
- **GIVEN** o feiticeiro do dono do turno está adjacente a uma invocação oponente
- **WHEN** a fase de batalha seleciona um atacante
- **THEN** o feiticeiro pode iniciar uma batalha, mas seu ataque de 0 não causa dano

### Requirement: Impedir movimentação dos feiticeiros
O sistema SHALL impedir que um feiticeiro seja movido por uma ação de movimentação de invocação.

#### Scenario: Tentar mover um feiticeiro
- **GIVEN** um feiticeiro está selecionado no campo
- **WHEN** o jogador tenta iniciar ou confirmar uma ação de movimento com ele
- **THEN** sua posição não muda e nenhuma energia é consumida
