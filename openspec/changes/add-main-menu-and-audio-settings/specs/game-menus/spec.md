# Spec Delta

## Purpose

Esta capacidade define como o jogador navega entre o menu inicial, as configurações e o menu pop-up durante a partida sem depender de mouse.

## ADDED Requirements

### Requirement: Initial menu precedes gameplay
Ao iniciar a aplicação, o sistema SHALL apresentar o menu inicial em vez de entrar diretamente no posicionamento da feiticeira.

#### Scenario: Aplicação inicia
- **WHEN** o jogador abre o jogo
- **THEN** o menu inicial aparece e a partida ainda não começou

### Requirement: Initial menu presents keyboard-selectable options
O menu inicial SHALL exibir o título centralizado horizontalmente, com fonte de tamanho 72 e centro vertical ligeiramente abaixo do meio da tela, e três opções alinhadas horizontalmente abaixo do título: iniciar, configurações e sair.

#### Scenario: Jogador navega pelo menu inicial
- **WHEN** o jogador usa `A` ou `D` para mover o seletor e `Enter` para ativar a opção selecionada
- **THEN** a opção selecionada fica identificável e é ativada sem uso do mouse

### Requirement: Starting the game uses the existing opening flow
Ativar a opção de iniciar SHALL iniciar a partida pelo posicionamento inicial da feiticeira, sem pular a distribuição inicial nem as regras existentes de abertura.

#### Scenario: Jogador inicia a partida
- **WHEN** o jogador ativa a opção de iniciar
- **THEN** a interface entra no posicionamento inicial da feiticeira

### Requirement: Main-menu settings can be opened and exited
A opção de configurações do menu inicial SHALL abrir as configurações de áudio; a opção de voltar SHALL retornar ao menu inicial.

#### Scenario: Jogador abre e fecha configurações iniciais
- **WHEN** o jogador abre configurações e ativa voltar
- **THEN** as configurações são substituídas pelo menu inicial

### Requirement: Menu controls use the keyboard selector
Todos os menus SHALL ser operáveis sem mouse pelo seletor de teclado: `A`/`D` navegam entre opções horizontais, `W`/`S` entre opções verticais, `Enter` ativa a opção focada e `A`/`D` ajustam o volume quando o controle de volume está focado.

#### Scenario: Jogador navega nas configurações pelo teclado
- **WHEN** o jogador usa `W`/`S` para focar o controle de volume ou voltar e `A`/`D` enquanto o volume está focado
- **THEN** o foco muda entre os controles e o volume pode ser ajustado sem uso do mouse

### Requirement: Main-menu exit terminates the application
Ativar a opção de sair no menu inicial SHALL encerrar o ciclo principal da aplicação de forma controlada.

#### Scenario: Jogador sai pelo menu inicial
- **WHEN** o jogador ativa a opção de sair
- **THEN** o ciclo principal termina e o jogo fecha

### Requirement: Pause menu is available during eligible player turns
Durante o estado normal do turno principal do jogador, `Esc` SHALL abrir um menu pop-up com opções de configurações e sair quando nenhuma invocação estiver em seleção para movimento. A navegação e ativação SHALL funcionar por teclado, sem uso do mouse.

#### Scenario: Jogador abre o menu pop-up
- **WHEN** o turno principal do jogador está ativo, nenhuma invocação está em seleção para movimento e o jogador pressiona `Esc`
- **THEN** o menu pop-up aparece com as opções de configurações e sair

### Requirement: Pause-menu settings return to the pause menu
A opção de configurações do menu pop-up SHALL abrir uma versão pop-up das configurações de áudio. Voltar das configurações SHALL retornar ao menu pop-up.

#### Scenario: Jogador retorna das configurações durante a partida
- **WHEN** o jogador abre as configurações pelo menu pop-up e ativa voltar
- **THEN** o menu pop-up permanece aberto

### Requirement: Pause menu can be dismissed with Escape
Enquanto o menu pop-up da partida estiver aberto, pressionar `Esc` SHALL fechá-lo e devolver o controle à partida sem alterar a seleção ou a visibilidade da HUD que existiam antes da abertura.

#### Scenario: Jogador fecha o menu pop-up
- **WHEN** o menu pop-up está aberto e o jogador pressiona `Esc`
- **THEN** o menu some e a partida retorna ao estado de interface anterior

### Requirement: Pause-menu exit terminates the application
Ativar a opção de sair no menu pop-up SHALL encerrar o ciclo principal da aplicação de forma controlada.

#### Scenario: Jogador sai durante a partida
- **WHEN** o jogador ativa sair no menu pop-up
- **THEN** o ciclo principal termina e o jogo fecha

### Requirement: Escape preserves active placement cancellation
Quando uma invocação estiver em posicionamento ou movimento, `Esc` SHALL manter o comportamento de cancelamento existente e não abrir o menu pop-up.

#### Scenario: Jogador cancela posicionamento ou movimento
- **WHEN** uma invocação está em posicionamento ou movimento e o jogador pressiona `Esc`
- **THEN** a operação é cancelada conforme o fluxo existente e o menu pop-up não aparece
