from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass
class _Agendamento:
    quadro_execucao: int
    callback: Callable[[], None]
    intervalo_repeticao: int | None


class AgendadorAcoes:
    def __init__(self) -> None:
        self.quadro_atual = 0
        self._proximo_id = 0
        self._agendamentos: dict[int, _Agendamento] = {}

    def agendar(
        self,
        intervalo_frames: int,
        callback: Callable[[], None],
        repetir: bool = False,
    ) -> int:
        if intervalo_frames <= 0:
            raise ValueError("O intervalo do agendamento deve ser positivo.")

        identificador = self._proximo_id
        self._proximo_id += 1
        self._agendamentos[identificador] = _Agendamento(
            self.quadro_atual + intervalo_frames,
            callback,
            intervalo_frames if repetir else None,
        )
        return identificador

    def cancelar(self, identificador: int) -> None:
        self._agendamentos.pop(identificador, None)

    def avancar_frame(self) -> None:
        self.quadro_atual += 1
        vencidos = sorted(
            identificador
            for identificador, agendamento in self._agendamentos.items()
            if agendamento.quadro_execucao <= self.quadro_atual
        )
        for identificador in vencidos:
            agendamento = self._agendamentos.get(identificador)
            if agendamento is None:
                continue
            if agendamento.intervalo_repeticao is None:
                del self._agendamentos[identificador]
            else:
                agendamento.quadro_execucao += agendamento.intervalo_repeticao
            agendamento.callback()
