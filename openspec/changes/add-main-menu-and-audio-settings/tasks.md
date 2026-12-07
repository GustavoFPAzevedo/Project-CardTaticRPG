# Tasks

## 1. Fluxo inicial e encerramento

- [x] 1.1 Criar o estado de menu inicial e sua transição para o posicionamento inicial já existente, mantendo a distribuição de cartas condicionada à confirmação válida da feiticeira; verificar com testes que a partida não começa antes da opção iniciar e que o fluxo de abertura permanece intacto.
- [x] 1.2 Encaminhar solicitações de sair dos menus ao loop principal sem chamar o encerramento do Pygame dentro dos estados; verificar que sair pelo menu inicial encerra a aplicação e que o evento normal de fechar a janela continua funcionando em `tests/test_main.py`.

## 2. Apresentação e navegação dos menus

- [x] 2.1 Criar a componente de desenho dos menus inicial, configurações e pop-up, com título de 72 px na posição definida, opções iniciais alinhadas horizontalmente, foco visível e geometria responsiva; verificar textos, alinhamentos e redimensionamento em testes de desenho.
- [x] 2.2 Integrar o foco das opções à seleção acompanhada por `EntradaTeclado`; verificar navegação por WASD e `Enter`, ausência de dependência do mouse e repetição de tecla sem regressões nos testes de teclado.

## 3. Volume e configurações

- [x] 3.1 Adicionar ao observador de áudio a aplicação do volume mestre aos efeitos carregados, com 100% como padrão e níveis de 100%, 75%, 50%, 25% e 0%; verificar aplicação uniforme, silêncio em 0% e valores com testes de `ObservadorAudio`.
- [x] 3.2 Implementar a tela de configurações com slider de cinco posições e opção voltar, acessível pelo menu inicial e pelo pop-up da partida; verificar ajuste ao vivo, persistência durante navegação na sessão e retorno ao menu correto em testes de interface.

## 4. Menu pop-up da partida

- [x] 4.1 Abrir o pop-up com `Esc` apenas no turno principal normal do jogador quando não houver invocação em seleção para movimento; oferecer configurações e sair, fechar com `Esc` e restaurar seleção/HUD ao retomar. Verificar também que `Esc` continua cancelando posicionamento ou movimento sem abrir o pop-up.

## 5. Verificação integrada

- [x] 5.1 Executar `python -m unittest discover -s tests` e `openspec validate add-main-menu-and-audio-settings --strict`; confirmar que a suíte completa e todos os artefatos passam sem avisos.
