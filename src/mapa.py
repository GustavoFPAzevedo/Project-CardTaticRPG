import pygame

from src.entidades import entidades


class mapa(entidades):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        grid_atributos: list[str],
        grid_cartas: list[str | entidades],
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(x, y, tamanho, sprite)
        self.grid_atributos = grid_atributos
        self.grid_cartas = grid_cartas