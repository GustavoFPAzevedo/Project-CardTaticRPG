# Tasks

## 1. Integrar feiticeiros ao combate

- [x] 1.1 Transformar `torre` em invocação com os atributos definidos e criar/registrar os feiticeiros do jogador e do oponente nas posições iniciais; adicionar testes para atributos, presença no campo e elegibilidade como atacante e alvo.
- [x] 1.2 Ajustar a renderização para mostrar cada feiticeiro sem duplicar o marcador, impedir que seja movido ou consuma energia e documentar seus atributos e participação no combate no README; verificar os testes de interface correspondentes.

## 2. Encerrar a partida com resultado visível

- [x] 2.1 Ao eliminar uma torre, transicionar para derrota ou vitória conforme o lado; adicionar testes para ambas as transições e para o bloqueio de ações, batalhas e avanços de turno após o resultado.
- [x] 2.2 Desenhar o overlay correspondente ao estado terminal, atualizar no README as condições de fim de partida e verificar a exibição de ambos os resultados nos testes.

## 3. Validar integração

- [x] 3.1 Executar `python -m unittest discover`, `openspec validate add-wizards-to-combat --strict` e `git diff --check`; confirmar que todos passam.
