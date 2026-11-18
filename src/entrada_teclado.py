import pygame

from src.interface import interface


class EntradaTeclado:
    teclas_movimento = frozenset(
        (pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d)
    )
    intervalo_repeticao = 7

    def __init__(self, interface_jogo: interface) -> None:
        self.interface_jogo = interface_jogo
        self.teclas_movimento_pressionadas: dict[int, int] = {}

    def processar_eventos(self) -> bool:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.teclas_movimento_pressionadas.clear()
                return False
            if evento.type == pygame.VIDEORESIZE:
                tamanho = (evento.w, evento.h)
                pygame.display.set_mode(tamanho, pygame.RESIZABLE)
                self.interface_jogo.atualizar_tamanho(tamanho)
            elif evento.type == pygame.KEYDOWN:
                if evento.key in self.teclas_movimento:
                    if evento.key not in self.teclas_movimento_pressionadas:
                        self.teclas_movimento_pressionadas[evento.key] = 0
                        self.interface_jogo.processar_tecla(evento.key)
                else:
                    self.interface_jogo.processar_tecla(evento.key)
            elif evento.type == pygame.KEYUP:
                self.teclas_movimento_pressionadas.pop(evento.key, None)
            elif evento.type == pygame.WINDOWFOCUSLOST:
                self.teclas_movimento_pressionadas.clear()
        return True

    def avancar_frame(self) -> None:
        for tecla, quadros in tuple(self.teclas_movimento_pressionadas.items()):
            quadros += 1
            if quadros == self.intervalo_repeticao:
                self.interface_jogo.processar_tecla(tecla)
                quadros = 0
            self.teclas_movimento_pressionadas[tecla] = quadros
