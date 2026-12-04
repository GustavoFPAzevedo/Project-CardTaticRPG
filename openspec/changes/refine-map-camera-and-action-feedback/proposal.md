# Proposal

## Why

O mapa e os feedbacks atuais não acompanham bem o foco do jogo: o campo é custoso de percorrer, o jogador não controla o zoom e várias ações autônomas ficam sem resposta adequada. A mudança unifica o foco da câmera e corrige a apresentação das mãos, dos sons e do retorno à HUD sem alterar as regras de combate.

## What Changes

- Reduzir o campo de 30×30 para 20×20, mantendo a zona inicial do jogador com 4×10 células nas linhas 17–20 e colunas 6–15, e posicionar o feiticeiro oponente na linha 3, coluna 10.
- Adicionar zoom em três níveis, controlado por `1`, `2` e `3` somente durante o estado principal do turno do jogador: tamanho atual, 50% maior e 100% maior.
- Centralizar a câmera por solicitações de foco dos elementos do campo antes de suas ações, incluindo movimentos e combates; mostrar áreas vazias além das bordas do grid quando necessário para centralizar posições periféricas.
- Manter a HUD em foco após posicionar a feiticeira ou uma invocação. Reproduzir áudio de movimento também na navegação da HUD e tornar explícitas as notificações de ações: o oponente toca seleção em cada ação confirmada (compra, invocação ou avanço), enquanto a batalha usa somente o som de ataque para ataques e contra-ataques.
- Manter todas as faces das cartas do oponente ocultas durante seu turno, preservando o contorno de seleção sobre o verso, e aplicar à mão do oponente o mesmo limite de sete cartas do jogador.

## Capabilities

### New Capabilities

- `large-map-navigation`: grid 20×20 e zoom da área do mapa restrito ao turno principal do jogador.
- `wizard-placement`: posição inicial dos feiticeiros e zona de posicionamento no grid reduzido.
- `toggleable-game-ui`: foco da HUD após posicionamentos.
- `action-feedback`: eventos explícitos de áudio do jogador e do oponente, incluindo a exclusão de declarações e transições da fase de batalha.
- `opponent-hand-observation`: faces sempre ocultas durante o turno do oponente, mantendo o destaque da carta selecionada.
- `adaptive-opponent-strategy`: limite de sete cartas em todas as compras do oponente.
- `map-action-focus`: foco de câmera solicitado por atores e ações do campo, inclusive em posições de borda.

### Modified Capabilities

Nenhuma. `openspec list --specs` não encontrou especificações principais existentes; os deltas desta mudança criarão os caminhos de capacidade listados acima.

## Impact

- Código relacionado: `src/interface.py`, `src/entrada_teclado.py`, `src/estados_interface.py` e `src/componentes_interface.py`.
- Testes: `tests/test_interface.py`, cobrindo dimensões e zoom, foco da HUD/câmera, eventos de áudio, cartas ocultas e limite de mão.
- Documentação: atualizar `README.md` com controles e comportamento visual.
- Não altera probabilidades do oponente, atributos, custos de energia ou regras de combate.
