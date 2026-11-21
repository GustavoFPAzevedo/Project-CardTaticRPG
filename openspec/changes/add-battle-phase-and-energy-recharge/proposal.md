# Proposal

## Why

Os turnos já alternam entre jogador e oponente, mas ainda não resolvem combates automáticos nem reabastecem as energias ao iniciar um novo turno. Esta mudança completa o ciclo de turno ao fazer as invocações do lado encerrado atacar quando houver alvo adjacente e recarregar a energia do próximo turno.

## What Changes

- Renomear a opção visual de fim de turno para `Batalhar`.
- Ao confirmar `Batalhar`, iniciar uma fase de batalha automática antes de iniciar o turno do oponente.
- Ao encerrar o turno do oponente, iniciar outra fase de batalha para as invocações do oponente antes de retornar ao turno do jogador.
- Percorrer as invocações do dono do turno encerrado em ordem e atacar aleatoriamente uma das invocações adversárias válidas adjacentes.
- Considerar alcance de ataque como apenas as células laterais horizontal e vertical, sem diagonais.
- Aplicar dano igual a `ataque do atacante - defesa do receptor`, com dano mínimo zero; preservar dano positivo ou aplicar redução até pelo menos zero conforme decisão da implementação validada.
- Executar contra-ataque do receptor contra o atacante após o ataque inicial.
- Eliminar imediatamente uma invocação que atingir 0 de HP e impedir seu contra-ataque caso tenha sido eliminada pelo ataque inicial.
- Aplicar os mesmos delays automáticos já registrados de preparação e observação a cada ação da fase de batalha.
- Recarregar 5 energias no início de cada turno, sem ultrapassar o máximo de 10. No primeiro turno o jogador começa com 10 energias cheias (altere também no readme)

## Capabilities

### New Capabilities

- `automatic-battle-phase`: Coordenar ataques e contra-ataques automáticos das invocações ao encerrar cada turno.
- `turn-energy-recharge`: Recarregar energia dos dois lados no início de seus respectivos turnos até o limite máximo.

### Modified Capabilities

- Nenhuma.

## Impact

- Estado de turno e novo estado de batalha em `src/estados_interface.py`.
- Modelagem de HP atual, ataques, defesas e campo em `src/invocação.py` e `src/interface.py`.
- Seleção e temporização automática em `src/interface.py`.
- Contadores de energia em `src/elementos_interface.py` e renderização em `src/componentes_interface.py`.
- Testes em `tests/test_interface.py` e documentação em `README.md`.
