import pygame

from classes.entidades import entidades


class torre(entidades):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        hp: int,
        movimento: int,
        defesa: int,
        alcance: int,
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(x, y, tamanho, sprite)
        self.hp = hp
        self.movimento = movimento
        self.defesa = defesa
        self.alcance = alcance