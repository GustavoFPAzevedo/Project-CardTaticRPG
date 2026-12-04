import pygame

from src.agendador_acoes import AgendadorAcoes
from src.interface import interface


class EntradaTeclado:
    teclas_movimento = frozenset(
        (pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d)
    )
    intervalo_movimento = 12
    intervalo_repeticao = 7
    atraso_repeticao_rapida = 60

    def __init__(
        self,
        interface_jogo: interface,
        agendador: AgendadorAcoes | None = None,
    ) -> None:
        self.interface_jogo = interface_jogo
        if agendador is None:
            agendador = getattr(interface_jogo, "agendador", None)
            if not isinstance(agendador, AgendadorAcoes):
                agendador = AgendadorAcoes()
        self.agendador = agendador
        self.teclas_movimento_pressionadas: dict[int, int | None] = {}
        self._quadro_ultima_entrada = self.agendador.quadro_atual
        self._quadro_ultimo_movimento: int | None = None

    def processar_eventos(self) -> bool:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self._limpar_teclas_movimento()
                return False
            if evento.type == pygame.VIDEORESIZE:
                tamanho = (evento.w, evento.h)
                pygame.display.set_mode(tamanho, pygame.RESIZABLE)
                self.interface_jogo.atualizar_tamanho(tamanho)
            elif evento.type == pygame.KEYDOWN:
                if evento.key in self.teclas_movimento:
                    if evento.key not in self.teclas_movimento_pressionadas:
                        self._reiniciar_contagem_rapida()
                        self.teclas_movimento_pressionadas[evento.key] = None
                        self._processar_movimento(evento.key)
                        self._agendar_repeticao(
                            evento.key,
                            self.intervalo_movimento,
                        )
                else:
                    self._reiniciar_contagem_rapida()
                    self.interface_jogo.processar_tecla(evento.key)
            elif evento.type == pygame.KEYUP:
                self._soltar_tecla_movimento(evento.key)
            elif evento.type == pygame.WINDOWFOCUSLOST:
                self._limpar_teclas_movimento()
                self._quadro_ultima_entrada = self.agendador.quadro_atual
        return True

    def avancar_frame(self) -> None:
        self.agendador.avancar_frame()

    def _reiniciar_contagem_rapida(self) -> None:
        self._quadro_ultima_entrada = self.agendador.quadro_atual
        for tecla in tuple(self.teclas_movimento_pressionadas):
            self._agendar_repeticao(tecla, self.intervalo_movimento)

    def _repeticao_rapida_ativa(self) -> bool:
        return (
            bool(self.teclas_movimento_pressionadas)
            and self.agendador.quadro_atual - self._quadro_ultima_entrada
            >= self.atraso_repeticao_rapida
        )

    def _processar_movimento(self, tecla: int) -> bool:
        if (
            not self._repeticao_rapida_ativa()
            and self._quadro_ultimo_movimento is not None
            and self.agendador.quadro_atual - self._quadro_ultimo_movimento
            < self.intervalo_movimento
        ):
            return False

        selecao_anterior = self.interface_jogo.selecao_atual
        self.interface_jogo.processar_tecla(tecla)
        if self.interface_jogo.selecao_atual is selecao_anterior:
            return False

        self._quadro_ultimo_movimento = self.agendador.quadro_atual
        return True

    def _agendar_repeticao(self, tecla: int, intervalo: int) -> None:
        agendamento_atual = self.teclas_movimento_pressionadas.get(tecla)
        if agendamento_atual is not None:
            self.agendador.cancelar(agendamento_atual)

        if tecla not in self.teclas_movimento_pressionadas:
            return

        self.teclas_movimento_pressionadas[tecla] = self.agendador.agendar(
            intervalo,
            lambda: self._repetir_movimento(tecla),
        )

    def _repetir_movimento(self, tecla: int) -> None:
        if tecla not in self.teclas_movimento_pressionadas:
            return
        self.teclas_movimento_pressionadas[tecla] = None
        self._processar_movimento(tecla)
        intervalo = (
            self.intervalo_repeticao
            if self._repeticao_rapida_ativa()
            else self.intervalo_movimento
        )
        self._agendar_repeticao(tecla, intervalo)

    def _soltar_tecla_movimento(self, tecla: int) -> None:
        agendamento = self.teclas_movimento_pressionadas.pop(tecla, None)
        if agendamento is not None:
            self.agendador.cancelar(agendamento)

    def _limpar_teclas_movimento(self) -> None:
        for tecla in tuple(self.teclas_movimento_pressionadas):
            self._soltar_tecla_movimento(tecla)
