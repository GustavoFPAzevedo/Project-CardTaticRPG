# Design

## Context

Consulte [proposal.md](./proposal.md) para motivação e [specs/map-terrain/spec.md](./specs/map-terrain/spec.md) para os contratos observáveis. O mapa já é uma grade 20×20 com atributos e ocupantes separados. A busca de rotas usa Dijkstra, custos inteiros (ortogonal 1, diagonal 2), e alimenta movimento do jogador, distâncias táticas e oponentes. A renderização não distingue atualmente atributos de terreno.

## Goals / Non-Goals

**Goals:**
- Integrar o layout fixo de terreno às validações e à busca de rotas existente.
- Fazer o custo de movimento fracionário ser exato e idêntico em alcance, execução e planejamento.
- Exibir os terrenos sem adicionar assets ou afetar os marcadores e destaques existentes.

**Non-Goals:**
- Alterar geometria ou tamanho do mapa, regras de combate, distribuição inicial de cartas ou regras estratégicas além das distâncias que dependem do terreno.
- Criar editor de mapas ou variação aleatória do layout.

## Decisions

1. **Representar os tipos de terreno como dados da grade, separados de ocupantes.** Inicializar as 400 células a partir da matriz da spec e usar valores explícitos para campo normal, parede e terreno lento. Isso mantém entidades sobre as células sem perder o tipo de terreno subjacente. Um mapa procedural ou uma nova estrutura de células não é necessário para este layout fixo.

2. **Usar meio-pontos inteiros como unidade interna da busca.** Dijkstra opera com custo ortogonal de 2 ticks em campo normal e 3 em terreno lento; diagonais custam 4 e 6 ticks, respectivamente. Um movimento de valor `n` permite até `2*n` ticks. A busca converte os custos de volta para pontos de movimento quando entrega distâncias aos consumidores, evitando erros de ponto flutuante e mantendo um formato compreensível para comparações táticas existentes. Alternativamente, usar floats diretamente simplificaria a leitura, mas introduziria comparações aproximadas em empates e alcance.

3. **Aplicar custo na entrada da célula de destino.** O tipo do terreno atravessado é o atributo da célula para a qual cada aresta se move; isso permite rotas com custos distintos por direção e impede que um saldo menor que o custo integral alcance a célula. O custo diagonal é o custo atual multiplicado por 1,5 somente quando o destino é terreno lento, conforme decisão confirmada pelo usuário. Regras atuais de diagonal e prevenção de corte entre bloqueios permanecem.

4. **Centralizar a transitabilidade no cálculo de rota e validações de célula.** Paredes não serão elegíveis como origem de posicionamento, destino ou passo de caminho; terreno lento continua transitável. Os consumidores atuais de alcance e rota da IA devem reutilizar esses resultados, em vez de manter um cálculo de terreno paralelo.

5. **Desenhar o terreno como camada base da célula.** A componente do mapa escolhe cores/estilos contrastantes para normal, parede e lento antes de desenhar cartas, alcance, seleção e marcadores. As sobreposições existentes continuam em camada superior. Cores concretas podem seguir a paleta atual; a alternativa de assets é descartada porque não foram fornecidos recursos gráficos.

## Risks / Trade-offs

- **Custo fracionário altera limiares da IA que usam distância de rota** → devolver distâncias em pontos, não ticks internos, e revisar comparações de orçamento/limite tático junto com testes para custos 1, 1,5, 2, 3 e rotas compostas.
- **O novo layout reduz células livres ou bloqueia rotas iniciais** → testar as posições iniciais e confirmar conectividade/alcance esperado através da matriz antes de concluir a implementação.
- **Mudança na camada base pode esconder feedbacks de interação** → testar desenho com terreno sob célula selecionada, destino alcançável e invocação, em diferentes níveis de zoom.

## Migration Plan

Não há dados persistidos para migrar. Trocar a inicialização uniforme do grid pelo layout especificado, atualizar validação e custos da busca, integrar a renderização e cobrir rotas e interações em testes. Se necessário reverter, restaurar a inicialização uniforme e os custos anteriores sem alterações de formato persistente.
