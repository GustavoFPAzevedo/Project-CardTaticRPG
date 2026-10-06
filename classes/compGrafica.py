import pygame

from classes.entidades import entidades


class compGrafica:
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