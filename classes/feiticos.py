import pygame

from classes.entidades import entidades


class feitico(entidades):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        efeito: str,
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(x, y, tamanho, sprite)
        self.efeito = efeito