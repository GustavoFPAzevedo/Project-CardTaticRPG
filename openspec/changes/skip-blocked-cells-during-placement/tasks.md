# Tarefas

## 1. Navegação inicial e posicionamento de invocação

- [x] 1.1 Implementar a busca direcional pela primeira célula elegível e aplicá-la ao posicionamento inicial e de invocação; testar células bloqueadas consecutivas, avanço para a célula válida mais próxima e permanência quando não houver destino elegível.

## 2. Navegação durante movimento de cartas

- [x] 2.1 Usar os destinos alcançáveis da carta como critério de elegibilidade durante a navegação de movimento; testar salto de obstáculo com rota alternativa válida e bloqueio quando nenhum destino alcançável existir adiante.

## 3. Validação integrada

- [x] 3.1 Executar `python -m unittest discover` e `openspec validate skip-blocked-cells-during-placement --strict`; confirmar compatibilidade com os fluxos de posicionamento e movimento existentes.
