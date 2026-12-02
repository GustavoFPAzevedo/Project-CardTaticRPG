# Tasks

## 1. Alcance e observador de combate

- [x] 1.1 Generalizar a busca de movimento para calcular alcance e custos de rota a partir de qualquer combatente, preservando terreno, diagonais e bloqueios; verificar os testes atuais do jogador e adicionar casos de avanço parcial que reduz a rota sem alcançar o alvo e de ausência de progresso legal.
- [x] 1.2 Implementar a observação de alvos, destinos de ataque e prioridades de avanço com desempate aleatório; verificar seleção da feiticeira ou alvo mais próximo, progresso parcial, bloqueio das quatro células adjacentes, ausência de avanço legal, revalidação após mudanças no campo e descarte dos dados ao fim do turno.

## 2. Avaliação de situação e políticas

- [x] 2.1 Calcular pontuação apenas no início do turno, incluindo os feiticeiros nas contagens, selecionar os estados defensivo/neutro/ofensivo e executar a compra obrigatória antes das políticas; verificar limites de pontuação, remoção de pontos temporários, estabilidade intraturno e compra sem energia ou com baralho vazio.
- [x] 2.2 Implementar as políticas de compras estratégicas e quantidade de invocações, com probabilidades e limites de energia/campo definidos; verificar cada distribuição com aleatoriedade controlada e documentar pontuação, probabilidades e limites no README.

## 3. Ações adaptativas do turno

- [x] 3.1 Substituir o posicionamento scriptado por invocações aleatórias nas células válidas ao redor do feiticeiro oponente e aplicar o avanço alternativo quando a área estiver cheia; verificar mão, campo, energia, seleção observável e a atualização correspondente do README.
- [x] 3.2 Implementar avanços posteriores por política, seleção da unidade que exige menos movimentos, custos de energia, probabilidades de alvo e observação visual; verificar limites de tentativas, empates, ausência de movimento legal, limpeza da observação, início da batalha normal e documentação no README.

## 4. Integração

- [x] 4.1 Executar `python -m unittest discover`, `openspec validate add-adaptive-opponent-decision-tree --strict` e `git diff --check`; confirmar que todos passam e que o fluxo de turnos anterior continua íntegro.
