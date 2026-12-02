# Proposal

## Why

Durante uma batalha, o ataque inicial e o contra-ataque são aplicados na mesma atualização, sem intervalo visual entre eles. A navegação também repete movimentos a cada 7 frames desde o início da tecla segurada, sem um intervalo de acomodação entre novas posições do seletor.

## What Changes

- Inserir um intervalo de 0,5 segundo entre o ataque inicial e o contra-ataque; manter a preparação e a observação atuais de 1 segundo e só contra-atacar se o alvo sobreviver.
- Aplicar um intervalo de 1/5 de segundo (12 frames a 60 FPS) entre todos os movimentos bem-sucedidos do seletor, incluindo toques separados; movimentos recebidos durante esse intervalo não são enfileirados.
- Preservar o movimento inicial imediato quando não houver intervalo pendente e, após 1 segundo contínuo de tecla de movimento pressionada, retomar a repetição atual de 7 frames.
- Reiniciar a contagem para o modo rápido quando outra entrada de teclado ocorrer; as teclas de movimento que continuarem pressionadas podem reativar a repetição rápida após mais 1 segundo.

## Capabilities

### New Capabilities

- `battle-action-timing`: Define a separação temporal visível entre ataque inicial e contra-ataque.
- `movement-input-timing`: Define o intervalo entre mudanças de posição e a aceleração de teclas de movimento mantidas.

### Modified Capabilities

Nenhuma. O inventário OpenSpec do projeto não contém specs principais; as capabilities acima serão registradas como novas.

## Impact

- `src/estados_interface.py` e `src/interface.py`: separar temporalmente ataque e contra-ataque na fase de batalha.
- `src/entrada_teclado.py`: controlar intervalo entre movimentos, duração da pressão e repetição acelerada.
- `tests/test_interface.py` e `tests/test_main.py`: cobrir temporização de batalha, cadência, interrupções e liberação das teclas.
- `README.md`: documentar os novos intervalos e o comportamento de teclas mantidas.
