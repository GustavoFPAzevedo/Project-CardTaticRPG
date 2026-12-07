import pygame

from src.entrada_teclado import EntradaTeclado
from src.interface import interface


def handle_input(entrada: EntradaTeclado) -> bool:
    return entrada.processar_eventos()


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Ars Tactica")
    screen = pygame.display.set_mode((1366, 768), pygame.RESIZABLE)
    clock = pygame.time.Clock()
    interface_jogo = interface()
    entrada = EntradaTeclado(interface_jogo)
    running = True

    while running and not interface_jogo.encerrar_solicitado:
        running = handle_input(entrada)
        if running and not interface_jogo.encerrar_solicitado:
            tela_atual = pygame.display.get_surface()
            if tela_atual is None:
                raise RuntimeError("A janela do jogo não possui uma superfície ativa.")
            screen = tela_atual
            interface_jogo.desenhar(screen)
            pygame.display.flip()
            clock.tick(60)
            interface_jogo.avancar_frame_turno()

    pygame.quit()


if __name__ == "__main__":
    main()
