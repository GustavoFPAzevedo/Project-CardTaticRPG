# Proposal

## Why

O mapa atual de 8×5 ocupa apenas parte da tela e a interface permanece visível durante toda a partida. Expandir o campo e permitir alternar os painéis cria uma área de jogo maior sem perder o acesso às cartas, ao baralho e às energias.

## What Changes

- Expandir o campo para 30×30 células quadradas. Na resolução de referência atual (1366×768), usar 110% da menor dimensão atual de célula, resultando em aproximadamente 85×85 px; manter escala proporcional ao redimensionamento da janela.
- Usar toda a janela como viewport do mapa e rolar a câmera quando o seletor se aproximar da borda visível, mantendo a célula selecionada à vista. A posição inicial da câmera deve mostrar a seleção inicial.
- Ocultar por padrão os painéis de mão do jogador, mão do oponente e baralho do jogador. `Tab` alterna a exibição desses painéis sobre o mapa; ambos os contadores de energia continuam visíveis.
- Separar a navegação entre mapa e UI na fase principal: `Tab` transfere o foco entre as áreas, sem navegação direta do mapa para cartas ou baralho. Ao abrir a UI, selecionar a carta mais à esquerda da mão, a última carta previamente selecionada ou, se não houver uma, o baralho do jogador.
- Em estados de posicionamento, `Tab` alterna somente a visibilidade dos painéis, sem trocar a seleção do mapa. Ao iniciar o posicionamento, ocultar os painéis e mover a seleção para o mapa; ao encerrar o posicionamento com os painéis visíveis, devolver o foco à UI.

## Capabilities

### New Capabilities
- `large-map-navigation`: campo de 30×30 células quadradas, viewport em tela cheia e rolagem da câmera para acompanhar o seletor.
- `toggleable-game-ui`: visibilidade sob demanda dos painéis, navegação separada entre UI e mapa e preservação do foco ao alternar durante posicionamento.

### Modified Capabilities

## Impact

- Código: dimensionamento e seleção do mapa em `src/interface.py`, armazenamento do tamanho da grade em `src/elementos_interface.py`, desenho em `src/componentes_interface.py` e transições de foco/visibilidade em `src/estados_interface.py`.
- Testes: `tests/test_interface.py`, cobrindo dimensões e formato das células, rolagem/visibilidade do seletor, alternância por `Tab` e transições de foco nos estados.
- Documentação: atualizar `README.md` para descrever mapa, câmera e controles da UI.
- Sem alterações em regras de combate, baralhos ou dependências externas.
