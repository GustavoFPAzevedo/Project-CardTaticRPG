# Design

## Context

See `proposal.md` for motivation and the capability specs for externally visible requirements. O loop principal atual é executado a 60 FPS. A repetição de teclado mantém contadores em `EntradaTeclado`; `EstadoTurnoOponente` e `EstadoBatalha` mantêm contadores próprios para transições; o brilho visual atual tem duração independente. O mixer é inicializado junto ao Pygame antes da criação da interface, e os três arquivos WAV solicitados estão em `assets/SFX/`.

## Goals / Non-Goals

**Goals:**
- Ter uma única fonte de avanço temporal para os intervalos de entrada, turno do oponente e batalha.
- Preservar os estados e suas transições, removendo deles apenas a responsabilidade de contar frames.
- Emitir eventos de movimento, confirmação e ataque no ponto em que a ação efetivamente ocorre, para evitar efeitos em entradas inválidas ou repetição por frame.
- Sincronizar os dois destaques de combate com o intervalo existente, sem acrescentar duração ao turno.

**Non-Goals:**
- Alterar durações, regras de combate, movimento, custos de energia ou probabilidades do oponente.
- Introduzir animação de deslocamento de unidades ou efeitos visuais além do destaque de combate solicitado.
- Substituir o brilho genérico atual de seleção, que não é um intervalo entre ações.

## Decisions

### Scheduler por frames no loop existente

Adicionar um scheduler de ações avançado uma vez por frame pelo loop principal. Ele controla temporizadores de uma execução e repetição, e executa callbacks vencidos uma única vez; não usa `sleep`, threads nem relógios independentes. `EntradaTeclado` usa os intervalos de 12, 60 e 7 frames; os estados de turno e batalha continuam sendo responsáveis pelas regras/transições do padrão State, mas consultam o scheduler em vez de manter contadores de atraso próprios. Isso preserva a ordem existente e oferece aos observadores a mesma referência temporal.

Alternativa considerada: manter contadores em cada estado e criar apenas um componente de áudio. Isso deixaria os atrasos duplicados e dificultaria sincronizar o destaque com cada ação.

### Observadores reagem a ações confirmadas

Adicionar um observador de áudio que carregue uma vez os três `Sound` após a inicialização do mixer. Notificações recebem ações concluídas/iniciadas, não teclas brutas: movimento só é reportado depois de mudar de célula, seleção somente depois de `Enter` ativar uma ação válida e ataque no ponto em que o dano começa a ser aplicado. Um movimento que atravessa várias células usa a rota legal existente e emite uma notificação por célula, sem criar animação ou intervalo novo. Falhas ao carregar assets ou inicializar o mixer devem ser explícitas, não convertidas em silêncio.

Alternativa considerada: tocar efeitos diretamente em cada manipulador de tecla. Isso duplicaria chamadas no teclado, posicionamento, turno automatizado e combate, e poderia tocar sons quando uma ação falha.

### Observador visual sequencial para combate

O observador visual mantém o combatente atualmente destacado e agenda a próxima etapa: atacante, depois alvo. Cada etapa dura metade do intervalo de apresentação da ação corrente; no contra-ataque, os papéis são invertidos. A cor é fornecida a partir da equipe da unidade, reutilizando verde do jogador e vermelho do oponente. O componente atual de brilho pode ser estendido para renderizar o item e a cor recebidos, mas sua animação genérica de seleção permanece independente.

Alternativa considerada: mudar apenas `selecao_atual` para representar o brilho. Isso interfere na navegação e no fluxo de batalha, além de não representar os dois combatentes sequencialmente.

## Risks / Trade-offs

- **O mixer ou um arquivo WAV não está disponível** → inicializar e validar os assets uma vez; propagar uma falha clara com o caminho em vez de ocultar a ausência de feedback.
- **Callbacks antigos executam após uma transição de estado** → associar temporizadores ao ciclo/estado que os criou e cancelar os pendentes quando esse ciclo termina ou a partida muda para resultado.
- **Baixa taxa de quadros alonga os intervalos** → manter a semântica atual baseada em frames e a cadência alvo de 60 FPS; não introduzir outro relógio que possa desalinhar a simulação.
- **Um movimento por rota produz vários sons no mesmo frame** → contar células pela rota legal, garantindo um disparo por célula e evitando inventar animações ou atrasos de movimento fora do escopo.

## Migration Plan

1. Adicionar scheduler e observadores sem alterar as regras dos estados; cobrir cada temporizador e evento com testes controlados por frames.
2. Migrar os temporizadores de entrada, turno do oponente e batalha para o scheduler, comparando transições e durações com os testes existentes.
3. Conectar efeitos sonoros e destaque de combate às notificações; executar a suíte completa e validar os assets no início do jogo.

Não há dados persistidos nem migração de formato. Em caso de regressão, a integração pode ser revertida para os contadores locais sem exigir alteração de saves.

## Open Questions

Nenhuma. A convenção de áudio escolhida é movimento para seletor/unidade e seleção somente na confirmação válida com `Enter`.
