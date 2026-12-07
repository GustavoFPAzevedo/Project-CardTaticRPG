from __future__ import annotations

import heapq
import math
import random
from typing import Callable, Literal

import pygame

from src.agendador_acoes import AgendadorAcoes
from src.componentes_interface import (
    ComponenteBrilho,
    ComponenteCartaHUD,
    ComponenteMenu,
    ComponenteMaos,
    ComponenteMapa,
    ComponenteRecursos,
    ComponenteTexto,
)
from src.baralhos_criaturas import criar_baralho_criaturas
from src.elementos_interface import (
    baralho,
    celula_mapa,
    contador_energias,
    fim_turno,
    mao,
    mapa,
    opcao_menu,
)
from src.estados_interface import (
    EstadoInterface,
    EstadoBatalha,
    EstadoConfiguracoes,
    EstadoEstrategiaDefensiva,
    EstadoEstrategiaNeutra,
    EstadoEstrategiaOfensiva,
    EstadoEstrategiaOponente,
    EstadoMenuInicial,
    EstadoMenuPausa,
    EstadoPosicionamento,
    EstadoPosicionamentoInvocacao,
    EstadoResultadoPartida,
    EstadoTurnoJogador,
    EstadoTurnoOponente,
)
from src.observador_audio import ObservadorAudio
from src.observador_audio import NIVEIS_VOLUME
from src.observador_foco_mapa import ObservadorFocoMapa
from src.observador_visual import DestaqueCombate, ObservadorVisualCombate

EstadoPartida = EstadoTurnoJogador
from src.entidades import entidades
from src.invocação import invocação
from src.torre import torre


class interface:
    linhas_terreno_inicial = (
        "00000000000000022000",
        "00000000000000022200",
        "00000000000000222000",
        "00000000000000220000",
        "00000000000002221000",
        "00000000000022010000",
        "00000000000122001000",
        "00000000011220001000",
        "00000000122200000100",
        "00000001222000000000",
        "00000112220000000001",
        "00000022000000000010",
        "00002220000000001100",
        "00222200000000010000",
        "02222000000000000000",
        "22220000000010000000",
        "00000000000100000000",
        "00000000001000000000",
        "00000000001000000000",
        "00000000001000000000",
    )
    tipos_terreno = {
        "0": "campo",
        "1": "parede",
        "2": "terreno_lento",
    }
    colunas_mapa = 20
    linhas_mapa = 20
    linhas_zona_posicionamento_inicial = 4
    colunas_zona_posicionamento_inicial = 10
    fatores_zoom_mapa = {1: 1.0, 2: 1.5, 3: 2.0}
    posicao_proporcional_mao_oponente = (0.25, 0.02)
    tamanho_proporcional_mao_oponente = (0.50, 0.12)
    posicao_proporcional_mao_jogador = (0.16, 0.77)
    tamanho_proporcional_mao_jogador = (0.815, 0.20)
    mao_oponente_visivel = False
    deslocamento_titulo_mao_oponente = (0.36, 0.08)
    deslocamento_titulo_mao_jogador = (0.015, 0.04)
    limite_cartas_mao = 7
    largura_tela_referencia = 1366
    altura_tela_referencia = 768
    proporcao_largura_carta = 0.42
    proporcao_altura_carta = 0.55
    fator_aumento_carta = 1.3

    def __init__(
        self,
        observador_audio: ObservadorAudio | None = None,
    ) -> None:
        pygame.font.init()
        self.agendador = AgendadorAcoes()
        self.observador_visual = ObservadorVisualCombate(self.agendador)
        self.observador_audio = (
            observador_audio
            if observador_audio is not None
            else ObservadorAudio()
        )
        self.nivel_volume = 100
        self.componente_texto = ComponenteTexto()
        self.componente_maos = ComponenteMaos(self.componente_texto)
        self.componente_carta_hud = ComponenteCartaHUD(self.componente_texto)
        self.componente_menu = ComponenteMenu()
        self.componente_recursos = ComponenteRecursos(self.componente_texto)
        self.componente_mapa = ComponenteMapa(self.componente_texto)
        self.componente_brilho = ComponenteBrilho()
        self.tamanho_tela = (0, 0)
        self.nivel_zoom_mapa = 1
        self.tamanho_celula_mapa_base = 1
        self.tamanho_celula_mapa = 1
        self.deslocamento_camera_x = 0
        self.deslocamento_camera_y = 0
        self.ui_visivel = False
        self.foco_ui = False

        self.mao_oponente = mao(0, 0, (0, 0))
        self.baralho_oponente: baralho = criar_baralho_criaturas()
        self.baralho_jogador: baralho = criar_baralho_criaturas()
        self.mao_jogador = mao(0, 0, (0, 0))
        self.energia_oponente = contador_energias(0, 0, (0, 0))
        self.energia_jogador = contador_energias(0, 0, (0, 0))
        self.energia_oponente.energia_maxima = 12
        self.energia_jogador.energia_maxima = 12
        self.energia_jogador.energia_atual = 10
        self.invocacoes_jogador: set[invocação] = set()
        self.invocacoes_oponente: set[invocação] = set()
        self.infantaria_oponente: set[invocação] = set()
        self.defesa_oponente: set[invocação] = set()
        self._vagas_infantaria_oponente = 0
        self._reservas_reposicao_oponente: list[invocação] = []
        self.batalha_atacante: invocação | None = None
        self.batalha_receptor: invocação | None = None
        self.torre_jogador: torre | None = None
        self.torre_oponente: torre | None = None
        self.fim_turno = fim_turno(0, 0, (1, 1))
        self.turno_atual = 0
        self.posicao_feiticeira_oponente: celula_mapa | None = None
        self.mao_oponente_visivel = False
        self.pontuacao_oponente = 0
        self.estrategia_oponente: EstadoEstrategiaOponente | None = None
        self.alvos_observados_oponente: dict[invocação, invocação] = {}
        self._fase_acoes_oponente = "saques"
        self._orcamento_energia_oponente = 0
        self._saques_oponente_restantes = 0
        self._movimentos_oponente_restantes = 0
        self._retomar_saques_apos_invocacao = False
        self._invocacoes_oponente_restantes: int | None = None
        self._avancos_oponente_concluidos = 0
        self._acao_oponente_pendente: (
            tuple[entidades, Callable[[], None]] | None
        ) = None
        quantidade_celulas = self.colunas_mapa * self.linhas_mapa
        terrenos_iniciais = [
            self.tipos_terreno[terreno]
            for linha in self.linhas_terreno_inicial
            for terreno in linha
        ]
        self.mapa_jogo = mapa(
            0,
            0,
            (0, 0),
            terrenos_iniciais,
            [""] * quantidade_celulas,
        )
        self.celulas_mapa = [
            celula_mapa(linha, coluna)
            for linha in range(self.linhas_mapa)
            for coluna in range(self.colunas_mapa)
        ]
        self.observador_foco_mapa = ObservadorFocoMapa(
            self._aplicar_foco_camera
        )

        self.itens_selecionaveis: list[entidades] = [
            self.baralho_jogador,
            *self.mao_jogador.cartas,
            *self.celulas_mapa,
        ]
        primeira_linha_valida = (
            self.linhas_mapa - self.linhas_zona_posicionamento_inicial
        )
        primeira_coluna_valida = (
            self.colunas_mapa - self.colunas_zona_posicionamento_inicial
        ) // 2
        indice_primeira_celula_valida = (
            primeira_linha_valida * self.colunas_mapa + primeira_coluna_valida
        )
        self.selecao_atual = self.celulas_mapa[indice_primeira_celula_valida]
        self.selecao_mapa = self.selecao_atual
        self.selecao_ui: entidades | None = None
        self.selecao_atual.selecionado = True
        self.opcoes_menu_inicial = [
            opcao_menu("iniciar", "Iniciar"),
            opcao_menu("configuracoes", "Configurações"),
            opcao_menu("sair", "Sair"),
        ]
        self.opcoes_configuracoes = [
            opcao_menu("volume", "Volume"),
            opcao_menu("voltar", "Voltar"),
        ]
        self.opcoes_menu_pausa = [
            opcao_menu("configuracoes", "Configurações"),
            opcao_menu("sair", "Sair"),
        ]
        self.estado_posicionamento = EstadoPosicionamento()
        self.estado_menu_inicial = EstadoMenuInicial(self.opcoes_menu_inicial)
        self.estado_menu_pausa = EstadoMenuPausa(self.opcoes_menu_pausa)
        self.estado_configuracoes_menu = EstadoConfiguracoes(
            self.opcoes_configuracoes,
            self.estado_menu_inicial,
            self.opcoes_menu_inicial[1],
        )
        self.estado_configuracoes_pausa = EstadoConfiguracoes(
            self.opcoes_configuracoes,
            self.estado_menu_pausa,
            self.opcoes_menu_pausa[0],
            modal=True,
        )
        self.estado_turno_jogador = EstadoTurnoJogador()
        self.estado_turno_oponente = EstadoTurnoOponente(self.agendador)
        self.estado_partida = self.estado_turno_jogador
        self.estado_atual: EstadoInterface = self.estado_menu_inicial
        self.posicao_feiticeira: celula_mapa | None = None
        self.encerrar_solicitado = False
        self.atualizar_tamanho((1366, 768))
        self._selecionar(self.opcoes_menu_inicial[0])

    @staticmethod
    def _criar_superficie(
        tamanho: tuple[int, int],
        cor: tuple[int, int, int],
    ) -> pygame.Surface:
        superficie = pygame.Surface(tamanho)
        superficie.fill(cor)
        return superficie

    def atualizar_tamanho(self, tamanho_tela: tuple[int, int]) -> None:
        largura, altura = tamanho_tela
        largura = max(1, largura)
        altura = max(1, altura)
        if (largura, altura) == self.tamanho_tela:
            return

        self.tamanho_tela = (largura, altura)
        self.componente_texto.atualizar_escala(largura, altura)
        self.componente_menu.atualizar_escala(largura, altura)

        self._definir_geometria(
            self.mao_oponente,
            (
                self.posicao_proporcional_mao_oponente[0] * largura,
                self.posicao_proporcional_mao_oponente[1] * altura,
            ),
            (
                self.tamanho_proporcional_mao_oponente[0] * largura,
                self.tamanho_proporcional_mao_oponente[1] * altura,
            ),
            (45, 48, 63),
        )
        self._definir_geometria(
            self.baralho_jogador,
            (0.025 * largura, 0.79 * altura),
            (0.12 * largura, 0.17 * altura),
            (65, 76, 100),
        )
        self._definir_geometria(
            self.mao_jogador,
            (
                self.posicao_proporcional_mao_jogador[0] * largura,
                self.posicao_proporcional_mao_jogador[1] * altura,
            ),
            (
                self.tamanho_proporcional_mao_jogador[0] * largura,
                self.tamanho_proporcional_mao_jogador[1] * altura,
            ),
            (45, 48, 63),
        )
        self._definir_geometria(
            self.fim_turno,
            (0.985 * largura - 0.065 * largura, 0.835 * altura),
            (0.065 * largura, 0.10 * altura),
            (78, 94, 74),
        )
        self._definir_geometria(
            self.energia_oponente,
            (0.025 * largura, 0.025 * altura),
            (0.13 * largura, 0.10 * altura),
            (70, 48, 55),
        )
        self._definir_geometria(
            self.energia_jogador,
            (0.845 * largura, 0.025 * altura),
            (0.13 * largura, 0.10 * altura),
            (48, 70, 58),
        )
        escala = min(
            largura / self.largura_tela_referencia,
            altura / self.altura_tela_referencia,
        )
        menor_celula_referencia = min(
            0.70 * self.largura_tela_referencia / 8,
            0.50 * self.altura_tela_referencia / 5,
        )
        self.tamanho_celula_mapa_base = max(
            1,
            math.ceil(menor_celula_referencia * 1.1 * escala),
        )
        self.tamanho_celula_mapa = max(
            1,
            math.ceil(
                self.tamanho_celula_mapa_base
                * self.fatores_zoom_mapa[self.nivel_zoom_mapa]
            ),
        )
        self.mapa_jogo.x = 0
        self.mapa_jogo.y = 0
        self.mapa_jogo.tamanho = (largura, altura)
        if self.observador_foco_mapa.celula_focada is None:
            self.observador_foco_mapa.notificar_selecao(self.selecao_mapa)
        else:
            self.observador_foco_mapa.reaplicar()
        self._posicionar_celulas_mapa()
        self._posicionar_cartas(self.mao_oponente, 0.42, 0.52)
        self._posicionar_cartas_jogador()
        self._posicionar_opcoes_menu()

    def _posicionar_opcoes_menu(self) -> None:
        retangulos = self.componente_menu.geometria_menu_inicial(
            self.tamanho_tela,
            len(self.opcoes_menu_inicial),
        )
        for opcao, retangulo in zip(self.opcoes_menu_inicial, retangulos):
            opcao.x, opcao.y = retangulo.topleft
            opcao.tamanho = retangulo.size

        volume, voltar = self.componente_menu.geometrias_configuracoes(
            self.tamanho_tela,
        )
        for opcao, retangulo in zip(
            self.opcoes_configuracoes,
            (volume, voltar),
        ):
            opcao.x, opcao.y = retangulo.topleft
            opcao.tamanho = retangulo.size

        retangulos_pausa = self.componente_menu.geometrias_menu_pausa(
            self.tamanho_tela,
            len(self.opcoes_menu_pausa),
        )
        for opcao, retangulo in zip(self.opcoes_menu_pausa, retangulos_pausa):
            opcao.x, opcao.y = retangulo.topleft
            opcao.tamanho = retangulo.size

    def _definir_zoom_mapa(self, nivel: int) -> None:
        if nivel not in self.fatores_zoom_mapa:
            raise ValueError(f"Nível de zoom inválido: {nivel}")
        self.nivel_zoom_mapa = nivel
        self.tamanho_celula_mapa = max(
            1,
            math.ceil(
                self.tamanho_celula_mapa_base
                * self.fatores_zoom_mapa[nivel]
            ),
        )
        self.observador_foco_mapa.reaplicar()

    def _aplicar_foco_camera(
        self,
        celula: celula_mapa,
        centralizar: bool,
    ) -> None:
        if centralizar:
            self.deslocamento_camera_x = round(
                (celula.coluna + 0.5) * self.tamanho_celula_mapa
                - self.mapa_jogo.tamanho[0] / 2
            )
            self.deslocamento_camera_y = round(
                (celula.linha + 0.5) * self.tamanho_celula_mapa
                - self.mapa_jogo.tamanho[1] / 2
            )
        else:
            self._ajustar_camera_para_celula(celula)
        self._posicionar_celulas_mapa()

    def _solicitar_foco_acao(self, celula: celula_mapa) -> None:
        self.observador_foco_mapa.notificar_acao(celula)

    def _focar_invocacao(self, combatente: invocação) -> None:
        coordenadas = self._coordenadas_da_invocacao(combatente)
        if coordenadas is None:
            return
        celula = self.celulas_mapa[
            coordenadas[0] * self.colunas_mapa + coordenadas[1]
        ]
        self._solicitar_foco_acao(celula)

    @staticmethod
    def _definir_geometria(
        elemento: entidades,
        posicao: tuple[float, float],
        tamanho: tuple[float, float],
        cor: tuple[int, int, int],
    ) -> None:
        elemento.x = round(posicao[0])
        elemento.y = round(posicao[1])
        elemento.tamanho = (max(1, round(tamanho[0])), max(1, round(tamanho[1])))
        elemento.sprite = interface._criar_superficie(elemento.tamanho, cor)

    @staticmethod
    def _posicionar_cartas(
        mao_elemento: mao,
        proporcao_largura: float,
        proporcao_altura: float,
    ) -> None:
        quantidade = len(mao_elemento.cartas)
        if quantidade == 0:
            return

        largura_carta = max(
            1,
            round(mao_elemento.tamanho[0] * proporcao_largura / quantidade),
        )
        altura_carta = max(1, round(mao_elemento.tamanho[1] * proporcao_altura))
        espaco = max(
            1,
            (mao_elemento.tamanho[0] - largura_carta * quantidade) // (quantidade + 1),
        )
        for indice, carta in enumerate(mao_elemento.cartas):
            carta.x = mao_elemento.x + espaco * (indice + 1) + largura_carta * indice
            carta.y = mao_elemento.y + (mao_elemento.tamanho[1] - altura_carta) // 2
            carta.tamanho = (largura_carta, altura_carta)

    def _posicionar_cartas_jogador(self) -> None:
        quantidade = len(self.mao_jogador.cartas)
        if quantidade == 0:
            return

        largura_carta, altura_carta = self._tamanho_carta_padrao_jogador()
        largura_mao = self.mao_jogador.tamanho[0]

        if quantidade * largura_carta <= largura_mao:
            espacamento = (largura_mao - quantidade * largura_carta) // (
                quantidade + 1
            )
            inicio_x = self.mao_jogador.x + espacamento
            passo = largura_carta + espacamento
        else:
            inicio_x = self.mao_jogador.x
            passo = (largura_mao - largura_carta) / max(1, quantidade - 1)

        y = self.mao_jogador.y + (
            self.mao_jogador.tamanho[1] - altura_carta
        ) // 2
        for indice, carta in enumerate(self.mao_jogador.cartas):
            carta.x = round(inicio_x + indice * passo)
            carta.y = y
            carta.tamanho = (largura_carta, altura_carta)

    def _tamanho_carta_padrao_jogador(self) -> tuple[int, int]:
        largura = round(
            self.largura_tela_referencia
            * self.tamanho_proporcional_mao_jogador[0]
            * self.proporcao_largura_carta
            / 8
            * self.fator_aumento_carta
        )
        altura = round(
            self.altura_tela_referencia
            * self.tamanho_proporcional_mao_jogador[1]
            * self.proporcao_altura_carta
            * self.fator_aumento_carta
        )
        return largura, altura

    def _posicionar_celulas_mapa(self) -> None:
        for celula in self.celulas_mapa:
            celula.x = (
                self.mapa_jogo.x
                + celula.coluna * self.tamanho_celula_mapa
                - self.deslocamento_camera_x
            )
            celula.y = (
                self.mapa_jogo.y
                + celula.linha * self.tamanho_celula_mapa
                - self.deslocamento_camera_y
            )
            celula.tamanho = (self.tamanho_celula_mapa, self.tamanho_celula_mapa)

    def _ajustar_camera_para_celula(self, celula: celula_mapa) -> None:
        tamanho = self.tamanho_celula_mapa
        largura_viewport, altura_viewport = self.mapa_jogo.tamanho
        x = celula.coluna * tamanho
        y = celula.linha * tamanho
        margem_x = min(3 * tamanho, max(0, (largura_viewport - tamanho) // 2))
        margem_y = min(3 * tamanho, max(0, (altura_viewport - tamanho) // 2))

        if x - self.deslocamento_camera_x < margem_x:
            self.deslocamento_camera_x = x - margem_x
        elif x + tamanho - self.deslocamento_camera_x > largura_viewport - margem_x:
            self.deslocamento_camera_x = (
                x + tamanho - largura_viewport + margem_x
            )

        if y - self.deslocamento_camera_y < margem_y:
            self.deslocamento_camera_y = y - margem_y
        elif y + tamanho - self.deslocamento_camera_y > altura_viewport - margem_y:
            self.deslocamento_camera_y = (
                y + tamanho - altura_viewport + margem_y
            )

        largura_mapa = self.colunas_mapa * tamanho
        altura_mapa = self.linhas_mapa * tamanho
        self.deslocamento_camera_x = max(
            0,
            min(self.deslocamento_camera_x, max(0, largura_mapa - largura_viewport)),
        )
        self.deslocamento_camera_y = max(
            0,
            min(self.deslocamento_camera_y, max(0, altura_mapa - altura_viewport)),
        )

    def processar_tecla(self, tecla: int) -> None:
        selecao_anterior = self.selecao_atual
        self.estado_atual.processar_tecla(self, tecla)
        if (
            tecla in (pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d)
            and self.selecao_atual is not selecao_anterior
        ):
            self.observador_audio.notificar_movimento()

    def _iniciar_partida(self) -> None:
        self.estado_atual = self.estado_posicionamento
        self.ui_visivel = False
        self.foco_ui = False
        if self.selecao_atual is not self.selecao_mapa:
            self._selecionar(self.selecao_mapa)

    def solicitar_encerramento(self) -> None:
        self.encerrar_solicitado = True

    def _ajustar_volume(self, tecla: int) -> None:
        indice_atual = NIVEIS_VOLUME.index(self.nivel_volume)
        if tecla == pygame.K_a:
            indice_novo = max(0, indice_atual - 1)
        elif tecla == pygame.K_d:
            indice_novo = min(len(NIVEIS_VOLUME) - 1, indice_atual + 1)
        else:
            return
        self.nivel_volume = NIVEIS_VOLUME[indice_novo]
        self.observador_audio.definir_volume(self.nivel_volume)

    def _celula_valida(self, linha: int, coluna: int) -> bool:
        primeira_linha_valida = (
            self.linhas_mapa - self.linhas_zona_posicionamento_inicial
        )
        primeira_coluna_valida = (
            self.colunas_mapa - self.colunas_zona_posicionamento_inicial
        ) // 2
        if not (
            primeira_linha_valida <= linha < self.linhas_mapa
            and primeira_coluna_valida
            <= coluna
            < primeira_coluna_valida + self.colunas_zona_posicionamento_inicial
        ):
            return False

        indice = linha * self.colunas_mapa + coluna
        return (
            self._terreno_transitavel(indice)
            and not self.mapa_jogo.grid_cartas[indice]
        )

    def _celula_valida_invocacao(self, linha: int, coluna: int) -> bool:
        return self._celula_valida_invocacao_perto(
            self.posicao_feiticeira,
            linha,
            coluna,
        )

    def _celula_valida_invocacao_oponente(
        self,
        linha: int,
        coluna: int,
    ) -> bool:
        return self._celula_valida_invocacao_perto(
            self.posicao_feiticeira_oponente,
            linha,
            coluna,
        )

    def _celula_valida_invocacao_perto(
        self,
        feiticeira: celula_mapa | None,
        linha: int,
        coluna: int,
    ) -> bool:
        if feiticeira is None or not (
            0 <= linha < self.linhas_mapa
            and 0 <= coluna < self.colunas_mapa
            and abs(linha - feiticeira.linha) <= 1
            and abs(coluna - feiticeira.coluna) <= 1
            and (linha, coluna) != (feiticeira.linha, feiticeira.coluna)
        ):
            return False

        indice = linha * self.colunas_mapa + coluna
        return (
            self._terreno_transitavel(indice)
            and not self.mapa_jogo.grid_cartas[indice]
        )

    def _custos_movimento(
        self,
        origem: celula_mapa,
        movimento: int | None,
        celulas_terminais: set[tuple[int, int]] | None = None,
        celulas_ignoradas: set[tuple[int, int]] | None = None,
        predecessores: dict[
            tuple[int, int],
            tuple[int, int],
        ] | None = None,
        custos_reversos: bool = False,
    ) -> dict[tuple[int, int], float]:
        origem_coordenadas = (origem.linha, origem.coluna)
        if (
            (movimento is not None and movimento <= 0)
            or not self._coordenadas_no_mapa(*origem_coordenadas)
        ):
            return {}
        terminais = celulas_terminais or set()
        ignoradas = celulas_ignoradas or set()
        limite_custo = movimento * 2 if movimento is not None else None

        def celula_transitavel(
            linha: int,
            coluna: int,
            permitir_terminal: bool = False,
        ) -> bool:
            if not self._coordenadas_no_mapa(linha, coluna):
                return False

            coordenadas = (linha, coluna)
            indice = linha * self.colunas_mapa + coluna
            if not self._terreno_transitavel(indice):
                return False
            if coordenadas == origem_coordenadas:
                return True

            feiticeira = self.posicao_feiticeira
            if (
                feiticeira is not None
                and coordenadas == (feiticeira.linha, feiticeira.coluna)
                and (not permitir_terminal or coordenadas not in terminais)
            ):
                return False
            if coordenadas in terminais:
                return permitir_terminal
            if coordenadas in ignoradas:
                return True
            return not self.mapa_jogo.grid_cartas[indice]

        distancias_ticks = {origem_coordenadas: 0}
        fila_prioridade = [(0, origem.linha, origem.coluna)]
        while fila_prioridade:
            custo_atual, linha_atual, coluna_atual = heapq.heappop(
                fila_prioridade,
            )
            coordenadas_atuais = (linha_atual, coluna_atual)
            if custo_atual != distancias_ticks[coordenadas_atuais]:
                continue
            if (
                coordenadas_atuais in terminais
                and coordenadas_atuais != origem_coordenadas
            ):
                continue

            for deslocamento_linha in (-1, 0, 1):
                for deslocamento_coluna in (-1, 0, 1):
                    if deslocamento_linha == deslocamento_coluna == 0:
                        continue

                    linha_destino = linha_atual + deslocamento_linha
                    coluna_destino = coluna_atual + deslocamento_coluna
                    if not celula_transitavel(
                        linha_destino,
                        coluna_destino,
                        permitir_terminal=True,
                    ):
                        continue

                    diagonal = deslocamento_linha != 0 and deslocamento_coluna != 0
                    if diagonal and not (
                        celula_transitavel(
                            linha_atual + deslocamento_linha,
                            coluna_atual,
                        )
                        or celula_transitavel(
                            linha_atual,
                            coluna_atual + deslocamento_coluna,
                        )
                    ):
                        continue

                    if custos_reversos:
                        indice_terreno = (
                            linha_atual * self.colunas_mapa + coluna_atual
                        )
                    else:
                        indice_terreno = (
                            linha_destino * self.colunas_mapa + coluna_destino
                        )
                    custo_terreno = self.mapa_jogo.grid_atributos[
                        indice_terreno
                    ]
                    multiplicador_diagonal = 2 if diagonal else 1
                    custo_ticks = (
                        3 * multiplicador_diagonal
                        if custo_terreno == "terreno_lento"
                        else 2 * multiplicador_diagonal
                    )
                    novo_custo = custo_atual + custo_ticks
                    destino = (linha_destino, coluna_destino)
                    if limite_custo is not None and novo_custo > limite_custo:
                        continue
                    if novo_custo >= distancias_ticks.get(
                        destino,
                        novo_custo + 1,
                    ):
                        continue

                    distancias_ticks[destino] = novo_custo
                    if predecessores is not None:
                        predecessores[destino] = coordenadas_atuais
                    heapq.heappush(
                        fila_prioridade,
                        (novo_custo, linha_destino, coluna_destino),
                    )

        return {
            coordenadas: custo_ticks / 2
            for coordenadas, custo_ticks in distancias_ticks.items()
        }

    def _caminho_movimento(
        self,
        origem: celula_mapa,
        destino: celula_mapa,
        movimento: int,
    ) -> tuple[celula_mapa, ...]:
        predecessores: dict[
            tuple[int, int],
            tuple[int, int],
        ] = {}
        coordenadas_origem = (origem.linha, origem.coluna)
        coordenadas_destino = (destino.linha, destino.coluna)
        custos = self._custos_movimento(
            origem,
            movimento,
            predecessores=predecessores,
        )
        if coordenadas_destino not in custos:
            return ()

        caminho: list[celula_mapa] = []
        coordenadas = coordenadas_destino
        while coordenadas != coordenadas_origem:
            caminho.append(
                self.celulas_mapa[
                    coordenadas[0] * self.colunas_mapa + coordenadas[1]
                ]
            )
            anterior = predecessores.get(coordenadas)
            if anterior is None:
                raise RuntimeError("Não foi possível reconstruir a rota legal.")
            coordenadas = anterior
        caminho.reverse()
        return tuple(caminho)

    def _celulas_alcancaveis_movimento(
        self,
        origem: celula_mapa,
        movimento: int,
    ) -> set[tuple[int, int]]:
        alcancaveis = self._custos_movimento(origem, movimento)
        alcancaveis.pop((origem.linha, origem.coluna), None)
        return set(alcancaveis)

    def _coordenadas_no_mapa(self, linha: int, coluna: int) -> bool:
        return (
            0 <= linha < self.linhas_mapa
            and 0 <= coluna < self.colunas_mapa
        )

    def _iniciar_posicionamento_invocacao(self, carta: invocação) -> None:
        self.ui_visivel = False
        self.foco_ui = False
        self.estado_atual = EstadoPosicionamentoInvocacao(carta)
        feiticeira = self.posicao_feiticeira
        if feiticeira is None:
            return

        candidatas = [
            celula
            for celula in self.celulas_mapa
            if max(
                abs(celula.linha - feiticeira.linha),
                abs(celula.coluna - feiticeira.coluna),
            )
            == 1
        ]
        celula_inicial = next(
            (
                celula
                for celula in candidatas
                if self._celula_valida_invocacao(celula.linha, celula.coluna)
            ),
            None,
        )
        if celula_inicial is None and candidatas:
            celula_inicial = candidatas[0]
        if celula_inicial is not None:
            self._selecionar(celula_inicial)

    @staticmethod
    def _movimento_da_carta(carta: entidades) -> int:
        movimento = getattr(carta, "movimento", 0)
        return movimento if isinstance(movimento, int) and movimento > 0 else 0

    def _iniciar_posicionamento_movimento(
        self,
        carta: entidades,
        origem: celula_mapa,
    ) -> None:
        indice_origem = origem.linha * self.colunas_mapa + origem.coluna
        if (
            not isinstance(carta, invocação)
            or carta not in self.invocacoes_jogador
            or carta in self.invocacoes_oponente
            or self.energia_jogador.energia_atual <= 0
            or self._movimento_da_carta(carta) <= 0
            or self.mapa_jogo.grid_cartas[indice_origem] is not carta
        ):
            return

        self.ui_visivel = False
        self.foco_ui = False
        self.estado_atual = EstadoPosicionamentoInvocacao(
            carta,
            operacao="movimento",
            celula_origem=origem,
        )
        self._solicitar_foco_acao(origem)

    def _confirmar_movimento(
        self,
        carta: entidades,
        origem: celula_mapa,
        destino: celula_mapa,
    ) -> bool:
        if not (
            self._coordenadas_no_mapa(origem.linha, origem.coluna)
            and self._coordenadas_no_mapa(destino.linha, destino.coluna)
        ):
            return False

        movimento = self._movimento_da_carta(carta)
        indice_origem = origem.linha * self.colunas_mapa + origem.coluna
        indice_destino = destino.linha * self.colunas_mapa + destino.coluna
        if (
            not isinstance(carta, invocação)
            or carta not in self.invocacoes_jogador
            or carta in self.invocacoes_oponente
            or self.energia_jogador.energia_atual <= 0
            or movimento <= 0
            or self.mapa_jogo.grid_cartas[indice_origem] is not carta
            or (destino.linha, destino.coluna)
            not in self._celulas_alcancaveis_movimento(origem, movimento)
        ):
            return False

        caminho = self._caminho_movimento(origem, destino, movimento)
        self.observador_audio.notificar_selecao()
        self.observador_audio.notificar_movimento(len(caminho))
        self.mapa_jogo.grid_cartas[indice_origem] = ""
        self.mapa_jogo.grid_cartas[indice_destino] = carta
        self.energia_jogador.energia_atual -= 1
        self.estado_atual = self.estado_partida
        self._selecionar(destino)
        self._solicitar_foco_acao(destino)
        self._restaurar_foco_apos_posicionamento()
        return True

    def _remover_carta_da_mao(self, carta: entidades, mao_alvo: mao) -> None:
        if mao_alvo is self.mao_jogador:
            if carta not in self.itens_selecionaveis:
                raise ValueError("A carta da mão do jogador não é selecionável.")
            mao_alvo.cartas.remove(carta)
            self.itens_selecionaveis.remove(carta)
            self._posicionar_cartas_jogador()
            return

        if mao_alvo is self.mao_oponente:
            mao_alvo.cartas.remove(carta)
            self._posicionar_cartas(mao_alvo, 0.42, 0.52)
            return

        raise ValueError("A mão informada não pertence a esta partida.")

    def _confirmar_posicionamento_invocacao(
        self,
        carta: invocação,
        celula: celula_mapa,
    ) -> None:
        if (
            carta not in self.mao_jogador.cartas
            or not self._celula_valida_invocacao(celula.linha, celula.coluna)
        ):
            return

        indice = celula.linha * self.colunas_mapa + celula.coluna
        self.observador_audio.notificar_selecao()
        self.mapa_jogo.grid_cartas[indice] = carta
        self.invocacoes_jogador.add(carta)
        self._remover_carta_da_mao(carta, self.mao_jogador)
        self.estado_atual = self.estado_partida
        self._selecionar(celula)
        self._solicitar_foco_acao(celula)
        self._restaurar_foco_apos_posicionamento(mostrar_ui=True)

    def _celula_livre(self, linha: int, coluna: int) -> bool:
        if not self._coordenadas_no_mapa(linha, coluna):
            return False
        indice = linha * self.colunas_mapa + coluna
        return (
            self._terreno_transitavel(indice)
            and not self.mapa_jogo.grid_cartas[indice]
        )

    def _terreno_transitavel(self, indice: int) -> bool:
        return self.mapa_jogo.grid_atributos[indice] in (
            "campo",
            "terreno_lento",
        )

    def _preparar_posicionamento_inicial_oponente(self) -> None:
        self.posicao_feiticeira_oponente = self.celulas_mapa[
            2 * self.colunas_mapa + 9
        ]
        feiticeiro = torre(
            self.posicao_feiticeira_oponente.x,
            self.posicao_feiticeira_oponente.y,
            self.posicao_feiticeira_oponente.tamanho,
            "Feiticeiro",
        )
        self.torre_oponente = feiticeiro
        indice = (
            self.posicao_feiticeira_oponente.linha * self.colunas_mapa
            + self.posicao_feiticeira_oponente.coluna
        )
        self.mapa_jogo.grid_cartas[indice] = feiticeiro
        self.invocacoes_oponente.add(feiticeiro)
        self._selecionar(self.posicao_feiticeira_oponente)

    def _colocar_feiticeira_jogador(self, celula: celula_mapa) -> None:
        self.observador_audio.notificar_selecao()
        feiticeira = torre(celula.x, celula.y, celula.tamanho, "Feiticeira")
        self.torre_jogador = feiticeira
        self.posicao_feiticeira = celula
        indice = celula.linha * self.colunas_mapa + celula.coluna
        self.mapa_jogo.grid_cartas[indice] = feiticeira
        self.invocacoes_jogador.add(feiticeira)

    def _avaliar_situacao_oponente(self) -> int:
        pontuacao = 0
        feiticeiro = self.posicao_feiticeira_oponente
        if feiticeiro is not None:
            alvos = {
                coordenadas
                for carta in self.invocacoes_jogador
                if (coordenadas := self._coordenadas_da_invocacao(carta))
                is not None
            }
            alcancaveis = self._custos_movimento(feiticeiro, 5, alvos)
            pontuacao += sum(coordenadas in alcancaveis for coordenadas in alvos)

        if self.torre_oponente is not None and self.torre_oponente.hp_atual < 10:
            pontuacao += 3

        feiticeira = self.posicao_feiticeira
        if feiticeira is not None:
            alvos = {
                coordenadas
                for carta in self.invocacoes_oponente
                if (coordenadas := self._coordenadas_da_invocacao(carta))
                is not None
            }
            alcancaveis = self._custos_movimento(feiticeira, 5, alvos)
            pontuacao -= sum(coordenadas in alcancaveis for coordenadas in alvos)

        if self.torre_jogador is not None and self.torre_jogador.hp_atual <= 10:
            pontuacao -= 3
        return pontuacao

    def _selecionar_estrategia_oponente(self) -> None:
        self.pontuacao_oponente = self._avaliar_situacao_oponente()
        if self.pontuacao_oponente >= 5:
            self.estrategia_oponente = EstadoEstrategiaDefensiva()
        elif self.pontuacao_oponente >= 1:
            self.estrategia_oponente = EstadoEstrategiaNeutra()
        else:
            self.estrategia_oponente = EstadoEstrategiaOfensiva()

    def _chave_distancia_tatica_oponente(
        self,
        combatente: invocação,
    ) -> tuple[float, int, int]:
        coordenadas = self._coordenadas_da_invocacao(combatente)
        coordenadas_feiticeira = (
            self._coordenadas_da_invocacao(self.torre_jogador)
            if self.torre_jogador is not None
            else None
        )
        if coordenadas is None:
            return math.inf, self.linhas_mapa, self.colunas_mapa
        if coordenadas_feiticeira is None:
            return math.inf, coordenadas[0], coordenadas[1]

        origem = self.celulas_mapa[
            coordenadas[0] * self.colunas_mapa + coordenadas[1]
        ]
        custos = self._custos_movimento(
            origem,
            None,
            {coordenadas_feiticeira},
        )
        return (
            custos.get(coordenadas_feiticeira, math.inf),
            coordenadas[0],
            coordenadas[1],
        )

    def _atualizar_grupos_oponente(self) -> None:
        estrategia = self.estrategia_oponente
        if estrategia is None:
            return

        unidades_oponente = {
            combatente
            for combatente in self.invocacoes_oponente
            if combatente is not self.torre_oponente
            and self._coordenadas_da_invocacao(combatente) is not None
        }
        unidades_moveis = {
            combatente
            for combatente in unidades_oponente
            if self._movimento_da_carta(combatente) > 0
        }
        self._vagas_infantaria_oponente += len(
            self.infantaria_oponente - unidades_moveis,
        )
        self.infantaria_oponente.intersection_update(unidades_moveis)
        self.defesa_oponente.intersection_update(unidades_oponente)
        self.defesa_oponente.update(
            unidades_oponente
            - self.infantaria_oponente
            - self.defesa_oponente
        )

        limite_infantaria = estrategia.calcular_limite_infantaria(
            len(unidades_moveis),
        )
        if len(self.infantaria_oponente) > limite_infantaria:
            reclassificar = sorted(
                self.infantaria_oponente,
                key=self._chave_distancia_tatica_oponente,
                reverse=True,
            )[: len(self.infantaria_oponente) - limite_infantaria]
            self.infantaria_oponente.difference_update(reclassificar)
            self.defesa_oponente.update(reclassificar)
        elif (
            len(self.infantaria_oponente) < limite_infantaria
            and self._vagas_infantaria_oponente == 0
        ):
            promover = sorted(
                self.defesa_oponente,
                key=self._chave_distancia_tatica_oponente,
            )[: limite_infantaria - len(self.infantaria_oponente)]
            self.defesa_oponente.difference_update(promover)
            self.infantaria_oponente.update(promover)

        self._vagas_infantaria_oponente = min(
            self._vagas_infantaria_oponente,
            max(0, limite_infantaria - len(self.infantaria_oponente)),
        )

        if (
            estrategia.estrategia == "defensiva"
            and not self.mao_oponente.cartas
            and self.baralho_oponente.quantidade_cartas == 0
        ):
            limite_defesa = min(3, len(unidades_oponente))
            if len(self.defesa_oponente) < limite_defesa:
                reclassificar = sorted(
                    self.infantaria_oponente,
                    key=self._chave_distancia_tatica_oponente,
                    reverse=True,
                )[: limite_defesa - len(self.defesa_oponente)]
                self.infantaria_oponente.difference_update(reclassificar)
                self.defesa_oponente.update(reclassificar)

        self._reservas_reposicao_oponente = [
            reserva
            for reserva in self._reservas_reposicao_oponente
            if reserva in self.defesa_oponente
            and self._movimento_da_carta(reserva) > 0
        ]
        minimo_defesa = (
            3
            if estrategia.estrategia == "defensiva"
            and not self.mao_oponente.cartas
            and self.baralho_oponente.quantidade_cartas == 0
            else 0
        )
        limite_reservas = max(
            0,
            len(self.defesa_oponente) - minimo_defesa,
        )
        self._reservas_reposicao_oponente = (
            self._reservas_reposicao_oponente[:limite_reservas]
        )
        frente = self._frente_infantaria_oponente()
        if frente is not None and self._vagas_infantaria_oponente:
            reservas_alcancadas = [
                reserva
                for reserva in self._reservas_reposicao_oponente
                if self._distancia_rota_legal(reserva, frente)
                <= 5
            ]
            for reserva in reservas_alcancadas[
                : self._vagas_infantaria_oponente
            ]:
                if len(self.defesa_oponente) <= minimo_defesa:
                    break
                self._reservas_reposicao_oponente.remove(reserva)
                self.defesa_oponente.remove(reserva)
                self.infantaria_oponente.add(reserva)
                self._vagas_infantaria_oponente -= 1

        reservas_necessarias = max(
            0,
            self._vagas_infantaria_oponente
            - len(self._reservas_reposicao_oponente),
        )
        reservas_necessarias = min(
            reservas_necessarias,
            max(
                0,
                len(self.defesa_oponente)
                - minimo_defesa
                - len(self._reservas_reposicao_oponente),
            ),
        )
        candidatas_reserva = sorted(
            (
                reserva
                for reserva in self.defesa_oponente
                if reserva not in self._reservas_reposicao_oponente
                and self._movimento_da_carta(reserva) > 0
            ),
            key=lambda reserva: self._chave_distancia_formacao_oponente(
                reserva,
                frente,
            ),
        )
        for reserva in candidatas_reserva:
            if reservas_necessarias <= 0:
                break
            if len(self.defesa_oponente) <= minimo_defesa:
                break
            self._reservas_reposicao_oponente.append(reserva)
            reservas_necessarias -= 1

    def _frente_infantaria_oponente(self) -> invocação | None:
        if not self.infantaria_oponente:
            return None
        return min(
            self.infantaria_oponente,
            key=self._chave_distancia_tatica_oponente,
        )

    def _distancia_rota_legal(
        self,
        origem: invocação,
        destino: invocação,
    ) -> float:
        coordenadas_origem = self._coordenadas_da_invocacao(origem)
        coordenadas_destino = self._coordenadas_da_invocacao(destino)
        if coordenadas_origem is None or coordenadas_destino is None:
            return math.inf
        celula_destino = self.celulas_mapa[
            coordenadas_destino[0] * self.colunas_mapa
            + coordenadas_destino[1]
        ]
        custos = self._custos_movimento(
            celula_destino,
            None,
            celulas_terminais={coordenadas_origem},
            custos_reversos=True,
        )
        return custos.get(coordenadas_origem, math.inf)

    def _chave_distancia_formacao_oponente(
        self,
        combatente: invocação,
        frente: invocação | None,
    ) -> tuple[float, int, int]:
        coordenadas = self._coordenadas_da_invocacao(combatente)
        if coordenadas is None:
            return math.inf, self.linhas_mapa, self.colunas_mapa
        if frente is not None:
            return (
                self._distancia_rota_legal(combatente, frente),
                coordenadas[0],
                coordenadas[1],
            )
        return self._chave_distancia_tatica_oponente(combatente)

    def _preparar_etapa_oponente(self) -> bool:
        self._acao_oponente_pendente = self._proxima_acao_oponente()
        if self._acao_oponente_pendente is None:
            self.mao_oponente_visivel = False
            return False
        entidade_selecionada = self._acao_oponente_pendente[0]
        self.mao_oponente_visivel = (
            entidade_selecionada is self.baralho_oponente
            or entidade_selecionada in self.mao_oponente.cartas
        )
        if isinstance(entidade_selecionada, invocação):
            self._focar_invocacao(entidade_selecionada)
        self._selecionar(entidade_selecionada)
        return True

    def _executar_etapa_oponente(self) -> None:
        acao = self._acao_oponente_pendente
        self._acao_oponente_pendente = None
        if acao is not None:
            acao[1]()

    def _iniciar_turno_oponente(self) -> None:
        self.turno_atual += 1
        self.energia_oponente.energia_atual = min(
            self.energia_oponente.energia_maxima,
            self.energia_oponente.energia_atual + 6,
        )
        self._selecionar_estrategia_oponente()
        self._atualizar_grupos_oponente()
        self.alvos_observados_oponente.clear()
        self.mao_oponente_visivel = False
        estrategia = self.estrategia_oponente
        self._orcamento_energia_oponente = (
            estrategia.sortear_orcamento_energia(
                self.energia_oponente.energia_atual,
            )
            if estrategia is not None
            else 0
        )
        (
            self._saques_oponente_restantes,
            self._movimentos_oponente_restantes,
        ) = (
            estrategia.sortear_alocacoes_energia(
                self._orcamento_energia_oponente,
                len(self.invocacoes_oponente),
            )
            if estrategia is not None
            else (0, 0)
        )
        self._fase_acoes_oponente = "saques"
        self._retomar_saques_apos_invocacao = False
        self._invocacoes_oponente_restantes = None
        self._avancos_oponente_concluidos = 0
        self._acao_oponente_pendente = None
        self.ui_visivel = False
        self.foco_ui = False
        self.estado_turno_oponente = EstadoTurnoOponente(self.agendador)
        self.estado_turno_oponente.acoes_movimento_alocadas = (
            self._movimentos_oponente_restantes
        )
        self.estado_atual = self.estado_turno_oponente
        if self._preparar_etapa_oponente():
            self.estado_turno_oponente.iniciar(self)
        else:
            self._encerrar_turno_oponente()
        if self.torre_oponente is not None:
            self._focar_invocacao(self.torre_oponente)

    def _proxima_acao_oponente(
        self,
    ) -> tuple[entidades, Callable[[], None]] | None:
        estrategia = self.estrategia_oponente
        if estrategia is None:
            return None

        while True:
            if self._fase_acoes_oponente == "saques":
                if self._saques_oponente_restantes > 0:
                    pode_comprar = (
                        self.energia_oponente.energia_atual > 0
                        and self.baralho_oponente.quantidade_cartas > 0
                    )
                    if (
                        pode_comprar
                        and len(self.mao_oponente.cartas)
                        < self.limite_cartas_mao
                    ):
                        self._saques_oponente_restantes -= 1
                        return self._acao_comprar_carta_oponente()
                    if (
                        pode_comprar
                        and len(self.mao_oponente.cartas)
                        >= self.limite_cartas_mao
                    ):
                        self._retomar_saques_apos_invocacao = True
                    else:
                        self._saques_oponente_restantes = 0
                self._fase_acoes_oponente = "invocacoes"

            if self._fase_acoes_oponente == "invocacoes":
                if self._invocacoes_oponente_restantes is None:
                    self._invocacoes_oponente_restantes = (
                        estrategia.sortear_quantidade_invocacoes(
                            len(self.mao_oponente.cartas),
                            len(self.invocacoes_oponente),
                        )
                    )
                if self._invocacoes_oponente_restantes > 0:
                    celulas_validas = self._celulas_invocacao_oponente()
                    cartas = [
                        carta
                        for carta in self.mao_oponente.cartas
                        if isinstance(carta, invocação)
                    ]
                    if celulas_validas and cartas:
                        self._invocacoes_oponente_restantes -= 1
                        carta = random.choice(cartas)
                        celula = celulas_validas[0]
                        return carta, lambda: self._executar_invocacao_oponente(
                            carta,
                            celula,
                        )

                    if (
                        self._movimentos_oponente_restantes > 0
                        and self.energia_oponente.energia_atual > 0
                    ):
                        combatentes = [
                            combatente
                            for combatente in self._invocacoes_na_area_oponente()
                            if combatente
                            not in self.estado_turno_oponente.unidades_que_alcancaram_batalha
                        ]
                        if combatentes:
                            combatente = random.choice(combatentes)
                            alvo = self._obter_alvo_observado_oponente(
                                combatente,
                            )
                            plano = (
                                self._calcular_avanco_oponente(
                                    combatente,
                                    alvo,
                                )
                                if alvo is not None
                                else None
                            )
                            if plano is not None:
                                self._invocacoes_oponente_restantes -= 1
                                self._movimentos_oponente_restantes -= 1
                                return combatente, lambda: self._executar_avanco_oponente(
                                    combatente,
                                    alvo,
                                )
                    self._invocacoes_oponente_restantes = 0

                if self._retomar_saques_apos_invocacao:
                    self._retomar_saques_apos_invocacao = False
                    if (
                        self._saques_oponente_restantes > 0
                        and len(self.mao_oponente.cartas)
                        < self.limite_cartas_mao
                        and self.energia_oponente.energia_atual > 0
                        and self.baralho_oponente.quantidade_cartas > 0
                    ):
                        self._fase_acoes_oponente = "saques"
                        continue
                    self._saques_oponente_restantes = 0
                self._fase_acoes_oponente = "avancos"

            if self._fase_acoes_oponente == "avancos":
                if (
                    self._movimentos_oponente_restantes <= 0
                    or self.energia_oponente.energia_atual <= 0
                ):
                    self._movimentos_oponente_restantes = 0
                    self._fase_acoes_oponente = "concluido"
                    continue

                plano = self._proximo_plano_movimento_oponente()
                if plano is None:
                    self._movimentos_oponente_restantes = 0
                    self._fase_acoes_oponente = "concluido"
                    continue
                combatente, _, destino = plano
                self._movimentos_oponente_restantes -= 1
                self._avancos_oponente_concluidos += 1
                return combatente, lambda: self._executar_movimento_oponente(
                    combatente,
                    destino,
                )

            if self._fase_acoes_oponente == "concluido":
                return None

            return None

    def _acao_comprar_carta_oponente(
        self,
    ) -> tuple[entidades, Callable[[], None]]:
        def executar() -> None:
            if (
                len(self.mao_oponente.cartas) >= self.limite_cartas_mao
                or self.energia_oponente.energia_atual <= 0
                or self.baralho_oponente.quantidade_cartas <= 0
            ):
                return
            self.observador_audio.notificar_selecao()
            carta = self.baralho_oponente.comprar_carta(self.mao_oponente)
            if carta is None:
                return
            self.energia_oponente.energia_atual -= 1
            self._posicionar_cartas(self.mao_oponente, 0.42, 0.52)
            self._selecionar(carta)

        return self.baralho_oponente, executar

    def _celulas_invocacao_oponente(self) -> list[celula_mapa]:
        feiticeiro = self.posicao_feiticeira_oponente
        if feiticeiro is None:
            return []
        celulas = []
        for linha in range(feiticeiro.linha - 1, feiticeiro.linha + 2):
            for coluna in range(feiticeiro.coluna - 1, feiticeiro.coluna + 2):
                if (
                    (linha, coluna) != (feiticeiro.linha, feiticeiro.coluna)
                    and self._celula_valida_invocacao_oponente(linha, coluna)
                ):
                    celulas.append(
                        self.celulas_mapa[
                            linha * self.colunas_mapa + coluna
                        ]
                    )
        return celulas

    def _executar_invocacao_oponente(
        self,
        carta: invocação,
        celula: celula_mapa,
    ) -> None:
        if (
            carta not in self.mao_oponente.cartas
            or not self._celula_valida_invocacao_oponente(
                celula.linha,
                celula.coluna,
            )
        ):
            return
        self.observador_audio.notificar_selecao()
        indice = celula.linha * self.colunas_mapa + celula.coluna
        self.mapa_jogo.grid_cartas[indice] = carta
        self.invocacoes_oponente.add(carta)
        self._remover_carta_da_mao(carta, self.mao_oponente)
        self._atualizar_grupos_oponente()
        self._selecionar(celula)
        self._solicitar_foco_acao(celula)

    def _invocacoes_na_area_oponente(self) -> list[invocação]:
        feiticeiro = self.posicao_feiticeira_oponente
        if feiticeiro is None:
            return []
        encontradas = []
        for combatente in self.invocacoes_oponente:
            coordenadas = self._coordenadas_da_invocacao(combatente)
            if coordenadas is None:
                continue
            if max(
                abs(coordenadas[0] - feiticeiro.linha),
                abs(coordenadas[1] - feiticeiro.coluna),
            ) <= 1:
                encontradas.append(combatente)
        return encontradas

    def _alvos_jogador_em_campo(self) -> list[invocação]:
        return sorted(
            (
                combatente
                for combatente in self.invocacoes_jogador
                if self._coordenadas_da_invocacao(combatente) is not None
            ),
            key=lambda combatente: self._coordenadas_da_invocacao(combatente)
            or (self.linhas_mapa, self.colunas_mapa),
        )

    def _obter_alvo_mais_proximo_oponente(
        self,
        combatente: invocação,
    ) -> invocação | None:
        coordenadas_origem = self._coordenadas_da_invocacao(combatente)
        alvos = self._alvos_jogador_em_campo()
        if coordenadas_origem is None or not alvos:
            return None

        origem = self.celulas_mapa[
            coordenadas_origem[0] * self.colunas_mapa + coordenadas_origem[1]
        ]
        coordenadas_alvos = {
            coordenadas
            for alvo in alvos
            if (coordenadas := self._coordenadas_da_invocacao(alvo)) is not None
        }
        custos = self._custos_movimento(origem, None, coordenadas_alvos)
        alcançaveis = [
            (custos[coordenadas], alvo)
            for alvo in alvos
            if (coordenadas := self._coordenadas_da_invocacao(alvo)) is not None
            and coordenadas in custos
        ]
        if not alcançaveis:
            return None
        menor_custo = min(custo for custo, _ in alcançaveis)
        mais_proximos = [
            alvo for custo, alvo in alcançaveis if custo == menor_custo
        ]
        return random.choice(mais_proximos)

    def _obter_alvo_observado_oponente(
        self,
        combatente: invocação,
    ) -> invocação | None:
        if combatente in self.alvos_observados_oponente:
            alvo = self.alvos_observados_oponente[combatente]
            return alvo if alvo in self._alvos_jogador_em_campo() else None

        estrategia = self.estrategia_oponente
        if estrategia is None:
            return None
        feiticeira = self.torre_jogador
        alvo_mais_proximo = self._obter_alvo_mais_proximo_oponente(combatente)
        if (
            feiticeira is not None
            and feiticeira in self.invocacoes_jogador
            and self._coordenadas_da_invocacao(feiticeira) is not None
            and estrategia.sortear_alvo_feiticeira()
        ):
            alvo = feiticeira
        else:
            alvo = alvo_mais_proximo
        if alvo is not None:
            self.alvos_observados_oponente[combatente] = alvo
        return alvo

    def _celulas_ataque_alvo(
        self,
        alvo: invocação,
    ) -> list[celula_mapa]:
        coordenadas = self._coordenadas_da_invocacao(alvo)
        if coordenadas is None:
            return []
        linha, coluna = coordenadas
        return [
            self.celulas_mapa[linha_alvo * self.colunas_mapa + coluna_alvo]
            for linha_alvo, coluna_alvo in (
                (linha - 1, coluna),
                (linha + 1, coluna),
                (linha, coluna - 1),
                (linha, coluna + 1),
            )
            if self._celula_livre(linha_alvo, coluna_alvo)
        ]

    def _calcular_avanco_oponente(
        self,
        combatente: invocação,
        alvo: invocação,
    ) -> tuple[celula_mapa, int] | None:
        coordenadas_origem = self._coordenadas_da_invocacao(combatente)
        coordenadas_alvo = self._coordenadas_da_invocacao(alvo)
        movimento = self._movimento_da_carta(combatente)
        if (
            coordenadas_origem is None
            or coordenadas_alvo is None
            or movimento <= 0
        ):
            return None
        if (
            abs(coordenadas_origem[0] - coordenadas_alvo[0])
            + abs(coordenadas_origem[1] - coordenadas_alvo[1])
            == 1
        ):
            return None

        celulas_ataque = self._celulas_ataque_alvo(alvo)
        if not celulas_ataque:
            return None
        distancias_ataque: dict[tuple[int, int], float] = {}
        coordenadas_origem_set = {coordenadas_origem}
        for celula in celulas_ataque:
            custos = self._custos_movimento(
                celula,
                None,
                celulas_ignoradas=coordenadas_origem_set,
                custos_reversos=True,
            )
            for coordenadas, custo in custos.items():
                if (
                    coordenadas not in distancias_ataque
                    or custo < distancias_ataque[coordenadas]
                ):
                    distancias_ataque[coordenadas] = custo

        distancia_atual = distancias_ataque.get(coordenadas_origem)
        if distancia_atual is None or distancia_atual <= 0:
            return None
        origem = self.celulas_mapa[
            coordenadas_origem[0] * self.colunas_mapa + coordenadas_origem[1]
        ]
        alcançaveis = self._custos_movimento(origem, movimento)
        progresso = []
        for coordenadas in alcançaveis:
            if (
                coordenadas == coordenadas_origem
                or not self._celula_livre(*coordenadas)
                or coordenadas not in distancias_ataque
            ):
                continue
            distancia_restante = distancias_ataque[coordenadas]
            if distancia_restante < distancia_atual:
                progresso.append((distancia_restante, coordenadas))
        if not progresso:
            return None

        menor_distancia = min(distancia for distancia, _ in progresso)
        melhores = [
            coordenadas
            for distancia, coordenadas in progresso
            if distancia == menor_distancia
        ]
        destino = random.choice(melhores)
        quantidade_movimentos = math.ceil(distancia_atual / movimento)
        return (
            self.celulas_mapa[destino[0] * self.colunas_mapa + destino[1]],
            quantidade_movimentos,
        )

    def _planos_avanco_oponente(
        self,
    ) -> list[tuple[invocação, invocação, int]]:
        planos = []
        for combatente in sorted(
            self.invocacoes_oponente,
            key=lambda carta: self._coordenadas_da_invocacao(carta)
            or (self.linhas_mapa, self.colunas_mapa),
        ):
            if self._coordenadas_da_invocacao(combatente) is None:
                continue
            alvo = self._obter_alvo_observado_oponente(combatente)
            if alvo is None:
                continue
            plano = self._calcular_avanco_oponente(combatente, alvo)
            if plano is not None:
                planos.append((combatente, alvo, plano[1]))
        return planos

    def _calcular_movimento_para_unidade(
        self,
        combatente: invocação,
        alvo: invocação,
    ) -> tuple[celula_mapa, int] | None:
        coordenadas_origem = self._coordenadas_da_invocacao(combatente)
        coordenadas_alvo = self._coordenadas_da_invocacao(alvo)
        movimento = self._movimento_da_carta(combatente)
        if (
            coordenadas_origem is None
            or coordenadas_alvo is None
            or movimento <= 0
        ):
            return None

        origem = self.celulas_mapa[
            coordenadas_origem[0] * self.colunas_mapa + coordenadas_origem[1]
        ]
        celula_alvo = self.celulas_mapa[
            coordenadas_alvo[0] * self.colunas_mapa + coordenadas_alvo[1]
        ]
        distancias_alvo = self._custos_movimento(
            celula_alvo,
            None,
            celulas_terminais={coordenadas_origem},
            custos_reversos=True,
        )
        distancia_atual = distancias_alvo.get(coordenadas_origem)
        if distancia_atual is None or distancia_atual <= 0:
            return None

        progresso = [
            (distancias_alvo[coordenadas], coordenadas)
            for coordenadas in self._custos_movimento(origem, movimento)
            if coordenadas != coordenadas_origem
            and coordenadas in distancias_alvo
            and self._celula_livre(*coordenadas)
            and distancias_alvo[coordenadas] < distancia_atual
        ]
        if not progresso:
            return None

        menor_distancia = min(distancia for distancia, _ in progresso)
        destinos = [
            coordenadas
            for distancia, coordenadas in progresso
            if distancia == menor_distancia
        ]
        destino = random.choice(destinos)
        return (
            self.celulas_mapa[destino[0] * self.colunas_mapa + destino[1]],
            distancia_atual,
        )

    def _proximo_plano_movimento_oponente(
        self,
    ) -> tuple[invocação, invocação | None, celula_mapa] | None:
        self._atualizar_grupos_oponente()
        estado_turno = self.estado_turno_oponente
        infantaria_ativa = (
            self.infantaria_oponente
            - estado_turno.unidades_que_alcancaram_batalha
        )

        if (
            self.torre_jogador is not None
            and estado_turno.acoes_movimento_alocadas >= 2
            and len(self.infantaria_oponente) >= 2
            and len(estado_turno.unidades_infantaria_priorizadas) < 2
        ):
            candidatas_prioritarias = sorted(
                infantaria_ativa - estado_turno.unidades_infantaria_priorizadas,
                key=self._chave_distancia_tatica_oponente,
            )
            for combatente in candidatas_prioritarias:
                plano = self._calcular_avanco_oponente(
                    combatente,
                    self.torre_jogador,
                )
                if plano is None:
                    continue
                estado_turno.unidades_infantaria_priorizadas.add(combatente)
                return combatente, self.torre_jogador, plano[0]

        alvos = self._alvos_jogador_em_campo()
        planos_alcancaveis = []
        for combatente in infantaria_ativa:
            for alvo in alvos:
                plano = self._calcular_avanco_oponente(combatente, alvo)
                if plano is not None and plano[1] == 1:
                    planos_alcancaveis.append((combatente, alvo, plano[0]))
        if planos_alcancaveis:
            combatente, alvo, destino = random.choice(planos_alcancaveis)
            return combatente, alvo, destino

        frente = (
            min(infantaria_ativa, key=self._chave_distancia_tatica_oponente)
            if infantaria_ativa
            else None
        )
        reservas_ativas = [
            reserva
            for reserva in self._reservas_reposicao_oponente
            if reserva not in estado_turno.unidades_que_alcancaram_batalha
        ]
        if reservas_ativas:
            for reserva in reservas_ativas:
                plano_reposicao = (
                    self._calcular_movimento_para_unidade(reserva, frente)
                    if frente is not None
                    else None
                )
                if plano_reposicao is not None:
                    return reserva, None, plano_reposicao[0]
                if frente is None and self.torre_jogador is not None:
                    plano_reposicao = self._calcular_avanco_oponente(
                        reserva,
                        self.torre_jogador,
                    )
                    if plano_reposicao is not None:
                        return reserva, self.torre_jogador, plano_reposicao[0]
            return None

        if frente is not None:
            unidades_fora_formacao = []
            for combatente in infantaria_ativa - {frente}:
                distancia = self._distancia_rota_legal(combatente, frente)
                if distancia <= 5:
                    continue
                plano_formacao = self._calcular_movimento_para_unidade(
                    combatente,
                    frente,
                )
                if plano_formacao is not None:
                    unidades_fora_formacao.append(
                        (distancia, combatente, plano_formacao[0])
                    )
            if unidades_fora_formacao:
                maior_distancia = max(
                    plano[0] for plano in unidades_fora_formacao
                )
                mais_distantes = [
                    plano
                    for plano in unidades_fora_formacao
                    if plano[0] == maior_distancia
                ]
                _, combatente, destino = random.choice(mais_distantes)
                return combatente, None, destino

            if self.torre_jogador is not None:
                planos_frente = [
                    (plano[1], combatente, plano[0])
                    for combatente in infantaria_ativa
                    if (
                        plano := self._calcular_avanco_oponente(
                            combatente,
                            self.torre_jogador,
                        )
                    )
                    is not None
                ]
                if planos_frente:
                    menor_custo = min(plano[0] for plano in planos_frente)
                    combatentes_mais_proximos = [
                        plano
                        for plano in planos_frente
                        if plano[0] == menor_custo
                    ]
                    _, combatente, destino = random.choice(
                        combatentes_mais_proximos
                    )
                    return combatente, self.torre_jogador, destino

        feiticeiro = self.torre_oponente
        if feiticeiro is None:
            return None
        coordenadas_alvos = {
            coordenadas
            for alvo in alvos
            if (coordenadas := self._coordenadas_da_invocacao(alvo))
            is not None
        }
        custos_regiao = self._custos_movimento(
            self.posicao_feiticeira_oponente,
            5,
            coordenadas_alvos,
        ) if self.posicao_feiticeira_oponente is not None else {}
        alvos_na_regiao = [
            alvo
            for alvo in alvos
            if (coordenadas := self._coordenadas_da_invocacao(alvo))
            is not None
            and coordenadas in custos_regiao
        ]
        planos_defesa = [
            (plano[1], combatente, alvo, plano[0])
            for combatente in (
                self.defesa_oponente
                - estado_turno.unidades_que_alcancaram_batalha
            )
            if combatente not in self._reservas_reposicao_oponente
            for alvo in alvos_na_regiao
            if (
                plano := self._calcular_avanco_oponente(combatente, alvo)
            )
            is not None
        ]
        if not planos_defesa:
            return None
        menor_custo = min(plano[0] for plano in planos_defesa)
        melhores_planos = [
            plano for plano in planos_defesa if plano[0] == menor_custo
        ]
        _, combatente, alvo, destino = random.choice(melhores_planos)
        return combatente, alvo, destino

    def _executar_movimento_oponente(
        self,
        combatente: invocação,
        destino: celula_mapa,
    ) -> bool:
        if (
            self.energia_oponente.energia_atual <= 0
            or combatente not in self.invocacoes_oponente
            or combatente
            in self.estado_turno_oponente.unidades_que_alcancaram_batalha
        ):
            return False
        coordenadas_origem = self._coordenadas_da_invocacao(combatente)
        if (
            coordenadas_origem is None
            or not self._celula_livre(destino.linha, destino.coluna)
        ):
            return False
        origem = self.celulas_mapa[
            coordenadas_origem[0] * self.colunas_mapa + coordenadas_origem[1]
        ]
        movimento = self._movimento_da_carta(combatente)
        caminho = self._caminho_movimento(origem, destino, movimento)
        if not caminho:
            return False

        indice_origem = (
            coordenadas_origem[0] * self.colunas_mapa + coordenadas_origem[1]
        )
        indice_destino = destino.linha * self.colunas_mapa + destino.coluna
        self.observador_audio.notificar_selecao()
        self.observador_audio.notificar_movimento(len(caminho))
        self.mapa_jogo.grid_cartas[indice_origem] = ""
        self.mapa_jogo.grid_cartas[indice_destino] = combatente
        self.energia_oponente.energia_atual -= 1
        self._selecionar(destino)
        self._solicitar_foco_acao(destino)
        self._atualizar_grupos_oponente()
        if self._alvos_laterais(combatente, self.invocacoes_jogador):
            self.estado_turno_oponente.unidades_que_alcancaram_batalha.add(
                combatente
            )
        return True

    def _executar_avanco_oponente(
        self,
        combatente: invocação,
        alvo: invocação,
    ) -> None:
        if (
            self.energia_oponente.energia_atual <= 0
            or combatente not in self.invocacoes_oponente
            or alvo not in self.invocacoes_jogador
        ):
            return
        coordenadas_origem = self._coordenadas_da_invocacao(combatente)
        plano = self._calcular_avanco_oponente(combatente, alvo)
        if coordenadas_origem is None or plano is None:
            return
        self._executar_movimento_oponente(combatente, plano[0])

    def _coordenadas_da_invocacao(
        self,
        carta: invocação,
    ) -> tuple[int, int] | None:
        for linha in range(self.linhas_mapa):
            for coluna in range(self.colunas_mapa):
                indice = linha * self.colunas_mapa + coluna
                if self.mapa_jogo.grid_cartas[indice] is carta:
                    return linha, coluna
        return None

    def _alvos_laterais(
        self,
        atacante: invocação,
        adversarios: set[invocação],
    ) -> list[invocação]:
        coordenadas = self._coordenadas_da_invocacao(atacante)
        if coordenadas is None:
            return []

        linha, coluna = coordenadas
        alvos: list[invocação] = []
        for linha_alvo, coluna_alvo in (
            (linha - 1, coluna),
            (linha + 1, coluna),
            (linha, coluna - 1),
            (linha, coluna + 1),
        ):
            if not self._coordenadas_no_mapa(linha_alvo, coluna_alvo):
                continue
            indice = linha_alvo * self.colunas_mapa + coluna_alvo
            carta = self.mapa_jogo.grid_cartas[indice]
            if isinstance(carta, invocação) and carta in adversarios:
                alvos.append(carta)
        return alvos

    def _eliminar_invocacao(self, carta: invocação) -> None:
        coordenadas = self._coordenadas_da_invocacao(carta)
        if coordenadas is not None:
            linha, coluna = coordenadas
            indice = linha * self.colunas_mapa + coluna
            self.mapa_jogo.grid_cartas[indice] = ""
        self.invocacoes_jogador.discard(carta)
        self.invocacoes_oponente.discard(carta)
        if carta is self.torre_jogador:
            self.posicao_feiticeira = None
            self.estado_atual = EstadoResultadoPartida("Derrota")
        elif carta is self.torre_oponente:
            self.posicao_feiticeira_oponente = None
            self.estado_atual = EstadoResultadoPartida("Vitória")

    def _preparar_proxima_batalha(
        self,
        dono: Literal["jogador", "oponente"],
        atacantes_processados: set[invocação],
    ) -> bool:
        if dono == "jogador":
            atacantes = self.invocacoes_jogador
            adversarios = self.invocacoes_oponente
        else:
            atacantes = self.invocacoes_oponente
            adversarios = self.invocacoes_jogador

        for linha in range(self.linhas_mapa):
            for coluna in range(self.colunas_mapa):
                indice = linha * self.colunas_mapa + coluna
                carta = self.mapa_jogo.grid_cartas[indice]
                if (
                    not isinstance(carta, invocação)
                    or carta not in atacantes
                    or carta in atacantes_processados
                ):
                    continue
                alvos = self._alvos_laterais(carta, adversarios)
                if not alvos:
                    continue
                receptor = random.choice(alvos)
                self.batalha_atacante = carta
                self.batalha_receptor = receptor
                atacantes_processados.add(carta)
                self._focar_invocacao(carta)
                self._selecionar(carta)
                return True

        self.batalha_atacante = None
        self.batalha_receptor = None
        return False

    def _executar_ataque_inicial(self) -> bool:
        atacante = self.batalha_atacante
        receptor = self.batalha_receptor
        if atacante is None or receptor is None:
            return False

        intervalo_visual = EstadoBatalha.intervalo_contra_ataque
        posicao_atacante = self._coordenadas_da_invocacao(atacante)
        posicao_receptor = self._coordenadas_da_invocacao(receptor)
        if posicao_atacante is None or posicao_receptor is None:
            raise RuntimeError("Os combatentes da batalha devem estar no campo.")
        self._focar_invocacao(atacante)
        if receptor not in self.invocacoes_jogador:
            equipe_receptor: Literal["jogador", "oponente"] = "oponente"
        else:
            equipe_receptor = "jogador"
        if atacante not in self.invocacoes_jogador:
            equipe_atacante: Literal["jogador", "oponente"] = "oponente"
        else:
            equipe_atacante = "jogador"

        self.observador_audio.notificar_ataque()
        dano = max(0, atacante.ataque - receptor.defesa)
        receptor.hp_atual = max(0, receptor.hp_atual - dano)
        if receptor.hp_atual <= 0:
            intervalo_visual = EstadoBatalha.intervalo_acao
        self.observador_visual.notificar_ataque(
            posicao_atacante,
            equipe_atacante,
            posicao_receptor,
            equipe_receptor,
            intervalo_visual,
        )
        if receptor.hp_atual <= 0:
            self._selecionar(receptor)
            self._eliminar_invocacao(receptor)
            self.batalha_receptor = None
            self._selecionar(atacante)
            return False

        self._focar_invocacao(receptor)
        self._selecionar(receptor)
        return True

    def _executar_contra_ataque(self) -> None:
        atacante = self.batalha_atacante
        receptor = self.batalha_receptor
        if atacante is None or receptor is None or receptor.hp_atual <= 0:
            return

        posicao_atacante = self._coordenadas_da_invocacao(receptor)
        posicao_receptor = self._coordenadas_da_invocacao(atacante)
        if posicao_atacante is None or posicao_receptor is None:
            raise RuntimeError("Os combatentes da batalha devem estar no campo.")
        self._focar_invocacao(receptor)
        equipe_atacante: Literal["jogador", "oponente"] = (
            "jogador" if receptor in self.invocacoes_jogador else "oponente"
        )
        equipe_receptor: Literal["jogador", "oponente"] = (
            "jogador" if atacante in self.invocacoes_jogador else "oponente"
        )
        self.observador_audio.notificar_ataque()
        contra_dano = max(0, receptor.ataque - atacante.defesa)
        atacante.hp_atual = max(0, atacante.hp_atual - contra_dano)
        self.observador_visual.notificar_ataque(
            posicao_atacante,
            equipe_atacante,
            posicao_receptor,
            equipe_receptor,
            EstadoBatalha.intervalo_acao,
        )
        if atacante.hp_atual <= 0:
            self._selecionar(atacante)
            self._eliminar_invocacao(atacante)
            self.batalha_atacante = None
            return
        self._selecionar(receptor)

    def _finalizar_fase_batalha(
        self,
        dono: Literal["jogador", "oponente"],
    ) -> None:
        self.batalha_atacante = None
        self.batalha_receptor = None
        if dono == "jogador":
            self._iniciar_turno_oponente()
        else:
            self.energia_jogador.energia_atual = min(
                self.energia_jogador.energia_maxima,
                self.energia_jogador.energia_atual + 6,
            )
            self.turno_atual += 1
            self.estado_atual = self.estado_turno_jogador
            self.estado_partida = self.estado_turno_jogador
            self.ui_visivel = True
            self.foco_ui = False
            if self.posicao_feiticeira is not None:
                self._selecionar(self.posicao_feiticeira)

    def _iniciar_fase_batalha(
        self,
        dono: Literal["jogador", "oponente"],
    ) -> None:
        self._cancelar_agendamento_estado_atual()
        self.ui_visivel = False
        self.foco_ui = False
        self.estado_atual = EstadoBatalha(dono, self.agendador)
        self.estado_atual.iniciar(self)

    def _cancelar_agendamento_estado_atual(self) -> None:
        if isinstance(self.estado_atual, (EstadoBatalha, EstadoTurnoOponente)):
            self.estado_atual.cancelar()

    def _encerrar_turno_oponente(self) -> None:
        self.alvos_observados_oponente.clear()
        self.mao_oponente_visivel = False
        self._acao_oponente_pendente = None
        self._fase_acoes_oponente = "concluido"
        self._iniciar_fase_batalha("oponente")

    def _encerrar_turno_jogador(self) -> None:
        self._iniciar_fase_batalha("jogador")

    def avancar_frame_turno(self) -> None:
        self.agendador.avancar_frame()

    def _processar_tecla_partida(self, tecla: int) -> None:
        if tecla == pygame.K_TAB:
            self._alternar_ui()
            return

        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self.componente_brilho.ativar()
            if self.selecao_atual is self.fim_turno:
                self._encerrar_turno_jogador()
            elif (
                isinstance(self.selecao_atual, invocação)
                and self.selecao_atual in self.mao_jogador.cartas
            ):
                self._iniciar_posicionamento_invocacao(self.selecao_atual)
            elif self.selecao_atual is self.baralho_jogador:
                self.sacar_carta()
            elif isinstance(self.selecao_atual, celula_mapa):
                indice = (
                    self.selecao_atual.linha * self.colunas_mapa
                    + self.selecao_atual.coluna
                )
                carta = self.mapa_jogo.grid_cartas[indice]
                if isinstance(carta, entidades):
                    self._iniciar_posicionamento_movimento(carta, self.selecao_atual)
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
        if not self.foco_ui and isinstance(self.selecao_atual, celula_mapa):
            linha = self.selecao_atual.linha + dy
            coluna = self.selecao_atual.coluna + dx
            if 0 <= linha < self.linhas_mapa and 0 <= coluna < self.colunas_mapa:
                destino = self.celulas_mapa[linha * self.colunas_mapa + coluna]
                self._selecionar(destino)
                return
            return

        if not self.foco_ui:
            return

        origem_x = self.selecao_atual.x + self.selecao_atual.tamanho[0] / 2
        origem_y = self.selecao_atual.y + self.selecao_atual.tamanho[1] / 2
        candidatos: list[tuple[float, entidades]] = []

        itens_ui = [
            self.baralho_jogador,
            *self.mao_jogador.cartas,
            self.fim_turno,
        ]
        for item in itens_ui:
            if item is self.selecao_atual:
                continue
            centro_x = item.x + item.tamanho[0] / 2
            centro_y = item.y + item.tamanho[1] / 2
            distancia_x = centro_x - origem_x
            distancia_y = centro_y - origem_y
            distancia_direcional = distancia_x * dx + distancia_y * dy
            if distancia_direcional <= 0:
                continue
            distancia_lateral = abs(distancia_x * dy - distancia_y * dx)
            pontuacao = distancia_direcional + distancia_lateral * 2
            candidatos.append((pontuacao, item))

        if candidatos:
            destino = min(candidatos, key=lambda candidato: candidato[0])[1]
            self._selecionar(destino)

    def alternar_visibilidade_ui(self) -> None:
        self.ui_visivel = not self.ui_visivel

    def _alternar_ui(self) -> None:
        self.alternar_visibilidade_ui()
        self.foco_ui = self.ui_visivel
        if self.ui_visivel:
            self._selecionar(self._obter_selecao_ui())
        else:
            self._selecionar(self.selecao_mapa)

    def _obter_selecao_ui(self) -> entidades:
        if self.selecao_ui in self.mao_jogador.cartas:
            return self.selecao_ui
        if self.mao_jogador.cartas:
            return self.mao_jogador.cartas[0]
        return self.baralho_jogador

    def _restaurar_foco_apos_posicionamento(
        self,
        mostrar_ui: bool = False,
    ) -> None:
        if mostrar_ui:
            self.ui_visivel = True
        if self.ui_visivel:
            self.foco_ui = True
            self._selecionar(self._obter_selecao_ui())
        else:
            self.foco_ui = False

    def _selecionar(self, destino: entidades) -> None:
        self.selecao_atual.selecionado = False
        self.selecao_atual = destino
        self.selecao_atual.selecionado = True
        if isinstance(destino, celula_mapa):
            self.selecao_mapa = destino
            self.observador_foco_mapa.notificar_selecao(destino)
        elif destino is self.baralho_jogador or destino in self.mao_jogador.cartas:
            self.selecao_ui = destino

    def _distribuir_maos_iniciais(self) -> None:
        for _ in range(4):
            carta_jogador = self.baralho_jogador.comprar_carta(self.mao_jogador)
            self.baralho_oponente.comprar_carta(self.mao_oponente)
            if carta_jogador is not None:
                self.itens_selecionaveis.insert(-1, carta_jogador)

        self._posicionar_cartas(self.mao_oponente, 0.42, 0.52)
        self._posicionar_cartas_jogador()

    def sacar_carta(self) -> None:
        if len(self.mao_jogador.cartas) >= self.limite_cartas_mao:
            return
        if self.energia_jogador.energia_atual <= 0:
            return
        if self.baralho_jogador.quantidade_cartas <= 0:
            return

        self.observador_audio.notificar_selecao()
        carta = self.baralho_jogador.comprar_carta(self.mao_jogador)
        if carta is None:
            return

        self.itens_selecionaveis.insert(-1, carta)
        self.energia_jogador.energia_atual -= 1
        self._posicionar_cartas_jogador()

    def _desenhar_hud_carta(self, tela: pygame.Surface) -> None:
        largura_padrao, altura_padrao = self._tamanho_carta_padrao_jogador()
        largura = largura_padrao * 3
        altura = altura_padrao * 3
        margem = max(8, round(self.tamanho_tela[1] * 0.02))
        y = max(0, self.tamanho_tela[1] - altura - margem)

        if isinstance(self.estado_atual, EstadoPosicionamentoInvocacao):
            estado = self.estado_atual
            if (
                estado.operacao == "movimento"
                and isinstance(estado.carta, invocação)
            ):
                retangulo = pygame.Rect(
                    max(0, round(self.tamanho_tela[0] * 0.02)),
                    max(margem * 2, round(self.tamanho_tela[1] * 0.16)),
                    largura,
                    altura,
                )
                self.componente_carta_hud.desenhar(
                    tela,
                    estado.carta,
                    retangulo,
                    "jogador",
                )
            return

        estado = self.estado_atual
        if not isinstance(estado, EstadoBatalha) or estado.fase not in (
            "ataque",
            "contra_ataque",
        ):
            return

        atacante = self.batalha_atacante
        receptor = self.batalha_receptor
        if atacante is None or receptor is None:
            return
        if (
            atacante in self.invocacoes_jogador
            and receptor in self.invocacoes_oponente
        ):
            carta_jogador, carta_oponente = atacante, receptor
        elif (
            atacante in self.invocacoes_oponente
            and receptor in self.invocacoes_jogador
        ):
            carta_jogador, carta_oponente = receptor, atacante
        else:
            return

        espacamento = max(8, round(largura * 0.08))
        x_inicial = max(
            0,
            (self.tamanho_tela[0] - largura * 2 - espacamento) // 2,
        )
        self.componente_carta_hud.desenhar(
            tela,
            carta_jogador,
            pygame.Rect(x_inicial, y, largura, altura),
            "jogador",
        )
        self.componente_carta_hud.desenhar(
            tela,
            carta_oponente,
            pygame.Rect(x_inicial + largura + espacamento, y, largura, altura),
            "oponente",
        )

    def desenhar(self, tela: pygame.Surface) -> None:
        self.atualizar_tamanho(tela.get_size())
        if isinstance(self.estado_atual, EstadoMenuInicial):
            self.componente_menu.desenhar_menu_inicial(
                tela,
                self.estado_atual.opcoes,
            )
            return
        if (
            isinstance(self.estado_atual, EstadoConfiguracoes)
            and not self.estado_atual.modal
        ):
            self.componente_menu.desenhar_configuracoes(
                tela,
                self.estado_atual.opcoes,
                self.nivel_volume,
            )
            return
        tela.fill((24, 27, 35))
        celulas_validas: set[tuple[int, int]] | None = None
        if isinstance(self.estado_atual, EstadoPosicionamento):
            celulas_validas = {
                (celula.linha, celula.coluna)
                for celula in self.celulas_mapa
                if self._celula_valida(celula.linha, celula.coluna)
            }
        elif isinstance(self.estado_atual, EstadoPosicionamentoInvocacao):
            if (
                self.estado_atual.operacao == "movimento"
                and self.estado_atual.celula_origem is not None
            ):
                celulas_validas = self._celulas_alcancaveis_movimento(
                    self.estado_atual.celula_origem,
                    self._movimento_da_carta(self.estado_atual.carta),
                )
            else:
                celulas_validas = {
                    (celula.linha, celula.coluna)
                    for celula in self.celulas_mapa
                    if self._celula_valida_invocacao(celula.linha, celula.coluna)
                }
        self.componente_mapa.desenhar(
            tela,
            self.mapa_jogo,
            self.colunas_mapa,
            self.linhas_mapa,
            self.tamanho_tela,
            self.tamanho_celula_mapa,
            (self.deslocamento_camera_x, self.deslocamento_camera_y),
            self.selecao_atual if isinstance(self.selecao_atual, celula_mapa) else None,
            celulas_validas,
            self.invocacoes_jogador,
            self.invocacoes_oponente,
            self.observador_visual.destaque_atual,
        )
        if self.ui_visivel or self.mao_oponente_visivel:
            self.componente_maos.desenhar(
                tela,
                self.mao_oponente,
                self.tamanho_tela[0],
                "Mão do oponente",
                set(),
                self.deslocamento_titulo_mao_oponente,
            )
        if self.ui_visivel:
            self.componente_recursos.desenhar_baralho(tela, self.baralho_jogador)
            self.componente_maos.desenhar(
                tela,
                self.mao_jogador,
                self.tamanho_tela[0],
                "Sua mão",
                set(self.mao_jogador.cartas),
                self.deslocamento_titulo_mao_jogador,
            )
            self.componente_recursos.desenhar_fim_turno(
                tela,
                self.fim_turno,
            )
        self.componente_recursos.desenhar_energias(
            tela,
            (
                (self.energia_oponente, "Energia rival"),
                (self.energia_jogador, "Sua energia"),
            ),
            self.tamanho_tela,
        )
        self.componente_recursos.desenhar_turno(
            tela,
            self.turno_atual,
        )
        self.componente_brilho.desenhar(
            tela,
            self.selecao_atual,
            self.tamanho_tela,
        )
        self._desenhar_hud_carta(tela)
        if isinstance(self.estado_atual, EstadoResultadoPartida):
            sobreposicao = pygame.Surface(self.tamanho_tela, pygame.SRCALPHA)
            sobreposicao.fill((12, 14, 20, 190))
            tela.blit(sobreposicao, (0, 0))
            resultado = self.estado_atual.resultado
            largura_texto, altura_texto = self.componente_texto.fonte.size(
                resultado
            )
            self.componente_texto.desenhar(
                tela,
                resultado,
                (self.tamanho_tela[0] - largura_texto) / 2,
                (self.tamanho_tela[1] - altura_texto) / 2,
            )
        elif isinstance(self.estado_atual, EstadoMenuPausa):
            self.componente_menu.desenhar_menu_pausa(
                tela,
                self.estado_atual.opcoes,
            )
        elif (
            isinstance(self.estado_atual, EstadoConfiguracoes)
            and self.estado_atual.modal
        ):
            self.componente_menu.desenhar_configuracoes(
                tela,
                self.estado_atual.opcoes,
                self.nivel_volume,
                modal=True,
            )
