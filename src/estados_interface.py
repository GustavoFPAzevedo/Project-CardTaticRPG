from __future__ import annotations

from typing import Callable, Literal, Protocol

import pygame

from src.elementos_interface import celula_mapa, contador_energias, mao, mapa
from src.entidades import entidades
from src.invocação import invocação


class ControladorInterface(Protocol):
    colunas_mapa: int
    linhas_mapa: int
    selecao_atual: entidades
    celulas_mapa: list[celula_mapa]
    mao_jogador: mao
    energia_jogador: contador_energias
    mapa_jogo: mapa
    estado_partida: EstadoInterface
    estado_atual: EstadoInterface
    turno_atual: int
    posicao_feiticeira: celula_mapa | None
    ui_visivel: bool

    def _celula_valida(self, linha: int, coluna: int) -> bool: ...

    def _celula_valida_invocacao(self, linha: int, coluna: int) -> bool: ...

    def _celulas_alcancaveis_movimento(
        self,
        origem: celula_mapa,
        movimento: int,
    ) -> set[tuple[int, int]]: ...

    def _movimento_da_carta(self, carta: entidades) -> int: ...

    def _selecionar(self, destino: entidades) -> None: ...

    def _distribuir_maos_iniciais(self) -> None: ...

    def _colocar_feiticeira_jogador(self, celula: celula_mapa) -> None: ...

    def _confirmar_posicionamento_invocacao(
        self,
        carta: invocação,
        celula: celula_mapa,
    ) -> None: ...

    def _confirmar_movimento(
        self,
        carta: entidades,
        origem: celula_mapa,
        destino: celula_mapa,
    ) -> bool: ...

    def _processar_tecla_partida(self, tecla: int) -> None: ...

    def alternar_visibilidade_ui(self) -> None: ...

    def _restaurar_foco_apos_posicionamento(self) -> None: ...

    def _encerrar_turno_jogador(self) -> None: ...

    def _encerrar_turno_oponente(self) -> None: ...

    def _iniciar_turno_oponente(self, primeiro_turno: bool = False) -> None: ...

    def avancar_frame_turno(self) -> None: ...

    def _preparar_posicionamento_inicial_oponente(self) -> None: ...

    def _preparar_etapa_oponente(self, etapa: int) -> None: ...

    def _executar_etapa_oponente(self, etapa: int) -> None: ...

    def _preparar_proxima_batalha(
        self,
        dono: Literal["jogador", "oponente"],
        atacantes_processados: set[invocação],
    ) -> bool: ...

    def _executar_ataque_inicial(self) -> bool: ...

    def _executar_contra_ataque(self) -> None: ...

    def _finalizar_fase_batalha(self, dono: Literal["jogador", "oponente"]) -> None: ...


class EstadoInterface(Protocol):
    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None: ...

    def avancar_frame(self, jogo: ControladorInterface) -> None: ...


def _proxima_celula_elegivel(
    jogo: ControladorInterface,
    origem: celula_mapa,
    dx: int,
    dy: int,
    elegivel: Callable[[int, int], bool],
) -> celula_mapa | None:
    linha = origem.linha + dy
    coluna = origem.coluna + dx
    while 0 <= linha < jogo.linhas_mapa and 0 <= coluna < jogo.colunas_mapa:
        if elegivel(linha, coluna):
            return jogo.celulas_mapa[linha * jogo.colunas_mapa + coluna]
        linha += dy
        coluna += dx
    return None


class EstadoPosicionamento:
    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        if tecla == pygame.K_TAB:
            jogo.alternar_visibilidade_ui()
            return

        if not isinstance(jogo.selecao_atual, celula_mapa):
            return
        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            celula = jogo.selecao_atual
            if jogo._celula_valida(celula.linha, celula.coluna):
                jogo._colocar_feiticeira_jogador(celula)
                jogo._distribuir_maos_iniciais()
                jogo.turno_atual = 1
                jogo._preparar_posicionamento_inicial_oponente()
                jogo.estado_atual = jogo.estado_turno_jogador
                jogo.ui_visivel = True
                jogo.foco_ui = True
                jogo._restaurar_foco_apos_posicionamento()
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
        destino = _proxima_celula_elegivel(
            jogo,
            jogo.selecao_atual,
            dx,
            dy,
            jogo._celula_valida,
        )
        if destino is not None:
            jogo._selecionar(destino)

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        return


class EstadoTurnoJogador:
    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        jogo._processar_tecla_partida(tecla)

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        return


EstadoPartida = EstadoTurnoJogador


class EstadoResultadoPartida:
    def __init__(self, resultado: Literal["Vitória", "Derrota"]) -> None:
        self.resultado = resultado

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        return

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        return


class EstadoTurnoOponente:
    def __init__(self, primeiro_turno: bool) -> None:
        self.primeiro_turno = primeiro_turno
        self.etapa = 0
        self.fase = "preparacao"
        self.quadros_decorridos = 0
        self.intervalo_acao = 60

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        return

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        self.quadros_decorridos += 1
        if self.quadros_decorridos < self.intervalo_acao:
            return

        self.quadros_decorridos = 0
        if self.fase == "preparacao":
            jogo._executar_etapa_oponente(self.etapa)
            self.fase = "observacao"
            return

        if self.fase == "observacao":
            if self.primeiro_turno:
                self.etapa += 1
                if self.etapa <= 3:
                    jogo._preparar_etapa_oponente(self.etapa)
                    self.fase = "preparacao"
                    return
            jogo._encerrar_turno_oponente()


class EstadoBatalha:
    intervalo_contra_ataque = 30

    def __init__(self, dono: Literal["jogador", "oponente"]) -> None:
        self.dono = dono
        self.atacantes_processados: set[invocação] = set()
        self.fase = "preparacao"
        self.quadros_decorridos = 0
        self.intervalo_acao = 60

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        return

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        self.quadros_decorridos += 1
        intervalo = (
            self.intervalo_contra_ataque
            if self.fase == "contra_ataque"
            else self.intervalo_acao
        )
        if self.quadros_decorridos < intervalo:
            return

        self.quadros_decorridos = 0
        if self.fase == "preparacao":
            if not jogo._preparar_proxima_batalha(
                self.dono,
                self.atacantes_processados,
            ):
                jogo._finalizar_fase_batalha(self.dono)
                return
            self.fase = "ataque"
            return

        if self.fase == "ataque":
            if jogo._executar_ataque_inicial():
                self.fase = "contra_ataque"
            else:
                self.fase = "observacao"
            return

        if self.fase == "contra_ataque":
            jogo._executar_contra_ataque()
            self.fase = "observacao"
            return

        if self.fase == "observacao":
            self.fase = "preparacao"


class EstadoPosicionamentoInvocacao:
    def __init__(
        self,
        carta: entidades,
        operacao: Literal["invocacao", "movimento"] = "invocacao",
        celula_origem: celula_mapa | None = None,
    ) -> None:
        self.carta = carta
        self.operacao = operacao
        self.celula_origem = celula_origem

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        if tecla == pygame.K_TAB:
            jogo.alternar_visibilidade_ui()
            return

        if tecla == pygame.K_ESCAPE:
            if self.operacao == "movimento" and self.celula_origem is not None:
                jogo._selecionar(self.celula_origem)
            jogo.estado_atual = jogo.estado_partida
            jogo._restaurar_foco_apos_posicionamento()
            return

        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if not isinstance(jogo.selecao_atual, celula_mapa):
                return

            if self.operacao == "movimento":
                if self.celula_origem is None:
                    return
                alcancaveis = jogo._celulas_alcancaveis_movimento(
                    self.celula_origem,
                    jogo._movimento_da_carta(self.carta),
                )
                coordenadas_destino = (
                    jogo.selecao_atual.linha,
                    jogo.selecao_atual.coluna,
                )
                if coordenadas_destino in alcancaveis:
                    jogo._confirmar_movimento(
                        self.carta,
                        self.celula_origem,
                        jogo.selecao_atual,
                    )
            elif isinstance(self.carta, invocação) and jogo._celula_valida_invocacao(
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

        if self.operacao == "movimento":
            if self.celula_origem is None:
                return
            alcancaveis = jogo._celulas_alcancaveis_movimento(
                self.celula_origem,
                jogo._movimento_da_carta(self.carta),
            )
            elegivel = lambda linha, coluna: (linha, coluna) in alcancaveis
        else:
            elegivel = jogo._celula_valida_invocacao

        dx, dy = direcao
        destino = _proxima_celula_elegivel(
            jogo,
            jogo.selecao_atual,
            dx,
            dy,
            elegivel,
        )
        if destino is not None:
            jogo._selecionar(destino)

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        return
