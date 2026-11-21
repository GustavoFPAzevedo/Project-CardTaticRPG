# Proposal

## Why

O ciclo atual considera a confirmação da feiticeira do jogador como entrada no turno do oponente e executa o script sem observar os intervalos necessários entre a preparação e a conclusão de cada ação. Isso altera a contagem inicial da partida e não permite que o jogador acompanhe o alvo scriptado antes e depois da execução.

## What Changes

- Remover estados de posicionamento das feiticeiras da contagem de turnos.
- Fazer o posicionamento da feiticeira do jogador distribuir as mãos e colocar a partida no turno `1` do jogador.
- Fazer o posicionamento do oponente continuar fora da contagem e imediatamente prepará-lo para o primeiro turno depois que ambos os feiticeiros estiverem posicionados.
- Iniciar o turno do oponente somente pela opção de fim de turno do jogador após o turno `1`.
- Antes de cada ação do oponente, posicionar o seletor no alvo e aguardar 1 segundo sem alterar o jogo.
- Após a ação, manter o seletor no alvo por mais 1 segundo antes de executar a próxima etapa ou encerrar o turno.
- Aplicar esse mesmo esquema de delay ao posicionamento da carta à esquerda, à compra da carta e ao posicionamento à direita no primeiro turno; nos turnos futuros, aguardar meio segundo antes e depois de qualquer ação vazia apenas como observação antes da passagem de turno.

## Capabilities

### New Capabilities

- `opponent-turn-flow`: Controlar a ordem correta entre posicionamentos, turno inicial do jogador e turnos posteriores do oponente.
- `scripted-opponent-action-delay`: Executar cada ação scriptada do oponente com observação antes e depois da ação.

### Modified Capabilities

- Nenhuma.

## Impact

- Estados de posicionamento e turnos em `src/estados_interface.py`.
- Controle do script, da seleção e da temporização em `src/interface.py`.
- Loop de avanço por frames em `main.py`.
- Testes de posição inicial, contador, fim de turno e temporização em `tests/test_interface.py` e `tests/test_main.py`.
- Documentação de fluxo de turnos no `README.md`.
