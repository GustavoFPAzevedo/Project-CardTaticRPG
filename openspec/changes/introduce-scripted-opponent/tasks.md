# Tasks

## 1. Estrutura de turnos e estado do oponente

- [x] 1.1 Criar estados distintos para turno do jogador e turno do oponente e uma transição pós-posicionamento que distribua as mãos e entre diretamente no primeiro turno do oponente; verificar por testes que nenhuma entrada do jogador altera o jogo durante o estado do oponente.
- [x] 1.2 Representar a posição da feiticeira do oponente separadamente da feiticeira do jogador e posicioná-la na célula interna correspondente à célula exibida `15,3`; verificar seu valor e a renderização no campo.
- [x] 1.3 Implementar o bloqueio central de todas as entradas atuais durante o turno do oponente, mantendo Tab, Enter, teclas de movimento e fim de turno sem efeito; verificar os testes de rejeição de entrada.

## 2. Script do primeiro turno e turnos futuros

- [x] 2.1 Executar a etapa do primeiro turno que seleciona a carta mais à esquerda da mão do oponente e a coloca na célula à esquerda da feiticeira do oponente quando livre e válida; verificar mão, campo e seleção.
- [x] 2.2 Executar a segunda etapa que compra uma carta do topo do baralho do oponente e a coloca à direita da feiticeira quando livre e válida; verificar remoção do baralho, adição ao campo e ausência de efeitos adicionais.
- [x] 2.3 Encerrar o primeiro turno e iniciar o turno do jogador, além de fazer turnos futuros do oponente aguardarem aproximadamente um segundo e passar diretamente o controle ao jogador; verificar temporização e ausência de compra ou posicionamento futuro.

## 3. Interface de turnos e seleção observável

- [x] 3.1 Adicionar uma opção selecionável de fim de turno à direita da mão do jogador e permitir sua confirmação apenas no turno do jogador; verificar navegação e transição de turno.
- [x] 3.2 Adicionar um contador global centralizado no topo da tela, iniciando em `1`, incrementando em toda troca de turno e permanecendo visível com ou sem painéis da UI; verificar renderização e valor após cada transição.
- [x] 3.3 Fazer o script posicionar o seletor em cada alvo observado, reutilizando a atualização de seleção para acompanhar a câmera naturalmente; verificar que o feiticeiro, a carta e o destino scriptado ficam visíveis.
- [x] 3.4 Integrar o fim de turno à UI atual sem interferir em Tab, posicionamento de cartas ou movimento das criaturas; verificar regressões dos estados de partida e posicionamento existentes.

## 4. Testes, documentação e validação

- [x] 4.1 Atualizar os testes de interface e entrada para cobrir primeiro turno do oponente, turnos futuros, bloqueio de entradas, fim de turno e contador; executar `python -m unittest discover` e confirmar 0 falhas.
- [x] 4.2 Atualizar o `README.md` com coordenada do feiticeiro oponente, fluxo de turnos, fim de turno e contador; revisar a descrição de controles.
- [x] 4.3 Executar `openspec validate introduce-scripted-opponent --strict` e `git diff --check`; confirmar que a proposta e a implementação planejada estão válidas.
