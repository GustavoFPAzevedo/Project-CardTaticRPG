# Proposal

## Why

A infantaria do oponente nem sempre prioriza a aproximação da feiticeira do jogador e uma unidade pode ser selecionada novamente após alcançar uma posição de combate no mesmo turno. Além disso, a capacidade e a recuperação de energia precisam aumentar, e o foco da câmera deve acompanhar o dono do turno.

## What Changes

- Priorizar ao menos duas ações de movimento da infantaria em direção à feiticeira quando houver pelo menos duas unidades móveis na infantaria e o orçamento de movimento já sorteado tiver duas ou mais ações; não aumentar o orçamento de movimento.
- Impedir que uma unidade do oponente que tenha alcançado uma posição de combate seja movida novamente naquele turno.
- Elevar para 12 o máximo de energia de cada lado e recuperar 6 energias no começo de cada turno, preservando as distribuições atuais da IA e aplicando a regra de saque de 9/10 energias também quando houver 11 ou 12 disponíveis.
- Centralizar a câmera no feiticeiro do oponente no começo do turno dele e na feiticeira do jogador no começo do turno dela.

## Capabilities

### New Capabilities

- `opponent-tactics`: priorização de aproximação da infantaria e controle de unidades que já alcançaram posição de combate no turno.
- `energy-management`: capacidade máxima, recuperação de energia, indicadores e compatibilidade da estratégia de saques com 11 ou 12 energias.
- `turn-camera-focus`: foco da câmera no feiticeiro correspondente ao dono de cada turno.

### Modified Capabilities

Nenhuma. O inventário OpenSpec não possui specs existentes; esta mudança introduz capabilities para os novos contratos.

## Impact

- Estratégias e ações da IA em `src/estados_interface.py` e `src/interface.py`.
- Inicialização, recuperação e exibição de energia em `src/interface.py` e `src/componentes_interface.py`.
- Observação do foco da câmera no início dos turnos em `src/interface.py` e `src/observador_foco_mapa.py`.
- Testes em `tests/test_interface.py` e documentação em `README.md`.

Ficam fora do escopo desta mudança as propostas de menus e de terrenos/obstáculos anotadas em `revisando.txt`, assim como a regra adicional de manter unidades em alcance de combate até participarem de uma batalha.
