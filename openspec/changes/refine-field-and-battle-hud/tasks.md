# Tasks

## 1. Apresentação do mapa e das invocações

- [x] 1.1 Remover as coordenadas do mapa e desenhar os contornos das células vazias com 75% da opacidade atual; adicionar testes em `tests/test_interface.py` que verifiquem a ausência das coordenadas e a opacidade reduzida.
- [x] 1.2 Simplificar as informações das invocações em campo para nome centralizado, `ATK` à esquerda e `HP` à direita; testar o conteúdo e a disposição em `tests/test_interface.py` e atualizar a descrição visual do campo no `README.md`.

## 2. HUD ampliada de cartas

- [x] 2.1 Criar uma apresentação reutilizável de carta com três vezes as dimensões da carta padrão e integrar à seleção de movimento; testar escala, atributos, contorno verde e ocultação ao concluir ou cancelar em `tests/test_interface.py`, e documentar a HUD no `README.md`.
- [x] 2.2 Exibir a HUD de combate com a carta do jogador à esquerda e a do oponente à direita, contornos por dono e atributos atuais; testar ordem, cores, atualização dos dados e visibilidade durante a troca de ataques em `tests/test_interface.py`, e documentar a HUD no `README.md`.

## 3. Temporização de combate

- [x] 3.1 Dobrar os intervalos das fases regulares para 120 frames e do contra-ataque para 60, mantendo o scheduler existente; testar as transições de preparação, ataque, observação e contra-ataque em `tests/test_interface.py` e atualizar os tempos de combate no `README.md`.

## 4. Verificação integrada

- [x] 4.1 Executar `python -m unittest discover -s tests -p test_interface.py` e `openspec validate refine-field-and-battle-hud --strict`; confirmar que os testes e a validação passam sem avisos.
