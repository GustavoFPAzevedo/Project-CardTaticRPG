# Proposal

## Why

O jogador consegue iniciar movimento com qualquer invocação no campo, inclusive as do oponente, e não há marcação visual que diferencie a equipe de cada unidade. Além disso, a mão do oponente fica oculta durante o turno automatizado, impedindo acompanhar compras e a carta escolhida para ser invocada.

## What Changes

- Restringir o movimento controlado pelo jogador às invocações que pertencem ao jogador, validando a propriedade tanto ao iniciar quanto ao confirmar o movimento.
- Adicionar uma componente visual reutilizável para desenhar contornos sem preenchimento nas células ocupadas, verdes para unidades do jogador e vermelhos para unidades do oponente.
- Exibir temporariamente a mão revelada do oponente durante compras automatizadas e ao selecionar uma carta para invocação, destacando a carta selecionada; ocultar novamente a mão fora dessas ações.

## Capabilities

### New Capabilities
- `field-unit-ownership-and-markers`: controle de movimento pelo dono da unidade e identificação visual da equipe no campo.
- `opponent-hand-observation`: apresentação temporária das cartas do oponente durante compras e seleção de invocações.

### Modified Capabilities
- Nenhuma. O projeto ainda não possui especificações de capacidades principais; estes comportamentos serão documentados como capacidades novas.

## Impact

- Código: `src/interface.py`, `src/componentes_interface.py` e possivelmente `src/compGrafica.py` para integrar a nova componente ao desenho do campo e ao fluxo de ações do oponente.
- Testes: `tests/test_interface.py`, cobrindo tentativas de mover unidades adversárias, contornos por equipe, revelação temporária da mão e destaque da carta em seleção.
- Documentação: atualizar `README.md` para descrever o controle de unidades e a visibilidade temporária da mão adversária.
