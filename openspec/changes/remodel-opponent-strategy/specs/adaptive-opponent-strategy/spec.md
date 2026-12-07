# Spec Delta

## Purpose

Define como a estratégia do oponente distribui energia entre compras e movimentos e coordena as unidades em grupos de infantaria e defesa ao longo do turno.

## ADDED Requirements

### Requirement: Sortear o orçamento de energia do turno
O sistema SHALL sortear o gasto planejado conforme a energia atual e a estratégia, limitando o gasto efetivo à energia disponível.

#### Scenario: Sortear gasto com até cinco energias
- **GIVEN** o oponente tem de 1 a 5 energias
- **WHEN** o orçamento é definido
- **THEN** escolhe 2, 3, 4 ou 5; na estratégia neutra usa 25% para cada resultado e nas estratégias defensiva e ofensiva usa 20%, 20%, 30% e 30%; o gasto efetivo não excede a energia disponível

#### Scenario: Sortear gasto com seis a oito energias
- **GIVEN** o oponente tem de 6 a 8 energias
- **WHEN** o orçamento é definido
- **THEN** escolhe 4, 5, 6 ou 7 com os pesos da estratégia: neutra 25% cada, defensiva e ofensiva 20%, 20%, 30% e 30%; o gasto efetivo não excede a energia disponível

#### Scenario: Sortear gasto com nove ou dez energias
- **GIVEN** o oponente tem 9 ou 10 energias
- **WHEN** o orçamento é definido
- **THEN** escolhe 4 a 7 na defensiva com pesos 20%, 20%, 30% e 30%, 5 a 9 na neutra com 20% cada, ou 6 a 10 na ofensiva com 20% cada

#### Scenario: O oponente não tem energia
- **GIVEN** o oponente tem zero energia
- **WHEN** o orçamento é definido
- **THEN** o gasto planejado e efetivo é zero

### Requirement: Distribuir cada energia planejada entre saque e movimento
O sistema SHALL sortear independentemente para cada energia do orçamento se ela será usada em um saque ou em um movimento, de acordo com a estratégia e a quantidade de invocações oponentes em campo, incluindo o feiticeiro.

#### Scenario: Alocar energia na estratégia defensiva
- **GIVEN** a estratégia é defensiva
- **WHEN** o oponente aloca cada energia e tem até 5 invocações em campo
- **THEN** cada energia tem 60% de chance de ser alocada a um saque e 40% a um movimento

#### Scenario: Alocar energia defensiva com exército maior
- **GIVEN** a estratégia é defensiva e há mais de 5 invocações oponentes em campo
- **WHEN** o oponente aloca cada energia
- **THEN** cada energia tem 50% de chance de ser alocada a um saque e 50% a um movimento

#### Scenario: Alocar energia na estratégia neutra
- **GIVEN** a estratégia é neutra
- **WHEN** o oponente aloca cada energia e tem até 5 invocações, ou mais de 5
- **THEN** cada energia tem, respectivamente, 50% ou 40% de chance de ser alocada a um saque, e o restante a um movimento

#### Scenario: Alocar energia na estratégia ofensiva
- **GIVEN** a estratégia é ofensiva
- **WHEN** o oponente aloca cada energia e tem até 5 invocações, ou mais de 5
- **THEN** cada energia tem, respectivamente, 50% ou 25% de chance de ser alocada a um saque, e o restante a um movimento

### Requirement: Não comprar obrigatoriamente por falta de invocações
O sistema SHALL executar compras somente quando houver energia alocada a saque, sem realizar uma compra obrigatória apenas porque a mão não contém invocações.

#### Scenario: A mão não contém invocações
- **GIVEN** o turno do oponente começa sem invocações na mão
- **WHEN** nenhuma energia foi alocada a saque
- **THEN** nenhuma carta é comprada por obrigação e o oponente continua as demais ações planejadas

#### Scenario: A mão atinge o limite durante os saques
- **GIVEN** há saques alocados e a mão atinge sete cartas
- **WHEN** ainda restam saques planejados
- **THEN** o oponente executa a quantidade de invocações definida pelas regras atuais antes de tentar os saques restantes; só compra se houver espaço e cartas no baralho

#### Scenario: Um saque alocado não pode ser executado
- **GIVEN** não há espaço na mão ou o baralho está vazio
- **WHEN** o oponente chega a um saque alocado
- **THEN** não compra nem gasta energia e não converte esse saque em um movimento

### Requirement: Manter os limites de invocação existentes
O sistema SHALL preservar a regra atual de quantidade de invocações e de células válidas, limitando as cartas posicionadas às disponíveis na mão.

#### Scenario: A estratégia define as invocações do turno
- **GIVEN** as compras do turno terminaram ou foram interrompidas pelo limite de mão
- **WHEN** o oponente define quantas invocações posicionar
- **THEN** aplica a distribuição e os limites atuais da estratégia, sem exceder as cartas disponíveis nem sete cartas na mão

### Requirement: Manter grupos de infantaria e defesa
O sistema SHALL atribuir papéis persistentes às invocações com movimento maior que zero, conforme a estratégia; unidades sem movimento não podem integrar a infantaria.

#### Scenario: Definir infantaria defensiva ou neutra
- **GIVEN** a estratégia é defensiva ou neutra
- **WHEN** os grupos são definidos
- **THEN** seleciona até 4 infantarias na defensiva ou até 6 na neutra; as demais unidades formam a defesa

#### Scenario: Definir infantaria ofensiva
- **GIVEN** a estratégia é ofensiva
- **WHEN** os grupos são definidos
- **THEN** todas as unidades móveis, exceto até 2 reservas, integram a infantaria

#### Scenario: Preservar os papéis das unidades
- **GIVEN** os grupos foram definidos para o oponente
- **WHEN** um novo turno começa sem que uma unidade tenha sido eliminada ou uma regra de reposição se aplique
- **THEN** cada unidade mantém seu papel de infantaria ou defesa

#### Scenario: Não há efetivo suficiente para completar um grupo
- **GIVEN** há menos unidades móveis que o limite de infantaria da estratégia
- **WHEN** os grupos são definidos
- **THEN** todas as unidades móveis disponíveis podem formar a infantaria e nenhuma unidade imóvel é classificada como infantaria

#### Scenario: Selecionar e ajustar a infantaria
- **GIVEN** unidades móveis ainda não têm papel, ou a estratégia mudou o limite da infantaria
- **WHEN** o oponente atualiza seus grupos
- **THEN** seleciona primeiro para a infantaria as unidades com menor custo de rota legal até a feiticeira do jogador, desempata pelas coordenadas do campo, promove as reservas mais próximas quando a infantaria precisa crescer e reclassifica primeiro as unidades mais distantes quando precisa diminuir; os demais papéis permanecem

### Requirement: Avançar infantaria em formação e priorizar alvos alcançáveis
O sistema SHALL aproximar a infantaria da feiticeira do jogador, manter seus membros a até 5 pontos de rota legal da unidade mais avançada e priorizar um alvo alcançável em um movimento completo.

#### Scenario: Manter a infantaria próxima da linha de frente
- **GIVEN** a infantaria está se aproximando da feiticeira do jogador
- **WHEN** a unidade mais avançada fica a mais de 5 pontos de rota legal de outros membros
- **THEN** os movimentos restantes priorizam aproximar esses membros da linha de frente

#### Scenario: Qualquer infantaria pode alcançar um alvo em um movimento
- **GIVEN** uma invocação inimiga pode ser alcançada a partir de uma unidade da infantaria em até um movimento completo
- **WHEN** o oponente escolhe a próxima ação de movimento
- **THEN** prioriza avançar essa unidade até uma célula legal adjacente ao alvo, independentemente da estratégia e da posição dela na infantaria

#### Scenario: O caminho até o alvo é bloqueado
- **GIVEN** uma invocação inimiga parece próxima, mas terreno ou ocupação impede um movimento legal até uma célula adjacente
- **WHEN** o oponente avalia a prioridade de um movimento completo
- **THEN** usa o custo do caminho legal; uma distância geométrica sem caminho válido não qualifica o alvo como alcançável

### Requirement: Usar a defesa para proteger a região do feiticeiro
O sistema SHALL movimentar unidades fora da infantaria para combater invocações do jogador alcançáveis a até 5 pontos de rota legal do feiticeiro oponente.

#### Scenario: Uma ameaça entra na região defendida
- **GIVEN** há uma invocação do jogador a até 5 pontos de rota legal do feiticeiro oponente
- **WHEN** uma energia é alocada a movimento e não há uma prioridade de infantaria mais alta
- **THEN** uma unidade de defesa avança para uma célula legal adjacente a um alvo nessa região

#### Scenario: Não há alvo na região defendida
- **GIVEN** nenhuma invocação do jogador está a até 5 pontos de rota legal do feiticeiro oponente
- **WHEN** uma energia é alocada a movimento para a defesa
- **THEN** nenhuma unidade de defesa avança com o propósito de perseguir um alvo fora dessa região

### Requirement: Repor baixas da infantaria com unidades da defesa
O sistema SHALL designar uma unidade de defesa para cada baixa da infantaria e priorizar seus movimentos alocados para aproximar as reservas designadas da linha de frente.

#### Scenario: Repor uma baixa
- **GIVEN** uma unidade de infantaria foi eliminada e há uma reserva disponível
- **WHEN** o oponente decide os movimentos do turno
- **THEN** designa uma reserva para cada baixa possível e usa movimentos alocados para aproximá-la da infantaria

#### Scenario: Repor várias baixas
- **GIVEN** mais de uma unidade de infantaria foi eliminada e há várias reservas disponíveis
- **WHEN** o oponente decide os movimentos do turno
- **THEN** designa mais de uma reserva, uma para cada baixa que puder repor

#### Scenario: Há um alvo de combate alcançável pela infantaria
- **GIVEN** uma unidade de infantaria pode alcançar uma invocação inimiga em até um movimento completo
- **WHEN** também há uma ou mais baixas a repor
- **THEN** o alvo alcançável mantém prioridade para a infantaria e os demais movimentos alocados aproximam as reservas designadas

### Requirement: Preservar três unidades na defesa quando faltarem cartas
O sistema SHALL priorizar manter pelo menos três unidades classificadas na defesa durante a estratégia defensiva quando mão e baralho estiverem vazios.

#### Scenario: Reclassificar infantaria para completar a defesa
- **GIVEN** a estratégia é defensiva, a mão e o baralho estão vazios e há menos de três unidades na defesa
- **WHEN** o oponente atualiza seus grupos
- **THEN** reclassifica unidades da infantaria para a defesa até atingir três, se houver efetivo suficiente, preservando unidades adicionais que já estejam na defesa

#### Scenario: Há menos de três unidades disponíveis
- **GIVEN** a estratégia é defensiva e mão e baralho estão vazios
- **WHEN** o oponente tem menos de três unidades que podem ser classificadas na defesa
- **THEN** classifica todas as unidades disponíveis na defesa

#### Scenario: Reservas em estratégias não defensivas
- **GIVEN** a estratégia é neutra ou ofensiva
- **WHEN** os grupos são atualizados
- **THEN** só mantém unidades na defesa quando a infantaria já não precisa de unidades para atingir seu limite estratégico
