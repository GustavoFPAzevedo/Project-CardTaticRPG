# Design

## Context

`interface.processar_tecla` concentra a seleção e as ações de teclado. A tela começa com uma carta selecionada; `Enter` pode sacar cartas e `W`, `A`, `S` e `D` navegam entre elementos. Ao tentar sair do mapa por uma borda, a navegação atual pode continuar para um elemento fora do mapa.

O mapa tem 8×5 células. `grid_atributos` marca todas como `campo` e `grid_cartas` está vazio. `ComponenteMapa` já desenha a célula selecionada, mas não há entidade visual da feiticeira nem sprites disponíveis em `assets`.

## Goals / Non-Goals

**Goals:**

- Representar o posicionamento e a partida como estados distintos.
- Restringir a navegação de posicionamento ao mapa e bloquear outras ações até a confirmação.
- Registrar a célula confirmada e mantê-la visível como posição da feiticeira após iniciar a partida.
- Retomar as interações de teclado existentes depois da transição de estado.

**Non-Goals:**

- Alterar as regras de cartas, energia, turnos ou combate.
- Permitir interações fora do mapa durante o posicionamento.
- Criar arte final ou adicionar dependências de imagem.

## Decisions

1. **Delegar o teclado ao estado ativo.** A interface mantém um objeto de estado: o estado de posicionamento trata somente navegação no grid e confirmação; ao confirmar, registra a célula e muda para o estado da partida, que preserva o processamento de teclado existente. Isso segue o padrão State definido no contexto do projeto. Uma flag booleana com condicionais em `processar_tecla` seria menor no curto prazo, mas espalharia o comportamento das fases pelo mesmo fluxo e não atenderia a essa diretriz.

2. **Validar células com os dados do mapa atual e a zona de posicionamento.** Uma célula é válida quando está dentro do grid, tem atributo `campo`, não contém carta e pertence a uma das duas últimas linhas. No mapa atual, isso permite as 16 células das linhas inferiores. Se uma tecla tentar mover para fora do mapa, para uma das três linhas superiores ou para uma célula inválida, a seleção permanece onde está; o estado de posicionamento não usa a navegação geométrica geral que pode selecionar outros elementos.

3. **Manter posição e seleção visual separadas.** A célula selecionada durante o posicionamento recebe o destaque de navegação. Ao confirmar, a posição da feiticeira é armazenada separadamente e `ComponenteMapa` desenha nela um marcador persistente, distinguível do destaque de seleção. Como não há sprites, o primeiro marcador usa primitivas de desenho do Pygame; arte específica fica para outra mudança.

4. **Iniciar a seleção na primeira célula válida.** A seleção começa na coluna mais à esquerda da primeira das duas linhas inferiores (a quarta linha do mapa atual). `Enter` e a tecla Enter do teclado numérico podem confirmar, preservando o suporte que o processamento atual já oferece.

## Risks / Trade-offs

- **O marcador inicial será simples e não representará arte final.** Usar um marcador contrastante, separado visualmente do contorno amarelo de seleção, mantém a posição legível sem incluir criação de assets.
- **A posição ainda não se conecta a uma entidade de feiticeira existente.** Guardar a célula confirmada como posição da partida atende ao fluxo atual; associá-la a uma entidade de jogo pode ser feito quando essa entidade existir.

## Migration Plan

Não há dados persistidos para migrar. Cada nova execução começa no estado de posicionamento.
