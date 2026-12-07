from pathlib import Path

import pygame


NIVEIS_VOLUME = (0, 25, 50, 75, 100)


class ObservadorAudio:
    arquivos = {
        "movimento": "move_Tic.wav",
        "selecao": "select_Tic.wav",
        "ataque": "atk_Tic.wav",
    }

    def __init__(self, pasta_assets: Path | None = None) -> None:
        if pygame.mixer.get_init() is None:
            raise RuntimeError(
                "O mixer do Pygame deve estar inicializado antes dos efeitos sonoros."
            )

        pasta = (
            pasta_assets
            if pasta_assets is not None
            else Path(__file__).resolve().parents[1] / "assets" / "SFX"
        )
        self._sons: dict[str, pygame.mixer.Sound] = {}
        self._volume_percentual = 100
        for evento, arquivo in self.arquivos.items():
            caminho = pasta / arquivo
            if not caminho.is_file():
                raise FileNotFoundError(
                    f"Arquivo de efeito sonoro não encontrado: {caminho}"
                )
            try:
                som = pygame.mixer.Sound(str(caminho))
            except pygame.error as erro:
                raise RuntimeError(
                    f"Não foi possível carregar o efeito sonoro: {caminho}"
                ) from erro
            self._sons[evento] = som
            som.set_volume(1.0)

    @property
    def volume_percentual(self) -> int:
        return self._volume_percentual

    def definir_volume(self, percentual: int) -> None:
        if percentual not in NIVEIS_VOLUME:
            raise ValueError(
                f"O volume deve corresponder a um dos níveis: {NIVEIS_VOLUME}."
            )
        for som in self._sons.values():
            som.set_volume(percentual / 100)
        self._volume_percentual = percentual

    def notificar_movimento(self, celulas_percorridas: int = 1) -> None:
        if celulas_percorridas < 0:
            raise ValueError("A quantidade de células percorridas não pode ser negativa.")
        for _ in range(celulas_percorridas):
            self._sons["movimento"].play()

    def notificar_selecao(self) -> None:
        self._sons["selecao"].play()

    def notificar_ataque(self) -> None:
        self._sons["ataque"].play()
