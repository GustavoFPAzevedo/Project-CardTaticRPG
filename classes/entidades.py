
import pygame


class entidades:
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        sprite: pygame.Surface | None = None,
    ) -> None:
        from classes.compGrafica import compGrafica

        self.x = x
        self.y = y
        self.tamanho = tamanho
        self.selecionado = False
        self.mouse_em_cima = False
        self.sprite = sprite
        self.componente_grafico = compGrafica()

    def desenhar(self, tela: pygame.Surface) -> None:
        self.componente_grafico.desenhar_entidade(tela, self)

    def verificar_selecionado(self) -> bool:
        self.verificar_mouse_em_cima()
        self.selecionado = self.mouse_em_cima and pygame.mouse.get_pressed()[0]
        return self.selecionado

    def verificar_mouse_em_cima(self) -> bool:
        retangulo = pygame.Rect(self.x, self.y, *self.tamanho)
        self.mouse_em_cima = retangulo.collidepoint(pygame.mouse.get_pos())
        return self.mouse_em_cima