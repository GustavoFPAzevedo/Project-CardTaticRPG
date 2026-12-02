# Tasks

## 1. Limitar ataques do dono do turno

- [x] 1.1 Rastrear na instância de `EstadoBatalha` somente as invocações do dono do turno que já iniciaram uma batalha; manter alvos adversários elegíveis enquanto estiverem no campo e verificar preservação da ordem e dos atrasos.
- [x] 1.2 Adicionar testes para impedir um segundo ataque da mesma invocação e permitir que um alvo sobrevivente enfrente vários atacantes e contra-ataque em cada batalha; executar os testes focados de batalha.
- [x] 1.3 Atualizar o README para explicar que cada invocação do dono do turno ataca no máximo uma vez por fase, enquanto um alvo adversário pode participar de várias batalhas; conferir a documentação atualizada.

## 2. Reorganizar indicadores de energia

- [x] 2.1 Desenhar os dez indicadores em duas linhas de cinco dentro do painel, preservando preenchimento e escala; verificar posições e limites do painel com teste de renderização.
- [x] 2.2 Atualizar o README para documentar a disposição 2×5 dos indicadores; conferir a documentação atualizada.

## 3. Validar integração

- [x] 3.1 Executar `python -m unittest discover`, `openspec validate limit-battles-and-reflow-energy-ui --strict` e `git diff --check`; confirmar que todos passam.
