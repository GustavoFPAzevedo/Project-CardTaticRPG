# Design

## Context

O posicionamento inicial e o posicionamento de invocação/movimento já usam estados existentes e funções distintas para validar células. Atualmente cada navegação testa apenas a célula adjacente. Ver [spec.md](./specs/map-cell-navigation/spec.md) para o comportamento esperado.

## Goals / Non-Goals

**Goals:**
- Reutilizar os estados existentes e procurar na direção pressionada até encontrar o destino válido mais próximo.
- Manter as regras atuais de elegibilidade de cada modo, inclusive alcance e bloqueios.

**Non-Goals:**
- Alterar confirmação, custo de energia, alcance ou cálculo dos caminhos válidos.
- Permitir movimento diagonal do seletor ou selecionar célula inválida.

## Decisions

- Usar uma busca direcional compartilhada pelos estados existentes, recebendo a regra de elegibilidade do modo ativo. A busca começa na célula adjacente, percorre uma linha ou coluna até o primeiro destino válido e termina na borda do mapa; assim, quando a célula adjacente já é válida, o seletor continua avançando exatamente um passo.
- No posicionamento inicial e de invocação, a busca consulta os validadores já existentes para cada célula candidata. No movimento de uma carta, usa o conjunto de destinos alcançáveis calculado para a origem e o atributo de movimento; isso permite saltar um obstáculo visual sem tornar alcançável um destino que não possa ser contornado dentro do alcance.
- Se não houver destino elegível na direção escolhida, não alterar a seleção. A busca ignora células apenas para navegação; elas continuam indisponíveis para confirmação.
- Manter o fluxo de `Enter` e `Esc` inalterado e não criar estado novo. Isso evita duplicar transições de partida e preserva a confirmação como autoridade final da ação.

## Risks / Trade-offs

- [Busca percorre várias células em uma tecla] → A grade é pequena e a busca termina na primeira célula elegível ou na borda; o custo é limitado pelo tamanho do mapa.
- [Uma célula distante pode ser selecionada após ignorar vários bloqueios] → O destino ainda precisa passar pela validação específica do modo, e o destaque existente continua indicando as células elegíveis.
