from typing import Literal

import pygame

from src.entidades import entidades


class compGrafica:
    def desenhar_marcador_equipe(
        self,
        tela: pygame.Surface,
        retangulo: pygame.Rect,
        equipe: Literal["jogador", "oponente"],
    ) -> None:
        cor = (0, 255, 0) if equipe == "jogador" else (255, 0, 0)
        largura = max(2, round(min(retangulo.size) * 0.035))
        pygame.draw.rect(tela, cor, retangulo, width=largura)

    def desenhar_destaque_combate(
        self,
        tela: pygame.Surface,
        retangulo: pygame.Rect,
        equipe: Literal["jogador", "oponente"],
    ) -> None:
        cor = (0, 255, 0) if equipe == "jogador" else (255, 0, 0)
        largura = max(4, round(min(retangulo.size) * 0.08))
        pygame.draw.rect(
            tela,
            cor,
            retangulo.inflate(largura * 2, largura * 2),
            width=largura,
        )

    def desenhar_entidade(
        self,
        tela: pygame.Surface,
        entidade: entidades,
    ) -> None:
        if entidade.sprite is not None:
            tela.blit(entidade.sprite, (entidade.x, entidade.y))

        if entidade.selecionado:
            retangulo = pygame.Rect(entidade.x, entidade.y, *entidade.tamanho)
            pygame.draw.rect(tela, (255, 255, 0), retangulo, width=2)