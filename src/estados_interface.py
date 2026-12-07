from __future__ import annotations

import random
from typing import Callable, Literal, Protocol

import pygame

from src.agendador_acoes import AgendadorAcoes
from src.elementos_interface import (
    celula_mapa,
    contador_energias,
    mao,
    mapa,
    opcao_menu,
)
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
    foco_ui: bool
    opcoes_menu_inicial: list[opcao_menu]
    opcoes_configuracoes: list[opcao_menu]
    opcoes_menu_pausa: list[opcao_menu]
    estado_configuracoes_menu: EstadoInterface
    estado_configuracoes_pausa: EstadoInterface
    estado_menu_pausa: EstadoInterface
    estado_turno_jogador: EstadoInterface
    nivel_volume: int

    def _celula_valida(self, linha: int, coluna: int) -> bool: ...

    def _celula_valida_invocacao(self, linha: int, coluna: int) -> bool: ...

    def _celulas_alcancaveis_movimento(
        self,
        origem: celula_mapa,
        movimento: int,
    ) -> set[tuple[int, int]]: ...

    def _movimento_da_carta(self, carta: entidades) -> int: ...

    def _selecionar(self, destino: entidades) -> None: ...

    def _iniciar_partida(self) -> None: ...

    def solicitar_encerramento(self) -> None: ...

    def _ajustar_volume(self, tecla: int) -> None: ...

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


class EstadoMenuInicial:
    def __init__(self, opcoes: list[opcao_menu]) -> None:
        self.opcoes = opcoes

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        if tecla in (pygame.K_a, pygame.K_d):
            _mover_foco_opcoes(jogo, self.opcoes, tecla)
            return

        if tecla not in (pygame.K_RETURN, pygame.K_KP_ENTER):
            return

        opcao = jogo.selecao_atual
        if not isinstance(opcao, opcao_menu):
            return
        if opcao.identificador == "iniciar":
            jogo._iniciar_partida()
        elif opcao.identificador == "configuracoes":
            jogo.estado_atual = jogo.estado_configuracoes_menu
            jogo._selecionar(jogo.opcoes_configuracoes[0])
        elif opcao.identificador == "sair":
            jogo.solicitar_encerramento()

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        return


class EstadoConfiguracoes:
    def __init__(
        self,
        opcoes: list[opcao_menu],
        estado_retorno: EstadoInterface,
        selecao_retorno: opcao_menu,
        modal: bool = False,
    ) -> None:
        self.opcoes = opcoes
        self.estado_retorno = estado_retorno
        self.selecao_retorno = selecao_retorno
        self.modal = modal

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        if tecla in (pygame.K_w, pygame.K_s):
            _mover_foco_opcoes(jogo, self.opcoes, tecla)
            return

        if tecla in (pygame.K_a, pygame.K_d):
            if jogo.selecao_atual is self.opcoes[0]:
                jogo._ajustar_volume(tecla)
            return

        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            if jogo.selecao_atual is self.opcoes[1]:
                self._voltar(jogo)
            return

        if tecla == pygame.K_ESCAPE and self.modal:
            self._voltar(jogo)

    def _voltar(self, jogo: ControladorInterface) -> None:
        jogo.estado_atual = self.estado_retorno
        jogo._selecionar(self.selecao_retorno)

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        return


class EstadoMenuPausa:
    def __init__(self, opcoes: list[opcao_menu]) -> None:
        self.opcoes = opcoes
        self._selecao_anterior: entidades | None = None
        self._ui_visivel_anterior = False
        self._foco_ui_anterior = False

    def abrir(self, jogo: ControladorInterface) -> None:
        self._selecao_anterior = jogo.selecao_atual
        self._ui_visivel_anterior = jogo.ui_visivel
        self._foco_ui_anterior = jogo.foco_ui
        jogo.estado_atual = self
        jogo._selecionar(self.opcoes[0])

    def processar_tecla(self, jogo: ControladorInterface, tecla: int) -> None:
        if tecla == pygame.K_ESCAPE:
            self._fechar(jogo)
            return
        if tecla in (pygame.K_w, pygame.K_s):
            _mover_foco_opcoes(jogo, self.opcoes, tecla)
            return
        if tecla not in (pygame.K_RETURN, pygame.K_KP_ENTER):
            return

        opcao = jogo.selecao_atual
        if not isinstance(opcao, opcao_menu):
            return
        if opcao.identificador == "configuracoes":
            jogo.estado_atual = jogo.estado_configuracoes_pausa
            jogo._selecionar(jogo.opcoes_configuracoes[0])
        elif opcao.identificador == "sair":
            jogo.solicitar_encerramento()

    def _fechar(self, jogo: ControladorInterface) -> None:
        if self._selecao_anterior is None:
            return
        jogo.estado_atual = jogo.estado_turno_jogador
        jogo.ui_visivel = self._ui_visivel_anterior
        jogo.foco_ui = self._foco_ui_anterior
        jogo._selecionar(self._selecao_anterior)
        self._selecao_anterior = None

    def avancar_frame(self, jogo: ControladorInterface) -> None:
        return


def _mover_foco_opcoes(
    jogo: ControladorInterface,
    opcoes: list[opcao_menu],
    tecla: int,
) -> None:
    indice_atual = next(
        (
            indice
            for indice, opcao in enumerate(opcoes)
            if opcao is jogo.selecao_atual
        ),
        0,
    )
    direcao = -1 if tecla in (pygame.K_a, pygame.K_w) else 1
    jogo._selecionar(opcoes[(indice_atual + direcao) % len(opcoes)])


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
        if tecla == pygame.K_ESCAPE:
            estado_pausa = jogo.estado_menu_pausa
            if isinstance(estado_pausa, EstadoMenuPausa):
                estado_pausa.abrir(jogo)
            return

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
    distribuicao_orcamento: tuple[int, int, int, int]
    opcoes_orcamento_alto: tuple[int, ...]
    distribuicao_orcamento_alto: tuple[int, ...]
    probabilidade_saque_ate_cinco: float
    probabilidade_saque_mais_de_cinco: float
    distribuicao_invocacoes: tuple[int, int, int]
    limite_combatentes: int
    limite_infantaria: int
    probabilidade_alvo_feiticeira: float
    probabilidades_avanco_adicional: tuple[float, ...]

    def sortear_orcamento_energia(self, energia_atual: int) -> int:
        if energia_atual <= 0:
            return 0
        if energia_atual <= 5:
            opcoes = (2, 3, 4, 5)
            distribuicao = self.distribuicao_orcamento
        elif energia_atual <= 8:
            opcoes = (4, 5, 6, 7)
            distribuicao = self.distribuicao_orcamento
        else:
            opcoes = self.opcoes_orcamento_alto
            distribuicao = self.distribuicao_orcamento_alto

        sorteado = random.choices(opcoes, weights=distribuicao)[0]
        return min(sorteado, energia_atual)

    def sortear_alocacoes_energia(
        self,
        quantidade_energia: int,
        combatentes_em_campo: int,
    ) -> tuple[int, int]:
        if quantidade_energia <= 0:
            return 0, 0
        probabilidade_saque = (
            self.probabilidade_saque_ate_cinco
            if combatentes_em_campo <= 5
            else self.probabilidade_saque_mais_de_cinco
        )
        saques = sum(
            random.random() < probabilidade_saque
            for _ in range(quantidade_energia)
        )
        return saques, quantidade_energia - saques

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

    def calcular_limite_infantaria(
        self,
        unidades_moveis: int,
    ) -> int:
        return min(self.limite_infantaria, unidades_moveis)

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
    distribuicao_orcamento = (25, 25, 25, 25)
    opcoes_orcamento_alto = (5, 6, 7, 8, 9)
    distribuicao_orcamento_alto = (20, 20, 20, 20, 20)
    probabilidade_saque_ate_cinco = 0.50
    probabilidade_saque_mais_de_cinco = 0.40
    distribuicao_invocacoes = (50, 25, 25)
    limite_combatentes = 5
    limite_infantaria = 6
    probabilidade_alvo_feiticeira = 0.25
    probabilidades_avanco_adicional = (0.50, 0.20)


class EstadoEstrategiaDefensiva(EstadoEstrategiaOponente):
    estrategia: Literal["defensiva"] = "defensiva"
    distribuicao_orcamento = (20, 20, 30, 30)
    opcoes_orcamento_alto = (4, 5, 6, 7)
    distribuicao_orcamento_alto = (20, 20, 30, 30)
    probabilidade_saque_ate_cinco = 0.60
    probabilidade_saque_mais_de_cinco = 0.50
    distribuicao_invocacoes = (30, 55, 15)
    limite_combatentes = 4
    limite_infantaria = 4
    probabilidade_alvo_feiticeira = 0.10
    probabilidades_avanco_adicional = (0.10,)


class EstadoEstrategiaOfensiva(EstadoEstrategiaOponente):
    estrategia: Literal["ofensiva"] = "ofensiva"
    distribuicao_orcamento = (20, 20, 30, 30)
    opcoes_orcamento_alto = (6, 7, 8, 9, 10)
    distribuicao_orcamento_alto = (20, 20, 20, 20, 20)
    probabilidade_saque_ate_cinco = 0.50
    probabilidade_saque_mais_de_cinco = 0.25
    distribuicao_invocacoes = (40, 35, 25)
    limite_combatentes = 6
    limite_infantaria = 0
    probabilidade_alvo_feiticeira = 0.35
    probabilidades_avanco_adicional = (0.60, 0.30)

    def calcular_limite_infantaria(
        self,
        unidades_moveis: int,
    ) -> int:
        return max(0, unidades_moveis - 2)


class EstadoTurnoOponente:
    def __init__(self, agendador: AgendadorAcoes | None = None) -> None:
        self.fase = "preparacao"
        self.intervalo_acao = 60
        self.agendador = agendador or AgendadorAcoes()
        self.acoes_movimento_alocadas = 0
        self.unidades_infantaria_priorizadas: set[invocação] = set()
        self.unidades_que_alcancaram_batalha: set[invocação] = set()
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
    intervalo_acao = 120
    intervalo_contra_ataque = 60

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
