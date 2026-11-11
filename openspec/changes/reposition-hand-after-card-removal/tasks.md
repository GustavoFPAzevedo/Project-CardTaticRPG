# Tarefas

## 1. Recalcular a disposição após remoções

- [x] 1.1 Centralizar a remoção de cartas e recalcular o layout da mão afetada conforme sua quantidade atual; testar remoções das mãos do jogador e do oponente, preservação da ordem e ausência de reposição.
- [x] 1.2 Testar a remoção da última carta e verificar que nenhuma carta removida continua desenhada na mão.

## 2. Validação de integração

- [x] 2.1 Executar `python -m unittest discover` e `openspec validate reposition-hand-after-card-removal --strict`; confirmar que todos os cenários da especificação passam.
