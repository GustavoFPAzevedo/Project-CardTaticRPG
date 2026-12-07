# Design

## Context

Consulte [proposal.md](./proposal.md) para a motivação e as especificações em [game-menus](./specs/game-menus/spec.md) e [audio-settings](./specs/audio-settings/spec.md) para os contratos observáveis. A aplicação cria a interface antes do loop principal; atualmente, `interface` inicia no estado de posicionamento da feiticeira. Os estados implementam `EstadoInterface`, e `EntradaTeclado` encaminha WASD aos estados, repetindo movimento somente quando a seleção muda. `ComponenteTexto` fornece fontes comuns de 24 e 18 px. `ObservadorAudio` mantém os efeitos carregados, mas ainda não define seus volumes.

## Goals / Non-Goals

**Goals:**

- Fazer os menus seguirem o padrão de estados já utilizado pelo jogo e manter desenho separado da lógica de navegação.
- Exibir o menu inicial e configurações antes da partida, abrir um menu pop-up somente no turno principal do jogador e restaurar a seleção e a visibilidade da HUD ao fechá-lo.
- Aplicar em tempo real um único nível de volume aos efeitos sonoros existentes e manter 100% como padrão de cada execução.
- Encerrar o loop de forma controlada tanto pelo menu inicial quanto pelo menu pop-up.

**Non-Goals:**

- Persistir configurações entre execuções, adicionar mouse ou introduzir novas dependências.
- Alterar regras de posicionamento, compra, turnos, movimento ou combate.
- Exibir o menu pop-up durante posicionamento de invocação, turno do oponente ou fase de batalha.

## Decisions

1. **Representar cada contexto de menu com estados.** Adicionar estados para o menu inicial, configurações e pausa que implementem `EstadoInterface`; as configurações recebem o contexto de retorno (menu inicial ou pausa). A opção iniciar muda para o estado de posicionamento já existente. O estado normal do turno do jogador trata `Esc` para abrir a pausa, enquanto o estado de posicionamento continua cancelando a operação como faz hoje. Isso mantém as transições dependentes de contexto no padrão State; um roteador global de teclas duplicaria regras que hoje pertencem aos estados.

2. **Integrar o foco dos menus com o seletor observado pela entrada.** A opção focada deve ser refletida como a seleção ativa da interface, para que o controle WASD existente reconheça mudanças de seleção e continue aplicando o intervalo e a repetição de movimento. Um índice de foco isolado, sem atualizar a seleção que a entrada observa, faria as repetições de menu divergir do restante do jogo.

3. **Separar a apresentação do menu das transições.** Uma componente de desenho renderiza opções, foco e o título; os estados decidem navegação e transições. O menu inicial e as configurações iniciais ocupam a tela, enquanto a pausa desenha um pop-up sobre a partida. A geometria acompanha a superfície redimensionável; o título usa fonte de 72 px, centralizado horizontalmente, com o centro ligeiramente abaixo do meio. As três opções iniciais ficam alinhadas horizontalmente. A navegação horizontal usa `A`/`D`; os menus verticais e o foco entre volume e voltar usam `W`/`S`; `A`/`D` ajustam o slider quando focado e `Enter` ativa a opção.

4. **Sinalizar saída ao loop principal em vez de encerrá-lo nos estados.** Os estados de menu solicitam encerramento por uma propriedade/resultado da interface que `main` verifica no loop. Assim, os estados não chamam `pygame.quit()` nem simulam um evento de janela, e o encerramento continua centralizado no ciclo da aplicação.

5. **Aplicar o volume no observador de áudio.** Manter o nível mestre da sessão nos cinco valores autorizados e oferecer uma operação no `ObservadorAudio` que atualize todas as instâncias de som carregadas com o mesmo fator. Inicializar o nível em 100% a cada execução; mudanças nas configurações aplicam-se imediatamente, inclusive quando abertas pela pausa. A alternativa de ajustar cada chamada de reprodução foi descartada porque espalharia a regra de volume entre os eventos de som.

6. **Preservar o contexto antes de abrir a pausa.** O estado de pausa guarda a seleção ativa e a visibilidade da HUD antes de trocar o foco para suas opções; ao fechar, restaura esses valores e o estado normal do turno do jogador. As configurações abertas pela pausa retornam ao pop-up pela ação voltar. Isso evita que o menu altere a área ou a carta que o jogador estava usando.

## Risks / Trade-offs

- **A seleção global da interface pode ser confundida com foco de menu** → guardar a seleção de jogo ao entrar em pausa e restaurá-la ao fechar; cobrir as transições com testes de teclado e HUD visível/oculta.
- **A repetição WASD depende de mudanças na identidade da seleção** → mover o foco entre opções por meio do seletor acompanhado pelo adaptador de entrada e testar navegação mantida e individual.
- **Um novo efeito sonoro pode ignorar o volume mestre** → manter o nível atual no observador e aplicá-lo ao carregar qualquer novo efeito.
- **O layout pode ficar comprimido ao redimensionar a janela** → posicionar os elementos com base no tamanho atual da superfície e testar em diferentes dimensões.
- **O loop pode processar mais um frame após uma solicitação de saída** → verificar a solicitação antes de desenhar e avançar o jogo no próximo ciclo.

## Migration Plan

Não há dados persistidos para migrar. Inicializar o volume em 100% a cada execução; caso seja necessário reverter, restaurar a entrada direta no posicionamento e remover os estados/componentes de menu sem alterar os formatos de dados da partida.
