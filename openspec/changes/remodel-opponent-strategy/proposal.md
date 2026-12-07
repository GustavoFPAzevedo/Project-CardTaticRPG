# Proposal

## Why

A política atual do oponente compra obrigatoriamente quando não tem invocações na mão e decide saques e avanços em etapas fixas, sem considerar a formação do exército. O novo planejamento de energia e a divisão entre infantaria e defesa devem tornar suas ações coerentes com a estratégia defensiva, neutra ou ofensiva escolhida para o turno.

## What Changes

- **BREAKING (comportamento):** remover a compra obrigatória quando não houver invocações na mão; saques passam a depender do orçamento e da alocação sorteados.
- Sortear o gasto total por faixa de energia e estratégia, limitando-o à energia disponível; dividir cada energia entre saque e movimento conforme a estratégia e o tamanho do exército.
- Ao atingir o limite de sete cartas, invocar segundo as regras atuais antes de tentar os saques ainda alocados; compras que continuem sem espaço ou baralho não são convertidas automaticamente em movimentos.
- Preservar a regra atual de quantidade de invocações a posicionar.
- Organizar unidades com movimento em infantaria e defesa: até 4 infantarias no modo defensivo, até 6 no neutro e todas exceto até 2 reservas no ofensivo. Manter as identidades dos grupos enquanto as unidades estiverem vivas.
- Fazer a infantaria avançar em formação, usando custo de rota legal para manter distância de até 5 células da unidade mais avançada; qualquer infantaria prioriza um alvo alcançável em até um movimento completo.
- Usar as unidades de defesa para combater invocações próximas ao feiticeiro oponente. Se a infantaria sofrer baixas, avançar reservas para repor cada unidade perdida, exceto quando uma infantaria tiver um alvo alcançável em até um movimento completo.
- No modo defensivo, se a mão e o deck acabarem, priorizar manter pelo menos três unidades na defesa, reclassificando infantaria apenas quando faltarem defensores e houver efetivo. Nos outros modos, manter reservas apenas quando a infantaria não precisar de mais unidades.
- Preservar a seleção/câmera, os intervalos atuais das ações automatizadas, o limite de mão e a fase normal de batalha após o turno do oponente.

## Capabilities

### New Capabilities
- `adaptive-opponent-strategy`: Define o orçamento de energia, os saques e a coordenação tática entre infantaria e defesa do oponente. Reutiliza o caminho da capability descrita na change anterior; ela ainda não consta no inventário de specs principais do projeto.

### Modified Capabilities
- Nenhuma. O inventário OpenSpec não contém specs principais publicadas. Esta mudança substitui explicitamente a regra de compra obrigatória da change `add-adaptive-opponent-decision-tree`.

## Impact

- Código: `src/estados_interface.py` para as políticas de estratégia e `src/interface.py` para o fluxo de turno, seleção de ações e coordenação das unidades.
- Testes: `tests/test_interface.py`, cobrindo distribuições, limites de energia/mão, formação, alvos prioritários, baixas e reposições.
- Documentação: `README.md`, atualizando a descrição da estratégia do oponente.
- Sem dependências novas nem alterações de API pública esperadas.
