# Spec Delta

## Purpose

Define uma apresentação mais legível das unidades no campo e uma visualização ampliada das cartas durante movimentos e combates, preservando as informações necessárias para acompanhar a partida.

## ADDED Requirements

### Requirement: Ocultar coordenadas das células
O mapa SHALL exibir as células sem imprimir suas coordenadas de linha e coluna.

#### Scenario: Mapa desenhado sem coordenadas
- **WHEN** o mapa é exibido em qualquer fase da partida
- **THEN** nenhuma célula apresenta texto de coordenada

### Requirement: Reduzir a opacidade do grid vazio
O mapa SHALL desenhar os contornos das células vazias com 25% menos opacidade que o valor atualmente utilizado, sem alterar a opacidade de outros elementos.

#### Scenario: Contorno de célula vazia
- **WHEN** uma célula vazia é exibida no mapa
- **THEN** seu contorno usa 75% da opacidade atual

### Requirement: Simplificar informações das invocações em campo
Cada invocação no campo SHALL exibir somente seu nome centralizado no topo, seu ataque identificado por `ATK` à esquerda e sua vida identificada por `HP` à direita.

#### Scenario: Invocação exibida no campo
- **WHEN** uma invocação ocupa uma célula do mapa
- **THEN** a célula apresenta o nome sem rótulo, `ATK` à esquerda e `HP` à direita, sem os demais atributos da carta

### Requirement: Exibir HUD da invocação selecionada para movimento
Quando o jogador seleciona uma invocação própria para movimentá-la, o sistema SHALL exibir uma HUD em formato de carta com três vezes as dimensões da carta padrão da mão, todos os atributos atuais e contorno verde. O nome fica centralizado; `ATK` e `HP` compartilham uma linha, com `MOV` abaixo de `ATK` e `DEF` abaixo de `HP`.

#### Scenario: Seleção de invocação para movimento
- **WHEN** o jogador inicia o movimento de uma invocação própria
- **THEN** a HUD ampliada exibe nome, ataque, vida, movimento e defesa nas posições especificadas e com contorno verde

#### Scenario: Movimento concluído ou cancelado
- **WHEN** a operação de movimento termina ou é cancelada
- **THEN** a HUD de movimento deixa de ser exibida

### Requirement: Exibir HUD das cartas durante combate
Durante um combate ativo, o sistema SHALL exibir as duas cartas em formato ampliado, com a aliada à esquerda e a inimiga à direita. Cada carta exibe nome e atributos no mesmo arranjo da HUD de movimento; o contorno identifica o dono, verde para o jogador e vermelho para o oponente.

#### Scenario: Combate entre duas invocações
- **WHEN** um combate começa entre uma invocação do jogador e uma do oponente
- **THEN** a HUD mostra a carta do jogador à esquerda e a do oponente à direita, com os atributos atuais e os contornos correspondentes

#### Scenario: Combate termina
- **WHEN** a troca de ataques e contra-ataques termina
- **THEN** a HUD de combate deixa de ser exibida

### Requirement: Dobrar os intervalos das fases de combate
O sistema SHALL dobrar os intervalos de todas as fases da máquina de estados de batalha: as fases regulares passam de 60 para 120 frames e a fase de contra-ataque passa de 30 para 60 frames. O scheduler continua controlando essas esperas.

#### Scenario: Fase regular da batalha
- **WHEN** a máquina de estados aguarda preparação, ataque inicial ou observação
- **THEN** a próxima transição ocorre após 120 frames

#### Scenario: Fase de contra-ataque
- **WHEN** a máquina de estados aguarda o contra-ataque
- **THEN** a próxima transição ocorre após 60 frames
