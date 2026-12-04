# Tasks

## 1. Redimensionar o campo e reposicionar os feiticeiros

- [x] 1.1 Ajustar o grid para 20×20, preservar a zona inicial nas linhas 17–20 e colunas 6–15 e posicionar o feiticeiro oponente em 3,10; adicionar testes para dimensões, posições e validação da zona e atualizar no README a descrição do campo. Verificar com `python -m unittest tests.test_interface`.

## 2. Adicionar níveis de zoom

- [x] 2.1 Implementar os níveis 100%, 150% e 200% pelas teclas `1`, `2` e `3`, restritos ao turno principal do jogador e persistentes após redimensionamento; adicionar testes para níveis, fases e geometria e documentar os controles no README. Verificar com `python -m unittest tests.test_interface`.

## 3. Centralizar a câmera nas ações do campo

- [x] 3.1 Implementar o observador central de foco, independente da seleção da HUD, e conectá-lo às seleções, movimentos, invocações e ataques/contra-ataques; permitir foco junto às bordas exibindo somente espaço vazio fora do grid. Adicionar testes para foco, bordas e índices válidos e documentar o comportamento no README. Verificar com `python -m unittest tests.test_interface`.

## 4. Restaurar o foco da HUD após posicionamentos

- [x] 4.1 Após posicionar a feiticeira ou uma invocação, manter a HUD visível e selecionar a carta apropriada ou o baralho quando a mão estiver vazia, sem alterar o foco independente da câmera; cobrir os casos com testes e documentar o retorno de foco no README. Verificar com `python -m unittest tests.test_interface`.

## 5. Tornar explícitos os eventos de feedback sonoro

- [x] 5.1 Emitir som de movimento em mudanças válidas de seleção no mapa e na HUD, som de seleção no início de cada ação válida do oponente e som de ataque por ataque/contra-ataque, sem sons de seleção ou movimento para declarações e transições da batalha; cobrir contagem, momento e ações sem efeito com testes e atualizar a descrição de feedback no README. Verificar com `python -m unittest tests.test_observador_audio tests.test_interface`.

## 6. Manter a mão do oponente oculta

- [x] 6.1 Separar orientação das cartas da visibilidade do painel, manter versos visíveis durante as ações observáveis e preservar o contorno da carta selecionada sem revelar faces; adicionar testes de renderização/apresentação e documentar a regra no README. Verificar com `python -m unittest tests.test_interface`.

## 7. Aplicar limite de mão às compras do oponente

- [x] 7.1 Impedir compras obrigatórias e estratégicas acima de sete cartas, revalidando a capacidade antes de gastar energia ou receber a carta; testar mão cheia e limite atingido durante compras e documentar a regra no README. Verificar com `python -m unittest tests.test_interface`.

## 8. Verificar integração

- [x] 8.1 Executar a suíte completa e corrigir regressões relacionadas à mudança. Verificar com `python -m unittest discover -s tests`.
