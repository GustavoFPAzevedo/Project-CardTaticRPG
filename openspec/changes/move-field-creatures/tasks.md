# Tarefas

## 1. Alcance e caminhos válidos

- [x] 1.1 Calcular destinos alcançáveis com custo ortogonal 1 e diagonal 2; testar alcance, limites do mapa, terreno inválido, cartas, feiticeira, rotas alternativas e bloqueio diagonal quando ambos os vizinhos ortogonais estiverem bloqueados.

## 2. Iniciar e cancelar a fase de movimento

- [x] 2.1 Generalizar o estado de posicionamento existente sem adicionar uma classe de estado e permitir iniciar ou cancelar a movimentação; testar carta sem movimento, energia insuficiente e cancelamento com `Esc` sem alterar mapa ou energia.

## 3. Destinos e confirmação

- [x] 3.1 Destacar apenas destinos livres alcançáveis durante a escolha de movimento; testar destinos elegíveis, bloqueados, feiticeira e célula de origem no desenho do mapa.
- [x] 3.2 Confirmar movimentação válida transferindo a mesma carta entre células e consumindo 1 energia somente após confirmação; testar destino inválido, energia, origem e destino após confirmação.

## 4. Validação integrada

- [x] 4.1 Executar `python -m unittest discover` e `openspec validate move-field-creatures --strict`; confirmar que todos os cenários da especificação passam.
