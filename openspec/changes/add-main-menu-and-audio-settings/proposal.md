# Proposal

## Why

O jogo inicia diretamente na partida e não oferece uma forma clara de começar, acessar configurações ou sair pelo teclado. Um menu inicial e um menu de pausa acessíveis pelo seletor tornam o fluxo de entrada e saída mais claro; o controle de volume permite ajustar todos os efeitos sonoros sem interromper a partida.

## What Changes

- Adicionar um menu inicial com título centralizado, três opções horizontais para iniciar, abrir configurações e sair, navegáveis por teclado.
- Adicionar uma tela de configurações com controle global de volume em cinco níveis e opção de voltar.
- Adicionar um menu pop-up acessível por `Esc` durante o turno principal do jogador quando não houver uma invocação em seleção para movimento; oferecer configurações e saída, e permitir fechar o pop-up com `Esc`.
- Aplicar o volume escolhido a todos os efeitos sonoros carregados e permitir ajustar o volume ao vivo.
- Preservar o comportamento de cancelamento de posicionamento ou movimento já associado a `Esc`.

## Capabilities

### New Capabilities

- `game-menus`: fluxo do menu inicial, configurações, menu pop-up durante a partida e navegação por teclado.
- `audio-settings`: ajuste global do volume dos efeitos sonoros nos níveis de 100%, 75%, 50%, 25% e 0%.

### Modified Capabilities

Nenhuma.

## Impacto

- Inicialização e ciclo principal em `main.py`.
- Estados, foco e desenho da interface em `src/interface.py`, `src/estados_interface.py` e `src/componentes_interface.py`.
- Navegação de teclado em `src/entrada_teclado.py` e aplicação do volume em `src/observador_audio.py`.
- Testes de inicialização, estados, navegação e áudio em `tests/test_main.py`, `tests/test_interface.py` e `tests/test_observador_audio.py`.
- Não requer novas dependências.

## Premissas

- O volume é aplicado imediatamente e permanece durante a sessão atual; persistência entre execuções não foi solicitada.
- A opção de voltar nas configurações de partida retorna ao menu pop-up, enquanto `Esc` fecha o pop-up e devolve o controle à partida.
- `Esc` mantém o cancelamento existente quando uma invocação está em posicionamento ou movimento; o menu pop-up é acessível no estado normal do turno do jogador.
