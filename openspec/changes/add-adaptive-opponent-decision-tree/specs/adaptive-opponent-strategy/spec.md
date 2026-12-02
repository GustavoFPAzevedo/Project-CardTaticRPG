# Spec Delta

## Purpose

Define como o oponente avalia a situação no início de cada turno e executa uma estratégia defensiva, neutra ou ofensiva para comprar, invocar e avançar suas unidades.

## ADDED Requirements

### Requirement: Avaliar a situação no início do turno
O sistema SHALL calcular a pontuação do oponente somente quando seu turno começa, usando a área alcançável em até 5 pontos de movimento, conforme as regras de movimento do campo.

#### Scenario: Pontuar combatentes próximos
- **GIVEN** o turno do oponente está começando
- **WHEN** o observador avalia o campo
- **THEN** soma 1 ponto por cada invocação do jogador, incluindo a feiticeira, alcançável a partir do feiticeiro oponente com movimento 5; soma 3 se o feiticeiro oponente tiver menos de 10 HP; subtrai 1 por cada invocação oponente, incluindo o feiticeiro, alcançável a partir da feiticeira com movimento 5; e subtrai 3 se a feiticeira tiver 10 HP ou menos

#### Scenario: Remover pontos de condições que deixaram de existir
- **GIVEN** a pontuação é calculada no início de um novo turno do oponente
- **WHEN** uma condição que gerava pontos deixou de ser verdadeira, como a feiticeira recuperar mais de 10 HP
- **THEN** os pontos dessa condição não são incluídos no novo total

### Requirement: Manter a estratégia durante o turno
O sistema SHALL escolher a estratégia pela pontuação no início do turno e mantê-la até o próximo turno do oponente.

#### Scenario: Selecionar estratégia pela pontuação
- **WHEN** o total calculado é 5 ou mais, de 1 a 4, ou menor que 1
- **THEN** a estratégia escolhida é, respectivamente, defensiva, neutra ou ofensiva

#### Scenario: Não reavaliar a estratégia durante o turno
- **GIVEN** a estratégia do turno foi escolhida
- **WHEN** HP ou posições mudam antes do fim desse turno
- **THEN** o oponente mantém a estratégia atual e só pode recalculá-la no começo do próximo turno

#### Scenario: Comprar quando não há invocação na mão
- **GIVEN** o turno do oponente começa e sua mão não contém invocações
- **WHEN** a preparação inicial do turno é executada antes das regras da estratégia
- **THEN** o oponente gasta 1 energia e compra uma carta do topo do baralho se tiver energia e o baralho não estiver vazio, no máximo uma vez nesse turno

### Requirement: Comprar cartas conforme a estratégia
O sistema SHALL sortear a quantidade de compras estratégicas conforme a distribuição da estratégia e limitar cada compra a 1 energia.

#### Scenario: Sortear compras neutras
- **GIVEN** a estratégia do oponente é neutra
- **WHEN** ele decide a quantidade de compras estratégicas
- **THEN** escolhe 1, 2 ou 3 compras com probabilidades de 50%, 35% e 15%, respectivamente

#### Scenario: Sortear compras defensivas
- **GIVEN** a estratégia do oponente é defensiva
- **WHEN** ele decide a quantidade de compras estratégicas
- **THEN** escolhe 1, 2 ou 3 compras com probabilidades de 60%, 30% e 10%, respectivamente

#### Scenario: Sortear compras ofensivas
- **GIVEN** a estratégia do oponente é ofensiva
- **WHEN** ele decide a quantidade de compras estratégicas
- **THEN** escolhe 1, 2 ou 3 compras com probabilidades de 45%, 40% e 15%, respectivamente

#### Scenario: Limitar compras estratégicas por energia
- **GIVEN** a quantidade foi sorteada
- **WHEN** o oponente calcula quantas cartas pode comprar
- **THEN** compra no máximo o menor valor entre a quantidade sorteada e a metade inteira da energia atual, limitado também pela energia disponível e pelas cartas restantes no baralho

### Requirement: Definir a quantidade de invocações a posicionar
O sistema SHALL escolher uma quantidade de invocações por turno conforme a estratégia e limitar essa quantidade às cartas disponíveis na mão.

#### Scenario: Sortear invocações neutras
- **GIVEN** a estratégia é neutra e o oponente tem até 5 invocações em campo, incluindo seu feiticeiro
- **WHEN** define sua quantidade de posicionamentos
- **THEN** se a mão estiver vazia escolhe zero; caso contrário escolhe metade arredondada para baixo da mão, metade mais 1 ou metade menos 1, com probabilidades de 50%, 25% e 25%, respectivamente, limitando o resultado entre 1 e o total disponível na mão

#### Scenario: Sortear invocações defensivas
- **GIVEN** a estratégia é defensiva e o oponente tem até 4 invocações em campo, incluindo seu feiticeiro
- **WHEN** define sua quantidade de posicionamentos
- **THEN** se a mão estiver vazia escolhe zero; caso contrário escolhe metade arredondada para baixo da mão, metade mais 1 ou metade menos 1, com probabilidades de 30%, 55% e 15%, respectivamente, limitando o resultado entre 1 e o total disponível na mão

#### Scenario: Sortear invocações ofensivas
- **GIVEN** a estratégia é ofensiva e o oponente tem até 6 invocações em campo, incluindo seu feiticeiro
- **WHEN** define sua quantidade de posicionamentos
- **THEN** se a mão estiver vazia escolhe zero; caso contrário escolhe metade arredondada para baixo da mão, metade mais 1 ou metade menos 1, com probabilidades de 40%, 35% e 25%, respectivamente, limitando o resultado entre 1 e o total disponível na mão

#### Scenario: Limitar posicionamentos quando o campo está povoado
- **GIVEN** a quantidade de invocações em campo excede o limite da estratégia
- **WHEN** o oponente define seus posicionamentos
- **THEN** sorteia zero ou uma invocação com 50% de probabilidade para cada resultado e nunca posiciona mais cartas do que há em sua mão

### Requirement: Posicionar invocações e avançar conforme a estratégia
O sistema SHALL posicionar invocações em células válidas ao redor do feiticeiro oponente e usar energia para aproximar unidades dos alvos quando não houver posição válida ou durante os avanços posteriores.

#### Scenario: Encontrar posição válida para invocar
- **GIVEN** o oponente definiu um ou mais posicionamentos
- **WHEN** percorre as células adjacentes ao seu feiticeiro
- **THEN** posiciona uma carta aleatória da mão na primeira célula livre e válida encontrada, repetindo até atingir o limite definido ou não haver carta ou energia disponível

#### Scenario: Não há célula válida para invocar
- **GIVEN** nenhuma célula adjacente ao feiticeiro está livre e válida
- **WHEN** o oponente tenta posicionar uma invocação
- **THEN** se houver uma invocação oponente nessa área e energia para avançar, escolhe uma delas aleatoriamente e a move em direção ao feiticeiro do jogador ou ao alvo mais próximo conforme a probabilidade da estratégia

#### Scenario: Executar avanços após os posicionamentos
- **GIVEN** a estratégia terminou de posicionar invocações e o oponente tem mais de 3 energias
- **WHEN** inicia sua sequência de avanços
- **THEN** tenta sempre um avanço e depois sorteia avanços adicionais: neutro 50% e 20%, defensivo 10%, ofensivo 60% e 30%; cada avanço custa 1 energia e usa a invocação que requer menos movimentos para alcançar uma posição adjacente ao objetivo, escolhendo aleatoriamente em caso de empate

#### Scenario: Encerrar as ações do turno
- **WHEN** as decisões de compra, posicionamento e avanço terminam
- **THEN** o oponente encerra sua etapa de ações e a fase normal de batalha começa

### Requirement: Tornar as ações do oponente observáveis
O sistema SHALL mostrar a seleção de cada carta e destino antes e depois das ações do oponente, mantendo a câmera alinhada à seleção e os intervalos atuais entre as etapas.

#### Scenario: Acompanhar uma ação autônoma
- **GIVEN** o oponente está prestes a comprar, invocar ou avançar
- **WHEN** a etapa da ação é preparada e executada
- **THEN** o seletor e a câmera acompanham a carta ou célula envolvida, com os mesmos intervalos de observação já usados pelo turno do oponente
