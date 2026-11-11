# Proposal

## Why

O jogo ainda usa cartas genéricas e não possui baralhos reais de criaturas; o sorteio atual cria placeholders, sem remover cartas de uma pilha. Adicionar cartas de criatura e uma operação de compra compartilhável dá ao jogador e ao oponente baralhos aleatorizados e mãos iniciais reais após o posicionamento.

## What Changes

- Definir os 12 perfis de criatura `E1`, `C1`, `A1`, `F1`, `E2`, `C2`, `A2`, `F2`, `E3`, `C3`, `A3` e `F3` com os valores fornecidos de HP, ataque, defesa e movimento.
- Criar dois baralhos independentes, um do jogador e outro do oponente, cada um com duas cópias de cada perfil (24 cartas por baralho) e ordem aleatória.
- Disponibilizar uma operação de compra reutilizável que retire a carta do topo da pilha e a adicione à mão correspondente; uma pilha vazia não fornece carta.
- Após a confirmação do posicionamento da feiticeira, comprar quatro cartas para a mão do jogador e quatro para a mão do oponente.
- Exibir nome e atributos (HP, ataque, defesa e movimento) nas cartas da mão do jogador, mantendo a mão do oponente oculta.
- Manter fora do escopo decisões e ações da IA do oponente e interações com o mapa.

## Capabilities

### New Capabilities

- `creature-card-decks`: catálogo de criaturas, criação e aleatorização de baralhos independentes, compra de cartas e distribuição das mãos iniciais.

### Modified Capabilities

Nenhuma.

## Impact

- `src/invocação.py`: instâncias das cartas com os valores de atributos fornecidos.
- `src/elementos_interface.py` e/ou novos módulos de cartas/baralhos: comportamento reutilizável de pilha e compra.
- `src/estados_interface.py` e `src/interface.py`: inicializar ambas as mãos após confirmar o posicionamento.
- `src/componentes_interface.py`: desenhar nome e atributos das cartas do jogador sem revelar as cartas do oponente.
- `tests/`: validar catálogo, composição e aleatorização dos baralhos, compra, mãos iniciais e preservação do fluxo de posicionamento.

Cada perfil é interpretado na ordem **nome, HP, ataque, defesa, movimento**. A classe `invocação` recebe atualmente os atributos numéricos na ordem HP, movimento, ataque, defesa; a criação das instâncias deve mapear os valores para os campos correspondentes, sem alterar os valores fornecidos.
