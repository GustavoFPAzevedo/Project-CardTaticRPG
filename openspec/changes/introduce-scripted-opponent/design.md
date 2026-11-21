# Design

## Context

Consulte `proposal.md` para a motivação. A partida já usa estados de interface para posicionamento e ações principais, baralhos independentes para cada lado e um seletor único que atualiza a câmera ao escolher uma célula. Esta mudança acrescenta o ciclo de turnos sem substituir os estados existentes de posicionamento de cartas.

## Goals / Non-Goals

**Goals:**

- Representar turno do jogador e turno do oponente como estados distintos.
- Executar uma única sequência scriptada no primeiro turno do oponente e apenas uma espera nos turnos seguintes.
- Centralizar mudança de turno, contador e seleção observável em componentes da interface.
- Impedir qualquer entrada atual do jogador enquanto o estado do oponente está ativo.

**Non-Goals:**

- Criar decisões ou ações imprevisíveis para o oponente.
- Adicionar movimento, combate, ataques ou IA de posicionamento além do script definido.
- Alterar o embaralhamento ou composição dos baralhos.
- Adicionar novos estados específicos para outras mecânicas fora do ciclo de turnos.

## Decisions

- **Estados explícitos de turno:** adicionar estados para turno do jogador e turno do oponente ao mesmo sistema State já usado pela interface. O estado do oponente será o único estado que bloqueia chamadas de entrada do jogador.
- **Transição após posicionamento:** ao confirmar a feiticeira do jogador, o fluxo distribuirá as mãos e mudará diretamente para o estado inicial do oponente, em vez de retornar ao estado principal.
- **Script em etapas:** implementar o primeiro turno como uma sequência com etapas observáveis: selecionar carta da mão do oponente, posicionar à esquerda, comprar do topo, posicionar à direita e terminar. Cada etapa fará seleção apenas em células válidas antes de atualizar o mapa.
- **Temporização desacoplada:** usar avanço por quadros ou tempo na interface principal, passando por uma chamada periódica já feita pelo loop do jogo. A espera futura de um segundo não bloqueará o render nem consumirá entradas.
- **Observador único de seleção:** reutilizar `_selecionar` como ponto central para que ações do jogador e do oponente atualizem o alvo selecionado e a câmera. O script apenas escolherá o próximo destino observável e delegará a seleção a essa operação.
- **Representação visual:** adicionar uma entidade selecionável de fim de turno à direita da mão do jogador e um componente textual centralizado para o contador global.
- **Contagem global:** iniciar em `1` ao confirmar o posicionamento da feiticeira; incrementar em `1` ao entrar no turno do oponente e novamente ao voltar ao turno do jogador.

## Risks / Trade-offs

- [A espera de um segundo pode variar em desempenho] → Usar o relógio ou contagem de quadros do loop principal em vez de sleep que bloqueia a janela.
- [A célula esquerda ou direita pode estar ocupada ou inválida] → O script tentará apenas uma célula livre válida e seguirá o fluxo até encerrar, sem escolher alternativas não scriptadas.
- [A UI pode cobrir o alvo observado no mapa] → Entrar no turno do oponente ocultará os painéis ou preservará apenas elementos não interativos, mantendo a seleção no mapa visível.
- [O contador pode ser interpretado como rodada e não turno] → Definir e testar como contador global que avança em toda troca de estado entre jogador e oponente.
- [O seletor pode permanecer em uma carta removida] → Ao terminar uma ação scriptada, restaurar o foco para uma célula ou elemento válido do turno ativo.

## Migration Plan

Não há persistência ou dados externos envolvidos. A mudança substitui a transição atual de posicionamento da feiticeira diretamente para a fase principal pela transição para o turno inicial do oponente.
