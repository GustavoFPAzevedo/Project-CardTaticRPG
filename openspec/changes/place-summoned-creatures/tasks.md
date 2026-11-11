# Tasks

## 1. Células válidas

- [x] 1.1 Implementar e testar a elegibilidade das células de invocação: alcance de até uma linha e coluna, diagonais incluídas, célula da feiticeira excluída, limites do mapa, terreno livre e ausência de ocupação.

## 2. Estado de posicionamento da invocação

- [x] 2.1 Criar o estado de posicionamento iniciado com `Enter` sobre uma carta, com navegação `W`/`A`/`S`/`D` e cancelamento com `Esc`; testar início, navegação, cancelamento e preservação da carta na mão.
- [x] 2.2 Confirmar somente uma célula válida, colocar a invocação no mapa, removê-la da mão e dos itens selecionáveis e retornar à partida; testar que uma célula inválida não consome a carta.

## 3. Destaque, apresentação e documentação

- [x] 3.1 Passar as células válidas ao desenho do mapa e destacá-las durante o posicionamento inicial da feiticeira e o posicionamento de invocação; testar que só as células elegíveis mudam de cor e que a seleção continua distinguível.
- [x] 3.2 Desenhar no campo o nome e HP, ataque, defesa e movimento da invocação posicionada; testar a exibição dos cinco dados dentro da célula.
- [x] 3.3 Documentar no README como posicionar e cancelar uma invocação; executar `python -m unittest discover` e `openspec validate place-summoned-creatures --strict`, verificando os cenários da especificação.
