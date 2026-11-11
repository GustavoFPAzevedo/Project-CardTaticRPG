# Tasks

## 1. Catálogo e baralhos

- [x] 1.1 Criar o catálogo dos doze perfis e a construção dos baralhos com duas instâncias independentes por perfil, embaralhando as duas pilhas; validar com testes os atributos, as 24 cartas por baralho, as cópias e a independência das instâncias.

## 2. Compra compartilhada

- [x] 2.1 Implementar a compra reutilizável do topo de um baralho para a mão correspondente, sem alteração quando a pilha estiver vazia; validar com testes para jogador e oponente e preservar os limites e o custo de energia da compra manual existente.

## 3. Abertura e apresentação da partida

- [x] 3.1 Integrar a distribuição de quatro cartas por lado à confirmação válida do posicionamento, sem custo de energia e antes da partida; validar que não há distribuição antes da confirmação e que os itens e contagens da interface refletem as cartas compradas.
- [x] 3.2 Atualizar a renderização para mostrar nome e HP, ataque, defesa e movimento das cartas reveladas do jogador, mantendo oculta a mão do oponente; validar cada campo exibido e a ocultação em testes de desenho.
- [x] 3.3 Atualizar a documentação do jogo sobre a distribuição das mãos e os dados exibidos nas cartas; executar `python -m unittest discover`, `openspec validate add-creature-card-decks --strict` e verificar que todos os cenários da especificação estão cobertos.
