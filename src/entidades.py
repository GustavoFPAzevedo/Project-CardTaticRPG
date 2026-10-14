
import pygame


class entidades:
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        sprite: pygame.Surface | None = None,
    ) -> None:
        from src.compGrafica import compGrafica

        self.x = x
        self.y = y
        self.tamanho = tamanho
        self.selecionado = False
        self.sprite = sprite
        self.componente_grafico = compGrafica()

