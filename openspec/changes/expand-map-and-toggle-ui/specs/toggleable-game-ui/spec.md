# Spec Delta

## Purpose

Define quando os painéis de jogo são mostrados e como o foco do seletor alterna entre o mapa e os elementos interativos da interface durante a partida e os estados de posicionamento.

## ADDED Requirements

### Requirement: Exibir painéis da interface sob demanda
O sistema SHALL iniciar com os painéis da mão do jogador, mão do oponente e baralho do jogador ocultos, mantendo os contadores de energia de ambos os lados sempre visíveis. Ao abrir a UI, os painéis SHALL sobrepor o mapa sem substituir o viewport.

#### Scenario: Iniciar partida com a UI oculta
- **WHEN** uma nova partida é iniciada
- **THEN** os painéis de mão e baralho ficam ocultos e ambos os contadores de energia permanecem visíveis

#### Scenario: Alternar visibilidade na fase principal
- **GIVEN** a partida está no estado principal
- **WHEN** o jogador pressiona `Tab`
- **THEN** os painéis de mão do jogador e do oponente e o baralho do jogador alternam entre visíveis e ocultos sobre o mapa, sem ocultar as energias

### Requirement: Alternar o foco entre mapa e UI na fase principal
Na fase principal, o sistema SHALL manter mapa e UI como áreas de navegação separadas, alternando o foco entre elas somente com `Tab`.

#### Scenario: Abrir a UI a partir do mapa
- **GIVEN** o mapa está em foco e a UI está oculta
- **WHEN** o jogador pressiona `Tab`
- **THEN** a UI fica visível e o foco passa para a última carta da mão do jogador selecionada antes da troca, ou para a carta mais à esquerda da mão se não houver uma

#### Scenario: Abrir a UI sem cartas disponíveis
- **GIVEN** o mapa está em foco, a mão do jogador está vazia e não existe carta da mão previamente selecionada
- **WHEN** o jogador pressiona `Tab`
- **THEN** a UI fica visível e o foco passa para o baralho do jogador

#### Scenario: Navegar pela UI e fechá-la
- **GIVEN** a UI está visível e em foco
- **WHEN** o jogador navega entre cartas da própria mão e o baralho, e então pressiona `Tab`
- **THEN** o foco sai da UI, os painéis são ocultados e o seletor retorna à última célula selecionada no mapa

#### Scenario: Não atravessar diretamente entre mapa e UI
- **GIVEN** o foco está no mapa ou na UI durante a fase principal
- **WHEN** o jogador usa as teclas direcionais
- **THEN** o foco permanece na área atual e não passa diretamente entre células do mapa, cartas da mão e baralho

### Requirement: Preservar foco e visibilidade durante posicionamentos
Durante qualquer estado de posicionamento, `Tab` SHALL alternar a visibilidade dos painéis sem alterar a seleção do mapa, e a entrada ou saída do estado SHALL restaurar a área de foco correspondente.

#### Scenario: Alternar UI durante posicionamento
- **GIVEN** um estado de posicionamento está ativo e uma célula do mapa está selecionada
- **WHEN** o jogador pressiona `Tab`
- **THEN** os painéis alternam sua visibilidade e a mesma célula continua selecionada no mapa

#### Scenario: Iniciar posicionamento com a UI visível
- **GIVEN** a UI está visível e uma carta da mão do jogador está em foco
- **WHEN** o jogador inicia o posicionamento dessa carta
- **THEN** os painéis são ocultados e a seleção passa para o mapa conforme as regras de posicionamento

#### Scenario: Encerrar posicionamento com a UI visível
- **GIVEN** um estado de posicionamento está ativo e os painéis estão visíveis
- **WHEN** o estado de posicionamento termina
- **THEN** o foco retorna à UI, usando a carta previamente selecionada se ainda estiver na mão, ou a carta mais à esquerda disponível e, se a mão estiver vazia, o baralho do jogador

#### Scenario: Encerrar posicionamento com a UI oculta
- **GIVEN** um estado de posicionamento está ativo e os painéis estão ocultos
- **WHEN** o estado de posicionamento termina
- **THEN** o foco permanece no mapa e a seleção continua na célula correspondente à operação
