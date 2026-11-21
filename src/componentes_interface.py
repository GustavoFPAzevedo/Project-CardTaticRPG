from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from src.entidades import entidades
from src.invocação import invocação

if TYPE_CHECKING:
    from src.elementos_interface import (
        baralho,
        celula_mapa,
        contador_energias,
        mao,
        mapa,
    )


class ComponenteTexto:
    def __init__(self) -> None:
        self.fonte = pygame.font.Font(None, 24)
        self.fonte_pequena = pygame.font.Font(None, 18)

    def atualizar_escala(self, largura: int, altura: int) -> None:
        escala = min(largura / 1366, altura / 768)
        self.fonte = pygame.font.Font(None, max(12, round(24 * escala)))
        self.fonte_pequena = pygame.font.Font(None, max(10, round(18 * escala)))

    def desenhar(
        self,
        tela: pygame.Surface,
        texto: str,
        x: float,
        y: float,
        pequeno: bool = False,
    ) -> None:
        fonte = self.fonte_pequena if pequeno else self.fonte
        superficie_texto = fonte.render(texto, True, (235, 237, 242))
        tela.blit(superficie_texto, (round(x), round(y)))


class ComponenteMaos:
    def __init__(self, texto: ComponenteTexto) -> None:
        self.texto = texto

    def desenhar(
        self,
        tela: pygame.Surface,
        mao: mao,
        largura_tela: int,
        titulo: str,
        cartas_reveladas: bool,
        deslocamento_titulo: tuple[float, float],
    ) -> None:
        if not cartas_reveladas:
            mao.selecionado = False

        mao.componente_grafico.desenhar_entidade(tela, mao)
        self.texto.desenhar(
            tela,
            titulo,
            mao.x + mao.tamanho[0] * deslocamento_titulo[0],
            mao.y + mao.tamanho[1] * deslocamento_titulo[1],
        )

        raio = max(1, round(largura_tela * (0.004 if cartas_reveladas else 0.003)))
        borda = max(1, round(largura_tela * 0.0015))
        for indice, carta in enumerate(mao.cartas):
            retangulo = pygame.Rect(carta.x, carta.y, *carta.tamanho)
            if cartas_reveladas:
                pygame.draw.rect(
                    tela,
                    (80, 91, 121),
                    retangulo,
                    border_radius=raio,
                )
                pygame.draw.rect(
                    tela,
                    (170, 181, 207),
                    retangulo,
                    borda,
                    border_radius=raio,
                )
                if isinstance(carta, invocação):
                    dados_carta = (
                        carta.nomeDaCarta,
                        f"HP {carta.hp_atual}",
                        f"Ataque {carta.ataque}",
                        f"Defesa {carta.defesa}",
                        f"Movimento {carta.movimento}",
                    )
                else:
                    dados_carta = (f"Carta {indice + 1}",)

                for linha, texto_carta in enumerate(dados_carta):
                    self.texto.desenhar(
                        tela,
                        texto_carta,
                        carta.x + carta.tamanho[0] * 0.08,
                        carta.y + carta.tamanho[1] * (0.08 + linha * 0.18),
                        True,
                    )
                if carta.selecionado:
                    pygame.draw.rect(
                        tela,
                        (255, 255, 0),
                        retangulo,
                        max(2, round(largura_tela * 0.003)),
                        border_radius=raio,
                    )
            else:
                pygame.draw.rect(
                    tela,
                    (110, 68, 76),
                    retangulo,
                    border_radius=raio,
                )
                pygame.draw.rect(
                    tela,
                    (185, 137, 137),
                    retangulo,
                    borda,
                    border_radius=raio,
                )


class ComponenteRecursos:
    def __init__(self, texto: ComponenteTexto) -> None:
        self.texto = texto

    def desenhar_energias(
        self,
        tela: pygame.Surface,
        contadores: tuple[tuple[contador_energias, str], ...],
        tamanho_tela: tuple[int, int],
    ) -> None:
        largura_tela, altura_tela = tamanho_tela
        margem = round(largura_tela * 0.008)
        escala = min(largura_tela / 1366, altura_tela / 768)
        diametro = max(1, round(20 * escala))
        espaco = max(1, round(6 * escala))
        for contador, titulo in contadores:
            contador.selecionado = False
            contador.componente_grafico.desenhar_entidade(tela, contador)
            self.texto.desenhar(
                tela,
                titulo,
                contador.x + margem,
                contador.y + margem,
            )
            quantidade_bolas = contador.energia_maxima
            largura_bolas = quantidade_bolas * diametro + (quantidade_bolas - 1) * espaco
            inicio_x = round(
                contador.x + (contador.tamanho[0] - largura_bolas) / 2
            )
            y = round(contador.y + contador.tamanho[1] * 0.58 - diametro / 2)
            energia_atual = max(0, min(contador.energia_atual, quantidade_bolas))
            for indice in range(quantidade_bolas):
                retangulo = pygame.Rect(
                    inicio_x + indice * (diametro + espaco),
                    y,
                    diametro,
                    diametro,
                )
                preenchida = indice < energia_atual
                cor_preenchimento = (235, 210, 115) if preenchida else (35, 39, 47)
                pygame.draw.ellipse(
                    tela,
                    cor_preenchimento,
                    retangulo,
                )
                pygame.draw.ellipse(
                    tela,
                    (145, 153, 165),
                    retangulo,
                    max(1, round(2 * escala)),
                )

    def desenhar_baralho(
        self,
        tela: pygame.Surface,
        baralho: baralho,
    ) -> None:
        baralho.componente_grafico.desenhar_entidade(tela, baralho)
        self.texto.desenhar(
            tela,
            "Deck",
            baralho.x + baralho.tamanho[0] * 0.18,
            baralho.y + baralho.tamanho[1] * 0.12,
        )
        self.texto.desenhar(
            tela,
            str(baralho.quantidade_cartas),
            baralho.x + baralho.tamanho[0] * 0.42,
            baralho.y + baralho.tamanho[1] * 0.57,
        )

    def desenhar_fim_turno(
        self,
        tela: pygame.Surface,
        fim_turno: entidades,
    ) -> None:
        pygame.draw.rect(
            tela,
            (78, 94, 74),
            pygame.Rect(fim_turno.x, fim_turno.y, *fim_turno.tamanho),
            border_radius=max(1, round(fim_turno.tamanho[0] * 0.08)),
        )
        if fim_turno.selecionado:
            pygame.draw.rect(
                tela,
                (255, 255, 0),
                pygame.Rect(
                    fim_turno.x,
                    fim_turno.y,
                    *fim_turno.tamanho,
                ),
                max(2, round(tela.get_width() * 0.003)),
            )
        self.texto.desenhar(
            tela,
            "Batalhar",
            fim_turno.x + fim_turno.tamanho[0] * 0.22,
            fim_turno.y + fim_turno.tamanho[1] * 0.32,
        )
        self.texto.desenhar(
            tela,
            "Turno",
            fim_turno.x + fim_turno.tamanho[0] * 0.12,
            fim_turno.y + fim_turno.tamanho[1] * 0.52,
            True,
        )

    def desenhar_turno(
        self,
        tela: pygame.Surface,
        turno: int,
    ) -> None:
        texto = f"Turno {turno}"
        superficie = self.texto.fonte.render(
            texto,
            True,
            (235, 237, 242),
        )
        x = (tela.get_width() - superficie.get_width()) // 2
        tela.blit(superficie, (x, round(tela.get_height() * 0.025)))


class ComponenteMapa:
    def __init__(self, texto: ComponenteTexto) -> None:
        self.texto = texto

    def desenhar(
        self,
        tela: pygame.Surface,
        mapa: mapa,
        colunas: int,
        linhas: int,
        tamanho_tela: tuple[int, int],
        tamanho_celula: int,
        deslocamento_camera: tuple[int, int],
        celula_selecionada: celula_mapa | None = None,
        celula_feiticeira: celula_mapa | None = None,
        celulas_validas: set[tuple[int, int]] | None = None,
        celula_feiticeira_oponente: celula_mapa | None = None,
    ) -> None:
        pygame.draw.rect(
            tela,
            (39, 58, 48),
            pygame.Rect(mapa.x, mapa.y, *mapa.tamanho),
        )
        deslocamento_x, deslocamento_y = deslocamento_camera
        largura_viewport, altura_viewport = mapa.tamanho
        coluna_inicial = max(0, deslocamento_x // tamanho_celula)
        coluna_final = min(
            colunas,
            (deslocamento_x + largura_viewport + tamanho_celula - 1)
            // tamanho_celula,
        )
        linha_inicial = max(0, deslocamento_y // tamanho_celula)
        linha_final = min(
            linhas,
            (deslocamento_y + altura_viewport + tamanho_celula - 1)
            // tamanho_celula,
        )
        borda = max(1, round(tamanho_tela[0] * 0.001))
        margem = round(tamanho_tela[0] * 0.004)

        for linha in range(linha_inicial, linha_final):
            for coluna in range(coluna_inicial, coluna_final):
                x = mapa.x + coluna * tamanho_celula - deslocamento_x
                y = mapa.y + linha * tamanho_celula - deslocamento_y
                retangulo = pygame.Rect(x, y, tamanho_celula, tamanho_celula)
                if celulas_validas is not None and (linha, coluna) in celulas_validas:
                    pygame.draw.rect(tela, (113, 145, 105), retangulo)
                pygame.draw.rect(tela, (85, 111, 85), retangulo, borda)
                self.texto.desenhar(
                    tela,
                    f"{coluna + 1},{linha + 1}",
                    x + margem,
                    y + margem,
                    True,
                )
                carta = mapa.grid_cartas[linha * colunas + coluna]
                if isinstance(carta, invocação):
                    dados_carta = (
                        carta.nomeDaCarta,
                        f"HP {carta.hp_atual}",
                        f"Ataque {carta.ataque}",
                        f"Defesa {carta.defesa}",
                        f"Movimento {carta.movimento}",
                    )
                    for indice, dado in enumerate(dados_carta):
                        self.texto.desenhar(
                            tela,
                            dado,
                            x + margem,
                            y + tamanho_celula * (0.2 + indice * 0.14),
                            True,
                        )
                if (
                    celula_selecionada is not None
                    and celula_selecionada.linha == linha
                    and celula_selecionada.coluna == coluna
                ):
                    pygame.draw.rect(
                        tela,
                        (255, 255, 0),
                        retangulo,
                        max(2, round(tamanho_tela[0] * 0.003)),
                    )

        if celula_feiticeira is not None:
            centro_x = celula_feiticeira.x + celula_feiticeira.tamanho[0] // 2
            centro_y = celula_feiticeira.y + celula_feiticeira.tamanho[1] // 2
            raio = max(4, min(celula_feiticeira.tamanho) // 8)
            pygame.draw.polygon(
                tela,
                (126, 73, 170),
                (
                    (centro_x, centro_y - 2 * raio),
                    (centro_x - 2 * raio, centro_y - raio // 2),
                    (centro_x + 2 * raio, centro_y - raio // 2),
                ),
            )
            pygame.draw.line(
                tela,
                (126, 73, 170),
                (centro_x - 2 * raio, centro_y - raio // 2),
                (centro_x + 2 * raio, centro_y - raio // 2),
                max(2, raio // 2),
            )
            pygame.draw.circle(
                tela,
                (243, 207, 166),
                (centro_x, centro_y + raio // 2),
                raio,
            )
        if celula_feiticeira_oponente is not None:
            centro_x = (
                celula_feiticeira_oponente.x
                + celula_feiticeira_oponente.tamanho[0] // 2
            )
            centro_y = (
                celula_feiticeira_oponente.y
                + celula_feiticeira_oponente.tamanho[1] // 2
            )
            raio = max(4, min(celula_feiticeira_oponente.tamanho) // 8)
            pygame.draw.circle(
                tela,
                (170, 76, 76),
                (centro_x, centro_y),
                raio,
            )
        self.texto.desenhar(
            tela,
            "Mapa",
            mapa.x + mapa.tamanho[0] * 0.47,
            mapa.y + tamanho_tela[1] * 0.01,
        )


class ComponenteBrilho:
    def __init__(self, duracao_ms: int = 450) -> None:
        self.duracao_ms = duracao_ms
        self.inicio_ms: int | None = None

    def ativar(self) -> None:
        self.inicio_ms = pygame.time.get_ticks()

    def desenhar(
        self,
        tela: pygame.Surface,
        item: entidades,
        tamanho_tela: tuple[int, int],
    ) -> None:
        if self.inicio_ms is None:
            return

        decorrido = pygame.time.get_ticks() - self.inicio_ms
        restante = 1 - decorrido / self.duracao_ms
        if restante <= 0:
            self.inicio_ms = None
            return

        intensidade = round(255 * restante)
        largura_borda = max(2, round(min(tamanho_tela) * 0.006))
        expansao = largura_borda * 2
        brilho = pygame.Surface(
            (item.tamanho[0] + expansao * 2, item.tamanho[1] + expansao * 2),
            pygame.SRCALPHA,
        )

        for camada in range(3, 0, -1):
            margem = expansao - camada * largura_borda // 2
            retangulo = pygame.Rect(
                margem,
                margem,
                item.tamanho[0] + (expansao - margem) * 2,
                item.tamanho[1] + (expansao - margem) * 2,
            )
            alpha = max(1, round(intensidade / (camada + 1)))
            pygame.draw.rect(
                brilho,
                (255, 20, 20, alpha),
                retangulo,
                width=largura_borda,
                border_radius=max(1, largura_borda),
            )

        tela.blit(brilho, (item.x - expansao, item.y - expansao))
