# Design

## Context

Consulte `proposal.md` para a motivação. No estado atual, `src/interface.py` define classes de suporte visual (`mao`, `baralho`, `contador_energias`, `mapa`, `celula_mapa`), os estados `EstadoPosicionamento` e `EstadoPartida`, e o controlador `interface`. A renderização já está em `src/componentes_interface.py`; entidades do jogo como `invocação`, `feitico`, `torre` e `mapa` já têm módulos próprios.

`main.py`, `tests/test_interface.py` e a tipagem de `componentes_interface.py` importam tipos de `src.interface`. Esses pontos de entrada devem continuar funcionando.

## Goals / Non-Goals

**Goals:**

- Agrupar classes de suporte da interface em `src/elementos_interface.py`.
- Mover os estados da interface para `src/estados_interface.py`.
- Deixar `src/interface.py` focado no controlador e na composição da tela.
- Manter os componentes gráficos em `src/componentes_interface.py`, sem lógica de estado do jogo.
- Preservar os símbolos importáveis de `src.interface` durante a reorganização.
- Preservar assinaturas, nomes, ordem de inicialização e resultados observáveis.

**Non-Goals:**

- Renomear classes ou padronizar o idioma dos identificadores.
- Consolidar as classes `mapa` que existem em módulos diferentes.
- Alterar arquitetura de jogo, regras, controles ou aparência.
- Dividir classes de entidades que já estão em arquivos dedicados.

## Decisions

1. **Agrupar elementos de suporte por responsabilidade.** Mover `mao`, `baralho`, `contador_energias`, `mapa` (a classe auxiliar atualmente definida em `interface.py`) e `celula_mapa` para `elementos_interface.py`. Essas classes representam elementos usados para compor a tela e dependem de `entidades`; mantê-las juntas evita um arquivo por classe trivial. As entidades existentes em seus módulos próprios permanecem intocadas.

2. **Separar a lógica dos estados.** Mover `EstadoInterface`, `EstadoPosicionamento` e `EstadoPartida` para `estados_interface.py`. Usar protocolo e anotações adiadas/TYPE_CHECKING para referenciar o controlador sem criar importação circular em runtime. Os estados continuam delegando as mesmas teclas e operações aos mesmos métodos do controlador.

3. **Manter `interface.py` como fachada compatível.** O módulo do controlador importa as classes movidas e as mantém disponíveis sob os nomes já usados, para que `from src.interface import interface` e os imports atuais dos testes/componentes não quebrem. Atualizar os imports internos para usar os módulos por responsabilidade; evitar uma migração de API pública dentro deste refactor.

4. **Manter a separação visual existente.** `componentes_interface.py` continua contendo desenho/renderização. Atualizar seus imports de tipos para apontar ao novo módulo de elementos sob `TYPE_CHECKING`, sem introduzir dependência circular nem mover código gráfico para os módulos de lógica.

5. **Verificar equivalência, não novo comportamento.** Antes e depois da extração, executar a suíte de testes, checar imports antigos e novos e comparar o fluxo/saída observável. Não adicionar requisitos funcionais nem alterar os testes para acomodar diferenças de comportamento.

## Risks / Trade-offs

- **Importações circulares entre controlador, estados e componentes** → os estados referenciam o controlador por protocolo e imports de tipo; elementos de interface não dependem do controlador; o controlador compõe esses módulos.
- **Consumidores dependentes dos caminhos de import atuais** → preservar reexportações em `src.interface` e cobrir os imports existentes em testes.
- **Mover classes com nomes semelhantes pode importar o tipo errado** → manter distinta a classe auxiliar `mapa` de `interface.py` e a entidade em `src/mapa.py`; não consolidá-las nesta mudança.

## Migration Plan

Mover as classes sem alterar corpos ou assinaturas, atualizar os imports e manter reexportações no módulo antigo. Executar testes e verificações de importação após cada grupo de extrações. Não há migração de dados; se a reorganização precisar ser revertida, restaurar as definições e imports no módulo anterior.
