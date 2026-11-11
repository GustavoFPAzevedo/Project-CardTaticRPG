from __future__ import annotations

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
    colunas_mapa = 8
    linhas_mapa = 5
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
        primeira_linha_valida = self.linhas_mapa - 2
        indice_primeira_celula_valida = primeira_linha_valida * self.colunas_mapa
        self.selecao_atual = self.celulas_mapa[indice_primeira_celula_valida]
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
        self.mapa_jogo.x = round(0.15 * largura)
        self.mapa_jogo.y = round(0.22 * altura)
        self.mapa_jogo.tamanho = (round(0.70 * largura), round(0.50 * altura))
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
        largura_celula = self.mapa_jogo.tamanho[0] // self.colunas_mapa
        altura_celula = self.mapa_jogo.tamanho[1] // self.linhas_mapa
        for celula in self.celulas_mapa:
            celula.x = self.mapa_jogo.x + celula.coluna * largura_celula
            celula.y = self.mapa_jogo.y + celula.linha * altura_celula
            celula.tamanho = (largura_celula, altura_celula)

    def processar_tecla(self, tecla: int) -> None:
        self.estado_atual.processar_tecla(self, tecla)

    def _celula_valida(self, linha: int, coluna: int) -> bool:
        if not (
            self.linhas_mapa - 2 <= linha < self.linhas_mapa
            and 0 <= coluna < self.colunas_mapa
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

    def _iniciar_posicionamento_invocacao(self, carta: invocação) -> None:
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

    def _processar_tecla_partida(self, tecla: int) -> None:
        if tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self.componente_brilho.ativar()
            if (
                isinstance(self.selecao_atual, invocação)
                and self.selecao_atual in self.mao_jogador.cartas
            ):
                self._iniciar_posicionamento_invocacao(self.selecao_atual)
            elif self.selecao_atual is self.baralho_jogador:
                self.sacar_carta()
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
        if isinstance(self.selecao_atual, celula_mapa):
            linha = self.selecao_atual.linha + dy
            coluna = self.selecao_atual.coluna + dx
            if 0 <= linha < self.linhas_mapa and 0 <= coluna < self.colunas_mapa:
                destino = self.celulas_mapa[linha * self.colunas_mapa + coluna]
                self._selecionar(destino)
                return

        origem_x = self.selecao_atual.x + self.selecao_atual.tamanho[0] / 2
        origem_y = self.selecao_atual.y + self.selecao_atual.tamanho[1] / 2
        candidatos: list[tuple[float, entidades]] = []

        for item in self.itens_selecionaveis:
            if item is self.selecao_atual:
                continue
            if isinstance(self.selecao_atual, celula_mapa) and isinstance(
                item,
                celula_mapa,
            ):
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

    def _selecionar(self, destino: entidades) -> None:
        self.selecao_atual.selecionado = False
        self.selecao_atual = destino
        self.selecao_atual.selecionado = True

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
            celulas_validas = {
                (celula.linha, celula.coluna)
                for celula in self.celulas_mapa
                if self._celula_valida_invocacao(celula.linha, celula.coluna)
            }
        self.componente_maos.desenhar(
            tela,
            self.mao_oponente,
            self.tamanho_tela[0],
            "Mão do oponente",
            self.cartas_mao_oponente_reveladas,
            self.deslocamento_titulo_mao_oponente,
        )
        self.componente_recursos.desenhar_energias(
            tela,
            (
                (self.energia_oponente, "Energia rival"),
                (self.energia_jogador, "Sua energia"),
            ),
            self.tamanho_tela,
        )
        self.componente_mapa.desenhar(
            tela,
            self.mapa_jogo,
            self.colunas_mapa,
            self.linhas_mapa,
            self.tamanho_tela,
            self.selecao_atual if isinstance(self.selecao_atual, celula_mapa) else None,
            self.posicao_feiticeira,
            celulas_validas,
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
        self.componente_brilho.desenhar(
            tela,
            self.selecao_atual,
            self.tamanho_tela,
        )
