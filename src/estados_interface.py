from __future__ import annotations

import random
from typing import Callable, Literal, Protocol

import pygame

from src.agendador_acoes import AgendadorAcoes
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

    def _definir_zoom_mapa(self, nivel: int) -> None: ...

    def _solicitar_foco_acao(self, celula: celula_mapa) -> None: ...

    def alternar_visibilidade_ui(self) -> None: ...

    def _restaurar_foco_apos_posicionamento(
        self,
        mostrar_ui: bool = False,
    ) -> None: ...

    def _encerrar_turno_jogador(self) -> None: ...

    def _encerrar_turno_oponente(self) -> None: ...

    def _iniciar_turno_oponente(self) -> None: ...

    def avancar_frame_turno(self) -> None: ...

    def _preparar_posicionamento_inicial_oponente(self) -> None: ...

    def _preparar_etapa_oponente(self) -> bool: ...

    def _executar_etapa_oponente(self) -> None: ...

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
                if jogo.posicao_feiticeira is not None:
                    jogo._solicitar_foco_acao(jogo.posicao_feiticeira)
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
        niveis_zoom = {
            pygame.K_1: 1,
            pygame.K_2: 2,
            pygame.K_3: 3,
        }
        nivel_zoom = niveis_zoom.get(tecla)
        if nivel_zoom is not None:
            jogo._definir_zoom_mapa(nivel_zoom)
            return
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


class EstadoEstrategiaOponente:
    estrategia: Literal["defensiva", "neutra", "ofensiva"]
    distribuicao_compras: tuple[int, int, int]
    distribuicao_invocacoes: tuple[int, int, int]
    limite_combatentes: int
    probabilidade_alvo_feiticeira: float
    probabilidades_avanco_adicional: tuple[float, ...]

    def sortear_compras(self) -> int:
        return random.choices(
            (1, 2, 3),
            weights=self.distribuicao_compras,
        )[0]

    def sortear_quantidade_invocacoes(
        self,
        quantidade_na_mao: int,
        combatentes_em_campo: int,
    ) -> int:
        if quantidade_na_mao <= 0:
            return 0
        if combatentes_em_campo > self.limite_combatentes:
            return random.choice((0, 1)) if quantidade_na_mao else 0

        metade = quantidade_na_mao // 2
        sorteada = random.choices(
            (metade, metade + 1, metade - 1),
            weights=self.distribuicao_invocacoes,
        )[0]
        return min(quantidade_na_mao, max(1, sorteada))

    def sortear_alvo_feiticeira(self) -> bool:
        return random.random() < self.probabilidade_alvo_feiticeira

    def sortear_avanco_adicional(self, avancos_concluidos: int) -> bool:
        indice = avancos_concluidos - 1
        if not 0 <= indice < len(self.probabilidades_avanco_adicional):
            return False
        return (
            random.random()
            < self.probabilidades_avanco_adicional[indice]
        )


class EstadoEstrategiaNeutra(EstadoEstrategiaOponente):
    estrategia: Literal["neutra"] = "neutra"
    distribuicao_compras = (50, 35, 15)
    distribuicao_invocacoes = (50, 25, 25)
    limite_combatentes = 5
    probabilidade_alvo_feiticeira = 0.25
    probabilidades_avanco_adicional = (0.50, 0.20)


class EstadoEstrategiaDefensiva(EstadoEstrategiaOponente):
    estrategia: Literal["defensiva"] = "defensiva"
    distribuicao_compras = (60, 30, 10)
    distribuicao_invocacoes = (30, 55, 15)
    limite_combatentes = 4
    probabilidade_alvo_feiticeira = 0.10
    probabilidades_avanco_adicional = (0.10,)


class EstadoEstrategiaOfensiva(EstadoEstrategiaOponente):
    estrategia: Literal["ofensiva"] = "ofensiva"
    distribuicao_compras = (45, 40, 15)
    distribuicao_invocacoes = (40, 35, 25)
    limite_combatentes = 6
    probabilidade_alvo_feiticeira = 0.35
    probabilidades_avanco_adicional = (0.60, 0.30)


class EstadoTurnoOponente:
    def __init__(self, agendador: AgendadorAcoes | None = None) -> None:
        self.fase = "preparacao"
        self.intervalo_acao = 60
        self.agendador = agendador or AgendadorAcoes()
        self._jogo: ControladorInterface | None = None
        self._agendamento: int | None = None

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        return

    def iniciar(self, jogo: ControladorInterface) -> None:
        self._jogo = jogo
        self._agendar_proxima_transicao()

    def cancelar(self) -> None:
        if self._agendamento is not None:
            self.agendador.cancelar(self._agendamento)
            self._agendamento = None

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        if self._jogo is None:
            self.iniciar(jogo)
        self.agendador.avancar_frame()

    def _agendar_proxima_transicao(self) -> None:
        if self._jogo is None or self._agendamento is not None:
            return

        self._agendamento = self.agendador.agendar(
            self.intervalo_acao,
            self._processar_transicao,
        )

    def _processar_transicao(self) -> None:
        self._agendamento = None
        jogo = self._jogo
        if jogo is None or jogo.estado_atual is not self:
            return

        if self.fase == "preparacao":
            jogo._executar_etapa_oponente()
            self.fase = "observacao"
        elif self.fase == "observacao":
            if jogo._preparar_etapa_oponente():
                self.fase = "preparacao"
            else:
                jogo._encerrar_turno_oponente()

        if jogo.estado_atual is self:
            self._agendar_proxima_transicao()


class EstadoBatalha:
    intervalo_acao = 60
    intervalo_contra_ataque = 30

    def __init__(
        self,
        dono: Literal["jogador", "oponente"],
        agendador: AgendadorAcoes | None = None,
    ) -> None:
        self.dono = dono
        self.atacantes_processados: set[invocação] = set()
        self.fase = "preparacao"
        self.agendador = agendador or AgendadorAcoes()
        self._jogo: ControladorInterface | None = None
        self._agendamento: int | None = None

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        return

    def iniciar(self, jogo: ControladorInterface) -> None:
        self._jogo = jogo
        self._agendar_proxima_transicao()

    def cancelar(self) -> None:
        if self._agendamento is not None:
            self.agendador.cancelar(self._agendamento)
            self._agendamento = None

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        if self._jogo is None:
            self.iniciar(jogo)
        self.agendador.avancar_frame()

    def _agendar_proxima_transicao(self) -> None:
        if self._jogo is None or self._agendamento is not None:
            return

        intervalo = (
            self.intervalo_contra_ataque
            if self.fase == "contra_ataque"
            else self.intervalo_acao
        )
        self._agendamento = self.agendador.agendar(
            intervalo,
            self._processar_transicao,
        )

    def _processar_transicao(self) -> None:
        self._agendamento = None
        jogo = self._jogo
        if jogo is None or jogo.estado_atual is not self:
            return

        if self.fase == "preparacao":
            if not jogo._preparar_proxima_batalha(
                self.dono,
                self.atacantes_processados,
            ):
                jogo._finalizar_fase_batalha(self.dono)
            else:
                self.fase = "ataque"
        elif self.fase == "ataque":
            if jogo._executar_ataque_inicial():
                self.fase = "contra_ataque"
            else:
                self.fase = "observacao"
        elif self.fase == "contra_ataque":
            jogo._executar_contra_ataque()
            self.fase = "observacao"
        elif self.fase == "observacao":
            self.fase = "preparacao"

        if jogo.estado_atual is self:
            self._agendar_proxima_transicao()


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
