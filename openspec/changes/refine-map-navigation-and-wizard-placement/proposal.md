# Proposal

## Why

Navegar pelo mapa exige pressionar repetidamente as teclas, e a câmera só começa a rolar quando o seletor chega perto demais da borda visível. Além disso, o posicionamento inicial da feiticeira cobre uma região ampla demais do campo e oferece poucas linhas para escolha.

## What Changes

- Fazer as teclas `W`, `A`, `S` e `D` moverem imediatamente ao serem pressionadas e repetirem o movimento a cada 7 frames enquanto permanecerem pressionadas, em toda navegação por teclado do jogo.
- Ajustar a margem da câmera para iniciar a rolagem quando o seletor estiver a três células da borda do viewport, preservando os limites atuais do mapa.
- Restringir o posicionamento inicial da feiticeira às quatro linhas inferiores e às dez colunas centrais do campo 30×30: linhas 27–30 e colunas 11–20 na numeração exibida.
- Iniciar a seleção na primeira célula válida da nova região, seguindo a ordem atual de varredura por linha e coluna.

## Capabilities

### New Capabilities
- `large-map-navigation`: repetição de movimento ao manter WASD pressionado e margem de três células para a câmera.
- `wizard-placement`: área válida e seleção inicial do posicionamento da feiticeira.

### Modified Capabilities

Não há especificações principais em `openspec/specs/` no momento. Os caminhos das novas capacidades reutilizam os nomes das especificações delta relacionadas já presentes em mudanças concluídas, evitando criar nomes concorrentes.

## Impact

- `main.py`: tratar pressionamento, liberação e repetição por frames das teclas de movimento.
- `src/interface.py` e `src/estados_interface.py`: atualizar a margem da câmera e a região válida/seleção inicial da feiticeira, mantendo os limites existentes.
- `tests/test_interface.py`: cobrir temporização da repetição, margem da câmera e limites da região de posicionamento.
- `README.md`: documentar os controles e a nova área de posicionamento.

Não altera as regras de movimento das invocações, o tamanho do mapa, o custo de energia, o combate ou as demais fases do jogo.
