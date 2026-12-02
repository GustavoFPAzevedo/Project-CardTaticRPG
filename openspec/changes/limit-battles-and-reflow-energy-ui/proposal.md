# Proposal

## Why

A fase de batalha pode selecionar repetidamente as mesmas invocações do dono do turno enquanto sobrevivem, fazendo com que ataquem mais de uma vez na mesma fase. Além disso, os dez indicadores de energia são exibidos em uma única linha que ultrapassa o espaço do painel e da tela.

## What Changes

- Limitar cada invocação do dono do turno a iniciar no máximo uma batalha por fase, preservando a ordem de campo.
- Permitir que uma invocação adversária participe como alvo de várias batalhas; cada contra-ataque integra a batalha que o provocou.
- Exibir os dez indicadores de energia em duas linhas de cinco dentro do painel de cada lado.
- Manter os valores, a recarga e o máximo de energia existentes; a mudança de energia é somente de apresentação.

## Capabilities

### New Capabilities

- `automatic-battle-phase`: Define o limite de ataques das invocações do dono do turno e a reutilização de alvos.
- `energy-indicator-layout`: Define a disposição dos indicadores de energia em duas linhas de cinco.

### Modified Capabilities

Nenhuma. O inventário OpenSpec do projeto não contém specs principais; as capabilities acima serão registradas como novas.

## Impact

- `src/interface.py` e `src/estados_interface.py`: limitar os ataques das invocações do dono do turno sem impedir que um alvo adversário participe de outras batalhas, preservando atrasos e resolução dos combates.
- `src/componentes_interface.py`: desenhar os indicadores em duas linhas de cinco.
- `tests/test_interface.py`: cobrir o limite de participação e a disposição dos indicadores.
- `README.md`: documentar as regras de participação na batalha e apresentação das energias.
