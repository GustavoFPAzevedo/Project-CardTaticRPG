# Proposal

## Why

Movimentos, seleções e ataques não têm respostas sonoras consistentes, e os atrasos que cadenciam a entrada e as ações do jogo estão distribuídos entre diferentes componentes. Observadores de feedback e um scheduler central tornarão as ações perceptíveis e manterão seus intervalos coordenados sem alterar a cadência atual.

## What Changes

- Adicionar feedback sonoro para movimentos, confirmações de seleção e ataques usando `assets/SFX/move_Tic.wav`, `assets/SFX/select_Tic.wav` e `assets/SFX/atk_Tic.wav`, respectivamente.
- Reproduzir o som de movimento uma vez por célula percorrida pelo seletor ou por uma unidade em campo; tocar o som de seleção apenas quando `Enter` confirmar ou ativar uma ação válida; tocar o som de ataque uma vez quando cada ataque ou contra-ataque começar a aplicar dano.
- Sinalizar cada combate com um destaque visual sequencial: primeiro a unidade atacante e depois a unidade atacada, usando a cor de sua equipe. Cada destaque dura metade do intervalo da ação, sem acrescentar espera ao combate.
- Centralizar no scheduler os atrasos existentes de movimento/repetição do teclado, ações do oponente e fases de batalha, preservando a cadência atual de 12/7/60/30 frames a 60 FPS.

## Capabilities

### New Capabilities
- `action-feedback`: respostas sonoras a movimentos, seleções e ataques, além do destaque sequencial das unidades envolvidas no combate.
- `action-timing`: coordenação central dos intervalos entre ações já existentes.

### Modified Capabilities

Nenhuma.

## Impact

- Código relacionado: `src/entrada_teclado.py`, `src/estados_interface.py`, `src/interface.py`, `src/componentes_interface.py` e inicialização de áudio em `main.py`; poderão ser adicionados componentes de observação e scheduler.
- Assets de áudio fornecidos em `assets/SFX/`; testes unitários de entrada, combate, feedback e temporização.
- A repetição normal do movimento continua em 12 frames; a repetição rápida começa após 60 frames sem outra entrada e repete a cada 7 frames. A cadência automatizada existente permanece em intervalos de 60 frames, com 30 frames antes do contra-ataque.
