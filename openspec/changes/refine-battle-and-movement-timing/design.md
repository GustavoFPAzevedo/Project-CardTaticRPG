# Design

## Context

Consulte `proposal.md` e `specs/` para a motivação e os comportamentos requeridos. O estado de batalha já avança por preparação, ataque e observação usando contagem de frames; a entrada de teclado processa o primeiro movimento no `KEYDOWN` e repete teclas mantidas a cada 7 frames, com atualização por frame a 60 FPS.

## Goals / Non-Goals

**Goals:**

- Separar a aplicação do ataque inicial e do contra-ataque em etapas temporizadas do estado de batalha.
- Usar a posição real do seletor para iniciar o intervalo comum de movimento, sem atrasar entradas que não mudam a seleção.
- Acompanhar a pressão contínua e reiniciar a contagem de aceleração quando ocorrer outra entrada de teclado.

**Non-Goals:**

- Alterar dano, defesa, eliminação, seleção de alvos ou ordem dos atacantes.
- Alterar os intervalos atuais de 1 segundo de preparação e observação da batalha.
- Modificar navegação por mouse, animações ou controles que não movem o seletor.

## Decisions

- **Dividir o combate em etapas do estado:** manter a preparação de 60 frames; aplicar primeiro o dano inicial; se o alvo sobreviver, aguardar 30 frames com o seletor no alvo e então aplicar o contra-ataque; depois, preservar a observação de 60 frames. Se o alvo for eliminado, ignorar a etapa de contra-ataque e iniciar a observação. O estado de batalha coordena as etapas; a interface mantém as operações de dano e remoção das invocações.
- **Medir o intervalo pelo movimento efetivo:** tratar uma mudança real de posição do seletor como início do intervalo normal de 12 frames, independentemente de a entrada ter vindo de uma tecla separada ou repetida. Entradas ocorridas antes do fim do intervalo são descartadas, não armazenadas; movimentos bloqueados que não alteram a posição não iniciam outro intervalo. Isso evita movimentos atrasados inesperados.
- **Manter o relógio de teclas na camada de entrada:** acompanhar as teclas de movimento mantidas e o tempo desde a última entrada de teclado. A cadência normal é 12 frames; após 60 frames sem outra entrada, as repetições passam para a cadência atual de 7 frames. Outra entrada reinicia a contagem de aceleração para as teclas que seguem pressionadas, sem soltá-las artificialmente. Alternativa considerada: usar a repetição automática do sistema operacional, mas ela não oferece intervalos determinísticos em frames nem o reset de contagem requerido.
- **Não adicionar estado de jogo para a navegação:** a temporização de teclas pertence ao controlador de entrada, que já mantém o estado de teclas pressionadas; o estado State permanece responsável apenas pela lógica dependente da fase de batalha.

## Risks / Trade-offs

- [O contra-ataque pode ocorrer depois de o alvo ter sido removido] → Só iniciar a espera de 30 frames quando o alvo sobreviver ao ataque inicial e validar novamente a sobrevivência antes do contra-ataque.
- [A contagem normal de teclas e o intervalo global podem divergir] → Iniciar o intervalo global somente quando a seleção realmente mudar e testar simultaneamente teclas separadas, repetição mantida e movimentos bloqueados.
- [Entradas durante o intervalo podem parecer descartadas] → Tornar explícito o descarte sem fila na spec e verificar que nenhuma entrada atrasada move o seletor depois.

## Migration Plan

Não há dados persistidos nem migração. As mudanças afetam somente estados temporários de batalha e de entrada; podem ser revertidas sem conversão de dados.
