# Tasks

## 1. Políticas de energia por estratégia

- [x] 1.1 Implementar nos estados de estratégia os orçamentos por faixa de energia e estratégia, limitando-os à energia disponível; adicionar testes para limites de faixa, pesos e energia zero e executar `python -m unittest discover -s tests -p "test_interface.py"`.
- [x] 1.2 Implementar a alocação independente de cada energia entre saque e movimento conforme estratégia e quantidade de unidades em campo; adicionar testes para ambos os lados dos limites de cinco unidades e executar `python -m unittest discover -s tests -p "test_interface.py"`.
- [x] 1.3 Atualizar no README as distribuições de orçamento e alocação por estratégia; conferir que os valores documentados correspondem aos estados e testes.

## 2. Fluxo de saques e invocações

- [x] 2.1 Substituir a compra obrigatória pelo plano temporário do turno, consumir somente saques alocados e preservar uma única cota de invocações ao intercalar invocações para liberar espaço; adicionar testes para mão vazia, limite de sete cartas, baralho vazio e energia não gasta em ações impossíveis e executar `python -m unittest discover -s tests -p "test_interface.py"`.
- [x] 2.2 Preservar a distribuição atual de quantidade de invocações ao intercalar compras e posicionamentos; adicionar testes para a cota não ser sorteada novamente e para posicionamentos limitados por cartas na mão e células válidas, com avanços dependentes de energia alocada, executando `python -m unittest discover -s tests -p "test_interface.py"`.
- [x] 2.3 Atualizar no README a regra de saque, limite de mão e intercalamento de invocações; conferir que a compra obrigatória antiga não permaneça documentada.

## 3. Papéis, formação e prioridades de movimento

- [x] 3.1 Implementar a classificação persistente de infantaria e defesa, os limites por estratégia, a seleção inicial por custo de rota e a reclassificação mínima em mudanças de estratégia; adicionar testes para preservação de papéis, baixas e meta defensiva de três unidades sem cartas e executar `python -m unittest discover -s tests -p "test_interface.py"`.
- [x] 3.2 Implementar movimentos da infantaria em formação, prioridade de alvos alcançáveis em um movimento, defesa regional e reposição de baixas; reutilizar os custos de rota legal e adicionar testes para bloqueios, distância de cinco células, alvo prioritário, múltiplas baixas e reserva sem rota, executando `python -m unittest discover -s tests -p "test_interface.py"`.
- [x] 3.3 Atualizar no README os papéis, limites e prioridades táticas; conferir que as regras descritas correspondem à spec e aos testes.

## 4. Integração

- [x] 4.1 Verificar o turno completo com saques, invocações, avanços, seleção/câmera e início da fase de batalha; executar `python -m unittest discover -s tests` e validar a change OpenSpec em modo estrito, resolvendo qualquer falha antes de concluir.
