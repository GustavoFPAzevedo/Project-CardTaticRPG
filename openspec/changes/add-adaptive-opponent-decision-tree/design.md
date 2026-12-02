# Design

## Context

Consulte `proposal.md` e as specs para os comportamentos requeridos. O turno do oponente hoje usa `EstadoTurnoOponente` com quatro etapas fixas no primeiro turno e apenas uma espera nos turnos seguintes. O campo já registra invocações de ambos os lados, e o cálculo atual de movimento considera terreno, ocupação, diagonais e custo de rota. Porém, a validação de invocação e parte do cálculo de rota são ancorados à feiticeira do jogador, e o cálculo de alcance retorna células, não o custo de rota necessário para comparar avanços.

## Goals / Non-Goals

**Goals:**

- Integrar avaliação, política do turno e execução de ações ao padrão State já usado pela partida.
- Manter a estratégia selecionada estável durante o turno, ainda que o campo mude em batalha ou por ações.
- Reutilizar as mesmas regras de custo e bloqueio de movimento para pontuação, observação de alvos e avanços.
- Preservar a observação das ações pelo seletor/câmera e as esperas existentes entre suas etapas.

**Non-Goals:**

- Alterar as regras de batalha, dano ou alcance de ataque.
- Fazer o oponente escolher alvos ou posições por aprendizado, busca adversarial ou comportamento fora das probabilidades especificadas.
- Alterar os baralhos ou a distribuição inicial, exceto pelas compras explicitamente definidas para o turno adaptativo.

## Decisions

- **Separar a política estratégica do fluxo temporal:** manter um estado coordenador do turno do oponente para processar preparação, observação, compra, invocação, avanço e encerramento sem bloquear o loop. Representar as políticas defensiva, neutra e ofensiva como estados de estratégia com as probabilidades e limites correspondentes. O estado coordenador seleciona a política uma vez no começo do turno e delega a ela as decisões até a fase de batalha.
- **Ordenar o início do turno:** primeiro atualizar a energia pelo fluxo existente, avaliar a situação e selecionar a política; em seguida, executar a compra obrigatória se a mão não tiver invocações; então executar a compra estratégica, definir o limite de posicionamentos, posicionar cartas e realizar avanços. A compra obrigatória é independente da compra estratégica e acontece antes das regras da política.
- **Avaliar cada turno a partir do campo atual:** recalcular o escore do zero no início de cada turno, percorrendo as invocações registradas por lado, incluindo os feiticeiros. Os bônus por HP só entram quando a condição está verdadeira nesse instante, evitando pontos persistentes de turnos anteriores.
- **Generalizar o cálculo de caminho:** extrair ou ampliar o cálculo atual para obter custos de rota e células alcançáveis a partir de qualquer combatente. Preservar terreno, diagonais e bloqueios atuais; usar como objetivos as quatro células livres adjacentes por lado ao alvo. Se nenhuma dessas células estiver no alcance do movimento atual, permitir um passo intermediário alcançável que reduza o menor custo de rota até um desses objetivos; se todas estiverem bloqueadas ou nenhum passo legal reduzir esse custo, não avançar.
- **Separar a observação de combate da política:** tratar o observador como serviço de consulta do campo, não como estado de jogo independente. Para a unidade selecionada, expor a feiticeira e o combatente do jogador mais próximo como opções de alvo; a política sorteia entre elas com suas probabilidades. Manter a escolha do alvo durante o turno e recalcular o destino depois de cada mudança do campo; limpar os dados ao encerrá-lo.
- **Definir busca de invocação de forma estável:** percorrer as oito células adjacentes ao feiticeiro oponente em ordem de campo e usar a primeira célula livre válida. A quantidade de cartas é calculada a partir da mão depois das compras do turno e limitada ao número de cartas disponíveis. O feiticeiro conta nos limites de unidades em campo conforme esclarecido pelo usuário.
- **Interpretar avanços como movimentos distintos:** cada deslocamento custa uma energia e move a unidade para a célula legal que mais a aproxima de uma célula de ataque ao alvo. Na sequência posterior às invocações, exigir mais de 3 energias para iniciar o primeiro avanço; tentativas adicionais seguem as probabilidades da política e param quando não há energia ou movimento legal. A escolha de unidade minimiza a quantidade de ações de movimento restante, com desempate aleatório.
- **Preservar apresentação do turno:** preparar a seleção da carta ou célula antes de cada ação, deixar o intervalo atual de observação antes e depois dela e usar o mecanismo central de seleção para que a câmera acompanhe. Ao concluir as ações, limpar a observação e iniciar a fase de batalha atual.

## Risks / Trade-offs

- [O cálculo atual depende da posição da feiticeira do jogador e não mede custo até um alvo ocupado] → Generalizar a busca sem mudar os resultados de movimento já cobertos pelos testes do jogador; adicionar casos para origem do oponente, terreno, bloqueios e células adjacentes ao alvo.
- [Compras obrigatórias e estratégicas podem consumir energia antes do posicionamento] → Aplicar cada limite usando a energia disponível no momento da decisão e encerrar ações que não possam pagar seu custo.
- [A aleatoriedade pode tornar os testes instáveis] → Fixar as escolhas aleatórias com mocks ou sementes nos testes e validar os limites exatos de cada distribuição.
- [Um alvo pode deixar de ser alcançável depois de outra ação] → Manter o combatente-alvo escolhido durante o turno e recalcular a rota após cada mudança; aceitar passos intermediários que reduzam a distância restante e não gastar energia se todas as células de ataque estiverem bloqueadas ou não houver progresso legal.
- [A estratégia escolhida pode não refletir mudanças de HP ou posição posteriores naquele turno] → Manter essa estabilidade intencional e reavaliar somente no turno seguinte, conforme a regra de mudança de estado.

## Migration Plan

Não há dados persistidos para migrar. A implementação substituirá a sequência fixa do primeiro turno e a espera sem ações dos turnos seguintes pelo mesmo fluxo adaptativo. Para reverter, restaurar a sequência scriptada e remover os estados de política e a observação por turno; o cálculo de movimento generalizado deve continuar preservando a movimentação já existente do jogador.
