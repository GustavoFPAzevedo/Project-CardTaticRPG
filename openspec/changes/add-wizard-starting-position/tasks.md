# Tasks

## 1. Fase de posicionamento e entrada

- [x] 1.1 Implementar estados State para posicionamento e partida e delegar a entrada ao estado ativo; verificar com testes que a partida começa no posicionamento, inicia na primeira célula das duas linhas inferiores e bloqueia ações normais.
- [x] 1.2 Implementar navegação `W`, `A`, `S` e `D` somente entre células válidas nas duas últimas linhas; verificar com testes que as três linhas superiores e posições fora do mapa não podem ser selecionadas.
- [x] 1.3 Confirmar com `Enter` ou `Enter` do teclado numérico, registrar a posição inicial e transitar para a partida; verificar com testes a posição registrada e a retomada das ações existentes.

## 2. Representação visual e instruções

- [x] 2.1 Desenhar um marcador persistente da feiticeira na célula confirmada, distinto do destaque de seleção; verificar em teste com uma superfície Pygame que o marcador aparece na célula correta e permanece após a seleção mudar.
- [x] 2.2 Atualizar o `README.md` para explicar os controles de posicionamento e confirmação; verificar que as instruções correspondem ao comportamento implementado.

## 3. Verificação integrada

- [x] 3.1 Executar `python -m unittest discover` e `python -m compileall main.py src`; verificar também o fluxo completo de posicionamento, bloqueio de ações antes da confirmação, marcador visível e retomada da partida.
