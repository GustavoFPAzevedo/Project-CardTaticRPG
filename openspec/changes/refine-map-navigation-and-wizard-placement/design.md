# Design

## Context

Ver [proposal.md](./proposal.md) e as especificações de [navegação do mapa](./specs/large-map-navigation/spec.md) e [posicionamento da feiticeira](./specs/wizard-placement/spec.md). Hoje `main.py` trata `KEYDOWN` uma vez e limita o loop a 60 FPS; o roteamento de WASD ocorre nos estados existentes. A câmera usa uma margem de uma célula, e a validação inicial aceita as duas linhas inferiores em qualquer coluna.

## Goals / Non-Goals

**Goals:**
- Entregar movimentos imediatos e repetidos por frames sem duplicar o primeiro `KEYDOWN`.
- Aplicar o mesmo mecanismo de repetição às rotas de navegação existentes, sem criar um estado de jogo novo.
- Preservar a visibilidade do seletor ao aumentar a margem da câmera, inclusive em viewports pequenos e nas bordas do mapa.
- Tornar explícitos e testáveis os limites da zona inicial.

**Non-Goals:**
- Alterar navegação por mouse, velocidade de movimento das invocações, alcance ou custo de energia.
- Alterar o tamanho do campo, o desenho das células ou a navegação entre UI e mapa.
- Adicionar configurações de repetição ou de zona inicial.

## Decisions

- **Contar frames no loop de entrada.** Manter as teclas de movimento pressionadas e um contador de frames em `main.py`. Processar a primeira tecla `KEYDOWN` imediatamente; depois, chamar `interface.processar_tecla` a cada sétimo frame enquanto a tecla continuar pressionada. `KEYUP` encerra a repetição. Ignorar eventos `KEYDOWN` repetidos para uma tecla já registrada evita duplicar o passo inicial. Usar quadros do loop, em vez de `pygame.key.set_repeat` ou milissegundos, atende ao intervalo exato solicitado e conserva o roteamento atual pelo estado em foco.
- **Compartilhar a repetição com as áreas de navegação.** A entrada repetida continua usando o mesmo método de processamento de teclas; assim, o estado atual decide se WASD navega no mapa, no posicionamento ou na UI. Enter, Escape e Tab continuam sendo eventos únicos.
- **Manter três células de margem sem violar limites.** Substituir a margem de uma célula por três células em cada lado do cálculo da câmera e continuar limitando o deslocamento às dimensões lógicas do mapa. Se o viewport não comportar essa margem, reduzi-la ao maior valor que ainda permita manter a célula selecionada visível; nas bordas lógicas, a câmera permanece limitada como hoje.
- **Centralizar a zona pela dimensão lógica.** Para um campo de 30×30, calcular o início das dez colunas centrais como `(30 - 10) // 2`, resultando nos índices 10–19 (colunas exibidas 11–20). Usar as quatro últimas linhas (índices 26–29, linhas exibidas 27–30). Iniciar na célula livre mais acima e à esquerda da zona, mantendo a varredura por linha e coluna.
- **Preservar os demais critérios de validade.** A nova região é uma condição adicional; terreno inválido e ocupação continuam impedindo a seleção/confirmação. Posicionamento de invocações e movimento das cartas não usam essa região.

## Risks / Trade-offs

- [Repetição por frames fica mais lenta quando o loop perde FPS] → Medir em quadros do jogo, conforme solicitado, e manter o limite atual de 60 FPS; não converter silenciosamente o requisito em intervalo de tempo.
- [Eventos de liberação podem não chegar após perda de foco da janela] → Limpar o conjunto de teclas pressionadas ao encerrar o loop e tratar perda de foco da janela quando suportada pelo Pygame.
- [Três células de margem não cabem em janelas pequenas ou junto às bordas do mapa] → Reduzir a margem efetiva somente nesses casos e manter sempre o seletor visível dentro dos limites.
- [Alterar a zona inicial invalida testes que presumem a antiga célula inicial] → Atualizar testes de posicionamento para os novos limites e manter casos explícitos fora da zona, com terreno inválido e célula ocupada.

## Migration Plan

Não há dados persistidos para migrar. A nova zona é aplicada ao iniciar cada partida; reverter a mudança restaura o posicionamento inicial e o comportamento de câmera anteriores.
