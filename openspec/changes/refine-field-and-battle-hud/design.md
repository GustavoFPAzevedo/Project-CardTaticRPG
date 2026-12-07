# Design

## Context

`ComponenteMapa` desenha o grid e as informações compactas das unidades; `ComponenteMaos` define o formato das cartas da mão. `interface.desenhar` compõe esses elementos. Durante o movimento, `EstadoPosicionamentoInvocacao` mantém a carta selecionada e o tipo de operação. Em batalha, `EstadoBatalha` controla preparação, ataque, contra-ataque e observação, enquanto a interface mantém atacante e receptor. Consulte `specs/card-presentation/spec.md` para o contrato observável.

## Goals / Non-Goals

**Goals:**
- Reutilizar o mesmo componente visual ampliado nos contextos de movimento e combate.
- Manter a apresentação sincronizada com a unidade e a fase atuais, sem duplicar estado de jogo.
- Preservar o scheduler existente e alterar apenas os intervalos definidos pela spec.

**Non-Goals:**
- Alterar regras de movimento, combate, dano ou seleção de alvos.
- Mudar o formato das cartas na mão ou os contornos que identificam as unidades no mapa.
- Introduzir um novo estado de jogo apenas para controlar a exibição de HUDs.

## Decisions

1. **Criar uma apresentação reutilizável de carta ampliada.** Um componente visual recebe a invocação e a cor de contorno e desenha nome, atributos e moldura em escala três vezes maior que a carta padrão. A interface o reutiliza para movimento e para cada lado do combate; isso evita manter layouts divergentes. Duplicar o desenho em cada contexto foi descartado por aumentar o risco de inconsistência. A HUD de movimento usa verde; no combate, a cor é determinada pelo dono da carta.

2. **Derivar a visibilidade do contexto já existente.** A interface exibe a HUD de movimento quando o estado de posicionamento representa uma operação de movimento e usa a carta já selecionada. Exibe a HUD de combate enquanto a máquina de batalha está nas fases de ataque ou contra-ataque e os dois participantes estão definidos. As cartas são ordenadas pelo dono, não por quem ataca: a do jogador fica à esquerda. Isso evita estado duplicado e faz a HUD acompanhar os valores atuais das unidades. Não será criada uma nova máquina de estados para apresentação.

3. **Compor os contornos do grid com transparência real.** Os contornos de células vazias serão desenhados em uma camada transparente e compostos sobre o mapa com 75% da opacidade atual. Isso representa a redução solicitada sem clarear ou alterar outras partes do grid. A cor diretamente desenhada na superfície principal foi descartada como mecanismo de opacidade, pois não oferece controle de transparência por célula.

4. **Manter o scheduler como autoridade temporal.** Os intervalos regulares de `EstadoBatalha` passam de 60 para 120 frames, e o de contra-ataque de 30 para 60. Como o intervalo regular também governa preparação e observação, essas fases igualmente passam a 120 frames, conforme a confirmação do usuário. Nenhum temporizador paralelo será introduzido.

5. **Manter o mapa compacto independente das HUDs.** A renderização das unidades no campo passa a mostrar somente nome, ATK e HP; a apresentação ampliada fica restrita às situações descritas na spec. O layout compacto mantém ATK à esquerda e HP à direita, conforme esclarecido pelo usuário.

## Risks / Trade-offs

- **A HUD ampliada pode cobrir parte do mapa ou da mão:** posicioná-la em uma região estável do viewport, adaptando a composição ao tamanho da janela e mantendo o foco da câmera independente da posição da HUD.
- **Alterar o intervalo regular aumenta a duração total da batalha:** esse efeito também alcança preparação e observação, pois compartilham o mesmo intervalo no State atual; essa abrangência foi confirmada pelo usuário.
- **A transparência pode variar conforme o destino de desenho:** compor a camada transparente sobre o mapa e testar o resultado em superfície real evita depender de suporte de alpha da superfície principal.

## Migration Plan

Não há dados persistidos nem migração de formato. Atualizar os testes de desenho, visibilidade e temporização junto com os componentes; atualizar o README para refletir a apresentação e a nova duração das fases de batalha.
