# Design

## Context

Consulte [proposal.md](./proposal.md) para a motivação e `specs/map-camera-navigation/spec.md` para o contrato observável. Atualmente, `ObservadorFocoMapa` já recebe notificações de seleção e de ação; a seleção aplica o enquadramento de margem enquanto as ações centralizam. A janela e o zoom reaplicam a última célula focada pelo mesmo observador.

## Goals / Non-Goals

**Goals:**
- Uniformizar o modo de foco do seletor e das ações usando a coordenação de câmera já existente.
- Preservar a célula focada durante atualização de geometria causada por redimensionamento ou zoom.
- Manter o desenho e os índices limitados às células existentes, mesmo quando o foco na borda mostrar espaço vazio além do mapa.

**Non-Goals:**
- Introduzir interpolação, animação, atraso ou uma nova política de velocidade da câmera.
- Alterar movimentação válida do seletor, regras do mapa ou seleção de elementos da HUD.

## Decisions

- Usar `ObservadorFocoMapa` como único ponto de notificação do foco e fazer com que a seleção no mapa solicite centralização, igual às ações. A seleção já passa pelo observador; mudar o modo evita criar um caminho paralelo para a câmera.
- Manter o cálculo do deslocamento visual em `interface` e a aplicação/reaplicação de foco no observador. Redimensionamento e zoom continuam reaplicando a última célula registrada, preservando a centralização sem depender da seleção da HUD.
- Centralizar de forma imediata, sem suavização. Uma interpolação poderia reduzir a sensação de mudança abrupta, mas alteraria a resposta e a duração do movimento; o comportamento solicitado é manter o seletor centralizado em cada entrada e não requer animação.
- Não restringir o enquadramento aos limites do tabuleiro. Células de borda permanecem centralizadas com área vazia fora do grid, enquanto os limites lógicos e a renderização de células continuam inalterados.

## Risks / Trade-offs

- [O mapa se desloca a cada movimento do seletor, em vez de permanecer parado até uma margem ser cruzada] → Esse deslocamento é intencional para manter o seletor centralizado; validar os quatro sentidos, as bordas e diferentes tamanhos de viewport.
- [A seleção da HUD pode deixar o mapa focado em uma célula anterior] → Manter o último foco do mapa no observador e reaplicá-lo somente quando zoom ou geometria mudarem, sem recentralizar por seleção de HUD.
