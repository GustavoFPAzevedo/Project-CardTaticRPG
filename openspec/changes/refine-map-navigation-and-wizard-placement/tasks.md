# Tasks

## 1. Repetição das teclas de navegação

- [x] 1.1 Implementar em `main.py` o registro de WASD pressionado, movimento inicial imediato e repetição a cada 7 frames, encerrada em `KEYUP`; testar passo inicial único, repetição no intervalo e interrupção ao soltar.
- [x] 1.2 Atualizar o `README.md` para explicar que WASD move imediatamente e repete a cada 7 frames enquanto pressionado; verificar que o controle descrito corresponde ao loop do jogo.

## 2. Margem da câmera

- [x] 2.1 Ajustar a câmera para usar três células de margem, respeitando limites do mapa e viewports pequenos; testar o acionamento da rolagem, a seleção visível e os limites horizontal e vertical.
- [x] 2.2 Documentar no `README.md` que a câmera começa a rolar quando o seletor entra na margem de três células; conferir a descrição em uma janela redimensionada.

## 3. Zona inicial da feiticeira

- [x] 3.1 Permitir posicionamento inicial somente nas linhas 27–30 e colunas 11–20, iniciar na primeira célula da zona e manter as restrições de terreno e ocupação; testar bordas incluídas/excluídas, seleção inicial e confirmação inválida.
- [x] 3.2 Atualizar o `README.md` para informar a área válida de posicionamento inicial; conferir que linhas e colunas descritas correspondem ao campo 30×30.

## 4. Validação integrada

- [x] 4.1 Executar `python -m unittest discover`, `openspec validate refine-map-navigation-and-wizard-placement --strict` e `git diff --check`; confirmar que a implementação e os artefatos estão válidos.
