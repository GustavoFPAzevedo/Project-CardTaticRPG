# Proposal

## Why

O mapa e as cartas em campo exibem informação visual excessiva: coordenadas ocupam cada célula e as cartas repetem atributos em um formato apertado. Durante movimentos e batalhas, falta uma visualização ampliada e consistente das cartas envolvidas, e os intervalos atuais de combate são curtos para acompanhar essa informação.

## What Changes

- Remover as coordenadas impressas nas células e reduzir em 25% a opacidade dos contornos do grid.
- Simplificar a informação permanente nas cartas em campo para nome centralizado no topo, `ATK` à esquerda e `HP` à direita.
- Exibir uma HUD em formato de carta, com três vezes o tamanho da carta da mão, ao selecionar uma invocação para movimento; mostrar nome e todos os atributos, com o contorno de equipe.
- Durante um combate ativo, exibir as cartas aliada e inimiga lado a lado, usando o mesmo formato ampliado e os contornos das respectivas equipes.
- Dobrar os intervalos existentes entre as etapas visuais de ataque e contra-ataque, preservando a coordenação pelo scheduler.

## Capabilities

### New Capabilities

- `card-presentation`: apresentação compacta das invocações no mapa e apresentação ampliada das cartas selecionadas para movimento ou envolvidas em combate.

### Modified Capabilities

Nenhuma. O inventário atual não contém specs existentes; esta mudança introduz uma capability.

## Impact

- Código de apresentação em `src/componentes_interface.py` e integração de estado em `src/interface.py`.
- Intervalos do State de batalha em `src/estados_interface.py`.
- Testes de renderização, seleção e temporização em `tests/test_interface.py`, com documentação correspondente no `README.md`.
