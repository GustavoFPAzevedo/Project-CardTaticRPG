# Proposal

## Why

`src/interface.py` concentra o controlador da tela, os estados do jogo e classes de suporte para mãos, baralho, energia, mapa e células. Separar essas responsabilidades em módulos coesos facilita localizar e manter as classes, sem mudar o funcionamento do jogo.

## What Changes

- Extrair os objetos de suporte da interface para um módulo próprio, agrupados por responsabilidade.
- Extrair os estados da interface para um módulo próprio.
- Manter o controlador da interface responsável pela composição dos objetos e pela coordenação da tela.
- Manter os componentes gráficos separados da lógica e atualizar as importações necessárias.
- Preservar os nomes e pontos de importação existentes quando necessário para evitar incompatibilidades.
- Não alterar comportamento, regras, controles ou apresentação do jogo.

## Capabilities

### New Capabilities

Nenhuma. Este refactor não introduz comportamento observável.

### Modified Capabilities

Nenhuma. Este refactor não altera requisitos funcionais.

## Impact

- `src/interface.py`: reduzir responsabilidades do módulo do controlador.
- Novos módulos em `src/` para classes de suporte da interface e estados, agrupados por responsabilidade.
- `src/componentes_interface.py`: permanece dedicado à renderização dos elementos gráficos.
- Módulos e testes que importam classes movidas: atualizar imports ou manter reexportações compatíveis.
- Testes automatizados: confirmar imports, construção dos objetos e comportamento existente sem regressões.
