from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from src.agendador_acoes import AgendadorAcoes


@dataclass(frozen=True)
class DestaqueCombate:
    linha: int
    coluna: int
    equipe: Literal["jogador", "oponente"]


class ObservadorVisualCombate:
    def __init__(self, agendador: AgendadorAcoes) -> None:
        self.agendador = agendador
        self._destaque_atual: DestaqueCombate | None = None
        self._destaque_alvo: DestaqueCombate | None = None
        self._agendamento_proximo: int | None = None
        self._agendamento_limpeza: int | None = None
        self._duracao_alvo = 0

    @property
    def destaque_atual(self) -> DestaqueCombate | None:
        return self._destaque_atual

    def notificar_ataque(
        self,
        posicao_atacante: tuple[int, int],
        equipe_atacante: Literal["jogador", "oponente"],
        posicao_alvo: tuple[int, int],
        equipe_alvo: Literal["jogador", "oponente"],
        intervalo_frames: int,
    ) -> None:
        if intervalo_frames < 2:
            raise ValueError("O intervalo do destaque deve ter ao menos 2 frames.")

        self.cancelar()
        self._destaque_atual = DestaqueCombate(
            *posicao_atacante,
            equipe_atacante,
        )
        self._destaque_alvo = DestaqueCombate(
            *posicao_alvo,
            equipe_alvo,
        )
        duracao_atacante = intervalo_frames // 2
        self._duracao_alvo = intervalo_frames - duracao_atacante
        self._agendamento_proximo = self.agendador.agendar(
            duracao_atacante,
            self._destacar_alvo,
        )

    def cancelar(self) -> None:
        if self._agendamento_proximo is not None:
            self.agendador.cancelar(self._agendamento_proximo)
            self._agendamento_proximo = None
        if self._agendamento_limpeza is not None:
            self.agendador.cancelar(self._agendamento_limpeza)
            self._agendamento_limpeza = None
        self._destaque_atual = None
        self._destaque_alvo = None

    def _destacar_alvo(self) -> None:
        self._agendamento_proximo = None
        self._destaque_atual = self._destaque_alvo
        self._agendamento_limpeza = self.agendador.agendar(
            self._duracao_alvo,
            self._limpar_destaque,
        )

    def _limpar_destaque(self) -> None:
        self._agendamento_limpeza = None
        self._destaque_atual = None
        self._destaque_alvo = None
