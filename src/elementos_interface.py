import pygame

from src.entidades import entidades


class mao(entidades):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        cartas: list[entidades] | None = None,
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(x, y, tamanho, sprite)
        self.cartas = cartas if cartas is not None else []

    def desenhar(self, tela: pygame.Surface) -> None:
        self.componente_grafico.desenhar_entidade(tela, self)


class baralho(entidades):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        cartas: list[entidades] | None = None,
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(x, y, tamanho, sprite)
        self.cartas = cartas if cartas is not None else []

    @property
    def quantidade_cartas(self) -> int:
        return len(self.cartas)

    def comprar_carta(self, mao_destino: mao) -> entidades | None:
        if not self.cartas:
            return None

        carta = self.cartas.pop(0)
        mao_destino.cartas.append(carta)
        return carta

    def desenhar(self, tela: pygame.Surface) -> None:
        self.componente_grafico.desenhar_entidade(tela, self)


class contador_energias(entidades):
    def __init__(
        self,
        x: int,
        y: int,
        tamanho: tuple[int, int],
        energia_atual: int = 0,
        energia_maxima: int = 6,
        sprite: pygame.Surface | None = None,
    ) -> None:
        super().__init__(x, y, tamanho, sprite)
        self.energia_atual = energia_atual
        self.energia_maxima = energia_maxima

    def desenhar(self, tela: pygame.Surface) -> None:
        self.componente_grafico.desenhar_entidade(tela, self)


class fim_turno(entidades):
    def __init__(self, x: int, y: int, tamanho: tuple[int, int]) -> None:
        super().__init__(x, y, tamanho)

    def desenhar(self, tela: pygame.Surface) -> None:
        pygame.draw.rect(
            tela,
            (78, 94, 74),
            pygame.Rect(self.x, self.y, *self.tamanho),
            border_radius=max(1, round(self.tamanho[0] * 0.08)),
        )


class opcao_menu(entidades):
    def __init__(self, identificador: str, texto: str) -> None:
        super().__init__(0, 0, (0, 0))
        self.identificador = identificador
        self.texto = texto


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

    def desenhar(self, tela: pygame.Surface) -> None:
        self.componente_grafico.desenhar_entidade(tela, self)


class celula_mapa(entidades):
    def __init__(self, linha: int, coluna: int) -> None:
        super().__init__(0, 0, (0, 0))
        self.linha = linha
        self.coluna = coluna
