# Tasks

## 1. Correção da contagem e transição de turnos

- [x] 1.1 Alterar a confirmação da feiticeira do jogador para distribuir as mãos e iniciar diretamente o turno `1` do jogador sem entrar no turno do oponente; verificar por testes que o contador começa em `1`.
- [x] 1.2 Posicionar o feiticeiro do oponente durante a preparação inicial sem incrementar o contador ou bloquear o turno do jogador; verificar a posição `15,3` e o estado ativo do turno do jogador.
- [x] 1.3 Fazer o fim do turno do jogador iniciar o turno do oponente como turno `2` e o encerramento posterior avançar corretamente ao próximo turno do jogador; verificar testes de transição.

## 2. Máquina temporal das ações do oponente

- [x] 2.1 Transformar `EstadoTurnoOponente` em uma sequência de preparação, execução e observação com 60 frames por segundo; verificar 1 segundo antes e depois em testes por avanço de frames.
- [x] 2.2 Implementar a primeira ação como preparação da carta mais à esquerda, execução no destino esquerdo e observação na célula; verificar mão, campo e seleção em cada fase.
- [x] 2.3 Implementar a compra como preparação no baralho, execução de remoção do topo e observação antes do posicionamento; verificar quantidade do baralho e permanência do seletor no alvo.
- [x] 2.4 Implementar o posicionamento à direita como preparação, execução e observação de 1 segundo; verificar campo, mão do oponente e encerramento do turno depois da observação.

## 3. Ações futuras e observação da seleção

- [x] 3.1 Aplicar preparação e observação vazias de 1 segundo nos turnos futuros do oponente sem alterar cartas, baralho, campo ou energia; verificar ausência de ações futuras.
- [x] 3.2 Garantir que o seletor e a câmera acompanhem o feiticeiro, carta, baralho e células usadas em cada fase sem permitir entradas do jogador; verificar bloqueio de teclas e visibilidade.

## 4. Testes, documentação e validação

- [x] 4.1 Atualizar os testes existentes e adicionar casos focados para turno inicial `1`, contador sem incrementos por posicionamento e delays de 60 frames antes e depois das ações; executar `python -m unittest discover`.
- [x] 4.2 Atualizar o `README.md` explicando que posicionamentos não contam como turnos e que ações do oponente têm meio segundo de preparação e observação; revisar os controles.
- [x] 4.3 Executar `openspec validate correct-opponent-turn-flow-and-delays --strict` e `git diff --check`; confirmar que os artefatos estão válidos.
