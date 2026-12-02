import pygame

from src.invocação import invocação


class torre(invocação):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        nomeDaCarta: str,
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(
            x,
            y,
            tamanho,
            hp=20,
            movimento=0,
            ataque=0,
            defesa=0,
            nomeDaCarta=nomeDaCarta,
            sprite=sprite,
        )