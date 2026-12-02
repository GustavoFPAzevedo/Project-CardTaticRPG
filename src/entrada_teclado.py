import pygame

from src.interface import interface


class EntradaTeclado:
    teclas_movimento = frozenset(
        (pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d)
    )
    intervalo_movimento = 12
    intervalo_repeticao = 7
    atraso_repeticao_rapida = 60

    def __init__(self, interface_jogo: interface) -> None:
        self.interface_jogo = interface_jogo
        self.teclas_movimento_pressionadas: dict[int, int] = {}
        self.quadros_sem_entrada = 0
        self.quadros_desde_ultimo_movimento = self.intervalo_movimento

    def processar_eventos(self) -> bool:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.teclas_movimento_pressionadas.clear()
                return False
            if evento.type == pygame.VIDEORESIZE:
                tamanho = (evento.w, evento.h)
                pygame.display.set_mode(tamanho, pygame.RESIZABLE)
                self.interface_jogo.atualizar_tamanho(tamanho)
            elif evento.type == pygame.KEYDOWN:
                if evento.key in self.teclas_movimento:
                    if evento.key not in self.teclas_movimento_pressionadas:
                        self._reiniciar_contagem_rapida()
                        self.teclas_movimento_pressionadas[evento.key] = 0
                        self._processar_movimento(evento.key)
                else:
                    self._reiniciar_contagem_rapida()
                    self.interface_jogo.processar_tecla(evento.key)
            elif evento.type == pygame.KEYUP:
                self.teclas_movimento_pressionadas.pop(evento.key, None)
            elif evento.type == pygame.WINDOWFOCUSLOST:
                self.teclas_movimento_pressionadas.clear()
                self.quadros_sem_entrada = 0
        return True

    def avancar_frame(self) -> None:
        self.quadros_sem_entrada = min(
            self.quadros_sem_entrada + 1,
            self.atraso_repeticao_rapida,
        )
        self.quadros_desde_ultimo_movimento = min(
            self.quadros_desde_ultimo_movimento + 1,
            self.intervalo_movimento,
        )
        intervalo = (
            self.intervalo_repeticao
            if self._repeticao_rapida_ativa()
            else self.intervalo_movimento
        )
        for tecla, quadros in tuple(self.teclas_movimento_pressionadas.items()):
            quadros += 1
            if quadros >= intervalo:
                self._processar_movimento(tecla)
                quadros = 0
            self.teclas_movimento_pressionadas[tecla] = quadros

    def _reiniciar_contagem_rapida(self) -> None:
        self.quadros_sem_entrada = 0
        for tecla in self.teclas_movimento_pressionadas:
            self.teclas_movimento_pressionadas[tecla] = 0

    def _repeticao_rapida_ativa(self) -> bool:
        return (
            bool(self.teclas_movimento_pressionadas)
            and self.quadros_sem_entrada >= self.atraso_repeticao_rapida
        )

    def _processar_movimento(self, tecla: int) -> bool:
        if (
            not self._repeticao_rapida_ativa()
            and self.quadros_desde_ultimo_movimento < self.intervalo_movimento
        ):
            return False

        selecao_anterior = self.interface_jogo.selecao_atual
        self.interface_jogo.processar_tecla(tecla)
        if self.interface_jogo.selecao_atual is selecao_anterior:
            return False

        self.quadros_desde_ultimo_movimento = 0
        return True
