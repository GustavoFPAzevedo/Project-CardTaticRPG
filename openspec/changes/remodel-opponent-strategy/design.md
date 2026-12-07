# Design

## Context

O fluxo do turno do oponente é agendado por `EstadoTurnoOponente` e obtém ações incrementalmente em `_proxima_acao_oponente`, no controlador. As políticas defensiva, neutra e ofensiva já são classes State em `estados_interface.py`. O cálculo de avanço já considera células de ataque, ocupação, terreno e custo de rota legal. Ver `proposal.md` para motivação e `specs/adaptive-opponent-strategy/spec.md` para os comportamentos exigidos.

## Goals / Non-Goals

**Goals:**
- Concentrar probabilidades e limites específicos de estratégia nos estados existentes.
- Representar o orçamento e as ações ainda pendentes como dados temporários do turno.
- Manter os papéis táticos de cada unidade entre turnos, atualizando-os quando houver baixas ou mudança de estratégia.
- Reutilizar o cálculo de caminho legal e o agendador de ações existentes.

**Non-Goals:**
- Alterar as regras de batalha, os limites de energia e mão, a interface de feedback ou os intervalos do agendador.
- Introduzir persistência fora da partida, novas dependências ou uma segunda implementação do cálculo de movimento.

## Decisions

### Manter políticas por estratégia no padrão State

Ampliar `EstadoEstrategiaOponente` e suas subclasses com as distribuições do orçamento, probabilidades de alocação saque/movimento e limites de infantaria. O controlador consulta o estado ativo, em vez de ramificar repetidamente por nome da estratégia. As regras comuns de execução e validação de ações permanecem no controlador.

**Alternativas consideradas:** centralizar todas as probabilidades em condicionais no controlador, o que duplicaria decisões de estratégia; criar uma hierarquia paralela de políticas, que repetiria o State já existente.

### Criar um plano de ações temporário por turno

No começo do turno, sortear uma vez o orçamento e a alocação de cada energia em contadores de saque e movimento. `EstadoTurnoOponente` continua coordenando as fases pelo agendador existente, e `_proxima_acao_oponente` consome os contadores conforme ações realmente executáveis. Sortear também uma única cota de invocações por turno e preservá-la caso seja necessário invocar entre saques para abrir espaço na mão; não sortear uma nova cota após cada compra. Se uma ação alocada não puder ser executada por falta de carta, espaço, alvo ou rota legal, não gastar sua energia nem convertê-la em outra categoria.

**Alternativas consideradas:** escolher cada decisão quando a ação ocorre, o que permitiria que mudanças de estado alterassem retroativamente o orçamento; substituir o fluxo por uma execução síncrona, que interromperia seleções, foco e delays já agendados.

### Preservar a identidade tática das unidades

Manter coleções de referências às instâncias das cartas para infantaria e defesa durante a partida, removendo referências a unidades eliminadas. Na primeira classificação, escolher primeiro como infantaria as unidades móveis com menor custo de rota legal até a feiticeira do jogador; desempatar pelas coordenadas do campo. Quando a estratégia mudar, reclassificar apenas as unidades necessárias para respeitar o novo limite: promover primeiro as reservas mais próximas e, ao reduzir o limite, reclassificar primeiro as infantarias mais distantes. Uma reserva designada para repor uma baixa só passa a integrar a infantaria quando alcança a formação.

**Alternativas consideradas:** escolher novamente todo o grupo a cada turno, o que faria as identidades oscilarem com posições e estratégia; classificar por atributos de ataque ou defesa, que não foram definidos como critério tático.

### Recalcular movimentos legais a cada ação

Para cada energia alocada a movimento, recalcular prioridades e destinos com as posições atuais. Reutilizar `_custos_movimento`, `_celulas_ataque_alvo` e `_calcular_avanco_oponente` ou extrair deles apenas a lógica comum necessária. Medir a formação e a proximidade de alvos pelo custo do caminho legal, não pela distância geométrica. Uma unidade que não tenha rota ou célula adjacente válida não gera uma ação executável.

**Alternativas consideradas:** planejar todos os destinos no início do turno, o que deixaria planos obsoletos após movimentos, invocações ou combates; introduzir um pathfinder paralelo, sujeito a divergências das regras do campo.

### Integrar baixas e reabastecimento aos papéis persistentes

Ao preparar o turno, comparar as unidades registradas com as ainda presentes no campo. Cada baixa da infantaria abre uma vaga; designar para ela uma unidade da defesa e priorizar seus movimentos alocados para aproximá-la da linha de frente. Antes de consumir cada movimento, reaplicar a prioridade especificada para alvos alcançáveis em um movimento completo. Se a estratégia defensiva estiver sem cartas e o grupo de defesa tiver menos de três unidades, reclassificar apenas as necessárias para completar a meta.

**Alternativas consideradas:** mudar papéis durante a fase de batalha, o que acoplaria a gestão tática ao controlador de combate; repor vagas na hora da morte, o que não permite executar movimentos até o turno automatizado seguinte.

### Preservar o fluxo observável de ações

Retornar no máximo uma ação executável por transição, como no fluxo atual. A execução continua passando pela seleção, câmera, observadores e agendador existentes. Compras e invocações intermediárias para liberar a mão usam as mesmas rotinas atuais; a etapa normal de batalha permanece após o encerramento do turno.

**Alternativas consideradas:** executar as ações do orçamento em lote, o que perderia o ritmo visual e os feedbacks existentes.

## Risks / Trade-offs

- [Papéis persistentes podem deixar de corresponder à estratégia após baixas ou mudança de estado] → reconciliar os grupos no início do turno e testar mudanças de estratégia, eliminações e reposições.
- [Terreno ou ocupação pode invalidar uma prioridade planejada] → recalcular após cada ação e não gastar energia quando não houver movimento legal.
- [O limite de mão pode intercalar compras e invocações] → manter uma única cota de invocações por turno e testar que a cota não é sorteada novamente.
- [Múltiplos critérios táticos podem competir por uma energia de movimento] → aplicar primeiro a prioridade de alvo alcançável em um movimento; depois reposições e formação/defesa, conforme os requisitos da spec.

## Migration Plan

Não há dados persistidos para migrar. Substituir no fluxo do oponente a compra obrigatória e as fases antigas de compras/avanços pelo plano temporário e pelas prioridades táticas, preservando a interface de ações agendadas. Reverter a alteração de código restaura o comportamento anterior; não há migração de dados a reverter.
