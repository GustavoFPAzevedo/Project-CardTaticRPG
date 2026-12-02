# Design

## Context

Consulte `proposal.md` para a motivação e `specs/` para os contratos de comportamento. A fase já percorre o grid em ordem de linha e coluna, mas cada preparação reinicia essa busca; os contadores têm dez pontos e são desenhados pelo componente de recursos em uma linha.

## Goals / Non-Goals

**Goals:**

- Limitar a uma batalha por fase as invocações do dono do turno, sem limitar a reutilização dos alvos adversários.
- Preservar a ordem estável de varredura, a seleção aleatória de alvo e os atrasos existentes.
- Centralizar cinco indicadores em cada uma das duas linhas, respeitando a geometria escalável dos painéis.

**Non-Goals:**

- Alterar dano, defesa, contra-ataque, duração dos atrasos ou sequência de turnos.
- Alterar energia inicial, recarga, consumo ou limite máximo.
- Reorganizar outros elementos da interface ou mudar o sistema de estados existente.

## Decisions

- **Rastrear somente atacantes na instância da fase:** manter em `EstadoBatalha` o conjunto de invocações do dono do turno que já iniciaram uma batalha, passando-o ao controlador na preparação do próximo ataque. A instância é criada para cada fase, evitando que participações de um turno afetem outro. Alvos adversários não são registrados nesse conjunto. Alternativa considerada: armazenar o registro no controlador e limpá-lo nas transições; isso separaria o ciclo de vida do dado do estado que o possui e aumentaria o risco de estado residual.
- **Filtrar atacantes, não alvos:** a varredura mantém a ordem atual do grid e ignora apenas invocações do dono do turno que já atacaram. A seleção de alvos inclui qualquer adversário válido que ainda esteja no campo, inclusive um que já tenha sido alvo de outra batalha; se sobreviver, pode contra-atacar em cada combate. Alternativa considerada: marcar também os alvos como participantes impediria a reutilização solicitada.
- **Dispor os indicadores como grade fixa 2×5:** calcular coluna e linha a partir da posição do indicador, centralizar as cinco colunas horizontalmente no painel e manter os indicadores preenchidos conforme a energia atual. Usar escala e espaçamento existentes, distribuindo as linhas no espaço abaixo do título. Alternativa considerada: reduzir diâmetro e espaçamento para manter os dez indicadores em uma linha; isso não atenderia ao formato solicitado e continuaria comprimindo o painel.
- **Manter desenho na camada de apresentação:** limitar a mudança de layout a `ComponenteRecursos`; não é necessário introduzir outro estado, pois a disposição não possui comportamento dependente de estado.

## Risks / Trade-offs

- [Um atacante sobrevivente poderia ser selecionado novamente] → Registrar o atacante quando uma batalha é preparada e ignorá-lo nas buscas seguintes da mesma fase.
- [O registro de atacantes poderia vazar para outra fase] → Guardá-lo na instância de `EstadoBatalha`, criada novamente ao iniciar cada fase.
- [Telas menores podem reduzir o espaço dos indicadores] → Posicionar as linhas usando as dimensões do painel e a escala atual para mantê-las dentro de seus limites.

## Migration Plan

Não há dados persistidos nem migração. A alteração pode ser revertida sem afetar energia ou estado salvo.
