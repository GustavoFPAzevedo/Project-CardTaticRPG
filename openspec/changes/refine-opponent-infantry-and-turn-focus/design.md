# Design

## Context

`EstadoEstrategiaOponente` fornece os orçamentos de energia e movimento e a classificação da infantaria. `interface` prepara ações do oponente e calcula seus movimentos; `EstadoTurnoOponente` agenda essas ações. As duas torres têm capacidade 10 e cada lado recebe 5 energias nas transições atuais. `ComponenteRecursos` já desenha a quantidade de indicadores indicada pelo contador. `ObservadorFocoMapa` centraliza regiões selecionadas ou associadas a ações. Consulte as três specs delta para os contratos observáveis.

## Goals / Non-Goals

**Goals:**
- Aplicar a prioridade da infantaria apenas às ações de movimento sorteadas e usar unidades distintas quando houver movimentos legais.
- Manter o controle de unidades já posicionadas para batalha limitado ao turno atual do oponente.
- Alterar capacidade, recuperação e foco nas transições existentes sem mudar o valor inicial da partida nem as distribuições estratégicas da IA.
- Reutilizar o observador de foco e a renderização de energia existente.

**Non-Goals:**
- Forçar movimentos adicionais além do orçamento, alterar pesos ou faixas atuais de estratégia, ou revisar outras regras da IA.
- Mudar menus, terrenos, obstáculos ou a regra de manter uma unidade pronta para combate sem movê-la.
- Alterar a energia inicial do primeiro turno do jogador.

## Decisions

1. **Manter prioridades e controle de movimento no turno existente do oponente.** A seleção de planos prioriza aproximações da feiticeira antes das demais tarefas, contabilizando somente ações de movimento já sorteadas e usando duas unidades móveis distintas. O estado do turno do oponente mantém o progresso dessa prioridade e o conjunto de unidades que chegaram a alcance válido de batalha. Após um movimento executado com sucesso, a elegibilidade é determinada pelas regras de alvos adjacentes já usadas pela batalha; unidades elegíveis são filtradas do restante do planejamento até o turno terminar. Criar uma lista global permanente foi descartado porque permitiria que a restrição vazasse para turnos seguintes.

2. **Preservar integralmente a tabela de orçamento da IA para 9+ energias.** A capacidade passa a 12 e os valores 11 e 12 usam a mesma faixa, pesos e limite de gasto aplicados hoje a 9 e 10. Não se alteram os sorteios de saques/movimentos nem as faixas estratégicas. O orçamento continua limitado pela energia disponível.

3. **Atualizar os contadores e conservar o renderizador dinâmico.** Ambos os contadores passam a capacidade 12 e as transições já responsáveis pela recuperação concedem 6, sempre limitadas ao máximo. O valor inicial do primeiro turno do jogador permanece o atual. Como o renderizador itera sobre `energia_maxima`, a capacidade ampliada gera automaticamente os doze indicadores; manter a organização atual de cinco colunas é preferível a introduzir um layout novo.

4. **Notificar o observador de foco nas transições de turno.** No início do turno de cada lado, a célula do feiticeiro correspondente é enviada ao observador já existente. Isso centraliza a câmera sem acrescentar outro mecanismo de deslocamento ou alterar a entidade que está selecionada.

## Risks / Trade-offs

- **Unidade considerada pronta para batalha pode não receber alvo na resolução:** usar o mesmo conjunto de alvos adjacentes aceitos pelo combate e somente marcar após um movimento bem-sucedido mantém o filtro alinhado às regras existentes.
- **Dois movimentos legais distintos podem não existir apesar do orçamento:** nesses casos a prioridade aplica-se às opções legais disponíveis; não há gasto adicional nem movimento inválido.
- **Doze indicadores podem ocupar mais altura:** o renderizador atual calcula dinamicamente as linhas mantendo cinco colunas; verificar ambos os contadores na resolução de referência e em redimensionamento.
- **A centralização pode mudar a região vista no início do turno:** esta é a intenção da mudança; o observador deve alterar o foco da câmera sem substituir a seleção ou foco de interface do jogador.

## Migration Plan

Não há dados persistidos nem alteração de formato. Atualizar os testes focados de estratégia, turnos, energia e observador de câmera; atualizar o README com a nova recuperação, capacidade e comportamento de foco. Validar a change em modo estrito.
