# Proposal

## Why

Os feiticeiros são atualmente desenhados como marcadores de mapa, não como entidades de combate; por isso, não possuem vida nem podem ser alvos das invocações. A partida também não tem estados terminais que representem vitória ou derrota quando um feiticeiro é eliminado.

## What Changes

- Transformar `torre` em uma subclasse de `invocação`, com 20 pontos de vida e movimento, ataque e defesa iguais a zero.
- Representar os feiticeiros do jogador e do oponente no campo como combatentes, sujeitos às regras existentes de seleção de alvos e resolução de batalha.
- Ao eliminar o feiticeiro do jogador, encerrar a partida em derrota; ao eliminar o do oponente, encerrá-la em vitória.
- Introduzir apresentação visível de vitória/derrota e bloquear ações de jogo e avanço de turnos após o resultado.

## Capabilities

### New Capabilities

- `wizard-combatants`: representa os feiticeiros como invocações presentes e elegíveis para combate no campo.
- `match-outcomes`: define os resultados terminais da partida, sua apresentação e o bloqueio do jogo após a vitória ou derrota.

### Modified Capabilities

Nenhuma. O inventário OpenSpec do projeto não contém specs principais.

## Impact

- `src/torre.py`: herança e atributos de combate do feiticeiro.
- `src/interface.py` e `src/estados_interface.py`: posicionamento dos combatentes, remoção e transições para estados terminais.
- `src/componentes_interface.py`: apresentação dos feiticeiros e do resultado final.
- `tests/test_interface.py`: cobertura de atributos, combate, eliminação e bloqueio após o resultado.
- `README.md`: documentação das regras e dos resultados da partida.
