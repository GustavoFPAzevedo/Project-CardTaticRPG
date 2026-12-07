# Proposal

## Why

Ao navegar pelo mapa, a câmera mantém o seletor visível dentro de uma margem e só desloca o enquadramento quando essa margem é cruzada, causando mudanças repentinas de posição. Centralizar o seletor em cada movimento e encaminhar os focos pelo observador existente deixa o acompanhamento previsível e consistente com os demais focos do jogo.

## What Changes

- Centralizar a câmera imediatamente na célula selecionada sempre que o seletor se mover pelo mapa.
- Encaminhar alterações de foco da câmera pelo observador central, incluindo focos reaplicados após redimensionamento ou mudança de zoom.
- Preservar os limites lógicos do mapa e o espaço vazio além de suas bordas quando uma célula de borda for centralizada.
- Não adicionar animação ou interpolação à movimentação da câmera.

## Capabilities

### New Capabilities
- `map-camera-navigation`: Define o acompanhamento da seleção no mapa e o encaminhamento uniforme dos focos pela câmera.

### Modified Capabilities
- Nenhuma. O inventário OpenSpec do projeto não contém specs principais existentes para modificar.

## Impact

- Código: `src/observador_foco_mapa.py`, `src/interface.py` e os caminhos de navegação em `src/estados_interface.py`.
- Testes: `tests/test_interface.py`, cobrindo centralização imediata em movimentos do seletor, focos reaplicados e células nas bordas.
- Documentação: `README.md`, atualizando o comportamento de navegação da câmera.
- Sem novas dependências ou mudanças de API pública esperadas.
