# Design

## Context

Consulte `proposal.md` e as specs para o escopo e os comportamentos requeridos. Atualmente, `torre` não é instanciada e os feiticeiros são apenas células desenhadas separadamente da grade de invocações. A seleção de alvos e a resolução de ataques já operam sobre invocações armazenadas na grade e nos conjuntos de cada lado. Os estados atuais não representam um resultado terminal.

## Goals / Non-Goals

**Goals:**

- Integrar cada feiticeiro à estrutura de combate já usada pelas invocações.
- Encerrar a partida pelo estado correspondente quando um feiticeiro for eliminado.
- Manter o resultado visível e impedir que o estado de batalha ou o turno continue.

**Non-Goals:**

- Alterar dano, alcance, seleção de alvos ou atributos das outras cartas.
- Adicionar reinício da partida ou outras condições de vitória/derrota.

## Decisions

- **Reutilizar a representação de invocação:** fazer `torre` herdar de `invocação` e inicializar seus atributos com 20 HP, movimento 0, ataque 0 e defesa 0. Criar uma instância por lado, registrá-la no conjunto correspondente e na célula de campo; manter as referências às células para posicionamento e limites de invocação. Isso permite que o fluxo atual de batalha encontre feiticeiros como atacantes e alvos sem lógica paralela.
- **Identificar o lado pelo conjunto de combate:** usar a associação do feiticeiro ao conjunto do jogador ou do oponente antes de removê-lo para determinar derrota ou vitória. Ao eliminá-lo, limpar também sua posição de feiticeiro para que o marcador não permaneça no mapa.
- **Representar o fim com um estado terminal:** criar um estado dependente de resultado, seguindo o padrão State já usado pela partida. Ele não processa teclas de jogo nem avança turnos ou batalhas. A interface consulta esse resultado para desenhar o overlay de “Vitória” ou “Derrota”; a janela ainda pode ser fechada pelo fluxo normal do programa.
- **Reaproveitar o renderizador de texto existente:** desenhar o resultado como overlay na tela já composta, sem criar um componente de interface independente para uma única mensagem. Ajustar o desenho da célula do feiticeiro para mostrar o combatente sem sobrepor indevidamente o marcador existente.

## Risks / Trade-offs

- [Um feiticeiro com ataque 0 ainda pode iniciar uma batalha e receber o contra-ataque] → Manter o comportamento, pois a spec o inclui como atacante; seu ataque causa 0 de dano e o contra-ataque segue as regras normais.
- [A referência à célula pode continuar desenhando um feiticeiro eliminado] → Limpar a referência correspondente junto com sua remoção da grade e dos conjuntos de combate.
- [Uma transição terminal durante a resolução pode deixar etapas de batalha pendentes] → O estado terminal substitui o estado atual e não avança; verificar que nenhuma ação ou mudança de turno ocorre depois da eliminação.

## Migration Plan

Não há dados persistidos para migrar. A reversão consiste em remover as instâncias de feiticeiro da grade e dos conjuntos e restaurar a representação anterior por marcadores.
