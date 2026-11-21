# Design

## Context

Consulte `proposal.md` para a motivação. O projeto já possui estados de turno, script do oponente, seleção única de entidades/células e contadores de energia com máximo implícito de 6. As invocações armazenam HP máximo, ataque, defesa e movimento, mas ainda não armazenam HP atual separado.

## Goals / Non-Goals

**Goals:**

- Inserir uma fase de batalha antes da mudança de turno.
- Resolver ataques e contra-ataques automáticos adjacentes.
- Escolher aleatoriamente entre alvos válidos numerados.
- Eliminar invocações em 0 de HP e impedir contra-ataques subsequentes.
- Recarregar a energia do lado que inicia cada turno em 5 até o máximo 10.

**Non-Goals:**

- Implementar alcance diferente de 1.
- Implementar bônus de terreno, equipamentos ou habilidades especiais.
- Implementar vitória ou derrota além das regras já descritas fora desta mudança.
- Permitir que o jogador escolha manualmente um alvo durante a batalha.

## Decisions

- **HP atual separado do HP máximo:** adicionar um atributo de HP atual a cada invocação, inicializado com o HP máximo na criação. Renderização e dano passarão a usar o HP atual.
- **Estado de batalha dedicado:** adicionar `EstadoBatalha` ao modelo State. Ele receberá o dono do turno encerrado e processará uma fila de invocações vigentes.
- **Ordem determinística das criaturas:** percorrer o campo por índice de linha e coluna, preservando uma ordem estável de batalha por posição.
- **Alvos e sorteio:** identificar apenas invocações adversárias ortogonalmente adjacentes e numerá-las; `random.choice` escolherá o alvo entre os índices.
- **Fórmula de dano:** usar `dano = max(0, ataque - defesa)` para evitar cura ou HP negativo. Um dano zerado não altera o HP do receptor.
- **Ataque em duas etapas:** após preparar o atacante e o alvo, executar o ataque inicial, observar, e só então verificar sobrevivência do receptor antes de executar o contra-ataque.
- **Eliminações:** remover imediatamente do grid uma invocação com HP atual menor ou igual a zero e limpar sua célula. Se o receptor morrer, o atacante não recebe contra-ataque.
- **Temporização:** reutilizar 60 frames em 60 FPS para preparação e observação de cada ação automática, já usada pelas ações oponentes.
- **Recarga:** ao iniciar o turno do jogador ou oponente, somar 5 ao contador correspondente e limitar a 10.
- **Fim de turno visual:** renomear `fim_turno` para `Batalhar` na UI e mantê-lo selecionável apenas no turno do jogador.

## Risks / Trade-offs

- [Uma batalha pode durar muitos ataques] → Processar uma fila finita e manter apenas invocações sobreviventes.
- [Eliminação simultânea pode depender da ordem] → Executar ataque inicial e contra-ataque antes de avançar; invocação eliminada no ataque inicial não contra-ataca.
- [Dano com defesa maior que ataque] → Tratar como dano zero, preservando HP atual.
- [Sorteio pode dificultar testes] → Permitir patch de `random.choice` nos testes e sempre manter uma lista numerada real.
- [A energia do oponente ainda não era recarregada] → Somar 2 ao entrar no turno do oponente e ao voltar ao turno do jogador.

## Migration Plan

Não há persistência envolvida. Ao confirmar `Batalhar`, o fluxo atual deve entrar no estado de batalha antes da transição existente para o turno do oponente. Ao encerrar o turno scriptado do oponente, a batalha deve resolver as criaturas oponentes antes da transição existente de volta ao jogador.
