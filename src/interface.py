from __future__ import annotations

import heapq
import math

import pygame

from src.componentes_interface import (
    ComponenteBrilho,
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
    mao,
    mapa,
)
from src.estados_interface import (
    EstadoInterface,
    EstadoPartida,
    EstadoPosicionamento,
    EstadoPosicionamentoInvocacao,
)
from src.entidades import entidades
from src.invocação import invocação


class interface:
    colunas_mapa = 30
    linhas_mapa = 30
    linhas_zona_posicionamento_inicial = 4
    colunas_zona_posicionamento_inicial = 10
    posicao_proporcional_mao_oponente = (0.25, 0.02)
    tamanho_proporcional_mao_oponente = (0.50, 0.12)
    posicao_proporcional_mao_jogador = (0.16, 0.77)
    tamanho_proporcional_mao_jogador = (0.815, 0.20)
    cartas_mao_oponente_reveladas = False
    cartas_mao_jogador_reveladas = True
    deslocamento_titulo_mao_oponente = (0.36, 0.08)
    deslocamento_titulo_mao_jogador = (0.015, 0.04)
    limite_cartas_mao = 7
    largura_tela_referencia = 1366
    altura_tela_referencia = 768
    proporcao_largura_carta = 0.42
    proporcao_altura_carta = 0.55
    fator_aumento_carta = 1.3

    def __init__(self) -> None:
        pygame.font.init()
        self.componente_texto = ComponenteTexto()
        self.componente_maos = ComponenteMaos(self.componente_texto)
        self.componente_recursos = ComponenteRecursos(self.componente_texto)
        self.componente_mapa = ComponenteMapa(self.componente_texto)
        self.componente_brilho = ComponenteBrilho()
        self.tamanho_tela = (0, 0)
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
        self.energia_jogador.energia_atual = 2
        quantidade_celulas = self.colunas_mapa * self.linhas_mapa
        self.mapa_jogo = mapa(
            0,
            0,
            (0, 0),
            ["campo"] * quantidade_celulas,
            [""] * quantidade_celulas,
        )
        self.celulas_mapa = [
            celula_mapa(linha, coluna)
            for linha in range(self.linhas_mapa)
            for coluna in range(self.colunas_mapa)
        ]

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
        self.estado_posicionamento = EstadoPosicionamento()
        self.estado_partida = EstadoPartida()
        self.estado_atual: EstadoInterface = self.estado_posicionamento
        self.posicao_feiticeira: celula_mapa | None = None
        self.atualizar_tamanho((1366, 768))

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
        self.tamanho_celula_mapa = max(
            1,
            math.ceil(menor_celula_referencia * 1.1 * escala),
        )
        self.mapa_jogo.x = 0
        self.mapa_jogo.y = 0
        self.mapa_jogo.tamanho = (largura, altura)
        self._ajustar_camera_para_celula(self.selecao_mapa)
        self._posicionar_celulas_mapa()
        self._posicionar_cartas(self.mao_oponente, 0.42, 0.52)
        self._posicionar_cartas_jogador()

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

        largura_carta = round(
            self.largura_tela_referencia
            * 0.815
            * self.proporcao_largura_carta
            / 8
            * self.fator_aumento_carta
        )
        altura_carta = round(
            self.altura_tela_referencia
            * 0.20
            * self.proporcao_altura_carta
            * self.fator_aumento_carta
        )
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
        self.estado_atual.processar_tecla(self, tecla)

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
            self.mapa_jogo.grid_atributos[indice] == "campo"
            and not self.mapa_jogo.grid_cartas[indice]
        )

    def _celula_valida_invocacao(self, linha: int, coluna: int) -> bool:
        feiticeira = self.posicao_feiticeira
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
            self.mapa_jogo.grid_atributos[indice] == "campo"
            and not self.mapa_jogo.grid_cartas[indice]
        )

    def _celulas_alcancaveis_movimento(
        self,
        origem: celula_mapa,
        movimento: int,
    ) -> set[tuple[int, int]]:
        origem_coordenadas = (origem.linha, origem.coluna)
        if movimento <= 0 or not self._coordenadas_no_mapa(*origem_coordenadas):
            return set()

        def celula_transitavel(linha: int, coluna: int) -> bool:
            if not self._coordenadas_no_mapa(linha, coluna):
                return False
            feiticeira = self.posicao_feiticeira
            if feiticeira is not None and (linha, coluna) == (
                feiticeira.linha,
                feiticeira.coluna,
            ):
                return False

            indice = linha * self.colunas_mapa + coluna
            return (
                self.mapa_jogo.grid_atributos[indice] == "campo"
                and (
                    (linha, coluna) == origem_coordenadas
                    or not self.mapa_jogo.grid_cartas[indice]
                )
            )

        distancias = {origem_coordenadas: 0}
        fila_prioridade = [(0, origem.linha, origem.coluna)]
        while fila_prioridade:
            custo_atual, linha_atual, coluna_atual = heapq.heappop(fila_prioridade)
            coordenadas_atuais = (linha_atual, coluna_atual)
            if custo_atual != distancias[coordenadas_atuais]:
                continue

            for deslocamento_linha in (-1, 0, 1):
                for deslocamento_coluna in (-1, 0, 1):
                    if deslocamento_linha == deslocamento_coluna == 0:
                        continue

                    linha_destino = linha_atual + deslocamento_linha
                    coluna_destino = coluna_atual + deslocamento_coluna
                    if not celula_transitavel(linha_destino, coluna_destino):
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

                    novo_custo = custo_atual + (2 if diagonal else 1)
                    destino = (linha_destino, coluna_destino)
                    if novo_custo > movimento or novo_custo >= distancias.get(
                        destino,
                        movimento + 1,
                    ):
                        continue

                    distancias[destino] = novo_custo
                    heapq.heappush(
                        fila_prioridade,
                        (novo_custo, linha_destino, coluna_destino),
                    )

        distancias.pop(origem_coordenadas)
        return set(distancias)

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
            self.energia_jogador.energia_atual <= 0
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
            self.energia_jogador.energia_atual <= 0
            or movimento <= 0
            or self.mapa_jogo.grid_cartas[indice_origem] is not carta
            or (destino.linha, destino.coluna)
            not in self._celulas_alcancaveis_movimento(origem, movimento)
        ):
            return False

        self.mapa_jogo.grid_cartas[indice_origem] = ""
        self.mapa_jogo.grid_cartas[indice_destino] = carta
        self.energia_jogador.energia_atual -= 1
        self.estado_atual = self.estado_partida
        self._selecionar(destino)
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
        self.mapa_jogo.grid_cartas[indice] = carta
        self._remover_carta_da_mao(carta, self.mao_jogador)
        self.estado_atual = self.estado_partida
        self._selecionar(celula)
        self._restaurar_foco_apos_posicionamento()

    def _processar_tecla_partida(self, tecla: int) -> None:
        if tecla == pygame.K_TAB:
            self._alternar_ui()
            return

        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self.componente_brilho.ativar()
            if (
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

        itens_ui = [self.baralho_jogador, *self.mao_jogador.cartas]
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

    def _restaurar_foco_apos_posicionamento(self) -> None:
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
            deslocamento_anterior = (
                self.deslocamento_camera_x,
                self.deslocamento_camera_y,
            )
            self._ajustar_camera_para_celula(destino)
            if deslocamento_anterior != (
                self.deslocamento_camera_x,
                self.deslocamento_camera_y,
            ):
                self._posicionar_celulas_mapa()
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

        carta = self.baralho_jogador.comprar_carta(self.mao_jogador)
        if carta is None:
            return

        self.itens_selecionaveis.insert(-1, carta)
        self.energia_jogador.energia_atual -= 1
        self._posicionar_cartas_jogador()

    def desenhar(self, tela: pygame.Surface) -> None:
        self.atualizar_tamanho(tela.get_size())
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
            self.posicao_feiticeira,
            celulas_validas,
        )
        if self.ui_visivel:
            self.componente_maos.desenhar(
                tela,
                self.mao_oponente,
                self.tamanho_tela[0],
                "Mão do oponente",
                self.cartas_mao_oponente_reveladas,
                self.deslocamento_titulo_mao_oponente,
            )
            self.componente_recursos.desenhar_baralho(tela, self.baralho_jogador)
            self.componente_maos.desenhar(
                tela,
                self.mao_jogador,
                self.tamanho_tela[0],
                "Sua mão",
                self.cartas_mao_jogador_reveladas,
                self.deslocamento_titulo_mao_jogador,
            )
        self.componente_recursos.desenhar_energias(
            tela,
            (
                (self.energia_oponente, "Energia rival"),
                (self.energia_jogador, "Sua energia"),
            ),
            self.tamanho_tela,
        )
        self.componente_brilho.desenhar(
            tela,
            self.selecao_atual,
            self.tamanho_tela,
        )
