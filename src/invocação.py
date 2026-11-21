import pygame

from src.entidades import entidades


class invocação(entidades):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        hp: int,
        movimento: int,
        ataque: int,
        defesa: int,
        nomeDaCarta: str,
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(x, y, tamanho, sprite)
        self.hp = hp
        self.hp_atual = hp
        self.movimento = movimento
        self.ataque = ataque
        self.defesa = defesa
        self.nomeDaCarta = nomeDaCarta