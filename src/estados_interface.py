from __future__ import annotations

from typing import Protocol

import pygame

from src.elementos_interface import celula_mapa, mao
from src.entidades import entidades
from src.invocação import invocação


class ControladorInterface(Protocol):
    colunas_mapa: int
    linhas_mapa: int
    selecao_atual: entidades
    celulas_mapa: list[celula_mapa]
    mao_jogador: mao
    estado_partida: EstadoInterface
    estado_atual: EstadoInterface
    posicao_feiticeira: celula_mapa | None

    def _celula_valida(self, linha: int, coluna: int) -> bool: ...

    def _celula_valida_invocacao(self, linha: int, coluna: int) -> bool: ...

    def _selecionar(self, destino: entidades) -> None: ...

    def _distribuir_maos_iniciais(self) -> None: ...

    def _confirmar_posicionamento_invocacao(
        self,
        carta: invocação,
        celula: celula_mapa,
    ) -> None: ...

    def _processar_tecla_partida(self, tecla: int) -> None: ...


class EstadoInterface(Protocol):
    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None: ...


class EstadoPosicionamento:
    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        if not isinstance(jogo.selecao_atual, celula_mapa):
            return
        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            celula = jogo.selecao_atual
            if jogo._celula_valida(celula.linha, celula.coluna):
                jogo.posicao_feiticeira = celula
                jogo._distribuir_maos_iniciais()
                jogo.estado_atual = jogo.estado_partida
            return

        direcoes = {
            pygame.K_w: (0, -1),
            pygame.K_a: (-1, 0),
            pygame.K_s: (0, 1),
            pygame.K_d: (1, 0),
        }
        direcao = direcoes.get(tecla)
        if direcao is None:
            return

        dx, dy = direcao
        linha = jogo.selecao_atual.linha + dy
        coluna = jogo.selecao_atual.coluna + dx
        if not jogo._celula_valida(linha, coluna):
            return

        indice = linha * jogo.colunas_mapa + coluna
        jogo._selecionar(jogo.celulas_mapa[indice])


class EstadoPartida:
    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        jogo._processar_tecla_partida(tecla)


class EstadoPosicionamentoInvocacao:
    def __init__(self, carta: invocação) -> None:
        self.carta = carta

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        if tecla == pygame.K_ESCAPE:
            jogo.estado_atual = jogo.estado_partida
            jogo._selecionar(self.carta)
            return

        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if isinstance(jogo.selecao_atual, celula_mapa) and jogo._celula_valida_invocacao(
                jogo.selecao_atual.linha,
                jogo.selecao_atual.coluna,
            ):
                jogo._confirmar_posicionamento_invocacao(
                    self.carta,
                    jogo.selecao_atual,
                )
            return

        direcoes = {
            pygame.K_w: (0, -1),
            pygame.K_a: (-1, 0),
            pygame.K_s: (0, 1),
            pygame.K_d: (1, 0),
        }
        direcao = direcoes.get(tecla)
        if direcao is None or not isinstance(jogo.selecao_atual, celula_mapa):
            return

        feiticeira = jogo.posicao_feiticeira
        if feiticeira is None:
            return

        dx, dy = direcao
        linha = jogo.selecao_atual.linha + dy
        coluna = jogo.selecao_atual.coluna + dx
        if not (
            0 <= linha < jogo.linhas_mapa
            and 0 <= coluna < jogo.colunas_mapa
            and abs(linha - feiticeira.linha) <= 1
            and abs(coluna - feiticeira.coluna) <= 1
            and (linha, coluna) != (feiticeira.linha, feiticeira.coluna)
        ):
            return

        indice = linha * jogo.colunas_mapa + coluna
        jogo._selecionar(jogo.celulas_mapa[indice])
