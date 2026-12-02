# Proposal

## Why

O oponente atual segue uma sequência fixa no primeiro turno e não toma decisões estratégicas nos turnos seguintes. Uma máquina de estados com avaliação de situação e observação de combate permitirá que ele adapte compras, invocações e avanços à posição e à vida dos combatentes, mantendo as escolhas observáveis e limitadas ao turno do oponente.

## What Changes

- Substituir as ações scriptadas do oponente por um ciclo de decisão executado em sua máquina de estados a cada turno, preservando o posicionamento inicial do feiticeiro e a fase de batalha existente.
- Avaliar a situação uma única vez no início do turno, calcular uma pontuação temporária e selecionar uma estratégia defensiva, neutra ou ofensiva; a estratégia permanece fixa até o próximo turno do oponente.
- Aplicar as regras de compra, invocação e avanço específicas de cada estratégia, com as probabilidades, limites de energia e quantidades de invocações definidos.
- Adicionar um observador de combate que identifica alvos e permite avanços parciais para células alcançáveis que reduzam a distância até uma célula de ataque; não avançar se as quatro células de ataque estiverem bloqueadas ou não houver movimento legal que aproxime a unidade; descartar as observações ao fim do turno.
- Manter a compra obrigatória de uma invocação quando a mão não contém nenhuma, antes das decisões específicas da estratégia, se houver energia e cartas disponíveis.
- Usar o limite ofensivo de pontuação menor que `1` (neutro `1–4`, defensivo `5` ou mais), limitar compras estratégicas a `min(escolha, piso(energia atual / 2))` e contar o feiticeiro nos limites de invocações em campo.
- Preservar a observação visual das ações pelo seletor/câmera e os intervalos já usados pelo turno do oponente; após as decisões, iniciar normalmente a fase de batalha.

## Capabilities

### New Capabilities

- `adaptive-opponent-strategy`: Avaliar a situação no início do turno, escolher e manter uma estratégia, e executar as decisões de compra, invocação e avanço correspondentes.
- `opponent-combat-observation`: Identificar alvos do jogador e determinar avanços possíveis e alcançáveis para as invocações do oponente.

### Modified Capabilities

Nenhuma. O projeto não possui especificações principais existentes.

## Impact

- `src/estados_interface.py` e `src/interface.py`: ciclo de estados, início do turno, decisões, compras, invocações e avanços do oponente.
- `src/interface.py`: reutilização do cálculo de alcance de movimento e integração com seleção, câmera e batalha já existentes.
- `tests/test_interface.py`: cobertura de pontuação, permanência da estratégia durante o turno, probabilidades/limites, observação de alvos, rotas e regressões do fluxo.
- `README.md`: documentação das estratégias adaptativas e dos limites de comportamento.
