# Spec Delta

## Purpose

Define o terreno inicial do campo e como seus tipos afetam a navegação, o posicionamento de unidades e a leitura visual do mapa. O custo e a validade das rotas devem ser consistentes para as ações do jogador e para as decisões automatizadas do oponente.

## ADDED Requirements

### Requirement: Inicializar o campo com o layout de terreno especificado
O sistema SHALL iniciar a partida com o mapa de terreno de 20 linhas por 20 colunas abaixo, em que cada caractere corresponde à célula da respectiva linha e coluna, começando em 1.

#### Scenario: Layout inicial do terreno
- **WHEN** uma nova partida é criada
- **THEN** os tipos das 400 células correspondem exatamente às linhas abaixo, onde `0` é campo normal, `1` é parede e `2` é terreno lento

```text
00000000000000022000
00000000000000022200
00000000000000222000
00000000000000220000
00000000000002221000
00000000000022010000
00000000000122001000
00000000011220001000
00000000122200000100
00000001222000000000
00000112220000000001
00000022000000000010
00002220000000001100
00222200000000010000
02222000000000000000
22220000000010000000
00000000000100000000
00000000001000000000
00000000001000000000
00000000001000000000
```

### Requirement: Bloquear passagem e posicionamento em paredes
O sistema SHALL tratar paredes como células intransponíveis, equivalentes a células ocupadas por uma invocação para fins de movimento e posicionamento.

#### Scenario: Parede não pode ser destino ou caminho
- **GIVEN** uma rota ou posicionamento incluiria uma célula de parede
- **WHEN** o jogador tenta mover ou posicionar uma unidade, ou a IA calcula uma rota
- **THEN** a célula não é considerada alcançável nem pode ser atravessada

#### Scenario: Rota alternativa ao redor de paredes
- **GIVEN** uma parede separa a unidade de um destino e existe um caminho livre alternativo
- **WHEN** o sistema calcula destinos alcançáveis ou uma rota tática
- **THEN** o caminho pode contornar a parede sem incluir nenhuma célula de parede

### Requirement: Aplicar custo de movimento ao terreno lento
O sistema SHALL cobrar custo fracionário ao entrar em terreno lento e permitir avançar apenas quando o saldo restante cobre integralmente o custo da próxima célula.

#### Scenario: Custo ortogonal do terreno
- **GIVEN** uma unidade se desloca ortogonalmente com pelo menos 1,5 ponto restante
- **WHEN** ela entra numa célula de terreno lento
- **THEN** o movimento restante diminui em 1,5 ponto; entrar numa célula normal diminui 1 ponto

#### Scenario: Saldo insuficiente para terreno lento
- **GIVEN** a unidade tem menos de 1,5 ponto restante antes de uma célula de terreno lento
- **WHEN** destinos alcançáveis são calculados
- **THEN** a unidade não pode entrar nessa célula

#### Scenario: Saldo fracionário não avança sobre campo normal
- **GIVEN** a unidade gastou movimento em terreno lento e resta menos de 1 ponto
- **WHEN** a próxima célula do caminho é campo normal
- **THEN** essa célula normal não é alcançável nesse movimento

### Requirement: Multiplicar o custo diagonal em terreno lento
O sistema SHALL preservar o custo diagonal de 2 pontos em campo normal e multiplicá-lo por 1,5 ao entrar diagonalmente em terreno lento.

#### Scenario: Movimento diagonal para terreno lento
- **GIVEN** uma unidade possui ao menos 3 pontos de movimento restantes e uma passagem diagonal válida
- **WHEN** entra diagonalmente numa célula de terreno lento
- **THEN** o movimento restante diminui em 3 pontos

#### Scenario: Movimento diagonal sem saldo suficiente
- **GIVEN** uma unidade possui menos de 3 pontos de movimento restantes
- **WHEN** o único próximo passo disponível é diagonal para terreno lento
- **THEN** esse destino não é alcançável

### Requirement: Distinguir visualmente os tipos de terreno
O sistema SHALL representar campo normal, paredes e terreno lento com aparências visualmente distintas, sem depender de novos assets, e sem confundir o terreno com seleção, alcance ou indicadores das unidades.

#### Scenario: Leitura dos tipos de terreno
- **GIVEN** o mapa é desenhado em qualquer nível de zoom
- **WHEN** células normais, paredes e terreno lento estão visíveis
- **THEN** cada tipo permanece visualmente distinguível dos demais e das sobreposições de seleção e alcance

### Requirement: Compartilhar as regras de terreno entre jogador e oponente
O sistema SHALL usar as mesmas regras de bloqueio e custo de terreno ao validar movimentos do jogador e ao calcular alcance, rotas e avanços da IA.

#### Scenario: Planejamento do oponente com terreno
- **GIVEN** uma rota tática do oponente contém paredes ou terreno lento
- **WHEN** a IA escolhe um destino ou calcula a distância até um alvo
- **THEN** paredes são excluídas e custos de terreno lento são considerados como nas regras de movimento do jogador
