# Tasks

## 1. Separar ataque e contra-ataque

- [x] 1.1 Dividir a resolução da batalha em etapas no estado existente: ataque inicial, espera de 30 frames e contra-ataque apenas se o alvo sobreviver; preservar preparação e observação de 60 frames. Verificar a transição do estado com testes focados de batalha.
- [x] 1.2 Adicionar testes para o dano inicial antes da espera, contra-ataque no 30º frame, eliminação sem contra-ataque e observação após a resolução; atualizar o README com a sequência e os atrasos e executar os testes focados de batalha.

## 2. Temporizar a movimentação do seletor

- [x] 2.1 Aplicar intervalo normal de 12 frames entre mudanças reais de posição, descartando entradas durante o intervalo; acelerar para 7 frames após 60 frames sem outra entrada e reiniciar a contagem quando houver novo input. Verificar a integração com as áreas de navegação existentes.
- [x] 2.2 Adicionar testes para movimentos imediatos e separados, descarte sem fila durante o intervalo, repetição rápida após 1 segundo, reset por outra tecla, reativação e soltura; atualizar o README e executar os testes focados de entrada.

## 3. Validar integração

- [x] 3.1 Executar `python -m unittest discover`, `openspec validate refine-battle-and-movement-timing --strict` e `git diff --check`; confirmar que todos passam.
