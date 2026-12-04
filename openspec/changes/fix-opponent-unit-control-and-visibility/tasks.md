# Tasks

## 1. Controle de propriedade

- [x] 1.1 Bloquear o início e a confirmação de movimento manual para invocações que não pertençam ao jogador; testar rejeição sem mudança de célula ou gasto de energia e preservar o movimento de unidades próprias, além de atualizar a orientação de movimento no `README.md`.

## 2. Marcadores de equipe

- [x] 2.1 Criar a componente reutilizável de contorno e integrá-la ao desenho das células ocupadas, com verde RGB (0, 255, 0) para o jogador e vermelho RGB (255, 0, 0) para o oponente; testar ambos os lados, contorno sem preenchimento e atualização após movimento/eliminação, e documentar o marcador e a futura integração com assets via `compGrafica` no `README.md`.

## 3. Observação da mão do oponente

- [x] 3.1 Mostrar a mão revelada durante compras automatizadas e a seleção da carta a invocar, mantendo o destaque da carta escolhida e ocultando faces nas demais ações e ao fim do turno; testar compra, seleção, ações sem carta e encerramento, e atualizar o `README.md`.

## 4. Integração

- [x] 4.1 Executar `python -m unittest discover`, `openspec validate fix-opponent-unit-control-and-visibility --strict` e `git diff --check`; confirmar que todos passam e que o fluxo existente de movimentos, compras e turnos permanece íntegro.
