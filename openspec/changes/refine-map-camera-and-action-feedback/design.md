# Design

## Context

Consulte `proposal.md` para a motivação e as specs para os contratos observáveis. O mapa lógico é alocado em `interface`, enquanto `ComponenteMapa` calcula quais células desenhar com base no viewport e no deslocamento da câmera. O zoom atual é derivado do tamanho da janela. A seleção da HUD e a seleção do mapa compartilham um cursor, mas a câmera hoje só acompanha células selecionadas e limita o deslocamento às bordas do grid.

O foco de entrada é controlado pelos estados em `estados_interface.py`; o oponente prepara callbacks de compra, invocação e avanço em `interface.py`. O desenho da mão atualmente usa um único booleano para visibilidade e revelação de toda a mão, e as compras do jogador já verificam `limite_cartas_mao`, enquanto as do oponente não.

## Goals / Non-Goals

**Goals:**
- Preservar índices, alcance e regras de movimento independentes do tamanho visual das células.
- Separar a seleção de HUD do foco espacial do mapa, para permitir acompanhar uma ação sem roubar o foco de entrada.
- Emitir eventos de áudio nos pontos explícitos de ação e preservar as cadências atuais de batalha e turno.
- Manter os comportamentos existentes de exibição do painel do oponente durante ações, sem revelar nenhuma face.

**Non-Goals:**
- Alterar terreno, alcance, atributos, energia, probabilidades da IA ou regras de combate.
- Criar células lógicas fora do grid para permitir a câmera nas bordas.
- Introduzir animações ou atrasos para movimentos de unidades.

## Decisions

### Zoom como escala visual das células

Manter o tamanho-base calculado para a janela e armazenar um dos multiplicadores 1,0, 1,5 ou 2,0. Aplicar o multiplicador somente ao mapa e recalcular a geometria após redimensionamento, preservando o nível escolhido. O estado principal existente decide se `1`, `2` ou `3` pode alterar o zoom; as outras fases ignoram essas teclas. Isso evita um novo estado de jogo e mantém as regras de movimento vinculadas às coordenadas lógicas, não aos pixels.

Alternativa considerada: escalar uma superfície completa do mapa. Isso também transformaria textos e marcadores e exigiria renderizar e redimensionar uma imagem grande a cada quadro.

### Foco espacial independente da seleção da HUD

Adicionar um observador de foco como componente da apresentação: ações e seleções no campo publicam uma coordenada, e o caminho de desenho usa o foco mais recente para calcular o viewport. A seleção da HUD continua independente. Unidades em movimento publicam a origem antes da ação e o destino após concluí-la; a preparação de combate publica o atacante antes da janela já existente de ataque, e a preparação do contra-ataque publica o novo atacante durante o intervalo existente de 30 frames.

Na preparação inicial, a câmera recebe a posição da feiticeira do jogador mesmo que a HUD passe a estar selecionada. Esse observador não representa uma regra ou fase da partida e, portanto, permanece um componente de interface, sem duplicar o padrão State.

Alternativa considerada: reutilizar a seleção do mapa como foco. Isso impediria manter a HUD selecionada enquanto a câmera acompanha a feiticeira ou uma ação automatizada.

### Câmera centrada com áreas vazias nas bordas

Permitir deslocamentos de câmera negativos ou além da extensão lógica quando necessários para centralizar uma região. O fundo do viewport continua sendo desenhado normalmente; o laço de renderização intersecta o viewport com as coordenadas válidas do grid e só consulta células existentes. Assim, espaço fora do campo é visualmente vazio e nunca participa de seleção, colisão ou movimento.

Alternativa considerada: limitar o deslocamento às bordas do grid, como hoje. Isso deixa posições periféricas fora do centro e não satisfaz o foco solicitado.

### Eventos de áudio explícitos por ação

Manter o som de navegação associado a uma mudança real de seleção, tanto no mapa quanto entre elementos da HUD. Cada ação automatizada do oponente emite seleção no ponto em que foi validada para execução; avanços emitem também os sons de movimento das células percorridas. A fase de batalha continua emitindo somente o som de ataque para dano: declarações, seleção de atacante/alvo e transições internas não geram som de seleção ou movimento.

As notificações devem partir dos caminhos que confirmam as ações, e não de diferenças genéricas de estado, energia ou seleção. Isso evita classificar o botão `Batalhar` como seleção e permite testar separadamente ações válidas e tentativas sem efeito.

Alternativa considerada: observar mudanças de estado para inferir eventos. Essa técnica já pode confundir declarações de batalha com jogadas e não identifica com segurança uma ação do oponente.

### Orientação e visibilidade das cartas como propriedades distintas

Representar orientação da face separadamente da visibilidade do painel. Cartas do jogador permanecem com a face exibida; cartas do oponente mantêm o verso durante todo o turno. A mão pode continuar aparecendo durante ações observáveis, e o contorno de seleção é desenhado sobre o verso sem exibir texto ou atributos.

Alternativa considerada: usar o booleano atual de “mão revelada” para esconder textos. Ele também controla a apresentação da mão e do contorno, não distinguindo cartas ocultas de cartas que simplesmente não estão sendo exibidas.

### Limite comum para compras do oponente

Aplicar o limite de sete ao preparar e executar tanto a compra obrigatória quanto cada compra estratégica. Revalidar a capacidade no ponto de execução impede gastar energia ou receber uma carta acima do limite; quando a mão fica cheia, as compras restantes são descartadas e a sequência continua para as demais ações.

Alternativa considerada: limitar somente a quantidade estratégica sorteada. Isso deixaria a compra obrigatória e compras já preparadas capazes de ultrapassar o limite.

## Risks / Trade-offs

- **O foco fora das bordas pode causar índices inválidos** → renderizar apenas a interseção do viewport com o grid lógico e testar cada borda em diferentes níveis de zoom.
- **Eventos de áudio duplicados ou emitidos para ações sem efeito** → notificar depois da validação e antes da mutação; cobrir as ações de jogador, oponente e batalha com testes de contagem.
- **O painel da mão pode ser ocultado junto com as faces** → separar visibilidade do painel, orientação das cartas e contorno da seleção.
- **Reduzir o grid pode alterar coordenadas ou zonas iniciais implicitamente** → testar explicitamente as 400 células, a zona 4×10 e as posições iniciais em coordenadas visíveis.

## Migration Plan

1. Atualizar dimensões e zona de posicionamento; testar posicionamento, custos e movimentos com o novo grid.
2. Introduzir zoom e foco espacial desacoplado da seleção; validar centralização, bordas e redimensionamento.
3. Separar orientação e visibilidade da mão e aplicar o limite de compras aos dois caminhos do oponente.
4. Conectar notificações de movimento e ação aos pontos validados, atualizar o README e executar os testes focados e a suíte completa.

Não há dados persistidos a migrar. Em caso de regressão, a mudança pode ser revertida sem alterar o formato dos baralhos ou das cartas.
