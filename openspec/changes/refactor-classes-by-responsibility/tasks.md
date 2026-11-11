# Tasks

## 1. Elementos de interface

- [x] 1.1 Mover `mao`, `baralho`, `contador_energias`, `mapa` e `celula_mapa` para `src/elementos_interface.py`, preservando corpos e assinaturas; manter os imports antigos em `src.interface` e verificar construção e identidade das classes com testes.

## 2. Estados da interface

- [x] 2.1 Mover `EstadoInterface`, `EstadoPosicionamento` e `EstadoPartida` para `src/estados_interface.py`, evitando imports circulares; verificar com os testes de interface que transições, navegação e confirmação continuam idênticas.

## 3. Importações e regressão

- [x] 3.1 Atualizar os imports de tipos de `src/componentes_interface.py` para os módulos por responsabilidade, mantendo-o dedicado à renderização; verificar que imports de produção e testes continuam resolvendo sem ciclos.
- [x] 3.2 Executar `python -m unittest discover` e `python -m compileall -q main.py src tests`; verificar que a reorganização não altera o comportamento existente nem a API de importação de `src.interface`.
