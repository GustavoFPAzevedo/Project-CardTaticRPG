# Design

## Context

Consulte `proposal.md` para a motivação. O fluxo atual confirma a feiticeira do jogador e já cria um estado de turno do oponente, enquanto o script aplica todas as ações imediatamente. A correção separará preparação, execução e observação em uma máquina de etapas temporal.

## Goals / Non-Goals

**Goals:**

- Garantir que apenas turnos reais sejam contabilizados.
- Tornar o turno `1` pertencente ao jogador após o posicionamento dos dois feiticeiros.
- Executar cada ação scriptada com espera de 1 segundo antes e depois.
- Preservar o seletor no alvo de cada etapa e manter a câmera acompanhando.

**Non-Goals:**

- Criar novas ações ou decisões para o oponente.
- Alterar os valores dos baralhos ou a aleatoriedade existente.
- Adicionar combate, movimento ou IA não scriptada.
- Alterar a duração dos posicionamentos controlados pelo jogador.

## Decisions

- **Separar posição inicial de turno:** o estado de posicionamento da feiticeira do jogador distribuirá as mãos e entrará no estado do turno do jogador com contador `1`; o posicionamento do oponente será parte da preparação inicial e não criará turno.
- **Subestados temporais do oponente:** ampliar `EstadoTurnoOponente` para controlar fases de preparação, execução e observação. A execução só será chamada após 60 frames de preparação em 60 FPS; a próxima etapa só será iniciada após 60 frames de observação.
- **Etapas do primeiro turno:** a sequência terá o feiticeiro como preparação inicial já concluída, seguida por carta à esquerda, compra, carta à direita e encerramento.
- **Seleção antes da alteração:** cada fase de preparação receberá explicitamente o destino ou elemento que será afetado e chamará `_selecionar` antes de iniciar o timer.
- **Observação no alvo:** o estado não moverá o seletor durante o período pós-ação; a confirmação final manterá esse alvo até o próximo delay ou até restaurar o turno do jogador.
- **Temporização por frames:** usar contagem de quadros já integrada ao loop principal, com 60 frames para cada segundo; evitar `sleep`, que bloquearia o render.

## Risks / Trade-offs

- [A máquina temporal pode avançar mais lentamente em taxas de quadro instáveis] → Converter cada tempo para quadros ou documentar explicitamente que 500 ms dependem do loop a 60 FPS; após implementação, considerar tempo por relógio para precisão.
- [Uma etapa pode perder seu alvo quando o elemento é removido da mão] → Selecionar primeiro a célula ou carta alvo, executar a remoção e recolocar o seletor no destino observado.
- [A UI pode ocultar o alvo do script] → Manter a UI oculta durante ações do oponente e destacar apenas o mapa.
- [Posicionamento inválido pode interromper a sequência] → Encerrar a etapa inválida como não realizada e continuar o mesmo fluxo de delays até o fim do turno, sem escolher uma alternativa fora do script.

## Migration Plan

Não há persistência envolvida. A transição atual de confirmação da feiticeira deve parar no turno `1` do jogador; o turno do oponente passará a iniciar apenas no fim de turno do jogador.
