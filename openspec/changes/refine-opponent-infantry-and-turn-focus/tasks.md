# Tasks

## 1. Prioridade e exclusão de movimentos da infantaria

- [x] 1.1 Fazer o planejamento priorizar até duas unidades distintas da infantaria rumo à feiticeira, apenas quando houver duas unidades e pelo menos duas ações de movimento sorteadas; verificar também orçamento menor, infantaria insuficiente, rota indisponível e que unidades que chegaram a alcance válido de batalha não sejam selecionadas novamente no mesmo turno. Adicionar testes em `tests/test_interface.py` e atualizar a descrição da estratégia no `README.md`.

## 2. Capacidade, recuperação e orçamento de energia

- [x] 2.1 Elevar a capacidade de ambos os lados para 12 e a recuperação nas transições de turno para 6, mantendo a energia inicial da partida e as distribuições atuais da IA; confirmar limite, recuperação e orçamento neutro, defensivo e ofensivo com 11/12 energias, assim como os 12 indicadores, em `tests/test_interface.py`; atualizar a seção de energia do `README.md`.

## 3. Foco de câmera por turno

- [x] 3.1 Notificar o observador de foco para centralizar no feiticeiro do dono no início do turno inicial do jogador, de cada turno do oponente e de cada turno subsequente do jogador; verificar posições focadas e preservação da seleção em `tests/test_interface.py` e atualizar a documentação da câmera no `README.md`.

## 4. Verificação integrada

- [x] 4.1 Executar `python -m unittest discover -s tests` e `openspec validate refine-opponent-infantry-and-turn-focus --strict`; confirmar que a suíte completa e a validação passam sem avisos.
