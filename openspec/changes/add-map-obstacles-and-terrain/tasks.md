# Tasks

## 1. Dados do mapa e paredes

- [x] 1.1 Inicializar o grid com a matriz 20×20 da spec e identificar campo normal, parede e terreno lento sem misturar terreno com ocupantes; adicionar teste que confira as 400 células e as posições iniciais válidas, atualizar a legenda do mapa no `README.md` e executar os testes focados de inicialização.
- [x] 1.2 Impedir posicionamento e passagem em paredes nas validações comuns e rotas, preservando terreno lento como transitável; adicionar testes de destino, caminho e rota alternativa com parede e executar os testes focados de posicionamento/movimento.

## 2. Custos de movimento e rotas táticas

- [x] 2.1 Atualizar a busca de rotas para custos exatos em meios-pontos: normal ortogonal 1, lento ortogonal 1,5, normal diagonal 2 e lento diagonal 3; cobrir saldo insuficiente e sequências com saldo fracionário em testes de alcance e execução, documentar as regras no `README.md` e executar os testes de movimento.
- [x] 2.2 Garantir que alcance, distâncias de rota e avanços da IA usem os mesmos custos e bloqueios; adicionar testes de planejamento para terreno lento, parede, rotas alternativas e limites táticos, atualizar o comportamento da IA no `README.md` e executar os testes táticos.

## 3. Representação visual do terreno

- [x] 3.1 Desenhar campo normal, paredes e terreno lento como base visual distinta sob cartas, seleção e alcance; testar diferenças visuais, sobreposições e zoom em `tests/test_interface.py`, documentar a legenda visual no `README.md` e executar os testes de renderização.

## 4. Verificação integrada

- [x] 4.1 Executar `python -m unittest discover -s tests` e `openspec validate add-map-obstacles-and-terrain --strict`; confirmar que a suíte completa e a validação passam sem avisos.
