# Design

## Context

Consulte [proposal.md](./proposal.md) para a motivação e [specs/creature-card-decks/spec.md](./specs/creature-card-decks/spec.md) para os requisitos. Atualmente, `invocação` guarda os atributos da criatura; `baralho` e `mao` guardam listas de entidades; `interface` cria mãos com entidades genéricas e implementa a compra do jogador; `EstadoPosicionamento` confirma a posição e troca para `EstadoPartida`; `ComponenteMaos` mostra o texto genérico das cartas reveladas.

## Goals / Non-Goals

**Goals:**
- Construir dois baralhos compostos por objetos distintos de `invocação`, preservando a lista de cartas como representação da pilha.
- Reutilizar o mesmo mecanismo de retirar do topo e adicionar à mão para os dois lados.
- Fazer a transição do estado de posicionamento distribuir as mãos iniciais uma única vez antes de iniciar a partida.
- Manter a energia e o limite da compra manual do jogador separados da distribuição inicial, que não custa energia.
- Renderizar os atributos da mão revelada sem expor as cartas da mão do oponente.

**Non-Goals:**
- Decidir ou executar ações da IA do oponente.
- Mudar regras de mapa, movimentação ou atributos de cartas após sua criação.

## Decisions

### Catálogo e construção de baralhos

Manter os dados dos doze perfis em um catálogo explícito e criar cada carta usando os argumentos nomeados de `invocação`. Isso evita confundir a ordem de entrada solicitada (HP, ataque, defesa, movimento) com a ordem posicional do construtor (HP, movimento, ataque, defesa). Uma fábrica de baralho constrói duas instâncias independentes por perfil e embaralha a lista de cada lado separadamente.

Alternativa considerada: armazenar os perfis como cartas pré-construídas e duplicar referências. Rejeitada porque uma carta representa uma instância com estado de jogo próprio; as cópias devem ser objetos distintos.

### Compra compartilhada

Centralizar a compra em um comportamento reutilizável que recebe o baralho de origem e a mão de destino, retira o primeiro item da pilha e o adiciona à mão. Se a pilha estiver vazia, não altera os dois lados. A interface continua responsável pelos efeitos específicos da compra manual do jogador, como limite de mão, energia e atualização dos itens selecionáveis; a distribuição inicial chama o mesmo mecanismo de transferência sem custo manual.

Alternativa considerada: manter regras duplicadas para a mão do oponente e a do jogador. Rejeitada porque divergiriam em remoção da pilha e tratamento de pilha vazia.

### Abertura da partida

Manter a distribuição no fluxo do padrão State: quando `EstadoPosicionamento` aceita uma confirmação válida, ele solicita à interface a distribuição de quatro cartas de cada baralho antes de mudar para `EstadoPartida`. Assim, entradas recebidas durante o posicionamento não distribuem cartas, e a confirmação que efetua a transição não pode repetir a distribuição.

### Apresentação das cartas

Usar `ComponenteMaos` para desenhar o nome e os quatro atributos quando a mão for revelada; manter o ramo existente de cartas ocultas sem desenhar dados específicos da carta. Isso preserva a distinção visual atual entre as mãos e não introduz outra camada gráfica.

Alternativa considerada: desenhar valores diretamente em `interface`. Rejeitada porque duplicaria responsabilidades já centralizadas no componente de mãos.

### Contagem de cartas

Usar o tamanho da lista do baralho como fonte de verdade para sua quantidade, inclusive na apresentação visual e nas verificações de pilha vazia. Isso evita manter um contador separado que possa divergir das cartas efetivamente removidas.

## Risks / Trade-offs

- [A ordem de argumentos posicional de `invocação` difere da ordem dos dados fornecidos] → Criar as cartas com argumentos nomeados e testar os doze perfis e seus valores.
- [A compra manual existente tem regras de energia e limite que não se aplicam à abertura] → Separar a transferência comum da validação e do custo da compra manual; testar que a distribuição inicial não reduz energia.
- [A aleatorização pode tornar testes frágeis se dependerem de uma ordem específica] → Validar composição e remoção, sem exigir uma sequência fixa de embaralhamento.
- [Nomes e atributos podem não caber em cartas em uma resolução reduzida] → Usar o texto pequeno já disponível e validar a renderização no tamanho de tela usado pelos testes.
