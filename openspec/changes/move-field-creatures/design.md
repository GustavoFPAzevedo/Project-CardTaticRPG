# Design

## Context

Consulte [proposal.md](./proposal.md) para motivação e [specs/field-unit-movement/spec.md](./specs/field-unit-movement/spec.md) para o contrato observável. A interface já mantém as cartas posicionadas em `mapa.grid_cartas`, valida células durante o posicionamento e possui um estado de posicionamento de invocação com navegação, confirmação e cancelamento. O mapa também recebe um conjunto de coordenadas válidas para destaque.

## Goals / Non-Goals

**Goals:**
- Reutilizar a fase de posicionamento existente sem adicionar outra implementação de estado.
- Calcular destinos alcançáveis e destacar apenas células que podem ser ocupadas por um caminho válido.
- Manter a carta e a energia consistentes ao confirmar ou cancelar uma movimentação.

**Non-Goals:**
- Criar novos estados de interface, comportamento de IA, combate ou regras de turno.
- Permitir movimento de cartas sem atributo de movimento positivo.

## Decisions

### Generalizar o estado de posicionamento existente

Generalizar o estado atualmente dedicado ao posicionamento de invocações para representar tanto a colocação quanto o movimento de uma entidade no mapa. O estado mantém a entidade e a célula de origem e delega a validação e confirmação de acordo com a operação. O tipo pode receber nome genérico, mas não será criada uma segunda classe de estado.

Alternativa considerada: implementar um estado separado para movimento. Rejeitada porque isso contraria o escopo explícito e duplica navegação, confirmação e cancelamento já existentes.

### Usar busca de caminhos com custos por passo

Tratar o mapa como grafo: passos ortogonais custam 1, diagonais custam 2, e o limite é o atributo de movimento. Uma busca de menor custo encontra todos os destinos livres dentro do orçamento e também permite contornar obstáculos quando outro trajeto válido existir.

Terreno diferente de `campo`, células ocupadas por cartas e a célula da feiticeira bloqueiam a entrada. Para um passo diagonal, verificar os dois vizinhos ortogonais adjacentes: permitir o passo se pelo menos um estiver livre e bloqueá-lo se ambos estiverem bloqueados. A origem da carta é tratada como livre para a busca, pois será desocupada na confirmação.

Alternativa considerada: usar apenas distância Manhattan e validar o destino. Rejeitada porque não detecta caminhos cortados por obstáculos e não satisfaz o destaque de destinos alcançáveis por trajetos livres.

### Confirmar o movimento como uma operação atômica

Na confirmação, revalidar destino, caminho e energia; então transferir a mesma referência da carta da célula de origem para a célula de destino e descontar uma energia. Durante a seleção, manter a carta na origem. No cancelamento, descartar a seleção temporária sem alterar o mapa ou a energia.

Alternativa considerada: remover a carta da origem ao entrar na fase de posicionamento. Rejeitada porque cancelamento e destinos inválidos exigiriam restaurar ocupação e seleção em múltiplos caminhos de erro.

## Risks / Trade-offs

- [O mapa usa coordenadas em uma grade e ocupação em um vetor paralelo] → Converter coordenadas em índice em um ponto consistente e testar bordas, obstáculos, diagonais e caminhos alternativos.
- [O mapa pode mudar enquanto a fase de escolha está ativa] → Revalidar destino, trajeto e energia no `Enter`, sem confiar apenas no conjunto usado para o destaque.
- [A origem da carta aparece ocupada durante a busca] → Tratá-la explicitamente como transitável para encontrar caminhos que passem pelo espaço que será liberado.
- [O custo diagonal e o bloqueio de cantos são regras específicas] → Cobrir diagonais livres, bloqueio por dois vizinhos ocupados e permissão quando um caminho ortogonal adjacente está livre.
