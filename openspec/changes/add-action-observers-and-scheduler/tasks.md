# Tasks

## 1. Scheduler central

- [x] 1.1 Criar o scheduler por frames e migrar a repetição do teclado e as transições dos estados de turno/batalha, preservando 12/60/7 e 60/30 frames; adicionar testes de limites, execução única e não bloqueio, atualizar a seção de temporização do `README.md` e executar os testes focados.

## 2. Observador de áudio

- [x] 2.1 Carregar os três WAVs uma vez e notificar o observador somente em movimentos confirmados, ativações válidas por `Enter` e início de dano; verificar uma reprodução por célula/ação, incluindo contra-ataques e falhas de carregamento, com testes focados e documentação dos controles/sons no `README.md`.

## 3. Observador visual de combate

- [x] 3.1 Destacar atacante e alvo em sequência durante os intervalos existentes, usando as cores de equipe e metade do intervalo para cada destaque; testar ordem, cores, duração e ausência de atraso adicional, e documentar o feedback visual no `README.md`.

## 4. Integração

- [x] 4.1 Executar `python -m unittest discover`, `openspec validate add-action-observers-and-scheduler --strict` e `git diff --check`; confirmar que a suíte completa preserva os fluxos de entrada, combate e turno automatizado.
