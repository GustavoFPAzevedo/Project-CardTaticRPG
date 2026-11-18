# Proposal

## Why

Durante o posicionamento, o seletor pode ficar preso quando a célula imediatamente adjacente está bloqueada, mesmo existindo uma célula válida logo adiante. Isso impede a navegação por teclado em situações em que o jogador deveria conseguir contornar o obstáculo.

## What Changes

- Fazer com que `W`, `A`, `S` e `D` avancem o seletor até a primeira célula válida naquela direção quando uma ou mais células intermediárias estiverem bloqueadas.
- Aplicar o comportamento em todos os modos de posicionamento no mapa: posição inicial da feiticeira, invocação e movimento de cartas em campo.
- Preservar os critérios de validade, alcance, limites do mapa e confirmação próprios de cada modo; o salto não torna células bloqueadas selecionáveis.

## Capabilities

### New Capabilities
- `map-cell-navigation`: navegação direcional do seletor até a célula válida mais próxima em cada modo de posicionamento.

### Modified Capabilities

## Impact

- Código: navegação dos estados de posicionamento em `src/estados_interface.py` e regras de elegibilidade existentes em `src/interface.py`.
- Testes: `tests/test_interface.py`, cobrindo obstáculos consecutivos, limites do mapa, elegibilidade por modo e preservação do fluxo de confirmação.
- Não requer mudanças em APIs externas nem novas dependências.
