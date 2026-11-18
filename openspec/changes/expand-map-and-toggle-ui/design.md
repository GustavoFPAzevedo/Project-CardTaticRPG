# Design

## Context

Hoje a grade é armazenada como listas paralelas de atributos e cartas; as células recebem posições diretamente do retângulo central do mapa, que também funciona como sua área de desenho. Os estados atuais encaminham teclas entre mapa e elementos da UI por uma única seleção. Ver [proposal.md](./proposal.md) e as especificações de [navegação do mapa](./specs/large-map-navigation/spec.md) e [UI alternável](./specs/toggleable-game-ui/spec.md).

## Goals / Non-Goals

**Goals:**
- Manter a grade lógica e a câmera independentes para que rolar a janela não altere as coordenadas do campo.
- Preservar foco distinto no mapa e na UI, inclusive durante transições de posicionamento.
- Limitar o desenho e a seleção à área visível sem alterar as regras de posicionamento ou movimento.

**Non-Goals:**
- Alterar terreno, ocupação, alcance, combate, baralhos ou regras de energia.
- Adicionar zoom, minimapa, salvamento da posição da câmera ou navegação por mouse.
- Tornar interativos os painéis da mão do oponente.

## Decisions

- **Separar a grade lógica do viewport.** Manter as 30×30 células indexadas por linha e coluna e calcular suas posições de tela a partir do tamanho quadrado da célula e do deslocamento da câmera. O viewport ocupa a janela; o mapa lógico mede 30 lados de célula. Isso evita que rolar a câmera altere índices, alcance ou ocupação.
- **Calcular o lado da célula pela menor dimensão atual.** Na referência 1366×768, a geometria existente produz uma célula de aproximadamente 119×77 px. Usar 110% da menor dimensão proporcional (cerca de 84,5 px), arredondando uma vez para um tamanho uniforme; aplicar a escala proporcional já usada pela interface ao redimensionar. Foi escolhida a menor dimensão em vez da maior para evitar células quadradas excessivamente grandes.
- **Rolar a câmera por margem de segurança.** Manter o seletor visível com uma margem de uma célula e alterar o deslocamento apenas quando ele se aproximar da borda do viewport. Limitar o deslocamento às dimensões lógicas do mapa; ao iniciar, enquadrar a seleção inicial. O desenho usa o mesmo deslocamento para células, cartas, feiticeira, destaques e seleção, e renderiza apenas o conteúdo que intersecta o viewport.
- **Tratar o foco como modo da interface, não como fase de jogo.** Guardar separadamente a última célula selecionada no mapa, o último elemento selecionado da UI, a área em foco e a visibilidade dos painéis. Reutilizar os estados existentes para tratar `Tab`: na fase principal ele alterna foco e visibilidade; durante posicionamento só alterna visibilidade. Iniciar um posicionamento fecha os painéis e mantém a seleção no mapa.
- **Restaurar a seleção da UI com fallback determinístico.** Ao abrir a UI, preferir a última carta da mão ainda disponível; caso contrário selecionar a carta mais à esquerda ou, se a mão estiver vazia, o baralho do jogador. Ao fechar, restaurar a última célula do mapa. Ao terminar um posicionamento com a UI visível, usar a mesma regra de fallback.
- Se um posicionamento terminar com os painéis ocultos, manter o foco no mapa e a seleção na célula correspondente à operação.
- **Desenhar a UI sobre o mapa e as energias por último.** Preservar o layout proporcional atual para mão do jogador, mão do oponente e baralho do jogador, desenhando esses painéis apenas quando visíveis. Desenhar sempre ambos os contadores de energia acima do mapa e dos painéis para mantê-los visíveis.

## Risks / Trade-offs

- [O deslocamento da câmera pode desalinhar cartas, destaques ou seletor] → Derivar todas as posições de tela da mesma transformação de coordenadas lógicas e testar a navegação em várias bordas.
- [Desenhar 900 células pode aumentar o custo por quadro] → Renderizar somente células e elementos que intersectam o viewport.
- [A UI sobreposta pode cobrir parte do mapa] → Manter o foco separado da visibilidade; durante posicionamento, as teclas continuam controlando o mapa sem alterar a seleção ao pressionar `Tab`.
- [O arredondamento do tamanho da célula pode alterar o total de pixels do campo] → Arredondar o lado quadrado uma única vez e usar exatamente esse valor em todas as linhas e colunas.

## Migration Plan

Não há dados persistidos para migrar. A grade é inicializada em memória com 30×30 células; reverter a mudança restaura o tamanho e a apresentação anteriores do mapa e da UI.
