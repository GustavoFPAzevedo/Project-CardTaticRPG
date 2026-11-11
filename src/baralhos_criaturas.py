import random

from src.elementos_interface import baralho
from src.invocação import invocação

PerfilCriatura = tuple[str, int, int, int, int]

PERFIS_CRIATURAS: tuple[PerfilCriatura, ...] = (
    ("E1", 6, 2, 0, 3),
    ("C1", 5, 2, 0, 3),
    ("A1", 4, 1, 0, 2),
    ("F1", 5, 3, 0, 4),
    ("E2", 3, 2, 0, 5),
    ("C2", 4, 2, 0, 4),
    ("A2", 3, 0, 0, 4),
    ("F2", 5, 2, 0, 4),
    ("E3", 6, 2, 0, 0),
    ("C3", 4, 2, 0, 3),
    ("A3", 3, 1, 0, 2),
    ("F3", 5, 1, 0, 4),
)


def criar_baralho_criaturas() -> baralho:
    cartas = [
        invocação(
            0,
            0,
            (0, 0),
            hp=hp,
            movimento=movimento,
            ataque=ataque,
            defesa=defesa,
            nomeDaCarta=nome,
        )
        for nome, hp, ataque, defesa, movimento in PERFIS_CRIATURAS
        for _ in range(2)
    ]
    random.shuffle(cartas)
    return baralho(0, 0, (0, 0), cartas)
