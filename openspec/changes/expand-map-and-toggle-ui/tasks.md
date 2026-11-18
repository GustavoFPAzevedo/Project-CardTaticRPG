# Tarefas

## 1. Grade e câmera do mapa

- [x] 1.1 Expandir a grade para 30×30 e calcular um tamanho único de célula quadrada, 10% acima da menor dimensão atual na escala de referência; testar quantidade de células, dimensões e redimensionamento.
- [x] 1.2 Separar o viewport da área lógica, implementar rolagem da câmera com margem e limites e desenhar somente conteúdo visível; testar seleção inicial, rolagem nas bordas e alinhamento de cartas, feiticeira e destaques.
- [x] 1.3 Atualizar o `README.md` para documentar o campo 30×30, o tamanho das células e a navegação com câmera; verificar que os controles descritos correspondem ao jogo.

## 2. UI alternável e foco

- [x] 2.1 Ocultar mão do jogador, mão do oponente e baralho por padrão, exibi-los sobre o mapa com `Tab` e manter ambas as energias sempre visíveis; testar visibilidade e ordem de desenho.
- [x] 2.2 Separar a navegação principal entre mapa e UI, preservar as duas seleções e aplicar os fallbacks de foco da especificação; testar alternância, navegação só por mão/baralho e retorno à última célula do mapa.
- [x] 2.3 Integrar `Tab` aos estados de posicionamento para alterar só a visibilidade, ocultar a UI ao iniciar posicionamento e restaurar o foco ao encerrá-lo; testar posicionamento inicial, invocação, movimento, confirmação e cancelamento.
- [x] 2.4 Atualizar o `README.md` com os controles de `Tab`, o foco separado e os painéis sempre visíveis; verificar a documentação junto dos testes de alternância.

## 3. Validação integrada

- [x] 3.1 Executar `python -m unittest discover` e `openspec validate expand-map-and-toggle-ui --strict`; confirmar os cenários das duas capacidades.
