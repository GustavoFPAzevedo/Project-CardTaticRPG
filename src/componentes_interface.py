from __future__ import annotations

from collections.abc import Set
from typing import TYPE_CHECKING, Literal

import pygame

from src.compGrafica import compGrafica
from src.elementos_interface import opcao_menu
from src.entidades import entidades
from src.observador_audio import NIVEIS_VOLUME
from src.invocação import invocação
from src.observador_visual import DestaqueCombate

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
        alinhamento: Literal["esquerda", "centro", "direita"] = "esquerda",
    ) -> None:
        fonte = self.fonte_pequena if pequeno else self.fonte
        superficie_texto = fonte.render(texto, True, (235, 237, 242))
        posicao_x = x
        if alinhamento == "centro":
            posicao_x -= superficie_texto.get_width() / 2
        elif alinhamento == "direita":
            posicao_x -= superficie_texto.get_width()
        tela.blit(superficie_texto, (round(posicao_x), round(y)))


class ComponenteMenu:
    niveis_volume = NIVEIS_VOLUME
    cor_fundo = (24, 27, 35)
    cor_painel = (38, 44, 58)
    cor_texto = (235, 237, 242)
    cor_selecao = (255, 255, 0)

    def __init__(self) -> None:
        self.fonte_titulo = pygame.font.Font(None, 72)
        self.fonte_opcao = pygame.font.Font(None, 32)
        self.fonte_pequena = pygame.font.Font(None, 18)

    def atualizar_escala(self, largura: int, altura: int) -> None:
        escala = min(largura / 1366, altura / 768)
        self.fonte_opcao = pygame.font.Font(None, max(18, round(32 * escala)))
        self.fonte_pequena = pygame.font.Font(None, max(12, round(18 * escala)))

    def geometria_menu_inicial(
        self,
        tamanho_tela: tuple[int, int],
        quantidade_opcoes: int,
    ) -> list[pygame.Rect]:
        largura, altura = tamanho_tela
        largura_opcao = round(largura * 0.22)
        altura_opcao = max(40, round(altura * 0.085))
        y = round(altura * 0.68)
        return [
            pygame.Rect(
                round(largura * (indice + 1) / (quantidade_opcoes + 1))
                - largura_opcao // 2,
                y,
                largura_opcao,
                altura_opcao,
            )
            for indice in range(quantidade_opcoes)
        ]

    def geometrias_configuracoes(
        self,
        tamanho_tela: tuple[int, int],
    ) -> tuple[pygame.Rect, pygame.Rect]:
        largura, altura = tamanho_tela
        painel = pygame.Rect(
            round(largura * 0.15),
            round(altura * 0.22),
            round(largura * 0.70),
            round(altura * 0.56),
        )
        volume = pygame.Rect(
            painel.x + round(painel.width * 0.10),
            painel.y + round(painel.height * 0.39),
            round(painel.width * 0.80),
            max(44, round(painel.height * 0.18)),
        )
        voltar = pygame.Rect(
            painel.centerx - round(painel.width * 0.16),
            painel.y + round(painel.height * 0.72),
            round(painel.width * 0.32),
            max(40, round(painel.height * 0.15)),
        )
        return volume, voltar

    def geometrias_menu_pausa(
        self,
        tamanho_tela: tuple[int, int],
        quantidade_opcoes: int,
    ) -> list[pygame.Rect]:
        largura, altura = tamanho_tela
        painel = pygame.Rect(
            round(largura * 0.25),
            round(altura * 0.24),
            round(largura * 0.50),
            round(altura * 0.52),
        )
        largura_opcao = round(painel.width * 0.68)
        altura_opcao = max(40, round(painel.height * 0.13))
        espacamento = painel.height * 0.16
        y_inicial = painel.y + round(painel.height * 0.48)
        return [
            pygame.Rect(
                painel.centerx - largura_opcao // 2,
                round(y_inicial + indice * espacamento),
                largura_opcao,
                altura_opcao,
            )
            for indice in range(quantidade_opcoes)
        ]

    def desenhar_menu_inicial(
        self,
        tela: pygame.Surface,
        opcoes: list[opcao_menu],
    ) -> None:
        tela.fill(self.cor_fundo)
        largura, altura = tela.get_size()
        self._desenhar_titulo(
            tela,
            "Ars Tactica",
            (largura // 2, round(altura * 0.55)),
        )
        for opcao in opcoes:
            self._desenhar_opcao(tela, opcao)

    def desenhar_configuracoes(
        self,
        tela: pygame.Surface,
        opcoes: list[opcao_menu],
        volume_percentual: int,
        modal: bool = False,
    ) -> None:
        largura, altura = tela.get_size()
        if modal:
            sobreposicao = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
            sobreposicao.fill((12, 14, 20, 190))
            tela.blit(sobreposicao, (0, 0))
        else:
            tela.fill(self.cor_fundo)

        painel = pygame.Rect(
            round(largura * 0.15),
            round(altura * 0.22),
            round(largura * 0.70),
            round(altura * 0.56),
        )
        pygame.draw.rect(tela, self.cor_painel, painel, border_radius=14)
        self._desenhar_titulo(
            tela,
            "Configurações",
            (painel.centerx, painel.y + round(painel.height * 0.19)),
        )
        opcao_volume, opcao_voltar = opcoes
        retangulo_volume = pygame.Rect(
            opcao_volume.x,
            opcao_volume.y,
            *opcao_volume.tamanho,
        )
        self._desenhar_foco(tela, opcao_volume)
        self._desenhar_foco(tela, opcao_voltar)
        self._desenhar_texto(
            tela,
            opcao_volume.texto,
            (retangulo_volume.x + 12, retangulo_volume.centery),
            "midleft",
        )

        x_inicio = retangulo_volume.x + round(retangulo_volume.width * 0.38)
        x_fim = retangulo_volume.right - round(retangulo_volume.width * 0.10)
        y_trilha = retangulo_volume.y + round(retangulo_volume.height * 0.42)
        pygame.draw.line(tela, (125, 143, 170), (x_inicio, y_trilha), (x_fim, y_trilha), 4)
        indice_selecionado = self.niveis_volume.index(volume_percentual)
        for indice, nivel in enumerate(self.niveis_volume):
            x = round(x_inicio + (x_fim - x_inicio) * indice / 4)
            cor = self.cor_selecao if indice == indice_selecionado else (190, 199, 215)
            pygame.draw.circle(tela, cor, (x, y_trilha), 9 if indice == indice_selecionado else 6)
            superficie_nivel = self.fonte_pequena.render(
                f"{nivel}%",
                True,
                self.cor_texto,
            )
            tela.blit(
                superficie_nivel,
                superficie_nivel.get_rect(center=(x, y_trilha + 24)),
            )

        self._desenhar_opcao(tela, opcao_voltar)

    def desenhar_menu_pausa(
        self,
        tela: pygame.Surface,
        opcoes: list[opcao_menu],
    ) -> None:
        largura, altura = tela.get_size()
        sobreposicao = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
        sobreposicao.fill((12, 14, 20, 190))
        tela.blit(sobreposicao, (0, 0))
        painel = pygame.Rect(
            round(largura * 0.25),
            round(altura * 0.24),
            round(largura * 0.50),
            round(altura * 0.52),
        )
        pygame.draw.rect(tela, self.cor_painel, painel, border_radius=14)
        self._desenhar_titulo(
            tela,
            "Menu",
            (painel.centerx, painel.y + round(painel.height * 0.25)),
        )
        for opcao in opcoes:
            self._desenhar_opcao(tela, opcao)

    def _desenhar_titulo(
        self,
        tela: pygame.Surface,
        texto: str,
        centro: tuple[int, int],
    ) -> None:
        superficie = self.fonte_titulo.render(texto, True, self.cor_texto)
        tela.blit(superficie, superficie.get_rect(center=centro))

    def _desenhar_opcao(
        self,
        tela: pygame.Surface,
        opcao: opcao_menu,
    ) -> None:
        retangulo = pygame.Rect(opcao.x, opcao.y, *opcao.tamanho)
        if opcao.selecionado:
            pygame.draw.rect(
                tela,
                (57, 70, 91),
                retangulo,
                border_radius=8,
            )
        self._desenhar_foco(tela, opcao)
        self._desenhar_texto(tela, opcao.texto, retangulo.center)

    def _desenhar_foco(
        self,
        tela: pygame.Surface,
        opcao: opcao_menu,
    ) -> None:
        if opcao.selecionado:
            pygame.draw.rect(
                tela,
                self.cor_selecao,
                pygame.Rect(opcao.x, opcao.y, *opcao.tamanho),
                width=2,
                border_radius=8,
            )

    def _desenhar_texto(
        self,
        tela: pygame.Surface,
        texto: str,
        posicao: tuple[int, int],
        ancora: str = "center",
    ) -> None:
        superficie = self.fonte_opcao.render(texto, True, self.cor_texto)
        tela.blit(superficie, superficie.get_rect(**{ancora: posicao}))


class ComponenteMaos:
    def __init__(self, texto: ComponenteTexto) -> None:
        self.texto = texto

    def desenhar(
        self,
        tela: pygame.Surface,
        mao: mao,
        largura_tela: int,
        titulo: str,
        cartas_viradas_para_cima: Set[entidades],
        deslocamento_titulo: tuple[float, float],
    ) -> None:
        mao.componente_grafico.desenhar_entidade(tela, mao)
        self.texto.desenhar(
            tela,
            titulo,
            mao.x + mao.tamanho[0] * deslocamento_titulo[0],
            mao.y + mao.tamanho[1] * deslocamento_titulo[1],
        )

        borda = max(1, round(largura_tela * 0.0015))
        for indice, carta in enumerate(mao.cartas):
            retangulo = pygame.Rect(carta.x, carta.y, *carta.tamanho)
            carta_virada_para_cima = carta in cartas_viradas_para_cima
            raio = max(
                1,
                round(largura_tela * (0.004 if carta_virada_para_cima else 0.003)),
            )
            if carta_virada_para_cima:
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
            if carta.selecionado:
                pygame.draw.rect(
                    tela,
                    (255, 255, 0),
                    retangulo,
                    max(2, round(largura_tela * 0.003)),
                    border_radius=raio,
                )


class ComponenteCartaHUD:
    cores_equipe: dict[Literal["jogador", "oponente"], tuple[int, int, int]] = {
        "jogador": (0, 255, 0),
        "oponente": (255, 0, 0),
    }

    def __init__(self, texto: ComponenteTexto) -> None:
        self.texto = texto

    def desenhar(
        self,
        tela: pygame.Surface,
        carta: invocação,
        retangulo: pygame.Rect,
        equipe: Literal["jogador", "oponente"],
    ) -> None:
        cor_contorno = self.cores_equipe[equipe]
        raio = max(1, round(retangulo.width * 0.025))
        margem = max(4, round(retangulo.width * 0.08))
        espessura = max(2, round(retangulo.width * 0.012))

        pygame.draw.rect(
            tela,
            (80, 91, 121),
            retangulo,
            border_radius=raio,
        )
        pygame.draw.rect(
            tela,
            cor_contorno,
            retangulo,
            espessura,
            border_radius=raio,
        )

        x_esquerda = retangulo.x + margem
        x_direita = retangulo.right - margem
        self.texto.desenhar(
            tela,
            carta.nomeDaCarta,
            retangulo.centerx,
            retangulo.y + retangulo.height * 0.08,
            alinhamento="centro",
        )
        self.texto.desenhar(
            tela,
            f"ATK {carta.ataque}",
            x_esquerda,
            retangulo.y + retangulo.height * 0.35,
        )
        self.texto.desenhar(
            tela,
            f"HP {carta.hp_atual}",
            x_direita,
            retangulo.y + retangulo.height * 0.35,
            alinhamento="direita",
        )
        self.texto.desenhar(
            tela,
            f"MOV {carta.movimento}",
            x_esquerda,
            retangulo.y + retangulo.height * 0.53,
        )
        self.texto.desenhar(
            tela,
            f"DEF {carta.defesa}",
            x_direita,
            retangulo.y + retangulo.height * 0.53,
            alinhamento="direita",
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
                contador.y + round(contador.tamanho[1] * 0.04),
            )
            quantidade_bolas = contador.energia_maxima
            colunas_bolas = 5
            linhas_bolas = max(
                1,
                (quantidade_bolas + colunas_bolas - 1) // colunas_bolas,
            )
            largura_bolas = (
                colunas_bolas * diametro + (colunas_bolas - 1) * espaco
            )
            altura_bolas = (
                linhas_bolas * diametro + (linhas_bolas - 1) * espaco
            )
            inicio_x = round(
                contador.x + (contador.tamanho[0] - largura_bolas) / 2
            )
            margem_inferior = round(contador.tamanho[1] * 0.04)
            inicio_y = (
                contador.y + contador.tamanho[1] - margem_inferior - altura_bolas
            )
            energia_atual = max(0, min(contador.energia_atual, quantidade_bolas))
            for indice in range(quantidade_bolas):
                coluna = indice % colunas_bolas
                linha = indice // colunas_bolas
                retangulo = pygame.Rect(
                    inicio_x + coluna * (diametro + espaco),
                    inicio_y + linha * (diametro + espaco),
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


class ComponenteMarcadorEquipe:
    def __init__(self, grafica: compGrafica) -> None:
        self.grafica = grafica

    def desenhar(
        self,
        tela: pygame.Surface,
        retangulo: pygame.Rect,
        equipe: Literal["jogador", "oponente"],
    ) -> None:
        self.grafica.desenhar_marcador_equipe(tela, retangulo, equipe)


class ComponenteDestaqueCombate:
    def __init__(self, grafica: compGrafica) -> None:
        self.grafica = grafica

    def desenhar(
        self,
        tela: pygame.Surface,
        retangulo: pygame.Rect,
        equipe: Literal["jogador", "oponente"],
    ) -> None:
        self.grafica.desenhar_destaque_combate(tela, retangulo, equipe)


class ComponenteMapa:
    def __init__(
        self,
        texto: ComponenteTexto,
        marcador_equipe: ComponenteMarcadorEquipe | None = None,
        destaque_combate: ComponenteDestaqueCombate | None = None,
    ) -> None:
        self.texto = texto
        self.marcador_equipe = marcador_equipe or ComponenteMarcadorEquipe(
            compGrafica()
        )
        self.destaque_combate = destaque_combate or ComponenteDestaqueCombate(
            self.marcador_equipe.grafica
        )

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
        celulas_validas: set[tuple[int, int]] | None = None,
        invocacoes_jogador: set[invocação] | None = None,
        invocacoes_oponente: set[invocação] | None = None,
        destaque_atual: DestaqueCombate | None = None,
    ) -> None:
        pygame.draw.rect(
            tela,
            (39, 58, 48),
            pygame.Rect(mapa.x, mapa.y, *mapa.tamanho),
        )
        cores_terreno = {
            "campo": (39, 58, 48),
            "terreno_lento": (117, 99, 60),
            "parede": (72, 75, 82),
        }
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
        contorno_celula_vazia = pygame.Surface(
            (tamanho_celula, tamanho_celula),
            pygame.SRCALPHA,
        )
        pygame.draw.rect(
            contorno_celula_vazia,
            (85, 111, 85, 191),
            contorno_celula_vazia.get_rect(),
            borda,
        )

        for linha in range(linha_inicial, linha_final):
            for coluna in range(coluna_inicial, coluna_final):
                x = mapa.x + coluna * tamanho_celula - deslocamento_x
                y = mapa.y + linha * tamanho_celula - deslocamento_y
                retangulo = pygame.Rect(x, y, tamanho_celula, tamanho_celula)
                indice = linha * colunas + coluna
                tipo_terreno = mapa.grid_atributos[indice]
                pygame.draw.rect(
                    tela,
                    cores_terreno.get(tipo_terreno, cores_terreno["campo"]),
                    retangulo,
                )
                if celulas_validas is not None and (linha, coluna) in celulas_validas:
                    pygame.draw.rect(tela, (113, 145, 105), retangulo)
                carta = mapa.grid_cartas[indice]
                if carta:
                    pygame.draw.rect(tela, (85, 111, 85), retangulo, borda)
                else:
                    tela.blit(contorno_celula_vazia, retangulo.topleft)
                if isinstance(carta, invocação):
                    self.texto.desenhar(
                        tela,
                        carta.nomeDaCarta,
                        x + tamanho_celula / 2,
                        y + margem,
                        True,
                        alinhamento="centro",
                    )
                    y_atributos = y + tamanho_celula * 0.55
                    self.texto.desenhar(
                        tela,
                        f"ATK {carta.ataque}",
                        x + margem,
                        y_atributos,
                        True,
                    )
                    self.texto.desenhar(
                        tela,
                        f"HP {carta.hp_atual}",
                        x + tamanho_celula - margem,
                        y_atributos,
                        True,
                        alinhamento="direita",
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
                if isinstance(carta, invocação):
                    if invocacoes_jogador is not None and carta in invocacoes_jogador:
                        equipe: Literal["jogador", "oponente"] | None = "jogador"
                    elif (
                        invocacoes_oponente is not None
                        and carta in invocacoes_oponente
                    ):
                        equipe = "oponente"
                    else:
                        equipe = None
                    if equipe is not None:
                        self.marcador_equipe.desenhar(tela, retangulo, equipe)
                if (
                    destaque_atual is not None
                    and destaque_atual.linha == linha
                    and destaque_atual.coluna == coluna
                ):
                    self.destaque_combate.desenhar(
                        tela,
                        retangulo,
                        destaque_atual.equipe,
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
