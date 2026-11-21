# Tasks

## 1. Modelo de combate das invocações

- [x] 1.1 Separar HP atual de HP máximo em `invocação`, inicializando o HP atual com o HP máximo e exibindo o HP atual nas informações da carta; verificar criação e renderização.
- [x] 1.2 Identificar invocações válidas pelas quatro células laterais e numerar os alvos adversários adjacentes; verificar diagonais excluídos e lista estável.
- [x] 1.3 Escolher aleatoriamente um dos alvos numerados e preparar o par atacante/receptor; verificar testes com seleção controlada.
- [x] 1.4 Aplicar dano `max(0, ataque - defesa)`, contra-ataque e eliminação em 0 de HP; verificar que receptor eliminado não contra-ataca e que atacante eliminado é removido.

## 2. Estado de batalha entre turnos

- [x] 2.1 Criar um estado de batalha que processe as invocações do dono do turno encerrado em ordem de campo; verificar que nenhuma ação é executada fora da fila.
- [x] 2.2 Renomear visualmente a opção de fim de turno para `Batalhar` e iniciá-la ao confirmar no turno do jogador; verificar seleção e transição.
- [x] 2.3 Fazer o fim do turno do oponente iniciar a fase de batalha das invocações oponentes antes de retornar ao turno do jogador; verificar ordem entre script, batalha e turno.
- [x] 2.4 Bloquear inputs do jogador durante a fase de batalha e usar 1 segundo de preparação e 1 segundo de observação em cada ação automática; verificar teclado e avanço por frames.
- [x] 2.5 Liberar células e impedir participação futura das invocações eliminadas; verificar grid e contagem de ataques subsequentes.

## 3. Recarga de energia

- [x] 3.1 Recarregar o contador do jogador em 5 ao iniciar seu turno, limitado a 10; verificar valores abaixo do máximo, próximos do máximo e no máximo.
- [x] 3.2 Recarregar o contador do oponente em 5 ao iniciar seu turno, limitado a 10; verificar os mesmos limites.
- [x] 3.3 Integrar recarga às transições de turno sem afetar gasto manual ou gasto por movimento; verificar regressões de energia.

## 4. Testes, documentação e validação

- [x] 4.1 Adicionar testes focados de alcance lateral, sorteio, dano, contra-ataque, eliminação e delays de batalha; executar `python -m unittest discover`.
- [x] 4.2 Atualizar o `README.md` com `Batalhar`, alcance lateral, ataque/contra-ataque, eliminação e recarga de 5 até 10; revisar os controles.
- [x] 4.3 Executar `openspec validate add-battle-phase-and-energy-recharge --strict` e `git diff --check`; confirmar que os artefatos estão válidos.
