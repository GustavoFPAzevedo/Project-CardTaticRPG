# Proposal

## Why

O mapa atual não oferece obstáculos permanentes nem terrenos com custos distintos, limitando o planejamento tático e a leitura espacial das rotas. A matriz proposta introduz barreiras e áreas de deslocamento lento, exigindo que o movimento do jogador e os cálculos de rota da IA respeitem o mesmo terreno.

## What Changes

- Definir o layout inicial fixo de 20×20 células usando a matriz fornecida: `0` representa campo normal, `1` parede intransponível e `2` terreno lento.
- Impedir que paredes sejam usadas para posicionamento, passagem ou destino, tratando-as como células ocupadas por invocações.
- Cobrar 1 ponto por célula normal ortogonal e 1,5 por célula de terreno lento; conservar o custo diagonal atual de 2 em terreno normal e multiplicá-lo por 1,5 (3) ao entrar diagonalmente em terreno lento. O movimento restante não permite entrar em uma célula cujo custo exceda o saldo.
- Diferenciar visualmente campo normal, paredes e terreno lento sem exigir novos assets.
- Aplicar os mesmos custos e bloqueios às rotas do jogador, à seleção de destinos e ao planejamento tático do oponente.

## Capabilities

### New Capabilities
- `map-terrain`: Define o layout do terreno, sua representação visual e as regras de bloqueio e custo de deslocamento.

### Modified Capabilities
- Nenhuma. O repositório não possui specs principais existentes; os requisitos serão introduzidos na nova capability.

## Impact

- Áreas prováveis: `src/interface.py` (inicialização do mapa, validação, busca de rotas e alcance), `src/componentes_interface.py` (renderização do terreno), `tests/test_interface.py` e `README.md`.
- A implementação deve integrar os custos fracionários à busca de rotas existente, hoje baseada em custos inteiros, sem divergir entre regras de movimento do jogador e da IA.
- Não há mudança de dependências externas. As posições iniciais e regras de cartas, combate e economia permanecem inalteradas.
