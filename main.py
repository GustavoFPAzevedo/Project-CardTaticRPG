import pygame

from src.interface import interface


def handle_input(interface_jogo: interface) -> bool:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.VIDEORESIZE:
            tamanho = (event.w, event.h)
            pygame.display.set_mode(tamanho, pygame.RESIZABLE)
            interface_jogo.atualizar_tamanho(tamanho)
        if event.type == pygame.KEYDOWN:
            interface_jogo.processar_tecla(event.key)
    return True


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Ars Tactica")
    screen = pygame.display.set_mode((1366, 768), pygame.RESIZABLE)
    clock = pygame.time.Clock()
    interface_jogo = interface()
    running = True

    while running:
        running = handle_input(interface_jogo)
        if running:
            tela_atual = pygame.display.get_surface()
            if tela_atual is None:
                raise RuntimeError("A janela do jogo não possui uma superfície ativa.")
            screen = tela_atual
            interface_jogo.desenhar(screen)
            pygame.display.flip()
            clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
