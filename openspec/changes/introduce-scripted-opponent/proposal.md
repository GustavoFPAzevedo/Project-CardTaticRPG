# Proposal

## Why

A partida ainda não possui uma disputa completa por turnos: após posicionar a feiticeira, o jogo não possui um oponente ativo nem uma forma explícita de encerrar o turno do jogador. Esta mudança introduz um ciclo mínimo e previsível, permitindo validar posicionamento, distribuição e ações básicas em uma batalha contra um oponente scriptado.

## What Changes

- Posicionar imediatamente o feiticeiro do oponente na célula visível `15,3` após o posicionamento inicial da feiticeira do jogador.
- Distribuir uma etapa scriptada de posicionamento e compra ao oponente.
- Adicionar uma opção visual de fim de turno à direita da mão do jogador.
- Introduzir um contador global de turnos no topo central da tela.
- Separar explicitamente os estados do turno do jogador e do turno do oponente.
- Bloquear todas as entradas de jogo enquanto o turno do oponente está ativo.
- Fazer o primeiro turno do oponente posicionar a carta mais à esquerda da mão à esquerda do feiticeiro, comprar uma carta e posicioná-la à direita do feiticeiro.
- Fazer turnos futuros do oponente esperar aproximadamente um segundo e encerrar sem ações scriptadas adicionais.
- Mover o seletor para cada alvo observado das ações do oponente e manter a câmera seguindo essa seleção.

## Capabilities

### New Capabilities

- `scripted-opponent-turn`: Coordenar o posicionamento inicial, as ações scriptadas e a passagem de turnos do oponente.
- `battle-turn-ui`: Exibir o controle de fim de turno e o contador global de turnos sem permitir ações fora do turno ativo.

### Modified Capabilities

- Nenhuma.

## Impact

- Estados de interface e controle da partida em `src/estados_interface.py` e `src/interface.py`.
- Loop principal em `main.py` para atualizar temporização baseada em frames ou tempo do turno do oponente.
- Renderização em `src/componentes_interface.py` e representação da seleção em `src/interface.py`.
- Testes focados em `tests/test_interface.py` e `tests/test_main.py`.
- Nenhuma alteração em inteligência não scriptada, interação com o mapa além do script definido ou criação dos baralhos existentes.
