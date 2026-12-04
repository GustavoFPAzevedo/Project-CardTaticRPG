from pathlib import Path

import pygame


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
        for evento, arquivo in self.arquivos.items():
            caminho = pasta / arquivo
            if not caminho.is_file():
                raise FileNotFoundError(
                    f"Arquivo de efeito sonoro não encontrado: {caminho}"
                )
            try:
                self._sons[evento] = pygame.mixer.Sound(str(caminho))
            except pygame.error as erro:
                raise RuntimeError(
                    f"Não foi possível carregar o efeito sonoro: {caminho}"
                ) from erro

    def notificar_movimento(self, celulas_percorridas: int = 1) -> None:
        if celulas_percorridas < 0:
            raise ValueError("A quantidade de células percorridas não pode ser negativa.")
        for _ in range(celulas_percorridas):
            self._sons["movimento"].play()

    def notificar_selecao(self) -> None:
        self._sons["selecao"].play()

    def notificar_ataque(self) -> None:
        self._sons["ataque"].play()
