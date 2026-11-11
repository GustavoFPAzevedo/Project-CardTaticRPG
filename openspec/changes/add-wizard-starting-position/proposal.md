# Proposal

## Why

O README descreve o posicionamento inicial da feiticeira, mas a implementação atual começa com uma carta selecionada e já permite interações de jogo. Uma fase explícita de posicionamento garante que a partida só avance depois que o jogador escolher e confirmar uma célula inicial.

## What Changes

- Adicionar uma fase de posicionamento antes das ações normais da partida.
- Permitir navegar entre células válidas do mapa com `W`, `A`, `S` e `D`, e confirmar a posição com `Enter`.
- Restringir as posições iniciais válidas às duas últimas linhas do mapa.
- Enquanto a posição não for confirmada, impedir ações de jogo fora do posicionamento.
- Após a confirmação, exibir a feiticeira na célula escolhida, iniciar a partida e liberar as interações existentes.

## Capabilities

### New Capabilities

- `wizard-placement`: seleção e confirmação da célula inicial da feiticeira antes das ações da partida.

### Modified Capabilities

Nenhuma.

## Impact

- `src/interface.py`: seleção do mapa, processamento de teclas e transição entre posicionamento e partida.
- `src/componentes_interface.py`: representação visual da feiticeira na célula confirmada.
- `README.md`: controles de teclado para posicionar e iniciar a partida.
- `main.py`: somente se a distribuição atual de eventos precisar distinguir a fase de posicionamento.
- O mapa atual tem 8×5 células marcadas como `campo`, sem ocupantes; as posições iniciais válidas são as células de campo livres nas duas últimas linhas.
