from collections.abc import Callable

from src.elementos_interface import celula_mapa


class ObservadorFocoMapa:
    def __init__(
        self,
        aplicar_foco: Callable[[celula_mapa, bool], None],
    ) -> None:
        self._aplicar_foco = aplicar_foco
        self.celula_focada: celula_mapa | None = None
        self.centralizar = False

    def notificar_selecao(self, celula: celula_mapa) -> None:
        self._notificar(celula, centralizar=False)

    def notificar_acao(self, celula: celula_mapa) -> None:
        self._notificar(celula, centralizar=True)

    def reaplicar(self) -> None:
        if self.celula_focada is not None:
            self._aplicar_foco(self.celula_focada, self.centralizar)

    def _notificar(self, celula: celula_mapa, centralizar: bool) -> None:
        self.celula_focada = celula
        self.centralizar = centralizar
        self._aplicar_foco(celula, centralizar)
