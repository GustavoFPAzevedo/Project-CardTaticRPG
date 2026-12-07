import math
import unittest
from unittest.mock import Mock, patch

import pygame

from src.elementos_interface import (
    baralho as baralho_modulo,
    celula_mapa as celula_mapa_modulo,
    contador_energias as contador_energias_modulo,
    mao as mao_modulo,
    mapa as mapa_modulo,
)
from src.estados_interface import (
    EstadoEstrategiaDefensiva,
    EstadoEstrategiaNeutra,
    EstadoEstrategiaOponente,
    EstadoEstrategiaOfensiva,
    EstadoMenuInicial as EstadoMenuInicial_modulo,
    EstadoMenuPausa as EstadoMenuPausa_modulo,
    EstadoPartida as EstadoPartida_modulo,
    EstadoPosicionamento as EstadoPosicionamento_modulo,
    EstadoPosicionamentoInvocacao as EstadoPosicionamentoInvocacao_modulo,
    EstadoResultadoPartida as EstadoResultadoPartida_modulo,
    EstadoBatalha as EstadoBatalha_modulo,
    EstadoTurnoOponente as EstadoTurnoOponente_modulo,
)
from src.entrada_teclado import EntradaTeclado
from src.interface import EstadoPartida, EstadoPosicionamento, celula_mapa, interface
from src.invocação import invocação
from src.observador_visual import DestaqueCombate
from src.torre import torre


class PlacementStateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.observador_audio = Mock()
        self.jogo = interface(observador_audio=self.observador_audio)
        self.jogo.processar_tecla(pygame.K_RETURN)

    def contar_invocacoes_de_cartas_em_campo(self) -> int:
        return sum(
            isinstance(carta, invocação) and not isinstance(carta, torre)
            for carta in self.jogo.mapa_jogo.grid_cartas
        )

    def test_interface_support_classes_keep_legacy_exports(self) -> None:
        from src.interface import baralho, contador_energias, mao, mapa

        self.assertIs(mao, mao_modulo)
        self.assertIs(baralho, baralho_modulo)
        self.assertIs(contador_energias, contador_energias_modulo)
        self.assertIs(mapa, mapa_modulo)
        self.assertIs(celula_mapa, celula_mapa_modulo)

        mao_instancia = mao_modulo(0, 0, (10, 10))
        baralho_instancia = baralho_modulo(0, 0, (10, 10))
        contador = contador_energias_modulo(0, 0, (10, 10))
        mapa_instancia = mapa_modulo(0, 0, (10, 10), ["campo"], [""])
        celula = celula_mapa_modulo(3, 2)

        self.assertEqual(len(mao_instancia.cartas), 0)
        self.assertEqual(len(baralho_instancia.cartas), 0)
        self.assertEqual(contador.energia_atual, 0)
        self.assertEqual(mapa_instancia.grid_atributos, ["campo"])
        self.assertEqual((celula.linha, celula.coluna), (3, 2))

    def test_interface_states_keep_legacy_exports(self) -> None:
        self.assertIs(EstadoPartida, EstadoPartida_modulo)
        self.assertIs(EstadoPosicionamento, EstadoPosicionamento_modulo)

    def test_initial_menu_precedes_placement_and_does_not_deal_hands(self) -> None:
        jogo = interface(observador_audio=Mock())

        self.assertIsInstance(jogo.estado_atual, EstadoMenuInicial_modulo)
        self.assertEqual(jogo.mao_jogador.cartas, [])
        self.assertEqual(jogo.mao_oponente.cartas, [])

        jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(jogo.estado_atual, EstadoPosicionamento_modulo)
        self.assertEqual(jogo.mao_jogador.cartas, [])
        self.assertEqual(jogo.mao_oponente.cartas, [])

    def test_initial_menu_draws_centered_title_and_responsive_options(self) -> None:
        jogo = interface(observador_audio=Mock())
        jogo.atualizar_tamanho((800, 600))
        tela = pygame.Surface((800, 600))
        with (
            patch.object(
                jogo.componente_menu,
                "_desenhar_titulo",
                wraps=jogo.componente_menu._desenhar_titulo,
            ) as desenhar_titulo,
            patch.object(
                jogo.componente_menu,
                "_desenhar_texto",
                wraps=jogo.componente_menu._desenhar_texto,
            ) as desenhar_texto,
        ):
            jogo.desenhar(tela)

        desenhar_titulo.assert_called_once_with(
            tela,
            "Ars Tactica",
            (400, 330),
        )
        self.assertEqual(
            [opcao.x + opcao.tamanho[0] // 2 for opcao in jogo.opcoes_menu_inicial],
            [200, 400, 600],
        )
        self.assertEqual(
            [chamada.args[1] for chamada in desenhar_texto.call_args_list],
            ["Iniciar", "Configurações", "Sair"],
        )
        opcao_focada = jogo.opcoes_menu_inicial[0]
        self.assertEqual(
            tela.get_at(
                (
                    opcao_focada.x + opcao_focada.tamanho[0] // 2,
                    opcao_focada.y,
                )
            )[:3],
            jogo.componente_menu.cor_selecao,
        )

        jogo.atualizar_tamanho((1200, 900))
        self.assertEqual(
            [opcao.x + opcao.tamanho[0] // 2 for opcao in jogo.opcoes_menu_inicial],
            [300, 600, 900],
        )

    def test_settings_slider_and_pause_popup_draw_focus_and_volume_level(self) -> None:
        jogo = interface(observador_audio=Mock())
        jogo.atualizar_tamanho((800, 600))
        tela = pygame.Surface((800, 600))
        opcao_volume = jogo.opcoes_configuracoes[0]
        opcao_volume.selecionado = True
        jogo.componente_menu.desenhar_configuracoes(
            tela,
            jogo.opcoes_configuracoes,
            75,
        )

        x_inicio = opcao_volume.x + round(opcao_volume.tamanho[0] * 0.38)
        x_fim = (
            opcao_volume.x
            + opcao_volume.tamanho[0]
            - round(opcao_volume.tamanho[0] * 0.10)
        )
        x_nivel_75 = round(x_inicio + (x_fim - x_inicio) * 0.75)
        y_trilha = opcao_volume.y + round(opcao_volume.tamanho[1] * 0.42)
        self.assertEqual(
            tela.get_at((x_nivel_75, y_trilha))[:3],
            jogo.componente_menu.cor_selecao,
        )

        tela.fill((100, 100, 100))
        jogo.componente_menu.desenhar_configuracoes(
            tela,
            jogo.opcoes_configuracoes,
            75,
            modal=True,
        )
        self.assertNotEqual(tela.get_at((0, 0))[:3], (100, 100, 100))

        opcao_pausa = jogo.opcoes_menu_pausa[0]
        opcao_pausa.selecionado = True
        jogo.componente_menu.desenhar_menu_pausa(tela, jogo.opcoes_menu_pausa)
        self.assertEqual(
            tela.get_at(
                (
                    opcao_pausa.x + opcao_pausa.tamanho[0] // 2,
                    opcao_pausa.y,
                )
            )[:3],
            jogo.componente_menu.cor_selecao,
        )

    def test_menu_navigation_uses_selector_and_repeats_held_keys(self) -> None:
        jogo = interface(observador_audio=Mock())
        entrada = EntradaTeclado(jogo)
        with patch(
            "src.entrada_teclado.pygame.event.get",
            return_value=[pygame.event.Event(pygame.KEYDOWN, key=pygame.K_d)],
        ):
            entrada.processar_eventos()

        self.assertIs(jogo.selecao_atual, jogo.opcoes_menu_inicial[1])
        for _ in range(entrada.intervalo_movimento):
            entrada.avancar_frame()
        self.assertIs(jogo.selecao_atual, jogo.opcoes_menu_inicial[2])

        with patch(
            "src.entrada_teclado.pygame.event.get",
            return_value=[pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN)],
        ):
            entrada.processar_eventos()
        self.assertTrue(jogo.encerrar_solicitado)

    def test_settings_use_keyboard_to_focus_back_and_adjust_volume(self) -> None:
        observador_audio = Mock()
        jogo = interface(observador_audio=observador_audio)
        jogo.processar_tecla(pygame.K_d)
        jogo.processar_tecla(pygame.K_RETURN)
        self.assertIs(jogo.selecao_atual, jogo.opcoes_configuracoes[0])

        jogo.processar_tecla(pygame.K_a)
        self.assertEqual(jogo.nivel_volume, 75)
        observador_audio.definir_volume.assert_called_once_with(75)

        jogo.processar_tecla(pygame.K_s)
        self.assertIs(jogo.selecao_atual, jogo.opcoes_configuracoes[1])
        jogo.processar_tecla(pygame.K_RETURN)
        self.assertIsInstance(jogo.estado_atual, EstadoMenuInicial_modulo)
        self.assertIs(jogo.selecao_atual, jogo.opcoes_menu_inicial[1])

    def test_escape_opens_pause_and_restores_game_selection_and_hud(self) -> None:
        jogo = interface(observador_audio=Mock())
        jogo.processar_tecla(pygame.K_RETURN)
        jogo.processar_tecla(pygame.K_RETURN)
        selecao_anterior = jogo.mao_jogador.cartas[0]
        jogo.ui_visivel = True
        jogo.foco_ui = True
        jogo._selecionar(selecao_anterior)

        jogo.processar_tecla(pygame.K_ESCAPE)
        self.assertIsInstance(jogo.estado_atual, EstadoMenuPausa_modulo)
        self.assertIs(jogo.selecao_atual, jogo.opcoes_menu_pausa[0])

        jogo.processar_tecla(pygame.K_ESCAPE)
        self.assertIs(jogo.estado_atual, jogo.estado_turno_jogador)
        self.assertIs(jogo.selecao_atual, selecao_anterior)
        self.assertTrue(jogo.ui_visivel)
        self.assertTrue(jogo.foco_ui)

    def test_pause_settings_are_modal_and_retain_volume_and_return_context(self) -> None:
        observador_audio = Mock()
        jogo = interface(observador_audio=observador_audio)
        jogo.processar_tecla(pygame.K_RETURN)
        jogo.processar_tecla(pygame.K_RETURN)
        selecao_anterior = jogo.selecao_atual
        ui_visivel_anterior = jogo.ui_visivel
        foco_ui_anterior = jogo.foco_ui

        jogo.processar_tecla(pygame.K_ESCAPE)
        jogo.processar_tecla(pygame.K_RETURN)
        self.assertIs(jogo.estado_atual, jogo.estado_configuracoes_pausa)
        jogo.processar_tecla(pygame.K_a)
        self.assertEqual(jogo.nivel_volume, 75)
        observador_audio.definir_volume.assert_called_once_with(75)

        tela = pygame.Surface((800, 600))
        jogo.desenhar(tela)
        jogo.processar_tecla(pygame.K_s)
        jogo.processar_tecla(pygame.K_RETURN)
        self.assertIs(jogo.estado_atual, jogo.estado_menu_pausa)
        self.assertEqual(jogo.nivel_volume, 75)

        jogo.processar_tecla(pygame.K_RETURN)
        jogo.processar_tecla(pygame.K_ESCAPE)
        self.assertIs(jogo.estado_atual, jogo.estado_menu_pausa)
        jogo.processar_tecla(pygame.K_ESCAPE)
        self.assertIs(jogo.estado_atual, jogo.estado_turno_jogador)
        self.assertIs(jogo.selecao_atual, selecao_anterior)
        self.assertEqual(jogo.ui_visivel, ui_visivel_anterior)
        self.assertEqual(jogo.foco_ui, foco_ui_anterior)

    def test_pause_exit_requests_controlled_shutdown(self) -> None:
        jogo = interface(observador_audio=Mock())
        jogo.processar_tecla(pygame.K_RETURN)
        jogo.processar_tecla(pygame.K_RETURN)
        jogo.processar_tecla(pygame.K_ESCAPE)
        jogo.processar_tecla(pygame.K_s)
        jogo.processar_tecla(pygame.K_RETURN)

        self.assertTrue(jogo.encerrar_solicitado)

    def iniciar_posicionamento_invocacao(self) -> invocação:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta = self.jogo.mao_jogador.cartas[0]
        self.jogo._selecionar(carta)
        self.jogo.processar_tecla(pygame.K_RETURN)
        return carta

    def posicionar_invocacao_no_campo(
        self,
        movimento: int = 3,
        preservar_ui: bool = False,
    ) -> tuple[invocação, celula_mapa]:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta = self.jogo.mao_jogador.cartas[0]
        carta.movimento = movimento
        self.jogo._selecionar(carta)
        self.jogo.processar_tecla(pygame.K_RETURN)
        origem = self.jogo.selecao_atual
        self.assertIsInstance(origem, celula_mapa)
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[
            origem.linha * self.jogo.colunas_mapa + origem.coluna
        ], carta)
        if not preservar_ui:
            self.jogo.processar_tecla(pygame.K_TAB)
        return carta, origem

    def posicao_selecionada(self) -> tuple[int, int]:
        selecao = self.jogo.selecao_atual
        self.assertIsInstance(selecao, celula_mapa)
        return (selecao.linha, selecao.coluna)

    def ocupar_celula(
        self,
        linha: int,
        coluna: int,
        ocupante: str = "ocupada",
    ) -> celula_mapa:
        celula = self.jogo.celulas_mapa[linha * self.jogo.colunas_mapa + coluna]
        self.jogo.mapa_jogo.grid_cartas[
            linha * self.jogo.colunas_mapa + coluna
        ] = ocupante
        return celula

    def usar_terreno_normal_no_teste(self) -> None:
        self.jogo.mapa_jogo.grid_atributos = ["campo"] * (
            self.jogo.colunas_mapa * self.jogo.linhas_mapa
        )

    def adicionar_invocacao(
        self,
        combatente: invocação,
        linha: int,
        coluna: int,
        lado: set[invocação],
    ) -> celula_mapa:
        celula = self.jogo.celulas_mapa[
            linha * self.jogo.colunas_mapa + coluna
        ]
        self.jogo.mapa_jogo.grid_cartas[
            linha * self.jogo.colunas_mapa + coluna
        ] = combatente
        lado.add(combatente)
        return celula

    def test_move_sound_is_emitted_only_when_selector_changes_cell(self) -> None:
        self.jogo.processar_tecla(pygame.K_d)
        self.observador_audio.notificar_movimento.assert_called_once_with()

        self.observador_audio.reset_mock()
        ultima_celula = self.jogo.celulas_mapa[
            self.jogo.colunas_mapa - 1
        ]
        self.jogo._selecionar(ultima_celula)
        self.jogo.processar_tecla(pygame.K_d)

        self.observador_audio.notificar_movimento.assert_not_called()

    def test_move_sound_is_emitted_for_hud_navigation(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.reset_mock()

        self.jogo.processar_tecla(pygame.K_a)

        self.observador_audio.notificar_movimento.assert_called_once_with()
        self.observador_audio.notificar_selecao.assert_not_called()

    def test_select_sound_requires_a_successful_enter_action(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.notificar_selecao.assert_called_once_with()

        self.observador_audio.reset_mock()
        self.jogo._selecionar(self.jogo.mao_jogador.cartas[0])
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.notificar_selecao.assert_not_called()

        self.jogo.estado_atual = EstadoResultadoPartida_modulo("Vitória")
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.notificar_selecao.assert_not_called()

    def test_opponent_invocation_and_player_draw_emit_selection_sound_once(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.reset_mock()
        carta = self.jogo.mao_oponente.cartas[0]
        celula = self.jogo._celulas_invocacao_oponente()[0]

        self.jogo._executar_invocacao_oponente(carta, celula)
        self.observador_audio.notificar_selecao.assert_called_once_with()

        self.observador_audio.reset_mock()
        self.jogo.sacar_carta()
        self.observador_audio.notificar_selecao.assert_called_once_with()

    def test_player_invocation_notifies_when_placement_is_confirmed(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.reset_mock()
        carta = self.jogo.mao_jogador.cartas[0]
        self.jogo._selecionar(carta)

        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.notificar_selecao.assert_not_called()
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.observador_audio.notificar_selecao.assert_called_once_with()

    def test_opponent_purchase_notifies_only_a_valid_action(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.reset_mock()
        self.jogo.energia_oponente.energia_atual = 0
        _, comprar = self.jogo._acao_comprar_carta_oponente()

        comprar()
        self.observador_audio.notificar_selecao.assert_not_called()

        self.jogo.energia_oponente.energia_atual = 1
        _, comprar = self.jogo._acao_comprar_carta_oponente()
        comprar()
        self.observador_audio.notificar_selecao.assert_called_once_with()

    def test_battle_declaration_does_not_emit_selection_sound(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.reset_mock()
        self.jogo._selecionar(self.jogo.fim_turno)

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.observador_audio.notificar_selecao.assert_not_called()
        self.observador_audio.notificar_movimento.assert_not_called()

    def test_player_move_sound_follows_each_cell_in_legal_route(self) -> None:
        combatente = invocação(
            0, 0, (1, 1), hp=8, movimento=4, ataque=1, defesa=0,
            nomeDaCarta="Movimento com rota",
        )
        origem = self.adicionar_invocacao(
            combatente,
            5,
            5,
            self.jogo.invocacoes_jogador,
        )
        destino = self.jogo.celulas_mapa[
            5 * self.jogo.colunas_mapa + 8
        ]

        self.assertTrue(
            self.jogo._confirmar_movimento(combatente, origem, destino)
        )
        self.observador_audio.notificar_selecao.assert_called_once_with()
        self.observador_audio.notificar_movimento.assert_called_once_with(3)

    def test_opponent_advance_sound_follows_each_cell_in_legal_route(self) -> None:
        combatente = invocação(
            0, 0, (1, 1), hp=8, movimento=4, ataque=1, defesa=0,
            nomeDaCarta="Avanço com rota",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        origem = self.adicionar_invocacao(
            combatente,
            5,
            5,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(
            alvo,
            5,
            10,
            self.jogo.invocacoes_jogador,
        )
        destino = self.jogo.celulas_mapa[
            5 * self.jogo.colunas_mapa + 8
        ]
        self.jogo.energia_oponente.energia_atual = 1

        with patch.object(
            self.jogo,
            "_calcular_avanco_oponente",
            return_value=(destino, 2),
        ):
            self.jogo._executar_avanco_oponente(combatente, alvo)

        self.assertIs(
            self.jogo.mapa_jogo.grid_cartas[
                destino.linha * self.jogo.colunas_mapa + destino.coluna
            ],
            combatente,
        )
        self.observador_audio.notificar_selecao.assert_called_once_with()
        self.observador_audio.notificar_movimento.assert_called_once_with(3)
        self.assertIsNotNone(origem)

    def test_attack_and_counterattack_each_emit_one_sound(self) -> None:
        atacante = invocação(
            0, 0, (1, 1), hp=10, movimento=1, ataque=2, defesa=0,
            nomeDaCarta="Atacante",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=10, movimento=1, ataque=2, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(
            atacante,
            4,
            4,
            self.jogo.invocacoes_jogador,
        )
        self.adicionar_invocacao(
            alvo,
            4,
            5,
            self.jogo.invocacoes_oponente,
        )
        self.jogo.batalha_atacante = atacante
        self.jogo.batalha_receptor = alvo

        self.assertTrue(self.jogo._executar_ataque_inicial())
        self.jogo._executar_contra_ataque()

        self.assertEqual(self.observador_audio.notificar_ataque.call_count, 2)
        self.observador_audio.notificar_selecao.assert_not_called()
        self.observador_audio.notificar_movimento.assert_not_called()

    def test_starts_in_placement_on_first_valid_cell(self) -> None:
        self.assertIsInstance(self.jogo.estado_atual, EstadoPosicionamento)
        self.assertIsInstance(self.jogo.selecao_atual, celula_mapa)
        self.assertEqual(
            self.posicao_selecionada(),
            (
                self.jogo.linhas_mapa - self.jogo.linhas_zona_posicionamento_inicial,
                (
                    self.jogo.colunas_mapa
                    - self.jogo.colunas_zona_posicionamento_inicial
                )
                // 2,
            ),
        )

    def test_initial_zone_includes_only_its_four_rows_and_center_columns(self) -> None:
        primeira_linha = (
            self.jogo.linhas_mapa - self.jogo.linhas_zona_posicionamento_inicial
        )
        primeira_coluna = (
            self.jogo.colunas_mapa - self.jogo.colunas_zona_posicionamento_inicial
        ) // 2
        ultima_linha = self.jogo.linhas_mapa - 1
        ultima_coluna = (
            primeira_coluna + self.jogo.colunas_zona_posicionamento_inicial - 1
        )

        self.assertTrue(self.jogo._celula_valida(primeira_linha, primeira_coluna))
        self.assertTrue(self.jogo._celula_valida(ultima_linha, ultima_coluna))
        self.assertFalse(self.jogo._celula_valida(primeira_linha - 1, primeira_coluna))
        self.assertFalse(self.jogo._celula_valida(primeira_linha, primeira_coluna - 1))
        self.assertFalse(self.jogo._celula_valida(ultima_linha + 1, primeira_coluna))
        self.assertFalse(self.jogo._celula_valida(ultima_linha, ultima_coluna + 1))

        indice_agua = primeira_linha * self.jogo.colunas_mapa + primeira_coluna + 1
        indice_ocupada = primeira_linha * self.jogo.colunas_mapa + primeira_coluna + 2
        self.jogo.mapa_jogo.grid_atributos[indice_agua] = "agua"
        self.jogo.mapa_jogo.grid_cartas[indice_ocupada] = "ocupada"
        self.assertFalse(self.jogo._celula_valida(primeira_linha, primeira_coluna + 1))
        self.assertFalse(self.jogo._celula_valida(primeira_linha, primeira_coluna + 2))

    def test_outside_initial_zone_cannot_be_confirmed(self) -> None:
        primeira_coluna = (
            self.jogo.colunas_mapa - self.jogo.colunas_zona_posicionamento_inicial
        ) // 2
        celula_fora = self.jogo.celulas_mapa[
            (self.jogo.linhas_mapa - self.jogo.linhas_zona_posicionamento_inicial - 1)
            * self.jogo.colunas_mapa
            + primeira_coluna
        ]
        self.jogo._selecionar(celula_fora)

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPosicionamento)
        self.assertIsNone(self.jogo.posicao_feiticeira)
        self.assertEqual(self.jogo.mao_jogador.cartas, [])

    def test_map_has_square_cells_and_scales_with_the_window(self) -> None:
        self.assertEqual((self.jogo.colunas_mapa, self.jogo.linhas_mapa), (20, 20))
        self.assertEqual(len(self.jogo.mapa_jogo.grid_atributos), 400)
        self.assertEqual(len(self.jogo.mapa_jogo.grid_cartas), 400)
        self.assertEqual(self.jogo.tamanho_celula_mapa, 85)
        self.assertTrue(
            all(
                celula.tamanho == (85, 85)
                for celula in self.jogo.celulas_mapa
            )
        )

        self.jogo.atualizar_tamanho((683, 384))

        self.assertEqual(self.jogo.tamanho_celula_mapa, 43)
        self.assertTrue(
            all(
                celula.tamanho == (43, 43)
                for celula in self.jogo.celulas_mapa
            )
        )
        self.assertEqual(self.jogo.mapa_jogo.tamanho, (683, 384))

    def test_map_starts_with_exact_terrain_matrix_and_valid_wizard_cells(
        self,
    ) -> None:
        expected = [
            self.jogo.tipos_terreno[value]
            for row in self.jogo.linhas_terreno_inicial
            for value in row
        ]

        self.assertEqual(len(expected), 400)
        self.assertEqual(self.jogo.mapa_jogo.grid_atributos, expected)
        self.assertEqual(expected.count("campo"), 333)
        self.assertEqual(expected.count("parede"), 22)
        self.assertEqual(expected.count("terreno_lento"), 45)

        self.assertTrue(
            self.jogo._celula_valida(
                self.jogo.selecao_atual.linha,
                self.jogo.selecao_atual.coluna,
            )
        )
        self.jogo.processar_tecla(pygame.K_RETURN)
        coordenadas_oponente = self.jogo._coordenadas_da_invocacao(
            self.jogo.torre_oponente,
        )
        self.assertIsNotNone(coordenadas_oponente)
        indice_oponente = (
            coordenadas_oponente[0] * self.jogo.colunas_mapa
            + coordenadas_oponente[1]
        )
        self.assertEqual(
            self.jogo.mapa_jogo.grid_atributos[indice_oponente],
            "campo",
        )

    def test_map_zoom_levels_persist_when_resizing_window(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        tamanho_base = self.jogo.tamanho_celula_mapa_base

        for nivel, tecla, fator in (
            (1, pygame.K_1, 1.0),
            (2, pygame.K_2, 1.5),
            (3, pygame.K_3, 2.0),
        ):
            self.jogo.processar_tecla(tecla)
            self.assertEqual(self.jogo.nivel_zoom_mapa, nivel)
            self.assertEqual(
                self.jogo.tamanho_celula_mapa,
                math.ceil(tamanho_base * fator),
            )
            self.assertTrue(
                all(
                    celula.tamanho
                    == (
                        self.jogo.tamanho_celula_mapa,
                        self.jogo.tamanho_celula_mapa,
                    )
                    for celula in self.jogo.celulas_mapa
                )
            )

        self.jogo.atualizar_tamanho((683, 384))
        self.assertEqual(self.jogo.nivel_zoom_mapa, 3)
        self.assertEqual(
            self.jogo.tamanho_celula_mapa,
            math.ceil(self.jogo.tamanho_celula_mapa_base * 2),
        )

    def test_zoom_keys_are_ignored_outside_player_main_turn(self) -> None:
        self.jogo.processar_tecla(pygame.K_3)
        self.assertEqual(self.jogo.nivel_zoom_mapa, 1)

        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.processar_tecla(pygame.K_2)
        self.assertEqual(self.jogo.nivel_zoom_mapa, 2)

        carta = self.jogo.mao_jogador.cartas[0]
        estados_fora_do_turno = (
            EstadoPosicionamentoInvocacao_modulo(carta),
            EstadoTurnoOponente_modulo(self.jogo.agendador),
            EstadoBatalha_modulo("jogador", self.jogo.agendador),
        )
        for estado in estados_fora_do_turno:
            self.jogo.estado_atual = estado
            self.jogo.processar_tecla(pygame.K_1)
            self.assertEqual(self.jogo.nivel_zoom_mapa, 2)

    def test_camera_centers_selector_on_every_map_move(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.processar_tecla(pygame.K_TAB)
        linha, coluna = 9, 9
        inicio = self.jogo.celulas_mapa[
            linha * self.jogo.colunas_mapa + coluna
        ]
        selecoes = (
            (
                pygame.K_d,
                self.jogo.celulas_mapa[
                    linha * self.jogo.colunas_mapa + coluna + 1
                ],
            ),
            (
                pygame.K_s,
                self.jogo.celulas_mapa[
                    (linha + 1) * self.jogo.colunas_mapa + coluna + 1
                ],
            ),
            (
                pygame.K_a,
                self.jogo.celulas_mapa[
                    (linha + 1) * self.jogo.colunas_mapa + coluna
                ],
            ),
            (pygame.K_w, inicio),
        )

        self.jogo._selecionar(inicio)
        for tecla, celula_esperada in selecoes:
            self.jogo.processar_tecla(tecla)
            celula = self.jogo.selecao_atual
            self.assertIs(celula, celula_esperada)
            self.assertIs(self.jogo.observador_foco_mapa.celula_focada, celula)
            self.assertTrue(self.jogo.observador_foco_mapa.centralizar)
            self.assertAlmostEqual(
                celula.x + celula.tamanho[0] / 2,
                self.jogo.tamanho_tela[0] / 2,
                delta=1,
            )
            self.assertAlmostEqual(
                celula.y + celula.tamanho[1] / 2,
                self.jogo.tamanho_tela[1] / 2,
                delta=1,
            )

    def test_camera_centers_selection_and_shows_empty_space_at_map_edges(self) -> None:
        canto_superior = self.jogo.celulas_mapa[0]
        self.jogo._selecionar(canto_superior)

        self.assertLess(self.jogo.deslocamento_camera_x, 0)
        self.assertLess(self.jogo.deslocamento_camera_y, 0)
        self.assertAlmostEqual(
            canto_superior.x + canto_superior.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )
        self.assertAlmostEqual(
            canto_superior.y + canto_superior.tamanho[1] / 2,
            self.jogo.tamanho_tela[1] / 2,
            delta=1,
        )

        canto_inferior = self.jogo.celulas_mapa[-1]
        self.jogo._selecionar(canto_inferior)

        self.assertEqual(len(self.jogo.mapa_jogo.grid_cartas), 400)
        self.assertEqual(len(self.jogo.mapa_jogo.grid_atributos), 400)
        self.assertAlmostEqual(
            canto_inferior.x + canto_inferior.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )
        self.assertAlmostEqual(
            canto_inferior.y + canto_inferior.tamanho[1] / 2,
            self.jogo.tamanho_tela[1] / 2,
            delta=1,
        )

    def test_camera_reapplies_selector_and_action_focus_after_viewport_changes(
        self,
    ) -> None:
        celula = self.jogo.celulas_mapa[
            9 * self.jogo.colunas_mapa + 9
        ]
        self.jogo._selecionar(celula)

        self.jogo._definir_zoom_mapa(2)
        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, celula)
        self.assertAlmostEqual(
            celula.x + celula.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )
        self.assertAlmostEqual(
            celula.y + celula.tamanho[1] / 2,
            self.jogo.tamanho_tela[1] / 2,
            delta=1,
        )

        self.jogo.atualizar_tamanho((1000, 700))
        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, celula)
        self.assertAlmostEqual(
            celula.x + celula.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )
        self.assertAlmostEqual(
            celula.y + celula.tamanho[1] / 2,
            self.jogo.tamanho_tela[1] / 2,
            delta=1,
        )

        celula_acao = self.jogo.celulas_mapa[
            5 * self.jogo.colunas_mapa + 5
        ]
        self.jogo._solicitar_foco_acao(celula_acao)
        self.jogo.atualizar_tamanho((1280, 720))
        self.assertIs(
            self.jogo.observador_foco_mapa.celula_focada,
            celula_acao,
        )
        self.assertAlmostEqual(
            celula_acao.x + celula_acao.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )
        self.assertAlmostEqual(
            celula_acao.y + celula_acao.tamanho[1] / 2,
            self.jogo.tamanho_tela[1] / 2,
            delta=1,
        )

    def test_camera_centers_selection_when_viewport_is_too_small(
        self,
    ) -> None:
        self.jogo.atualizar_tamanho((1, 1))
        self.jogo._selecionar(self.jogo.celulas_mapa[-1])

        self.assertEqual(self.jogo.tamanho_celula_mapa, 1)
        self.assertEqual(
            (self.jogo.selecao_atual.x, self.jogo.selecao_atual.y),
            (0, 0),
        )
        self.assertLessEqual(
            self.jogo.selecao_atual.x + self.jogo.tamanho_celula_mapa,
            self.jogo.mapa_jogo.tamanho[0],
        )
        self.assertLessEqual(
            self.jogo.selecao_atual.y + self.jogo.tamanho_celula_mapa,
            self.jogo.mapa_jogo.tamanho[1],
        )

    def test_action_focus_centers_edge_cell_without_extending_the_grid(self) -> None:
        celula = self.jogo.celulas_mapa[0]

        self.jogo._solicitar_foco_acao(celula)

        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, celula)
        self.assertTrue(self.jogo.observador_foco_mapa.centralizar)
        self.assertLess(self.jogo.deslocamento_camera_x, 0)
        self.assertLess(self.jogo.deslocamento_camera_y, 0)
        self.assertAlmostEqual(
            celula.x + celula.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )
        self.assertAlmostEqual(
            celula.y + celula.tamanho[1] / 2,
            self.jogo.tamanho_tela[1] / 2,
            delta=1,
        )

        tela = pygame.Surface(self.jogo.tamanho_tela)
        self.jogo.desenhar(tela)
        self.assertEqual(len(self.jogo.mapa_jogo.grid_cartas), 400)
        self.assertEqual(len(self.jogo.mapa_jogo.grid_atributos), 400)

    def test_focusing_movement_and_battle_tracks_the_active_combatant(self) -> None:
        combatente = invocação(
            0, 0, (1, 1), hp=10, movimento=4, ataque=2, defesa=0,
            nomeDaCarta="Combatente",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=10, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        origem = self.adicionar_invocacao(
            combatente,
            5,
            5,
            self.jogo.invocacoes_jogador,
        )
        destino = self.jogo.celulas_mapa[
            5 * self.jogo.colunas_mapa + 6
        ]

        self.jogo._iniciar_posicionamento_movimento(combatente, origem)
        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, origem)
        self.assertAlmostEqual(
            origem.x + origem.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )
        self.assertTrue(self.jogo._confirmar_movimento(combatente, origem, destino))
        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, destino)

        self.adicionar_invocacao(
            alvo,
            5,
            7,
            self.jogo.invocacoes_oponente,
        )
        self.assertTrue(self.jogo._preparar_proxima_batalha("jogador", set()))
        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, destino)
        self.assertAlmostEqual(
            destino.x + destino.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )

        self.assertTrue(self.jogo._executar_ataque_inicial())
        celula_alvo = self.jogo.celulas_mapa[
            5 * self.jogo.colunas_mapa + 7
        ]
        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, celula_alvo)
        self.assertAlmostEqual(
            celula_alvo.x + celula_alvo.tamanho[0] / 2,
            self.jogo.tamanho_tela[0] / 2,
            delta=1,
        )

    def test_map_renderer_draws_only_cells_in_the_viewport(self) -> None:
        tela = pygame.Surface(self.jogo.tamanho_tela)
        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.componente_mapa.desenhar(
                tela,
                self.jogo.mapa_jogo,
                self.jogo.colunas_mapa,
                self.jogo.linhas_mapa,
                self.jogo.tamanho_tela,
                self.jogo.tamanho_celula_mapa,
                (
                    self.jogo.deslocamento_camera_x,
                    self.jogo.deslocamento_camera_y,
                ),
                self.jogo.selecao_atual,
            )

        self.assertLess(draw_text.call_count, len(self.jogo.celulas_mapa))

    def test_map_renderer_distinguishes_terrain_under_entities_and_overlays(
        self,
    ) -> None:
        from src.elementos_interface import mapa as mapa_modulo

        carta = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Terreno lento",
        )
        campo = mapa_modulo(
            0,
            0,
            (135, 45),
            ["campo", "terreno_lento", "parede"],
            ["", carta, ""],
        )
        tela = pygame.Surface((135, 45))
        componente_mapa = self.jogo.componente_mapa

        def desenhar_com_zoom(tamanho_celula: int) -> None:
            with patch.object(self.jogo.componente_texto, "desenhar"):
                componente_mapa.desenhar(
                    tela,
                    campo,
                    3,
                    1,
                    (135, 45),
                    tamanho_celula,
                    (0, 0),
                    celula_selecionada=self.jogo.celulas_mapa[1],
                    celulas_validas={(0, 0)},
                )

        desenhar_com_zoom(45)
        cores_zoom_padrao = [
            tuple(tela.get_at((coluna * 45 + 22, 22))[:3])
            for coluna in range(3)
        ]
        self.assertEqual(cores_zoom_padrao[0], (113, 145, 105))
        self.assertEqual(cores_zoom_padrao[1], (117, 99, 60))
        self.assertEqual(cores_zoom_padrao[2], (72, 75, 82))
        self.assertEqual(tuple(tela.get_at((45, 1))[:3]), (255, 255, 0))

        desenhar_com_zoom(30)
        cores_zoom_reduzido = [
            tuple(tela.get_at((coluna * 30 + 15, 15))[:3])
            for coluna in range(3)
        ]
        self.assertEqual(cores_zoom_reduzido, cores_zoom_padrao)

    def test_map_hides_coordinates_and_fades_empty_cell_borders(self) -> None:
        campo = mapa_modulo(0, 0, (20, 20), ["campo"], [""])
        tela = pygame.Surface((20, 20))

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.componente_mapa.desenhar(
                tela,
                campo,
                1,
                1,
                (20, 20),
                20,
                (0, 0),
            )

        textos = [chamada.args[1] for chamada in draw_text.call_args_list]
        self.assertNotIn("1,1", textos)

        alpha = 191 / 255
        cor_fundo = (39, 58, 48)
        cor_contorno = (85, 111, 85)
        cor_esperada = tuple(
            round(contorno * alpha + fundo * (1 - alpha))
            for contorno, fundo in zip(cor_contorno, cor_fundo)
        )
        pixel_contorno = tela.get_at((0, 0))[:3]
        for canal, esperado in zip(pixel_contorno, cor_esperada):
            self.assertLessEqual(abs(canal - esperado), 1)

    def test_map_renderer_draws_team_outlines_and_updates_after_movement(self) -> None:
        from src.elementos_interface import mapa as mapa_modulo

        jogador = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Jogador",
        )
        oponente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Oponente",
        )
        campo = mapa_modulo(
            0,
            0,
            (100, 100),
            ["campo"] * 4,
            [jogador, oponente, "", ""],
        )
        tela = pygame.Surface((100, 100))
        componente_mapa = self.jogo.componente_mapa

        def desenhar_campo() -> None:
            with patch.object(self.jogo.componente_texto, "desenhar"):
                componente_mapa.desenhar(
                    tela,
                    campo,
                    2,
                    2,
                    (100, 100),
                    40,
                    (0, 0),
                    invocacoes_jogador={jogador},
                    invocacoes_oponente={oponente},
                )

        desenhar_campo()

        self.assertEqual(tela.get_at((1, 1))[:3], (0, 255, 0))
        self.assertEqual(tela.get_at((41, 1))[:3], (255, 0, 0))
        self.assertEqual(tela.get_at((20, 20))[:3], (39, 58, 48))

        campo.grid_cartas[0] = ""
        campo.grid_cartas[3] = jogador
        desenhar_campo()

        self.assertNotEqual(tela.get_at((1, 1))[:3], (0, 255, 0))
        self.assertEqual(tela.get_at((41, 41))[:3], (0, 255, 0))
        self.assertEqual(tela.get_at((41, 1))[:3], (255, 0, 0))

        campo.grid_cartas[1] = ""
        desenhar_campo()
        self.assertNotEqual(tela.get_at((41, 1))[:3], (255, 0, 0))

    def test_map_entities_and_highlights_stay_aligned_after_horizontal_scroll(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.processar_tecla(pygame.K_TAB)
        feiticeira = self.jogo.celulas_mapa[
            (self.jogo.linhas_mapa - 2) * self.jogo.colunas_mapa
            + self.jogo.colunas_mapa
            - 1
        ]
        torre_jogador = self.jogo.torre_jogador
        indice_original = self.jogo._coordenadas_da_invocacao(torre_jogador)
        if indice_original is None:
            self.fail("A torre da jogadora não está no campo.")
        indice_original = (
            indice_original[0] * self.jogo.colunas_mapa + indice_original[1]
        )
        self.jogo.mapa_jogo.grid_cartas[indice_original] = ""
        self.jogo.posicao_feiticeira = feiticeira
        self.jogo._selecionar(feiticeira)
        torre_jogador.x = feiticeira.x
        torre_jogador.y = feiticeira.y
        indice_feiticeira = (
            feiticeira.linha * self.jogo.colunas_mapa + feiticeira.coluna
        )
        self.jogo.mapa_jogo.grid_cartas[indice_feiticeira] = torre_jogador
        carta = self.jogo.mao_jogador.cartas[0]
        celula_carta = self.jogo.celulas_mapa[
            (feiticeira.linha - 1) * self.jogo.colunas_mapa
            + feiticeira.coluna
            - 1
        ]
        self.jogo.mapa_jogo.grid_cartas[
            celula_carta.linha * self.jogo.colunas_mapa + celula_carta.coluna
        ] = carta
        self.jogo._remover_carta_da_mao(carta, self.jogo.mao_jogador)
        self.jogo.estado_atual = EstadoPosicionamentoInvocacao_modulo(carta)
        self.jogo._selecionar(
            self.jogo.celulas_mapa[
                (feiticeira.linha - 1) * self.jogo.colunas_mapa
                + feiticeira.coluna
            ]
        )
        self.assertGreater(self.jogo.deslocamento_camera_x, 0)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.desenhar(tela)

        chamadas_nome_carta = [
            chamada.args
            for chamada in draw_text.call_args_list
            if chamada.args[1] == carta.nomeDaCarta
        ]
        self.assertTrue(chamadas_nome_carta)
        self.assertTrue(
            any(
                celula_carta.x <= chamada[2] < celula_carta.x + celula_carta.tamanho[0]
                and celula_carta.y
                <= chamada[3]
                < celula_carta.y + celula_carta.tamanho[1]
                for chamada in chamadas_nome_carta
            )
        )

        chamadas_feiticeira = [
            chamada.args
            for chamada in draw_text.call_args_list
            if chamada.args[1] == "Feiticeira"
        ]
        self.assertTrue(
            any(
                feiticeira.x <= chamada[2] < feiticeira.x + feiticeira.tamanho[0]
                and feiticeira.y <= chamada[3] < feiticeira.y + feiticeira.tamanho[1]
                for chamada in chamadas_feiticeira
            )
        )

        celula_destacada = self.jogo.celulas_mapa[
            feiticeira.linha * self.jogo.colunas_mapa + feiticeira.coluna - 1
        ]
        ponto_destacado = (
            celula_destacada.x + celula_destacada.tamanho[0] * 3 // 4,
            celula_destacada.y + celula_destacada.tamanho[1] * 3 // 4,
        )
        self.assertEqual(
            tuple(tela.get_at(ponto_destacado)[:3]),
            (113, 145, 105),
        )

    def test_ui_panels_start_hidden_while_energies_are_drawn(self) -> None:
        self.assertFalse(self.jogo.ui_visivel)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with (
            patch.object(self.jogo.componente_maos, "desenhar") as draw_hands,
            patch.object(
                self.jogo.componente_recursos,
                "desenhar_baralho",
            ) as draw_deck,
            patch.object(
                self.jogo.componente_recursos,
                "desenhar_energias",
            ) as draw_energies,
        ):
            self.jogo.desenhar(tela)

        draw_hands.assert_not_called()
        draw_deck.assert_not_called()
        draw_energies.assert_called_once()

    def test_energy_indicators_fit_three_rows_inside_panel(self) -> None:
        contador = self.jogo.energia_jogador
        contador.energia_atual = 4
        for tamanho in ((1366, 768), (800, 480)):
            self.jogo.atualizar_tamanho(tamanho)
            tela = pygame.Surface(tamanho)

            with patch("pygame.draw.ellipse") as draw_ellipse:
                self.jogo.componente_recursos.desenhar_energias(
                    tela,
                    ((contador, "Energia"),),
                    tamanho,
                )

            chamadas_preenchimento = draw_ellipse.call_args_list[::2]
            retangulos = [chamada.args[2] for chamada in chamadas_preenchimento]
            self.assertEqual(len(retangulos), 12)
            linhas = {}
            for retangulo in retangulos:
                linhas.setdefault(retangulo.y, []).append(retangulo)
                self.assertGreaterEqual(retangulo.left, contador.x)
                self.assertLessEqual(
                    retangulo.right,
                    contador.x + contador.tamanho[0],
                )
                self.assertGreaterEqual(retangulo.top, contador.y)
                self.assertLessEqual(
                    retangulo.bottom,
                    contador.y + contador.tamanho[1],
                )

            self.assertEqual(len(linhas), 3)
            self.assertEqual(
                sorted(len(linha) for linha in linhas.values()),
                [2, 5, 5],
            )
            self.assertEqual(
                [chamada.args[1] for chamada in chamadas_preenchimento],
                [(235, 210, 115)] * 4 + [(35, 39, 47)] * 8,
            )
            self.assertEqual(contador.energia_atual, 4)

    def test_initial_position_enters_game_focused_on_ui(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertEqual(self.jogo.turno_atual, 1)
        self.assertEqual(self.jogo.energia_jogador.energia_maxima, 12)
        self.assertEqual(self.jogo.energia_oponente.energia_maxima, 12)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 10)
        self.assertTrue(self.jogo.ui_visivel)
        self.assertTrue(self.jogo.foco_ui)
        self.assertIs(self.jogo.selecao_atual, self.jogo.mao_jogador.cartas[0])
        self.assertIs(
            self.jogo.observador_foco_mapa.celula_focada,
            self.jogo.posicao_feiticeira,
        )
        self.assertTrue(self.jogo.observador_foco_mapa.centralizar)

        self.jogo.processar_tecla(pygame.K_a)
        self.assertIs(self.jogo.selecao_atual, self.jogo.baralho_jogador)
        self.jogo.processar_tecla(pygame.K_d)
        self.assertIs(self.jogo.selecao_atual, self.jogo.mao_jogador.cartas[0])
        self.jogo.processar_tecla(pygame.K_w)
        self.assertIn(
            self.jogo.selecao_atual,
            [self.jogo.baralho_jogador, *self.jogo.mao_jogador.cartas],
        )

        self.jogo.processar_tecla(pygame.K_TAB)
        self.assertFalse(self.jogo.ui_visivel)
        self.assertFalse(self.jogo.foco_ui)
        self.assertIsInstance(self.jogo.selecao_atual, celula_mapa)

    def test_opponent_turn_start_focuses_wizard_without_changing_selection(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        selecao_antes = self.jogo.selecao_atual

        with patch.object(self.jogo, "_preparar_etapa_oponente", return_value=True):
            self.jogo._iniciar_turno_oponente()

        posicao_feiticeiro_oponente = self.jogo._coordenadas_da_invocacao(
            self.jogo.torre_oponente,
        )
        self.assertIsNotNone(posicao_feiticeiro_oponente)
        self.assertIs(self.jogo.selecao_atual, selecao_antes)
        self.assertIs(
            self.jogo.observador_foco_mapa.celula_focada,
            self.jogo.celulas_mapa[
                posicao_feiticeiro_oponente[0] * self.jogo.colunas_mapa
                + posicao_feiticeiro_oponente[1]
            ],
        )
        self.assertTrue(self.jogo.observador_foco_mapa.centralizar)
        self.jogo.estado_turno_oponente.cancelar()

    def test_player_turn_start_focuses_wizard_and_keeps_wizard_selected(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.jogo._finalizar_fase_batalha("oponente")

        self.assertIs(self.jogo.selecao_atual, self.jogo.posicao_feiticeira)
        self.assertIs(
            self.jogo.observador_foco_mapa.celula_focada,
            self.jogo.posicao_feiticeira,
        )
        self.assertTrue(self.jogo.observador_foco_mapa.centralizar)

    def test_successful_summon_restores_visible_ui_and_keeps_map_focus(self) -> None:
        carta, celula = self.posicionar_invocacao_no_campo(preservar_ui=True)

        self.assertTrue(self.jogo.ui_visivel)
        self.assertTrue(self.jogo.foco_ui)
        self.assertIs(self.jogo.selecao_atual, self.jogo.mao_jogador.cartas[0])
        self.assertNotIn(carta, self.jogo.mao_jogador.cartas)
        self.assertIs(self.jogo.observador_foco_mapa.celula_focada, celula)
        self.assertTrue(self.jogo.observador_foco_mapa.centralizar)

    def test_wizards_are_registered_as_invocations_with_fixed_stats(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)

        feiticeira = self.jogo.torre_jogador
        feiticeiro = self.jogo.torre_oponente
        self.assertIsInstance(feiticeira, torre)
        self.assertIsInstance(feiticeiro, torre)
        self.assertIsInstance(feiticeira, invocação)
        self.assertIsInstance(feiticeiro, invocação)
        for combatente in (feiticeira, feiticeiro):
            self.assertEqual(combatente.hp, 20)
            self.assertEqual(combatente.hp_atual, 20)
            self.assertEqual(combatente.movimento, 0)
            self.assertEqual(combatente.ataque, 0)
            self.assertEqual(combatente.defesa, 0)

        for celula, combatente, combatentes in (
            (
                self.jogo.posicao_feiticeira,
                feiticeira,
                self.jogo.invocacoes_jogador,
            ),
            (
                self.jogo.posicao_feiticeira_oponente,
                feiticeiro,
                self.jogo.invocacoes_oponente,
            ),
        ):
            indice = celula.linha * self.jogo.colunas_mapa + celula.coluna
            self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice], combatente)
            self.assertIn(combatente, combatentes)

    def test_wizard_cannot_move_or_consume_energy(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeira = self.jogo.posicao_feiticeira
        indice = feiticeira.linha * self.jogo.colunas_mapa + feiticeira.coluna
        energia = self.jogo.energia_jogador.energia_atual
        self.jogo.foco_ui = False
        self.jogo._selecionar(feiticeira)

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIs(self.jogo.estado_atual, self.jogo.estado_partida)
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice], self.jogo.torre_jogador)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)

    def test_player_wizard_can_attack_adjacent_invocation(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeira = self.jogo.torre_jogador
        posicao = self.jogo.posicao_feiticeira
        alvo = invocação(
            0, 0, (1, 1), hp=6, movimento=1, ataque=2, defesa=1,
            nomeDaCarta="Alvo",
        )
        celula_alvo = self.jogo.celulas_mapa[
            posicao.linha * self.jogo.colunas_mapa + posicao.coluna + 1
        ]
        indice_alvo = (
            celula_alvo.linha * self.jogo.colunas_mapa + celula_alvo.coluna
        )
        self.jogo.mapa_jogo.grid_cartas[indice_alvo] = alvo
        self.jogo.invocacoes_oponente.add(alvo)

        self.assertTrue(
            self.jogo._preparar_proxima_batalha("jogador", set())
        )
        self.assertIs(self.jogo.batalha_atacante, feiticeira)
        self.assertIs(self.jogo.batalha_receptor, alvo)

    def test_opponent_wizard_can_be_selected_as_battle_target(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeiro = self.jogo.torre_oponente
        posicao = self.jogo.posicao_feiticeira_oponente
        self.assertEqual((posicao.linha, posicao.coluna), (2, 9))
        atacante = invocação(
            0, 0, (1, 1), hp=6, movimento=1, ataque=2, defesa=1,
            nomeDaCarta="Atacante",
        )
        indice_atacante = (
            posicao.linha * self.jogo.colunas_mapa + posicao.coluna - 1
        )
        self.jogo.mapa_jogo.grid_cartas[indice_atacante] = atacante
        self.jogo.invocacoes_jogador.add(atacante)

        self.assertTrue(
            self.jogo._preparar_proxima_batalha("jogador", set())
        )
        self.assertIs(self.jogo.batalha_atacante, atacante)
        self.assertIs(self.jogo.batalha_receptor, feiticeiro)

    def test_eliminating_player_wizard_enters_defeat(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeira = self.jogo.torre_jogador

        self.jogo._eliminar_invocacao(feiticeira)

        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoResultadoPartida_modulo,
        )
        self.assertEqual(self.jogo.estado_atual.resultado, "Derrota")
        self.assertIsNone(self.jogo.posicao_feiticeira)
        self.assertNotIn(feiticeira, self.jogo.invocacoes_jogador)
        self.assertNotIn(feiticeira, self.jogo.mapa_jogo.grid_cartas)

    def test_eliminating_opponent_wizard_enters_victory(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeiro = self.jogo.torre_oponente

        self.jogo._eliminar_invocacao(feiticeiro)

        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoResultadoPartida_modulo,
        )
        self.assertEqual(self.jogo.estado_atual.resultado, "Vitória")
        self.assertIsNone(self.jogo.posicao_feiticeira_oponente)
        self.assertNotIn(feiticeiro, self.jogo.invocacoes_oponente)
        self.assertNotIn(feiticeiro, self.jogo.mapa_jogo.grid_cartas)

    def test_terminal_state_blocks_actions_battles_and_turn_advancement(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeiro = self.jogo.torre_oponente
        self.jogo._eliminar_invocacao(feiticeiro)
        estado_terminal = self.jogo.estado_atual
        turno = self.jogo.turno_atual
        energia = self.jogo.energia_jogador.energia_atual
        grade = list(self.jogo.mapa_jogo.grid_cartas)
        selecao = self.jogo.selecao_atual

        with patch.object(self.jogo, "_executar_ataque_inicial") as attack:
            self.jogo.processar_tecla(pygame.K_RETURN)
            self.jogo.processar_tecla(pygame.K_TAB)
            self.jogo.processar_tecla(pygame.K_w)
            self.jogo.avancar_frame_turno()

        self.assertIs(self.jogo.estado_atual, estado_terminal)
        self.assertEqual(self.jogo.turno_atual, turno)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)
        self.assertEqual(self.jogo.mapa_jogo.grid_cartas, grade)
        self.assertIs(self.jogo.selecao_atual, selecao)
        attack.assert_not_called()

    def test_victory_result_is_drawn_as_centered_overlay(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo._eliminar_invocacao(self.jogo.torre_oponente)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.desenhar(tela)

        chamadas_resultado = [
            chamada.args
            for chamada in draw_text.call_args_list
            if chamada.args[1] == "Vitória"
        ]
        self.assertEqual(len(chamadas_resultado), 1)
        largura, altura = self.jogo.componente_texto.fonte.size("Vitória")
        self.assertEqual(
            chamadas_resultado[0][2:4],
            (
                (self.jogo.tamanho_tela[0] - largura) / 2,
                (self.jogo.tamanho_tela[1] - altura) / 2,
            ),
        )

    def test_defeat_result_is_drawn_as_centered_overlay(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo._eliminar_invocacao(self.jogo.torre_jogador)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.desenhar(tela)

        chamadas_resultado = [
            chamada.args
            for chamada in draw_text.call_args_list
            if chamada.args[1] == "Derrota"
        ]
        self.assertEqual(len(chamadas_resultado), 1)
        largura, altura = self.jogo.componente_texto.fonte.size("Derrota")
        self.assertEqual(
            chamadas_resultado[0][2:4],
            (
                (self.jogo.tamanho_tela[0] - largura) / 2,
                (self.jogo.tamanho_tela[1] - altura) / 2,
            ),
        )

    def test_empty_hand_uses_deck_as_ui_focus_fallback(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_jogador.cartas.clear()
        self.jogo.selecao_ui = None

        self.jogo.processar_tecla(pygame.K_TAB)
        self.jogo.processar_tecla(pygame.K_TAB)

        self.assertIs(self.jogo.selecao_atual, self.jogo.baralho_jogador)
        self.assertTrue(self.jogo.foco_ui)

    def test_tab_during_initial_placement_preserves_map_selection(self) -> None:
        selecao_mapa = self.jogo.selecao_atual

        self.jogo.processar_tecla(pygame.K_TAB)

        self.assertTrue(self.jogo.ui_visivel)
        self.assertFalse(self.jogo.foco_ui)
        self.assertIs(self.jogo.selecao_atual, selecao_mapa)

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertTrue(self.jogo.ui_visivel)
        self.assertTrue(self.jogo.foco_ui)
        self.assertIs(self.jogo.selecao_atual, self.jogo.mao_jogador.cartas[0])

    def test_tab_and_cancel_during_invocation_restore_ui_focus(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta = self.jogo.selecao_atual
        self.jogo.processar_tecla(pygame.K_RETURN)
        selecao_mapa = self.jogo.selecao_atual

        self.assertIsInstance(self.jogo.estado_atual, EstadoPosicionamentoInvocacao_modulo)
        self.assertFalse(self.jogo.ui_visivel)

        self.jogo.processar_tecla(pygame.K_TAB)
        self.assertTrue(self.jogo.ui_visivel)
        self.assertIs(self.jogo.selecao_atual, selecao_mapa)
        self.jogo.processar_tecla(pygame.K_ESCAPE)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertTrue(self.jogo.ui_visivel)
        self.assertTrue(self.jogo.foco_ui)
        self.assertIs(self.jogo.selecao_atual, carta)

    def test_tab_during_movement_preserves_map_and_restores_focus_on_confirm(self) -> None:
        carta, origem = self.posicionar_invocacao_no_campo()
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.assertIsInstance(self.jogo.estado_atual, EstadoPosicionamentoInvocacao_modulo)
        self.assertIs(self.jogo.selecao_atual, origem)

        self.jogo.processar_tecla(pygame.K_TAB)
        self.assertTrue(self.jogo.ui_visivel)
        self.assertIs(self.jogo.selecao_atual, origem)
        destino = self.jogo.celulas_mapa[
            (origem.linha - 1) * self.jogo.colunas_mapa + origem.coluna
        ]
        self.jogo._selecionar(destino)
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertTrue(self.jogo.ui_visivel)
        self.assertTrue(self.jogo.foco_ui)
        self.assertIn(
            self.jogo.selecao_atual,
            [self.jogo.baralho_jogador, *self.jogo.mao_jogador.cartas],
        )
        self.assertNotIn(carta, self.jogo.mao_jogador.cartas)

    def test_gameplay_action_is_blocked_before_position_confirmation(self) -> None:
        cartas_no_baralho = self.jogo.baralho_jogador.quantidade_cartas
        energia = self.jogo.energia_jogador.energia_atual
        self.jogo.selecao_atual = self.jogo.baralho_jogador

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, cartas_no_baralho)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)

    def test_initial_hands_are_dealt_only_after_valid_position(self) -> None:
        self.assertEqual(self.jogo.mao_jogador.cartas, [])
        self.assertEqual(self.jogo.mao_oponente.cartas, [])

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertEqual(len(self.jogo.mao_jogador.cartas), 4)
        self.assertEqual(len(self.jogo.mao_oponente.cartas), 4)
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, 20)
        self.assertEqual(self.jogo.baralho_oponente.quantidade_cartas, 20)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 10)
        self.assertTrue(
            all(
                card in self.jogo.itens_selecionaveis
                for card in self.jogo.mao_jogador.cartas
            )
        )

    def test_invalid_position_confirmation_does_not_deal_initial_hands(self) -> None:
        cell = self.jogo.selecao_atual
        indice = cell.linha * self.jogo.colunas_mapa + cell.coluna
        self.jogo.mapa_jogo.grid_atributos[indice] = "agua"

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPosicionamento)
        self.assertEqual(self.jogo.mao_jogador.cartas, [])
        self.assertEqual(self.jogo.mao_oponente.cartas, [])
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, 24)
        self.assertEqual(self.jogo.baralho_oponente.quantidade_cartas, 24)

    def test_player_cards_display_name_and_all_attributes(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.componente_maos.desenhar(
                tela,
                self.jogo.mao_jogador,
                self.jogo.tamanho_tela[0],
                "Sua mão",
                set(self.jogo.mao_jogador.cartas),
                self.jogo.deslocamento_titulo_mao_jogador,
            )

        textos = [call.args[1] for call in draw_text.call_args_list]
        for carta in self.jogo.mao_jogador.cartas:
            self.assertIn(carta.nomeDaCarta, textos)
            self.assertIn(f"HP {carta.hp}", textos)
            self.assertIn(f"Ataque {carta.ataque}", textos)
            self.assertIn(f"Defesa {carta.defesa}", textos)
            self.assertIn(f"Movimento {carta.movimento}", textos)

    def test_opponent_cards_remain_hidden_when_hand_is_not_revealed(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.componente_maos.desenhar(
                tela,
                self.jogo.mao_oponente,
                self.jogo.tamanho_tela[0],
                "Mão do oponente",
                set(),
                self.jogo.deslocamento_titulo_mao_oponente,
            )

        textos = [call.args[1] for call in draw_text.call_args_list]
        for carta in self.jogo.mao_oponente.cartas:
            self.assertNotIn(carta.nomeDaCarta, textos)
            self.assertNotIn(f"HP {carta.hp}", textos)
            self.assertNotIn(f"Ataque {carta.ataque}", textos)
            self.assertNotIn(f"Defesa {carta.defesa}", textos)
            self.assertNotIn(f"Movimento {carta.movimento}", textos)

    def test_opponent_hand_is_visible_face_down_during_purchase(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas.clear()
        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=1,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(1, 0),
            ),
        ):
            self.jogo._iniciar_turno_oponente()

        self.assertTrue(self.jogo.mao_oponente_visivel)
        self.assertIs(self.jogo.selecao_atual, self.jogo.baralho_oponente)
        tela = pygame.Surface(self.jogo.tamanho_tela)
        with (
            patch.object(
                self.jogo.componente_maos,
                "desenhar",
            ) as draw_hands,
            patch.object(
                self.jogo.componente_recursos,
                "desenhar_baralho",
            ) as draw_player_deck,
        ):
            self.jogo.desenhar(tela)

        draw_hands.assert_called_once()
        self.assertEqual(draw_hands.call_args.args[4], set())
        draw_player_deck.assert_not_called()

        self.jogo._executar_etapa_oponente()
        carta_comprada = self.jogo.selecao_atual
        self.assertIn(carta_comprada, self.jogo.mao_oponente.cartas)
        self.assertTrue(carta_comprada.selecionado)

        self.jogo._encerrar_turno_oponente()
        self.assertFalse(self.jogo.mao_oponente_visivel)
        with patch.object(
            self.jogo.componente_maos,
            "desenhar",
        ) as draw_hands:
            self.jogo.desenhar(tela)
        draw_hands.assert_not_called()

    def test_opponent_hand_highlights_card_selected_for_invocation(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta_escolhida = self.jogo.mao_oponente.cartas[1]
        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=0,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(0, 0),
            ),
            patch.object(
                EstadoEstrategiaOfensiva,
                "sortear_quantidade_invocacoes",
                return_value=1,
            ),
            patch("src.interface.random.choice", return_value=carta_escolhida),
        ):
            self.jogo._iniciar_turno_oponente()

        self.assertIs(self.jogo.selecao_atual, carta_escolhida)
        self.assertTrue(carta_escolhida.selecionado)
        self.assertTrue(self.jogo.mao_oponente_visivel)
        tela = pygame.Surface(self.jogo.tamanho_tela)
        with (
            patch("pygame.draw.rect", wraps=pygame.draw.rect) as draw_rect,
            patch.object(
                self.jogo.componente_texto,
                "desenhar",
            ) as draw_text,
        ):
            self.jogo.componente_maos.desenhar(
                tela,
                self.jogo.mao_oponente,
                self.jogo.tamanho_tela[0],
                "Mão do oponente",
                set(),
                self.jogo.deslocamento_titulo_mao_oponente,
            )

        retangulo_carta = pygame.Rect(
            carta_escolhida.x,
            carta_escolhida.y,
            *carta_escolhida.tamanho,
        )
        self.assertTrue(
            any(
                chamada.args[1] == (255, 255, 0)
                and chamada.args[2] == retangulo_carta
                for chamada in draw_rect.call_args_list
            )
        )
        self.assertNotIn(
            carta_escolhida.nomeDaCarta,
            [chamada.args[1] for chamada in draw_text.call_args_list],
        )
        self.jogo._encerrar_turno_oponente()
        self.assertFalse(self.jogo.mao_oponente_visivel)

    def test_opponent_hand_stays_hidden_during_advance_actions(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        combatente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Avançante",
        )
        self.adicionar_invocacao(
            combatente,
            3,
            13,
            self.jogo.invocacoes_oponente,
        )
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 4
        self.jogo._fase_acoes_oponente = "avancos"
        self.jogo._movimentos_oponente_restantes = 1
        self.jogo._movimentos_oponente_restantes = 1
        self.jogo._avancos_oponente_concluidos = 0
        self.jogo.alvos_observados_oponente[combatente] = self.jogo.torre_jogador
        self.jogo.ui_visivel = False

        self.assertTrue(self.jogo._preparar_etapa_oponente())
        self.assertIs(self.jogo.selecao_atual, combatente)
        self.assertFalse(self.jogo.mao_oponente_visivel)
        tela = pygame.Surface(self.jogo.tamanho_tela)
        with patch.object(
            self.jogo.componente_maos,
            "desenhar",
        ) as draw_hands:
            self.jogo.desenhar(tela)

        draw_hands.assert_not_called()

    def test_enter_confirms_position_and_resumes_gameplay(self) -> None:
        posicao = self.jogo.selecao_atual
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertEqual(self.jogo.turno_atual, 1)
        self.assertIs(self.jogo.posicao_feiticeira, posicao)

        self.jogo._selecionar(self.jogo.baralho_jogador)
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, 19)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 9)
        self.assertEqual(len(self.jogo.mao_jogador.cartas), 5)

    def test_removing_player_card_repositions_remaining_hand(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        cartas_iniciais = list(self.jogo.mao_jogador.cartas)
        carta_removida = cartas_iniciais[1]
        self.jogo._selecionar(carta_removida)
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.processar_tecla(pygame.K_RETURN)

        cartas_restantes = [cartas_iniciais[0], cartas_iniciais[2], cartas_iniciais[3]]
        espacamentos = [
            seguintes.x - (anterior.x + anterior.tamanho[0])
            for anterior, seguintes in zip(cartas_restantes, cartas_restantes[1:])
        ]
        self.assertEqual(self.jogo.mao_jogador.cartas, cartas_restantes)
        self.assertEqual(espacamentos[0], espacamentos[1])
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, 20)
        self.assertEqual(len(self.jogo.mao_jogador.cartas), 3)

    def test_removing_opponent_card_repositions_opponent_hand(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        cartas_iniciais = list(self.jogo.mao_oponente.cartas)
        self.jogo._remover_carta_da_mao(cartas_iniciais[1], self.jogo.mao_oponente)

        cartas_restantes = [cartas_iniciais[0], cartas_iniciais[2], cartas_iniciais[3]]
        espacamentos = [
            seguintes.x - (anterior.x + anterior.tamanho[0])
            for anterior, seguintes in zip(cartas_restantes, cartas_restantes[1:])
        ]
        self.assertEqual(self.jogo.mao_oponente.cartas, cartas_restantes)
        self.assertEqual(espacamentos[0], espacamentos[1])
        self.assertEqual(self.jogo.baralho_oponente.quantidade_cartas, 20)
        self.assertEqual(len(self.jogo.mao_jogador.cartas), 4)

    def test_removing_last_player_card_leaves_no_card_in_hand_rendering(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        cartas_removidas = list(self.jogo.mao_jogador.cartas)
        for carta in cartas_removidas:
            self.jogo._remover_carta_da_mao(carta, self.jogo.mao_jogador)

        self.assertEqual(self.jogo.mao_jogador.cartas, [])
        self.assertFalse(
            any(carta in self.jogo.itens_selecionaveis for carta in cartas_removidas)
        )

        tela = pygame.Surface(self.jogo.tamanho_tela)
        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.componente_maos.desenhar(
                tela,
                self.jogo.mao_jogador,
                self.jogo.tamanho_tela[0],
                "Sua mão",
                set(),
                self.jogo.deslocamento_titulo_mao_jogador,
            )

        textos = [chamada.args[1] for chamada in draw_text.call_args_list]
        for carta in cartas_removidas:
            self.assertNotIn(carta.nomeDaCarta, textos)

    def test_manual_draw_preserves_energy_when_blocked_or_deck_is_empty(self) -> None:
        cartas_no_baralho = self.jogo.baralho_jogador.quantidade_cartas
        self.jogo.energia_jogador.energia_atual = 0
        self.jogo.sacar_carta()
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, cartas_no_baralho)
        self.assertEqual(self.jogo.mao_jogador.cartas, [])

        self.jogo.energia_jogador.energia_atual = 10
        self.jogo.mao_jogador.cartas = self.jogo.baralho_jogador.cartas[
            : self.jogo.limite_cartas_mao
        ]
        self.jogo.sacar_carta()
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, cartas_no_baralho)
        self.assertEqual(len(self.jogo.mao_jogador.cartas), self.jogo.limite_cartas_mao)

        self.jogo.mao_jogador.cartas.clear()
        self.jogo.baralho_jogador.cartas.clear()
        self.jogo.sacar_carta()
        self.assertEqual(self.jogo.mao_jogador.cartas, [])
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 10)

    def test_keypad_enter_confirms_position(self) -> None:
        posicao = self.jogo.selecao_atual
        self.jogo.processar_tecla(pygame.K_KP_ENTER)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertEqual(self.jogo.turno_atual, 1)
        self.assertIs(self.jogo.posicao_feiticeira, posicao)
        self.assertTrue(self.jogo.ui_visivel)
        self.assertTrue(self.jogo.foco_ui)
        self.assertIs(self.jogo.selecao_atual, self.jogo.mao_jogador.cartas[0])

    def test_wizard_uses_invocation_rendering_without_duplicate_marker(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        celula_feiticeira = self.jogo.posicao_feiticeira
        if celula_feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")

        outra_celula = self.jogo.celulas_mapa[-self.jogo.colunas_mapa]
        self.jogo._selecionar(outra_celula)
        tela = pygame.Surface(self.jogo.tamanho_tela)
        with (
            patch.object(self.jogo.componente_texto, "desenhar") as draw_text,
            patch("src.componentes_interface.pygame.draw.polygon") as draw_polygon,
            patch("src.componentes_interface.pygame.draw.circle") as draw_circle,
        ):
            self.jogo.componente_mapa.desenhar(
                tela,
                self.jogo.mapa_jogo,
                self.jogo.colunas_mapa,
                self.jogo.linhas_mapa,
                self.jogo.tamanho_tela,
                self.jogo.tamanho_celula_mapa,
                (
                    self.jogo.deslocamento_camera_x,
                    self.jogo.deslocamento_camera_y,
                ),
                outra_celula,
            )

        textos = [chamada.args[1] for chamada in draw_text.call_args_list]
        self.assertEqual(textos.count("Feiticeira"), 1)
        self.assertEqual(textos.count("HP 20"), 1)
        draw_polygon.assert_not_called()
        draw_circle.assert_not_called()

    def test_wasd_moves_only_between_valid_cells_in_initial_zone(self) -> None:
        for tecla in (pygame.K_d, pygame.K_s, pygame.K_w, pygame.K_a):
            self.jogo.processar_tecla(tecla)

        self.assertEqual(
            self.posicao_selecionada(),
            (
                self.jogo.linhas_mapa - self.jogo.linhas_zona_posicionamento_inicial,
                (
                    self.jogo.colunas_mapa
                    - self.jogo.colunas_zona_posicionamento_inicial
                )
                // 2,
            ),
        )

    def test_cells_outside_initial_zone_cannot_be_selected(self) -> None:
        primeira_linha = (
            self.jogo.linhas_mapa - self.jogo.linhas_zona_posicionamento_inicial
        )
        primeira_coluna = (
            self.jogo.colunas_mapa - self.jogo.colunas_zona_posicionamento_inicial
        ) // 2
        self.jogo.processar_tecla(pygame.K_w)
        self.jogo.processar_tecla(pygame.K_a)
        self.assertEqual(self.posicao_selecionada(), (primeira_linha, primeira_coluna))

        for _ in range(self.jogo.colunas_zona_posicionamento_inicial - 1):
            self.jogo.processar_tecla(pygame.K_d)
        ultima_coluna = (
            primeira_coluna + self.jogo.colunas_zona_posicionamento_inicial - 1
        )
        self.assertEqual(self.posicao_selecionada(), (primeira_linha, ultima_coluna))
        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(self.posicao_selecionada(), (primeira_linha, ultima_coluna))

        for _ in range(self.jogo.linhas_zona_posicionamento_inicial - 1):
            self.jogo.processar_tecla(pygame.K_s)
        self.assertEqual(
            self.posicao_selecionada(),
            (self.jogo.linhas_mapa - 1, ultima_coluna),
        )
        self.jogo.processar_tecla(pygame.K_s)
        self.assertEqual(
            self.posicao_selecionada(),
            (self.jogo.linhas_mapa - 1, ultima_coluna),
        )

    def test_initial_navigation_skips_blocked_cells_and_stops_without_destination(
        self,
    ) -> None:
        linha = (
            self.jogo.linhas_mapa - self.jogo.linhas_zona_posicionamento_inicial
        )
        coluna = (
            self.jogo.colunas_mapa - self.jogo.colunas_zona_posicionamento_inicial
        ) // 2
        indice_agua = linha * self.jogo.colunas_mapa + coluna + 1
        indice_ocupada = linha * self.jogo.colunas_mapa + coluna + 2
        self.jogo.mapa_jogo.grid_atributos[indice_agua] = "agua"
        self.jogo.mapa_jogo.grid_cartas[indice_ocupada] = "ocupada"
        for coluna_bloqueada in range(
            coluna + 4,
            coluna + self.jogo.colunas_zona_posicionamento_inicial,
        ):
            self.jogo.mapa_jogo.grid_atributos[
                linha * self.jogo.colunas_mapa + coluna_bloqueada
            ] = "agua"

        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(self.posicao_selecionada(), (linha, coluna + 3))

        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(self.posicao_selecionada(), (linha, coluna + 3))

    def test_invocation_navigation_skips_blocked_cells_within_placement_range(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeira = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        self.jogo.posicao_feiticeira = feiticeira
        carta = self.jogo.mao_jogador.cartas[0]
        self.jogo._selecionar(carta)
        self.jogo.processar_tecla(pygame.K_RETURN)
        origem = self.jogo.selecao_atual
        self.assertIsInstance(origem, celula_mapa)
        self.assertEqual((origem.linha, origem.coluna), (1, 2))
        self.jogo.mapa_jogo.grid_atributos[
            origem.linha * self.jogo.colunas_mapa + origem.coluna + 1
        ] = "agua"

        self.jogo.processar_tecla(pygame.K_d)

        self.assertEqual(
            self.posicao_selecionada(),
            (origem.linha, origem.coluna + 2),
        )
        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(
            self.posicao_selecionada(),
            (origem.linha, origem.coluna + 2),
        )

    def test_movement_navigation_skips_blocker_only_to_reachable_destinations(
        self,
    ) -> None:
        carta, origem_inicial = self.posicionar_invocacao_no_campo(movimento=4)
        indice_origem_inicial = (
            origem_inicial.linha * self.jogo.colunas_mapa + origem_inicial.coluna
        )
        origem = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 2]
        indice_origem = origem.linha * self.jogo.colunas_mapa + origem.coluna
        self.jogo.mapa_jogo.grid_cartas[indice_origem_inicial] = ""
        self.jogo.mapa_jogo.grid_cartas[indice_origem] = carta
        self.jogo.mapa_jogo.grid_cartas[
            2 * self.jogo.colunas_mapa + 3
        ] = "bloqueio"
        self.jogo._selecionar(origem)
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(self.posicao_selecionada(), (2, 4))

        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(self.posicao_selecionada(), (2, 4))

    def test_initial_placement_highlights_only_valid_cells(self) -> None:
        linha_valida = (
            self.jogo.linhas_mapa - self.jogo.linhas_zona_posicionamento_inicial
        )
        coluna_valida = (
            self.jogo.colunas_mapa - self.jogo.colunas_zona_posicionamento_inicial
        ) // 2
        indice_agua = linha_valida * self.jogo.colunas_mapa + coluna_valida + 1
        indice_ocupada = (
            (linha_valida + 1) * self.jogo.colunas_mapa + coluna_valida
        )
        self.jogo.mapa_jogo.grid_atributos[indice_agua] = "agua"
        self.jogo.mapa_jogo.grid_cartas[indice_ocupada] = "ocupada"

        tela = pygame.Surface(self.jogo.tamanho_tela)
        self.jogo.desenhar(tela)
        celula_valida = self.jogo.celulas_mapa[
            linha_valida * self.jogo.colunas_mapa + coluna_valida
        ]
        celula_invalida = self.jogo.celulas_mapa[
            (linha_valida - 1) * self.jogo.colunas_mapa + coluna_valida
        ]
        celula_agua = self.jogo.celulas_mapa[indice_agua]
        celula_ocupada = self.jogo.celulas_mapa[indice_ocupada]

        def cor_interior(celula: celula_mapa) -> tuple[int, int, int]:
            ponto = (
                celula.x + celula.tamanho[0] * 3 // 4,
                celula.y + celula.tamanho[1] * 3 // 4,
            )
            return tuple(tela.get_at(ponto)[:3])

        cor_normal = cor_interior(celula_invalida)
        self.assertNotEqual(cor_interior(celula_valida), cor_normal)
        self.assertEqual(cor_interior(celula_agua), cor_normal)
        self.assertEqual(cor_interior(celula_ocupada), cor_normal)
        self.assertEqual(
            tuple(tela.get_at((celula_valida.x + 1, celula_valida.y + 1))[:3]),
            (255, 255, 0),
        )

    def test_invocation_cells_include_diagonals_but_exclude_wizard_cell(self) -> None:
        feiticeira = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        self.jogo.posicao_feiticeira = feiticeira

        for linha_offset in (-1, 0, 1):
            for coluna_offset in (-1, 0, 1):
                linha = feiticeira.linha + linha_offset
                coluna = feiticeira.coluna + coluna_offset
                esperado = (linha_offset, coluna_offset) != (0, 0)
                self.assertEqual(
                    self.jogo._celula_valida_invocacao(linha, coluna),
                    esperado,
                    (linha_offset, coluna_offset),
                )

        self.assertFalse(self.jogo._celula_valida_invocacao(0, feiticeira.coluna))
        self.assertFalse(self.jogo._celula_valida_invocacao(-1, feiticeira.coluna))
        self.assertFalse(
            self.jogo._celula_valida_invocacao(
                feiticeira.linha,
                self.jogo.colunas_mapa,
            )
        )

    def test_invocation_cells_must_have_free_field_terrain(self) -> None:
        feiticeira = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        self.jogo.posicao_feiticeira = feiticeira
        linha, coluna = feiticeira.linha - 1, feiticeira.coluna - 1
        indice = linha * self.jogo.colunas_mapa + coluna

        self.jogo.mapa_jogo.grid_atributos[indice] = "terreno_lento"
        self.assertTrue(self.jogo._celula_valida_invocacao(linha, coluna))

        self.jogo.mapa_jogo.grid_atributos[indice] = "parede"
        self.assertFalse(self.jogo._celula_valida_invocacao(linha, coluna))

        self.jogo.mapa_jogo.grid_atributos[indice] = "agua"
        self.assertFalse(self.jogo._celula_valida_invocacao(linha, coluna))

        self.jogo.mapa_jogo.grid_atributos[indice] = "campo"
        self.jogo.mapa_jogo.grid_cartas[indice] = "ocupada"
        self.assertFalse(self.jogo._celula_valida_invocacao(linha, coluna))

    def test_walls_are_unreachable_and_routes_can_go_around_them(self) -> None:
        colunas = self.jogo.colunas_mapa
        self.jogo.mapa_jogo.grid_atributos = [
            "campo"
        ] * (colunas * self.jogo.linhas_mapa)
        self.jogo.mapa_jogo.grid_cartas = [
            ""
        ] * (colunas * self.jogo.linhas_mapa)
        parede = (5, 4)
        self.jogo.mapa_jogo.grid_atributos[
            parede[0] * colunas + parede[1]
        ] = "parede"
        origem = self.jogo.celulas_mapa[5 * colunas + 3]
        destino = self.jogo.celulas_mapa[5 * colunas + 5]

        custos = self.jogo._custos_movimento(
            origem,
            None,
            {(destino.linha, destino.coluna)},
        )
        caminho = self.jogo._caminho_movimento(origem, destino, 10)

        self.assertNotIn(parede, custos)
        self.assertTrue(caminho)
        self.assertNotIn(
            parede,
            {(celula.linha, celula.coluna) for celula in caminho},
        )
        self.assertFalse(self.jogo._celula_livre(*parede))

    def test_wall_barrier_cannot_be_crossed(self) -> None:
        colunas = self.jogo.colunas_mapa
        self.jogo.mapa_jogo.grid_atributos = [
            "campo"
        ] * (colunas * self.jogo.linhas_mapa)
        self.jogo.mapa_jogo.grid_cartas = [
            ""
        ] * (colunas * self.jogo.linhas_mapa)
        for coluna in range(colunas):
            self.jogo.mapa_jogo.grid_atributos[5 * colunas + coluna] = "parede"
        origem = self.jogo.celulas_mapa[4 * colunas]

        custos = self.jogo._custos_movimento(
            origem,
            None,
            {(6, 0)},
        )

        self.assertNotIn((6, 0), custos)

    def test_movement_reach_uses_orthogonal_and_diagonal_costs(self) -> None:
        origem = self.ocupar_celula(2, 3, "carta")

        alcançaveis = self.jogo._celulas_alcancaveis_movimento(origem, 2)

        esperadas = {
            (linha, coluna)
            for linha in range(1, 4)
            for coluna in range(2, 5)
            if (linha, coluna) != (2, 3)
        } | {(2, 1), (2, 5), (0, 3), (4, 3)}
        self.assertEqual(alcançaveis, esperadas)
        self.assertNotIn((1, 5), alcançaveis)

    def test_slow_terrain_requires_one_and_a_half_orthogonal_movement(self) -> None:
        colunas = self.jogo.colunas_mapa
        self.jogo.mapa_jogo.grid_atributos = [
            "campo"
        ] * (colunas * self.jogo.linhas_mapa)
        origem = self.jogo.celulas_mapa[5 * colunas + 5]
        self.jogo.mapa_jogo.grid_atributos[5 * colunas + 6] = "terreno_lento"
        self.jogo.mapa_jogo.grid_atributos[5 * colunas + 7] = "campo"

        com_dois_movimentos = self.jogo._custos_movimento(origem, 2)
        com_tres_movimentos = self.jogo._custos_movimento(origem, 3)

        self.assertEqual(com_dois_movimentos[(5, 6)], 1.5)
        self.assertNotIn((5, 7), com_dois_movimentos)
        self.assertEqual(com_tres_movimentos[(5, 7)], 2.5)

    def test_diagonal_cost_is_two_on_normal_and_three_on_slow_terrain(
        self,
    ) -> None:
        colunas = self.jogo.colunas_mapa
        self.jogo.mapa_jogo.grid_atributos = [
            "campo"
        ] * (colunas * self.jogo.linhas_mapa)
        origem = self.jogo.celulas_mapa[5 * colunas + 5]
        self.jogo.mapa_jogo.grid_atributos[5 * colunas + 6] = (
            "terreno_lento"
        )
        self.jogo.mapa_jogo.grid_atributos[6 * colunas + 6] = (
            "terreno_lento"
        )
        self.jogo.mapa_jogo.grid_atributos[6 * colunas + 5] = "parede"
        celula_normal = (4, 6)

        custos_dois = self.jogo._custos_movimento(origem, 2)
        custos_tres = self.jogo._custos_movimento(origem, 3)

        self.assertEqual(custos_dois[celula_normal], 2)
        self.assertNotIn((6, 6), custos_dois)
        self.assertEqual(custos_tres[(6, 6)], 3)

    def test_opponent_route_and_advance_use_entered_terrain_costs(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        colunas = self.jogo.colunas_mapa
        self.jogo.mapa_jogo.grid_atributos = [
            "parede"
        ] * (colunas * self.jogo.linhas_mapa)
        self.jogo.mapa_jogo.grid_cartas = [
            ""
        ] * (colunas * self.jogo.linhas_mapa)
        for coluna in range(5, 10):
            self.jogo.mapa_jogo.grid_atributos[5 * colunas + coluna] = (
                "campo"
            )
        self.jogo.mapa_jogo.grid_atributos[5 * colunas + 8] = (
            "terreno_lento"
        )
        attacker = invocação(
            0, 0, (1, 1), hp=8, movimento=3, ataque=1, defesa=0,
            nomeDaCarta="Atacante",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=0, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(
            attacker,
            5,
            5,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(
            target,
            5,
            9,
            self.jogo.invocacoes_jogador,
        )

        self.assertEqual(self.jogo._distancia_rota_legal(attacker, target), 4.5)
        plano = self.jogo._calcular_avanco_oponente(attacker, target)

        self.assertIsNotNone(plano)
        self.assertEqual((plano[0].linha, plano[0].coluna), (5, 7))
        self.assertEqual(plano[1], 2)

        self.jogo.mapa_jogo.grid_atributos[5 * colunas + 6] = "parede"

        self.assertEqual(
            self.jogo._distancia_rota_legal(attacker, target),
            math.inf,
        )
        self.assertIsNone(self.jogo._calcular_avanco_oponente(attacker, target))

    def test_opponent_advance_finds_an_alternative_route_around_a_wall(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        attacker = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Atacante",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=0, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(
            attacker,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(
            target,
            10,
            14,
            self.jogo.invocacoes_jogador,
        )
        self.jogo.mapa_jogo.grid_atributos[
            10 * self.jogo.colunas_mapa + 11
        ] = "parede"

        self.assertTrue(math.isfinite(self.jogo._distancia_rota_legal(attacker, target)))
        plano = self.jogo._calcular_avanco_oponente(attacker, target)

        self.assertIsNotNone(plano)
        self.assertNotEqual((plano[0].linha, plano[0].coluna), (10, 11))

    def test_route_costs_support_other_origins_and_occupied_terminal_cells(self) -> None:
        colunas = self.jogo.colunas_mapa
        self.jogo.mapa_jogo.grid_atributos = [
            "agua"
        ] * (colunas * self.jogo.linhas_mapa)
        self.jogo.mapa_jogo.grid_cartas = [
            ""
        ] * (colunas * self.jogo.linhas_mapa)
        for coluna in range(3, 7):
            self.jogo.mapa_jogo.grid_atributos[5 * colunas + coluna] = "campo"

        origem = self.ocupar_celula(5, 3, "feiticeiro oponente")
        destino = self.ocupar_celula(5, 5, "alvo")

        custos = self.jogo._custos_movimento(
            origem,
            None,
            {(destino.linha, destino.coluna)},
        )

        self.assertEqual(custos[(origem.linha, origem.coluna)], 0)
        self.assertEqual(custos[(destino.linha, destino.coluna)], 2)
        self.assertNotIn((5, 6), custos)

    def test_opponent_advance_makes_partial_progress_toward_attack_cell(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        atacante = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Avançante",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        origem = self.adicionar_invocacao(
            atacante,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(alvo, 10, 16, self.jogo.invocacoes_jogador)
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        celulas_ataque = self.jogo._celulas_ataque_alvo(alvo)
        coordenadas_ataque = {
            (celula.linha, celula.coluna) for celula in celulas_ataque
        }
        distancia_inicial = min(
            self.jogo._custos_movimento(
                origem,
                None,
                coordenadas_ataque,
            )[coordenadas]
            for coordenadas in coordenadas_ataque
        )

        plano = self.jogo._calcular_avanco_oponente(atacante, alvo)

        self.assertIsNotNone(plano)
        destino, movimentos_restantes = plano
        distancia_restante = min(
            self.jogo._custos_movimento(
                destino,
                None,
                coordenadas_ataque,
            )[coordenadas]
            for coordenadas in coordenadas_ataque
        )
        self.assertLess(distancia_restante, distancia_inicial)
        self.assertGreater(
            abs(destino.linha - 10) + abs(destino.coluna - 16),
            1,
        )
        self.assertEqual(movimentos_restantes, distancia_inicial)

    def test_opponent_advance_is_rejected_when_no_move_reduces_distance(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        atacante = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Preso",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(
            atacante,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(alvo, 10, 16, self.jogo.invocacoes_jogador)
        for linha in range(9, 12):
            for coluna in range(9, 12):
                if (linha, coluna) != (10, 10):
                    self.jogo.mapa_jogo.grid_atributos[
                        linha * self.jogo.colunas_mapa + coluna
                    ] = "agua"

        self.assertIsNone(self.jogo._calcular_avanco_oponente(atacante, alvo))
        indice_origem = 10 * self.jogo.colunas_mapa + 10
        self.jogo.energia_oponente.energia_atual = 5
        self.jogo._executar_avanco_oponente(atacante, alvo)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 5)
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice_origem], atacante)

    def test_opponent_advance_is_rejected_when_attack_cells_are_blocked(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        atacante = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Atacante",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(
            atacante,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(alvo, 10, 16, self.jogo.invocacoes_jogador)
        for linha, coluna in ((9, 16), (11, 16), (10, 15), (10, 17)):
            self.ocupar_celula(linha, coluna, "bloqueio")

        self.assertIsNone(self.jogo._calcular_avanco_oponente(atacante, alvo))
        self.jogo.energia_oponente.energia_atual = 5
        self.jogo._executar_avanco_oponente(atacante, alvo)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 5)

    def test_opponent_advance_revalidates_destination_after_field_changes(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        atacante = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Avançante",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(
            atacante,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(alvo, 10, 16, self.jogo.invocacoes_jogador)
        self.jogo.alvos_observados_oponente[atacante] = alvo

        primeiro_plano = self.jogo._calcular_avanco_oponente(atacante, alvo)
        self.assertIsNotNone(primeiro_plano)
        primeiro_destino = primeiro_plano[0]
        self.jogo.mapa_jogo.grid_cartas[
            primeiro_destino.linha * self.jogo.colunas_mapa
            + primeiro_destino.coluna
        ] = "obstaculo"

        segundo_plano = self.jogo._calcular_avanco_oponente(atacante, alvo)

        self.assertIsNotNone(segundo_plano)
        self.assertNotEqual(segundo_plano[0], primeiro_destino)
        self.assertIs(
            self.jogo._obter_alvo_observado_oponente(atacante),
            alvo,
        )

    def test_movement_path_is_blocked_by_water_or_occupied_cells(self) -> None:
        origem = self.ocupar_celula(2, 2, "carta")
        obstaculo_indice = 2 * self.jogo.colunas_mapa + 3
        destino = (2, 4)

        for terreno, ocupante in (("agua", ""), ("campo", "bloqueio")):
            with self.subTest(terreno=terreno, ocupante=ocupante):
                self.jogo.mapa_jogo.grid_atributos = ["campo"] * (
                    self.jogo.colunas_mapa * self.jogo.linhas_mapa
                )
                self.jogo.mapa_jogo.grid_cartas = [""] * (
                    self.jogo.colunas_mapa * self.jogo.linhas_mapa
                )
                self.jogo.mapa_jogo.grid_cartas[
                    2 * self.jogo.colunas_mapa + 2
                ] = "carta"
                self.jogo.mapa_jogo.grid_atributos[obstaculo_indice] = terreno
                self.jogo.mapa_jogo.grid_cartas[obstaculo_indice] = ocupante

                alcançaveis = self.jogo._celulas_alcancaveis_movimento(origem, 2)

                self.assertNotIn(destino, alcançaveis)

    def test_movement_can_route_around_an_obstacle_within_budget(self) -> None:
        origem = self.ocupar_celula(2, 2, "carta")
        self.ocupar_celula(2, 3)

        alcançaveis = self.jogo._celulas_alcancaveis_movimento(origem, 4)

        self.assertIn((2, 4), alcançaveis)
        self.assertNotIn((2, 3), alcançaveis)

    def test_diagonal_movement_requires_at_least_one_open_corner_cell(self) -> None:
        origem = self.ocupar_celula(2, 2, "carta")
        self.ocupar_celula(1, 2)
        self.ocupar_celula(2, 3)

        alcançaveis = self.jogo._celulas_alcancaveis_movimento(origem, 2)
        self.assertNotIn((1, 3), alcançaveis)

        self.jogo.mapa_jogo.grid_cartas[1 * self.jogo.colunas_mapa + 2] = ""
        alcançaveis = self.jogo._celulas_alcancaveis_movimento(origem, 2)
        self.assertIn((1, 3), alcançaveis)

    def test_wizard_cell_blocks_movement_paths_and_destinations(self) -> None:
        origem = self.ocupar_celula(2, 2, "carta")
        self.jogo.posicao_feiticeira = self.jogo.celulas_mapa[
            2 * self.jogo.colunas_mapa + 3
        ]

        alcançaveis = self.jogo._celulas_alcancaveis_movimento(origem, 2)

        self.assertNotIn((2, 3), alcançaveis)
        self.assertNotIn((2, 4), alcançaveis)

    def test_movement_highlights_only_reachable_free_destinations(self) -> None:
        carta, origem = self.posicionar_invocacao_no_campo()
        feiticeira = self.jogo.posicao_feiticeira
        if feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")
        indice_ocupado = (
            origem.linha * self.jogo.colunas_mapa + origem.coluna + 1
        )
        self.jogo.mapa_jogo.grid_cartas[indice_ocupado] = "ocupada"
        self.jogo.processar_tecla(pygame.K_RETURN)

        tela = pygame.Surface(self.jogo.tamanho_tela)
        self.jogo.desenhar(tela)
        celula_valida = self.jogo.celulas_mapa[
            (origem.linha - 1) * self.jogo.colunas_mapa + origem.coluna
        ]
        celula_ocupada = self.jogo.celulas_mapa[indice_ocupado]

        def cor_interior(celula: celula_mapa) -> tuple[int, int, int]:
            ponto = (
                celula.x + celula.tamanho[0] * 3 // 4,
                celula.y + celula.tamanho[1] * 3 // 4,
            )
            return tuple(tela.get_at(ponto)[:3])

        celula_normal = origem
        cor_normal = cor_interior(celula_normal)
        self.assertNotEqual(cor_interior(celula_valida), cor_normal)
        self.assertEqual(cor_interior(celula_ocupada), cor_normal)
        self.assertEqual(cor_interior(feiticeira), cor_normal)
        self.assertEqual(cor_interior(origem), cor_normal)
        self.assertIn(carta, self.jogo.mapa_jogo.grid_cartas)

    def test_confirming_movement_moves_card_and_spends_energy_only_for_valid_destination(
        self,
    ) -> None:
        carta, origem = self.posicionar_invocacao_no_campo()
        indice_origem = origem.linha * self.jogo.colunas_mapa + origem.coluna
        indice_ocupado = indice_origem + 1
        self.jogo.mapa_jogo.grid_cartas[indice_ocupado] = "ocupada"
        energia = self.jogo.energia_jogador.energia_atual

        self.jogo.processar_tecla(pygame.K_RETURN)
        celula_ocupada = self.jogo.celulas_mapa[indice_ocupado]
        self.assertFalse(
            self.jogo._confirmar_movimento(carta, origem, celula_ocupada)
        )
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice_origem], carta)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)

        self.jogo.processar_tecla(pygame.K_RETURN)
        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoPosicionamentoInvocacao_modulo,
        )
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)
        self.jogo.processar_tecla(pygame.K_w)
        destino = self.jogo.selecao_atual
        self.assertIsInstance(destino, celula_mapa)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)

        self.jogo.processar_tecla(pygame.K_RETURN)

        indice_destino = destino.linha * self.jogo.colunas_mapa + destino.coluna
        self.assertEqual(self.jogo.mapa_jogo.grid_cartas[indice_origem], "")
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice_destino], carta)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia - 1)
        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)

    def test_enter_on_movable_field_card_starts_placement_without_energy_cost(self) -> None:
        carta, origem = self.posicionar_invocacao_no_campo()
        energia = self.jogo.energia_jogador.energia_atual

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoPosicionamentoInvocacao_modulo,
        )
        self.assertEqual(self.jogo.estado_atual.operacao, "movimento")
        self.assertIs(self.jogo.estado_atual.carta, carta)
        self.assertIs(self.jogo.estado_atual.celula_origem, origem)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)

    def test_player_cannot_start_or_confirm_movement_of_opponent_invocation(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta_oponente = invocação(
            0,
            0,
            (1, 1),
            hp=8,
            movimento=3,
            ataque=2,
            defesa=1,
            nomeDaCarta="Invocação do oponente",
        )
        origem = self.adicionar_invocacao(
            carta_oponente,
            19,
            15,
            self.jogo.invocacoes_oponente,
        )
        destino = self.jogo.celulas_mapa[19 * self.jogo.colunas_mapa + 16]
        indice_origem = origem.linha * self.jogo.colunas_mapa + origem.coluna
        indice_destino = destino.linha * self.jogo.colunas_mapa + destino.coluna
        energia = self.jogo.energia_jogador.energia_atual
        self.jogo.foco_ui = False
        self.jogo._selecionar(origem)

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice_origem], carta_oponente)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)
        self.assertFalse(
            self.jogo._confirmar_movimento(
                carta_oponente,
                origem,
                destino,
            )
        )
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice_origem], carta_oponente)
        self.assertEqual(self.jogo.mapa_jogo.grid_cartas[indice_destino], "")
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)

    def test_zero_movement_or_insufficient_energy_cannot_start_movement(self) -> None:
        for movimento, energia_atual in ((0, 2), (3, 0)):
            with self.subTest(movimento=movimento, energia=energia_atual):
                self.jogo = interface(observador_audio=Mock())
                self.jogo.processar_tecla(pygame.K_RETURN)
                _, origem = self.posicionar_invocacao_no_campo(movimento)
                self.jogo.energia_jogador.energia_atual = energia_atual

                self.jogo.processar_tecla(pygame.K_RETURN)

                self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
                self.assertIs(self.jogo.selecao_atual, origem)
                self.assertEqual(
                    self.jogo.energia_jogador.energia_atual,
                    energia_atual,
                )

    def test_escape_cancels_movement_and_restores_original_selection(self) -> None:
        carta, origem = self.posicionar_invocacao_no_campo()
        indice_origem = origem.linha * self.jogo.colunas_mapa + origem.coluna
        energia = self.jogo.energia_jogador.energia_atual
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.processar_tecla(pygame.K_w)
        self.assertIsNot(self.jogo.selecao_atual, origem)

        self.jogo.processar_tecla(pygame.K_ESCAPE)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIs(self.jogo.selecao_atual, origem)
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice_origem], carta)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, energia)

    def test_enter_on_hand_card_starts_invocation_placement(self) -> None:
        carta = self.iniciar_posicionamento_invocacao()

        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoPosicionamentoInvocacao_modulo,
        )
        self.assertIsInstance(self.jogo.selecao_atual, celula_mapa)
        self.assertIn(carta, self.jogo.mao_jogador.cartas)
        self.assertIn(carta, self.jogo.itens_selecionaveis)

    def test_invocation_placement_navigation_stays_in_wizard_area(self) -> None:
        self.iniciar_posicionamento_invocacao()
        feiticeira = self.jogo.posicao_feiticeira
        if feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")

        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha - 1, feiticeira.coluna),
        )
        self.jogo.processar_tecla(pygame.K_s)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha + 1, feiticeira.coluna),
        )
        self.jogo.processar_tecla(pygame.K_w)
        self.jogo.processar_tecla(pygame.K_w)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha - 1, feiticeira.coluna),
        )
        self.jogo.processar_tecla(pygame.K_w)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha - 1, feiticeira.coluna),
        )

    def test_invocation_navigation_skips_wizard_cell_to_next_valid_cell(self) -> None:
        self.iniciar_posicionamento_invocacao()
        feiticeira = self.jogo.posicao_feiticeira
        if feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")

        self.jogo._selecionar(
            self.jogo.celulas_mapa[
                (feiticeira.linha - 1) * self.jogo.colunas_mapa
                + feiticeira.coluna
            ]
        )
        self.jogo.processar_tecla(pygame.K_s)

        self.assertIsNot(self.jogo.selecao_atual, feiticeira)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha + 1, feiticeira.coluna),
        )
        self.assertFalse(
            self.jogo._celula_valida_invocacao(feiticeira.linha, feiticeira.coluna)
        )

    def test_escape_cancels_invocation_placement_without_consuming_card(self) -> None:
        carta = self.iniciar_posicionamento_invocacao()
        self.jogo.processar_tecla(pygame.K_ESCAPE)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIsInstance(self.jogo.selecao_atual, celula_mapa)
        self.assertFalse(self.jogo.ui_visivel)
        self.assertIn(carta, self.jogo.mao_jogador.cartas)
        self.assertIn(carta, self.jogo.itens_selecionaveis)
        self.assertEqual(self.contar_invocacoes_de_cartas_em_campo(), 0)
        self.jogo.processar_tecla(pygame.K_TAB)
        self.assertIs(self.jogo.selecao_atual, carta)

    def test_invalid_invocation_cell_does_not_consume_card(self) -> None:
        carta = self.iniciar_posicionamento_invocacao()
        feiticeira = self.jogo.posicao_feiticeira
        if feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")

        self.jogo._selecionar(feiticeira)
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoPosicionamentoInvocacao_modulo,
        )
        self.assertIn(carta, self.jogo.mao_jogador.cartas)
        self.assertIn(carta, self.jogo.itens_selecionaveis)
        self.assertEqual(self.contar_invocacoes_de_cartas_em_campo(), 0)

    def test_valid_invocation_cell_places_and_consumes_card(self) -> None:
        carta = self.iniciar_posicionamento_invocacao()
        celula = self.jogo.selecao_atual
        self.assertIsInstance(celula, celula_mapa)
        indice = celula.linha * self.jogo.colunas_mapa + celula.coluna

        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIs(self.jogo.mapa_jogo.grid_cartas[indice], carta)
        self.assertNotIn(carta, self.jogo.mao_jogador.cartas)
        self.assertNotIn(carta, self.jogo.itens_selecionaveis)
        self.assertEqual(self.contar_invocacoes_de_cartas_em_campo(), 1)

    def test_invocation_placement_highlights_only_valid_cells(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        feiticeira = self.jogo.posicao_feiticeira
        if feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")

        indice_agua = (feiticeira.linha - 1) * self.jogo.colunas_mapa + feiticeira.coluna + 1
        indice_ocupada = feiticeira.linha * self.jogo.colunas_mapa + feiticeira.coluna + 1
        self.jogo.mapa_jogo.grid_atributos[indice_agua] = "agua"
        self.jogo.mapa_jogo.grid_cartas[indice_ocupada] = "ocupada"
        carta = self.jogo.mao_jogador.cartas[0]
        self.jogo._selecionar(carta)
        self.jogo.processar_tecla(pygame.K_RETURN)

        tela = pygame.Surface(self.jogo.tamanho_tela)
        self.jogo.desenhar(tela)
        celula_valida = self.jogo.celulas_mapa[
            (feiticeira.linha - 1) * self.jogo.colunas_mapa + feiticeira.coluna
        ]
        celula_agua = self.jogo.celulas_mapa[indice_agua]
        celula_ocupada = self.jogo.celulas_mapa[indice_ocupada]
        celula_feiticeira = feiticeira

        def cor_interior(celula: celula_mapa) -> tuple[int, int, int]:
            ponto = (
                celula.x + celula.tamanho[0] * 3 // 4,
                celula.y + celula.tamanho[1] * 3 // 4,
            )
            return tuple(tela.get_at(ponto)[:3])

        cor_normal = cor_interior(
            self.jogo.celulas_mapa[
                (feiticeira.linha - 3) * self.jogo.colunas_mapa
                + feiticeira.coluna
                + 5
            ]
        )
        self.assertNotEqual(cor_interior(celula_valida), cor_normal)
        self.assertEqual(cor_interior(celula_agua), cor_normal)
        self.assertEqual(cor_interior(celula_ocupada), cor_normal)
        self.assertEqual(cor_interior(celula_feiticeira), cor_normal)
        self.assertNotEqual(
            tuple(tela.get_at((celula_valida.x + 1, celula_valida.y + 1))[:3]),
            cor_interior(celula_valida),
        )

    def test_placed_invocation_draws_compact_attributes_inside_its_cell(self) -> None:
        carta = self.iniciar_posicionamento_invocacao()
        celula = self.jogo.selecao_atual
        self.assertIsInstance(celula, celula_mapa)
        self.jogo.processar_tecla(pygame.K_RETURN)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.desenhar(tela)

        dados_carta = (
            carta.nomeDaCarta,
            f"ATK {carta.ataque}",
            f"HP {carta.hp_atual}",
        )
        chamadas_na_celula = [
            chamada
            for chamada in draw_text.call_args_list
            if chamada.args[1] in dados_carta
            and celula.x <= chamada.args[2] < celula.x + celula.tamanho[0]
            and celula.y <= chamada.args[3] < celula.y + celula.tamanho[1]
        ]
        textos_desenhados = {chamada.args[1] for chamada in chamadas_na_celula}
        self.assertEqual(textos_desenhados, set(dados_carta))

        chamadas = {chamada.args[1]: chamada for chamada in chamadas_na_celula}
        margem = round(self.jogo.tamanho_tela[0] * 0.004)
        chamada_nome = chamadas[carta.nomeDaCarta]
        self.assertAlmostEqual(
            chamada_nome.args[2],
            celula.x + celula.tamanho[0] / 2,
        )
        self.assertEqual(chamada_nome.kwargs["alinhamento"], "centro")
        chamada_ataque = chamadas[f"ATK {carta.ataque}"]
        chamada_vida = chamadas[f"HP {carta.hp_atual}"]
        self.assertEqual(chamada_ataque.args[2], celula.x + margem)
        self.assertEqual(
            chamada_vida.args[2],
            celula.x + celula.tamanho[0] - margem,
        )
        self.assertEqual(chamada_ataque.args[3], chamada_vida.args[3])
        self.assertEqual(chamada_vida.kwargs["alinhamento"], "direita")

    def test_card_hud_draws_all_attributes_and_player_outline(self) -> None:
        carta = invocação(
            0,
            0,
            (1, 1),
            hp=12,
            movimento=3,
            ataque=5,
            defesa=2,
            nomeDaCarta="Guardião",
        )
        retangulo = pygame.Rect(10, 20, 228, 330)
        tela = pygame.Surface((300, 400))

        with (
            patch.object(self.jogo.componente_texto, "desenhar") as draw_text,
            patch(
                "src.componentes_interface.pygame.draw.rect",
                wraps=pygame.draw.rect,
            ) as draw_rect,
        ):
            self.jogo.componente_carta_hud.desenhar(
                tela,
                carta,
                retangulo,
                "jogador",
            )

        textos = [chamada.args[1] for chamada in draw_text.call_args_list]
        self.assertEqual(
            set(textos),
            {
                "Guardião",
                "ATK 5",
                "HP 12",
                "MOV 3",
                "DEF 2",
            },
        )
        chamada_nome = next(
            chamada
            for chamada in draw_text.call_args_list
            if chamada.args[1] == "Guardião"
        )
        self.assertEqual(chamada_nome.kwargs["alinhamento"], "centro")
        self.assertEqual(
            draw_rect.call_args_list[1].args[1],
            (0, 255, 0),
        )

    def test_movement_hud_uses_triple_size_and_hides_after_finishing(self) -> None:
        for tecla_final in (pygame.K_ESCAPE, pygame.K_RETURN):
            with self.subTest(tecla_final=tecla_final):
                self.setUp()
                carta, origem = self.posicionar_invocacao_no_campo()
                self.jogo._selecionar(origem)
                self.jogo.processar_tecla(pygame.K_RETURN)
                tela = pygame.Surface(self.jogo.tamanho_tela)

                with patch.object(
                    self.jogo.componente_carta_hud,
                    "desenhar",
                ) as draw_hud:
                    self.jogo.desenhar(tela)

                draw_hud.assert_called_once()
                _, carta_desenhada, retangulo, equipe = (
                    draw_hud.call_args.args
                )
                self.assertIs(carta_desenhada, carta)
                self.assertEqual(
                    retangulo.size,
                    tuple(
                        dimensao * 3
                        for dimensao in self.jogo._tamanho_carta_padrao_jogador()
                    ),
                )
                self.assertEqual(equipe, "jogador")

                if tecla_final == pygame.K_RETURN:
                    destino = next(
                        celula
                        for celula in self.jogo.celulas_mapa
                        if (
                            celula.linha,
                            celula.coluna,
                        )
                        in self.jogo._celulas_alcancaveis_movimento(
                            origem,
                            carta.movimento,
                        )
                    )
                    self.jogo._selecionar(destino)
                self.jogo.processar_tecla(tecla_final)

                with patch.object(
                    self.jogo.componente_carta_hud,
                    "desenhar",
                ) as draw_hud:
                    self.jogo.desenhar(tela)

                draw_hud.assert_not_called()

    def test_battle_hud_orders_cards_by_owner_and_tracks_current_health(self) -> None:
        jogador = invocação(
            0,
            0,
            (1, 1),
            hp=12,
            movimento=2,
            ataque=4,
            defesa=1,
            nomeDaCarta="Aliada",
        )
        oponente = invocação(
            0,
            0,
            (1, 1),
            hp=10,
            movimento=1,
            ataque=5,
            defesa=2,
            nomeDaCarta="Inimiga",
        )
        jogador.hp_atual = 7
        oponente.hp_atual = 3
        self.jogo.invocacoes_jogador.add(jogador)
        self.jogo.invocacoes_oponente.add(oponente)
        self.jogo.batalha_atacante = oponente
        self.jogo.batalha_receptor = jogador
        estado = EstadoBatalha_modulo("oponente")
        self.jogo.estado_atual = estado
        tela = pygame.Surface(self.jogo.tamanho_tela)

        for fase in ("preparacao", "ataque", "contra_ataque", "observacao"):
            with self.subTest(fase=fase):
                estado.fase = fase
                with (
                    patch.object(
                        self.jogo.componente_carta_hud,
                        "desenhar",
                        wraps=self.jogo.componente_carta_hud.desenhar,
                    ) as draw_hud,
                    patch.object(
                        self.jogo.componente_texto,
                        "desenhar",
                    ) as draw_text,
                ):
                    self.jogo.desenhar(tela)

                if fase in ("ataque", "contra_ataque"):
                    self.assertEqual(draw_hud.call_count, 2)
                    chamada_jogador, chamada_oponente = (
                        draw_hud.call_args_list
                    )
                    self.assertIs(chamada_jogador.args[1], jogador)
                    self.assertIs(chamada_oponente.args[1], oponente)
                    self.assertLess(
                        chamada_jogador.args[2].x,
                        chamada_oponente.args[2].x,
                    )
                    self.assertEqual(chamada_jogador.args[3], "jogador")
                    self.assertEqual(chamada_oponente.args[3], "oponente")
                    textos = [
                        chamada.args[1]
                        for chamada in draw_text.call_args_list
                    ]
                    self.assertIn("HP 7", textos)
                    self.assertIn("HP 3", textos)
                else:
                    draw_hud.assert_not_called()

    def test_battle_hud_uses_opponent_outline(self) -> None:
        carta = invocação(
            0,
            0,
            (1, 1),
            hp=8,
            movimento=1,
            ataque=2,
            defesa=3,
            nomeDaCarta="Inimiga",
        )
        with patch(
            "src.componentes_interface.pygame.draw.rect",
            wraps=pygame.draw.rect,
        ) as draw_rect:
            self.jogo.componente_carta_hud.desenhar(
                pygame.Surface((300, 400)),
                carta,
                pygame.Rect(10, 20, 228, 330),
                "oponente",
            )

        self.assertEqual(draw_rect.call_args_list[1].args[1], (255, 0, 0))

    def test_strategy_states_use_the_configured_distributions_and_limits(self) -> None:
        for strategy_type, invocation_weights in (
            (EstadoEstrategiaNeutra, (50, 25, 25)),
            (EstadoEstrategiaDefensiva, (30, 55, 15)),
            (EstadoEstrategiaOfensiva, (40, 35, 25)),
        ):
            with self.subTest(strategy=strategy_type.__name__):
                strategy = strategy_type()
                with patch(
                    "src.estados_interface.random.choices",
                    return_value=[3],
                ) as choose:
                    quantidade = strategy.sortear_quantidade_invocacoes(4, 1)
                self.assertEqual(quantidade, 3)
                choose.assert_called_once_with(
                    (2, 3, 1),
                    weights=invocation_weights,
                )

                with patch(
                    "src.estados_interface.random.choice",
                    return_value=1,
                ) as choose:
                    self.assertEqual(
                        strategy.sortear_quantidade_invocacoes(
                            4,
                            strategy.limite_combatentes + 1,
                        ),
                        1,
                    )
                choose.assert_called_once_with((0, 1))

    def test_strategy_states_calculate_infantry_limits(self) -> None:
        self.assertEqual(
            EstadoEstrategiaDefensiva().calcular_limite_infantaria(8),
            4,
        )
        self.assertEqual(
            EstadoEstrategiaNeutra().calcular_limite_infantaria(8),
            6,
        )
        self.assertEqual(
            EstadoEstrategiaOfensiva().calcular_limite_infantaria(8),
            6,
        )
        self.assertEqual(
            EstadoEstrategiaOfensiva().calcular_limite_infantaria(2),
            0,
        )

    def test_strategy_energy_budgets_use_configured_ranges_and_weights(
        self,
    ) -> None:
        for strategy_type, base_weights, high_options, high_weights in (
            (
                    EstadoEstrategiaNeutra,
                    (25, 25, 25, 25),
                    (5, 6, 7, 8, 9),
                    (20, 20, 20, 20, 20),
            ),
            (
                    EstadoEstrategiaDefensiva,
                    (20, 20, 30, 30),
                    (4, 5, 6, 7),
                    (20, 20, 30, 30),
            ),
            (
                    EstadoEstrategiaOfensiva,
                    (20, 20, 30, 30),
                    (6, 7, 8, 9, 10),
                    (20, 20, 20, 20, 20),
            ),
        ):
            with self.subTest(strategy=strategy_type.__name__):
                    strategy = strategy_type()
                    for energy, options, weights, expected in (
                        (5, (2, 3, 4, 5), base_weights, 5),
                        (8, (4, 5, 6, 7), base_weights, 7),
                        (9, high_options, high_weights, high_options[-1]),
                        (10, high_options, high_weights, high_options[-1]),
                        (11, high_options, high_weights, high_options[-1]),
                        (12, high_options, high_weights, high_options[-1]),
                    ):
                        with self.subTest(energy=energy):
                            with patch(
                                "src.estados_interface.random.choices",
                                return_value=[options[-1]],
                            ) as choose:
                                esperado_limitado = min(expected, energy)
                                self.assertEqual(
                                    strategy.sortear_orcamento_energia(energy),
                                    esperado_limitado,
                                )
                            choose.assert_called_once_with(
                                options,
                                weights=weights,
                            )

    def test_strategy_energy_budget_is_capped_by_available_energy(self) -> None:
        strategy = EstadoEstrategiaNeutra()
        with patch(
            "src.estados_interface.random.choices",
            return_value=[5],
        ) as choose:
            self.assertEqual(strategy.sortear_orcamento_energia(1), 1)
        choose.assert_called_once_with(
            (2, 3, 4, 5),
            weights=(25, 25, 25, 25),
        )

        with patch("src.estados_interface.random.choices") as choose:
            self.assertEqual(strategy.sortear_orcamento_energia(0), 0)
        choose.assert_not_called()

        for energy in (11, 12):
            with self.subTest(energy=energy):
                for strategy_type in (
                    EstadoEstrategiaNeutra,
                    EstadoEstrategiaDefensiva,
                    EstadoEstrategiaOfensiva,
                ):
                    strategy = strategy_type()
                    budget = strategy.sortear_orcamento_energia(energy)
                    self.assertLessEqual(budget, energy)

    def test_opponent_tactical_groups_preserve_roles_and_follow_strategy(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        coordenadas = (
            (15, 8),
            (15, 10),
            (15, 12),
            (16, 8),
            (16, 10),
            (16, 12),
            (3, 19),
        )
        unidades = []
        for linha, coluna in coordenadas:
            unidade = invocação(
                0,
                0,
                (1, 1),
                hp=8,
                movimento=2,
                ataque=1,
                defesa=0,
                nomeDaCarta="Unidade",
            )
            self.adicionar_invocacao(
                unidade,
                linha,
                coluna,
                self.jogo.invocacoes_oponente,
            )
            unidades.append(unidade)

        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo._atualizar_grupos_oponente()

        self.assertEqual(len(self.jogo.infantaria_oponente), 6)
        self.assertEqual(len(self.jogo.defesa_oponente), 1)
        self.assertNotIn(unidades[-1], self.jogo.infantaria_oponente)
        grupo_inicial = set(self.jogo.infantaria_oponente)

        self.jogo._atualizar_grupos_oponente()
        self.assertEqual(self.jogo.infantaria_oponente, grupo_inicial)

        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo._atualizar_grupos_oponente()

        self.assertEqual(len(self.jogo.infantaria_oponente), 4)
        self.assertEqual(len(self.jogo.defesa_oponente), 3)
        self.assertTrue(self.jogo.infantaria_oponente <= grupo_inicial)

    def test_opponent_groups_track_infantry_losses_and_defend_without_cards(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        unidades = []
        for linha, coluna in (
            (15, 8),
            (15, 10),
            (15, 12),
            (16, 8),
            (16, 10),
            (16, 12),
            (3, 19),
        ):
            unidade = invocação(
                0,
                0,
                (1, 1),
                hp=8,
                movimento=2,
                ataque=1,
                defesa=0,
                nomeDaCarta="Unidade",
            )
            self.adicionar_invocacao(
                unidade,
                linha,
                coluna,
                self.jogo.invocacoes_oponente,
            )
            unidades.append(unidade)
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo._atualizar_grupos_oponente()

        baixa = next(iter(self.jogo.infantaria_oponente))
        coordenadas = self.jogo._coordenadas_da_invocacao(baixa)
        indice = coordenadas[0] * self.jogo.colunas_mapa + coordenadas[1]
        self.jogo.mapa_jogo.grid_cartas[indice] = ""
        self.jogo.invocacoes_oponente.remove(baixa)
        self.jogo._atualizar_grupos_oponente()

        self.assertEqual(self.jogo._vagas_infantaria_oponente, 1)
        self.assertNotIn(baixa, self.jogo.infantaria_oponente)
        self.assertEqual(len(self.jogo.infantaria_oponente), 5)

        self.jogo.mao_oponente.cartas.clear()
        self.jogo.baralho_oponente.cartas.clear()
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo._atualizar_grupos_oponente()

        self.assertEqual(len(self.jogo.defesa_oponente), 3)
        self.assertEqual(len(self.jogo.infantaria_oponente), 3)
        self.assertEqual(self.jogo._vagas_infantaria_oponente, 0)

    def test_infantry_closes_legal_route_gaps_larger_than_five(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        frente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Frente",
        )
        retaguarda = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Retaguarda",
        )
        self.adicionar_invocacao(frente, 10, 5, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(
            retaguarda,
            10,
            11,
            self.jogo.invocacoes_oponente,
        )
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 2

        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], retaguarda)
        self.assertIsNone(plano[1])
        self.assertEqual(
            self.jogo._distancia_rota_legal(retaguarda, frente),
            6,
        )

        self.assertTrue(
            self.jogo._executar_movimento_oponente(plano[0], plano[2]),
            (
                plano[2].linha,
                plano[2].coluna,
                self.jogo._coordenadas_da_invocacao(retaguarda),
            ),
        )

        self.assertLessEqual(
            self.jogo._distancia_rota_legal(retaguarda, frente),
            5,
        )

    def test_slow_terrain_counts_toward_the_infantry_formation_limit(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        frente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Frente",
        )
        retaguarda = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Retaguarda",
        )
        self.adicionar_invocacao(frente, 10, 5, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(
            retaguarda,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.jogo.mapa_jogo.grid_atributos[
            10 * self.jogo.colunas_mapa + 7
        ] = "terreno_lento"
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 1

        self.assertEqual(
            self.jogo._distancia_rota_legal(retaguarda, frente),
            5.5,
        )
        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], retaguarda)
        self.assertIsNone(plano[1])

    def test_infantry_at_five_route_cost_does_not_need_formation_movement(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        frente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Frente",
        )
        retaguarda = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Retaguarda",
        )
        self.adicionar_invocacao(frente, 10, 5, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(
            retaguarda,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()

        self.assertEqual(self.jogo._distancia_rota_legal(retaguarda, frente), 5)
        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], frente)
        self.assertIs(plano[1], self.jogo.torre_jogador)

    def test_infantry_prioritizes_target_reachable_in_one_move(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        attacker = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Atacante",
        )
        other = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Outra",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(attacker, 10, 10, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(other, 10, 5, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(target, 10, 12, self.jogo.invocacoes_jogador)
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()

        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], attacker)
        self.assertIs(plano[1], target)

    def test_blocked_attack_route_does_not_count_as_one_move_target(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        attacker = invocação(
            0, 0, (1, 1), hp=8, movimento=3, ataque=1, defesa=0,
            nomeDaCarta="Atacante",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo bloqueado",
        )
        self.adicionar_invocacao(attacker, 10, 10, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(target, 10, 12, self.jogo.invocacoes_jogador)
        for linha, coluna in ((9, 12), (11, 12), (10, 11), (10, 13)):
            self.ocupar_celula(linha, coluna, "bloqueio")
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()

        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIsNot(plano[1], target)

    def test_defense_targets_invocations_within_five_legal_route_points(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        infantry = [
            invocação(
                0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
                nomeDaCarta=f"Infantaria {index}",
            )
            for index in range(4)
        ]
        for unit, (linha, coluna) in zip(
            infantry,
            ((10, 1), (10, 2), (10, 3), (10, 4)),
        ):
            self.adicionar_invocacao(
                unit,
                linha,
                coluna,
                self.jogo.invocacoes_oponente,
            )
        defender = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Defensor",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Ameaça",
        )
        self.adicionar_invocacao(
            defender,
            9,
            9,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(target, 7, 9, self.jogo.invocacoes_jogador)
        for coluna in range(self.jogo.colunas_mapa):
            self.ocupar_celula(14, coluna, "bloqueio")
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo.infantaria_oponente = set(infantry)
        self.jogo.defesa_oponente = {defender}

        self.assertEqual(
            self.jogo._custos_movimento(
                self.jogo.posicao_feiticeira_oponente,
                5,
                {(7, 9)},
            ).get((7, 9)),
            5,
        )
        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], defender)
        self.assertIs(plano[1], target)

    def test_infantry_uses_two_distinct_wizard_advances_with_budget(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        infantry = [
            invocação(
                0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
                nomeDaCarta=f"Infantaria {index}",
            )
            for index in range(2)
        ]
        for unit, position in zip(infantry, ((8, 8), (9, 8))):
            self.adicionar_invocacao(
                unit,
                position[0],
                position[1],
                self.jogo.invocacoes_oponente,
            )
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo._atualizar_grupos_oponente()
        self.jogo.energia_oponente.energia_atual = 2
        self.jogo._fase_acoes_oponente = "avancos"
        self.jogo._movimentos_oponente_restantes = 2
        self.jogo.estado_turno_oponente.acoes_movimento_alocadas = 2

        primeira_acao = self.jogo._proxima_acao_oponente()
        self.assertIsNotNone(primeira_acao)
        primeira_unidade = primeira_acao[0]
        primeira_acao[1]()
        segunda_acao = self.jogo._proxima_acao_oponente()

        self.assertIsNotNone(segunda_acao)
        segunda_unidade = segunda_acao[0]
        self.assertIsNot(primeira_unidade, segunda_unidade)
        segunda_acao[1]()
        self.assertIsNone(self.jogo._proxima_acao_oponente())
        self.assertEqual(
            self.jogo.estado_turno_oponente.unidades_infantaria_priorizadas,
            {primeira_unidade, segunda_unidade},
        )

    def test_single_movement_budget_does_not_override_attack_priority(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        attacker = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Atacante",
        )
        other = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Outra",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(attacker, 10, 10, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(other, 8, 8, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(target, 10, 12, self.jogo.invocacoes_jogador)
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo._atualizar_grupos_oponente()
        self.jogo.estado_turno_oponente.acoes_movimento_alocadas = 1

        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], attacker)
        self.assertIs(plano[1], target)
        self.assertFalse(
            self.jogo.estado_turno_oponente.unidades_infantaria_priorizadas
        )

    def test_one_infantry_unit_does_not_trigger_two_unit_priority(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        attacker = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Atacante",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(attacker, 10, 10, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(target, 10, 12, self.jogo.invocacoes_jogador)
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo._atualizar_grupos_oponente()
        self.jogo.estado_turno_oponente.acoes_movimento_alocadas = 2

        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], attacker)
        self.assertIs(plano[1], target)
        self.assertFalse(
            self.jogo.estado_turno_oponente.unidades_infantaria_priorizadas
        )

    def test_infantry_without_legal_route_is_not_prioritized(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        player_position = self.jogo._coordenadas_da_invocacao(
            self.jogo.torre_jogador,
        )
        opponent_position = self.jogo._coordenadas_da_invocacao(
            self.jogo.torre_oponente,
        )
        self.assertIsNotNone(player_position)
        self.assertIsNotNone(opponent_position)
        wall_row = (player_position[0] + opponent_position[0]) // 2
        unit_row = wall_row - 2
        infantry = [
            invocação(
                0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
                nomeDaCarta=f"Infantaria {index}",
            )
            for index in range(2)
        ]
        for unit, column in zip(
            infantry,
            (player_position[1] - 1, player_position[1] + 1),
        ):
            self.adicionar_invocacao(
                unit,
                unit_row,
                column,
                self.jogo.invocacoes_oponente,
            )
        for column in range(self.jogo.colunas_mapa):
            self.ocupar_celula(wall_row, column, "bloqueio")
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo._atualizar_grupos_oponente()
        self.jogo.estado_turno_oponente.acoes_movimento_alocadas = 2

        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNone(plano)
        self.assertFalse(
            self.jogo.estado_turno_oponente.unidades_infantaria_priorizadas
        )

    def test_unit_reaching_battle_range_cannot_move_again_this_turn(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        unit = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Infantaria",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(unit, 10, 10, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(target, 10, 12, self.jogo.invocacoes_jogador)
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo._atualizar_grupos_oponente()
        self.jogo.energia_oponente.energia_atual = 1

        self.assertTrue(
            self.jogo._executar_movimento_oponente(
                unit,
                self.jogo.celulas_mapa[10 * self.jogo.colunas_mapa + 11],
            )
        )

        self.assertIn(
            unit,
            self.jogo.estado_turno_oponente.unidades_que_alcancaram_batalha,
        )
        self.assertIsNone(self.jogo._proximo_plano_movimento_oponente())

    def test_defense_does_not_chase_targets_outside_its_region(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        infantry = [
            invocação(
                0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
                nomeDaCarta=f"Infantaria {index}",
            )
            for index in range(4)
        ]
        for unit, (linha, coluna) in zip(
            infantry,
            ((10, 1), (10, 2), (10, 3), (10, 4)),
        ):
            self.adicionar_invocacao(
                unit,
                linha,
                coluna,
                self.jogo.invocacoes_oponente,
            )
        defender = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Defensor",
        )
        target = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Ameaça distante",
        )
        self.adicionar_invocacao(
            defender,
            10,
            9,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(target, 8, 9, self.jogo.invocacoes_jogador)
        for coluna in range(self.jogo.colunas_mapa):
            self.ocupar_celula(14, coluna, "bloqueio")
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo.infantaria_oponente = set(infantry)
        self.jogo.defesa_oponente = {defender}

        self.assertEqual(
            self.jogo._custos_movimento(
                self.jogo.posicao_feiticeira_oponente,
                5,
                {(8, 9)},
            ).get((8, 9)),
            None,
        )
        self.assertIsNone(self.jogo._proximo_plano_movimento_oponente())

    def test_multiple_infantry_losses_assign_separate_reserves(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        units = [
            invocação(
                0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
                nomeDaCarta=f"Unidade {index}",
            )
            for index in range(6)
        ]
        positions = (
            (12, 5),
            (12, 6),
            (12, 7),
            (12, 8),
            (11, 8),
            (12, 14),
        )
        for unit, (linha, coluna) in zip(units, positions):
            self.adicionar_invocacao(
                unit,
                linha,
                coluna,
                self.jogo.invocacoes_oponente,
            )
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo.infantaria_oponente = set(units[:4])
        self.jogo.defesa_oponente = set(units[4:])

        for baixa in units[2:4]:
            coordenadas = self.jogo._coordenadas_da_invocacao(baixa)
            indice = coordenadas[0] * self.jogo.colunas_mapa + coordenadas[1]
            self.jogo.mapa_jogo.grid_cartas[indice] = ""
            self.jogo.invocacoes_oponente.remove(baixa)
        self.jogo._atualizar_grupos_oponente()

        self.assertEqual(self.jogo._vagas_infantaria_oponente, 2)
        self.assertEqual(len(self.jogo._reservas_reposicao_oponente), 2)
        self.assertEqual(
            set(self.jogo._reservas_reposicao_oponente),
            set(units[4:]),
        )

        self.jogo._atualizar_grupos_oponente()

        self.assertEqual(self.jogo._vagas_infantaria_oponente, 1)
        self.assertIn(units[4], self.jogo.infantaria_oponente)
        self.assertIn(units[5], self.jogo._reservas_reposicao_oponente)

    def test_reserved_unit_moves_to_formation_and_replaces_a_casualty(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.usar_terreno_normal_no_teste()
        frente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Frente",
        )
        baixa = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Baixa",
        )
        reserva = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Reserva",
        )
        self.adicionar_invocacao(frente, 12, 5, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(baixa, 12, 6, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(reserva, 12, 12, self.jogo.invocacoes_oponente)
        self.jogo.estrategia_oponente = EstadoEstrategiaDefensiva()
        self.jogo.infantaria_oponente = {frente, baixa}
        self.jogo.defesa_oponente = {reserva}

        coordenadas_baixa = self.jogo._coordenadas_da_invocacao(baixa)
        indice_baixa = (
            coordenadas_baixa[0] * self.jogo.colunas_mapa
            + coordenadas_baixa[1]
        )
        self.jogo.mapa_jogo.grid_cartas[indice_baixa] = ""
        self.jogo.invocacoes_oponente.remove(baixa)
        self.jogo._atualizar_grupos_oponente()
        self.jogo.energia_oponente.energia_atual = 3

        plano = self.jogo._proximo_plano_movimento_oponente()

        self.assertIsNotNone(plano)
        self.assertIs(plano[0], reserva)
        self.assertIsNone(plano[1])
        self.assertTrue(self.jogo._executar_movimento_oponente(plano[0], plano[2]))

        self.assertIn(reserva, self.jogo.infantaria_oponente)
        self.assertNotIn(reserva, self.jogo._reservas_reposicao_oponente)
        self.assertEqual(self.jogo._vagas_infantaria_oponente, 0)
        self.assertLessEqual(
            self.jogo._distancia_rota_legal(reserva, frente),
            5,
        )

    def test_reserve_without_legal_route_does_not_consume_movement(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        frente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Frente",
        )
        reserva = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Reserva",
        )
        self.adicionar_invocacao(frente, 10, 5, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(reserva, 10, 11, self.jogo.invocacoes_oponente)
        for linha in range(self.jogo.linhas_mapa):
            self.ocupar_celula(linha, 8, "bloqueio")
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.infantaria_oponente = {frente}
        self.jogo.defesa_oponente = {reserva}
        self.jogo._vagas_infantaria_oponente = 1
        self.jogo._reservas_reposicao_oponente = [reserva]
        self.jogo._fase_acoes_oponente = "avancos"
        self.jogo._movimentos_oponente_restantes = 1
        self.jogo.energia_oponente.energia_atual = 2
        energia = self.jogo.energia_oponente.energia_atual

        acao = self.jogo._proxima_acao_oponente()

        self.assertIsNone(acao)
        self.assertEqual(self.jogo._movimentos_oponente_restantes, 0)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, energia)
        self.assertEqual(
            self.jogo._distancia_rota_legal(reserva, frente),
            math.inf,
        )

    def test_strategy_allocates_each_energy_by_army_size(self) -> None:
        for strategy_type, expected_saques in (
            (EstadoEstrategiaDefensiva, (3, 2)),
            (EstadoEstrategiaNeutra, (2, 1)),
            (EstadoEstrategiaOfensiva, (2, 1)),
        ):
            for combatants, quantidade_saques in zip(
                (5, 6),
                expected_saques,
            ):
                with self.subTest(
                    strategy=strategy_type.__name__,
                    combatants=combatants,
                ):
                    strategy = strategy_type()
                    with patch(
                        "src.estados_interface.random.random",
                        side_effect=(0.10, 0.45, 0.55, 0.75),
                    ) as roll:
                        self.assertEqual(
                            strategy.sortear_alocacoes_energia(4, combatants),
                            (quantidade_saques, 4 - quantidade_saques),
                        )
                    self.assertEqual(roll.call_count, 4)

    def test_strategy_does_not_roll_allocations_without_energy(self) -> None:
        strategy = EstadoEstrategiaNeutra()
        with patch("src.estados_interface.random.random") as roll:
            self.assertEqual(strategy.sortear_alocacoes_energia(0, 5), (0, 0))
        roll.assert_not_called()

    def test_strategy_target_and_extra_advance_probabilities(self) -> None:
        neutra = EstadoEstrategiaNeutra()
        defensiva = EstadoEstrategiaDefensiva()
        ofensiva = EstadoEstrategiaOfensiva()
        with patch("src.estados_interface.random.random", return_value=0.30):
            self.assertFalse(neutra.sortear_alvo_feiticeira())
            self.assertFalse(defensiva.sortear_alvo_feiticeira())
            self.assertTrue(ofensiva.sortear_alvo_feiticeira())
            self.assertTrue(neutra.sortear_avanco_adicional(1))
            self.assertFalse(defensiva.sortear_avanco_adicional(1))
            self.assertTrue(ofensiva.sortear_avanco_adicional(1))
        with patch("src.estados_interface.random.random", return_value=0.19):
            self.assertTrue(neutra.sortear_avanco_adicional(2))
            self.assertFalse(defensiva.sortear_avanco_adicional(2))
            self.assertTrue(ofensiva.sortear_avanco_adicional(2))

    def test_situation_score_includes_nearby_wizards_and_selects_thresholds(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        for linha, coluna in ((1, 8), (1, 10), (3, 8), (3, 10)):
            self.adicionar_invocacao(
                invocação(
                    0, 0, (1, 1), hp=6, movimento=1, ataque=1, defesa=0,
                    nomeDaCarta="Aliada",
                ),
                linha,
                coluna,
                self.jogo.invocacoes_jogador,
            )

        self.assertEqual(self.jogo._avaliar_situacao_oponente(), 4)
        self.jogo._selecionar_estrategia_oponente()
        self.assertIsInstance(
            self.jogo.estrategia_oponente,
            EstadoEstrategiaNeutra,
        )

        self.adicionar_invocacao(
            invocação(
                0, 0, (1, 1), hp=6, movimento=1, ataque=1, defesa=0,
                nomeDaCarta="Aliada adicional",
            ),
            2,
            11,
            self.jogo.invocacoes_jogador,
        )
        self.assertEqual(self.jogo._avaliar_situacao_oponente(), 5)
        self.jogo._selecionar_estrategia_oponente()
        self.assertIsInstance(
            self.jogo.estrategia_oponente,
            EstadoEstrategiaDefensiva,
        )

    def test_situation_score_recomputes_temporary_wizard_hp_points(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.torre_oponente.hp_atual = 9
        self.jogo.torre_jogador.hp_atual = 10
        self.assertEqual(self.jogo._avaliar_situacao_oponente(), 0)

        self.jogo.torre_jogador.hp_atual = 11
        self.assertEqual(self.jogo._avaliar_situacao_oponente(), 3)
        self.jogo.torre_oponente.hp_atual = 10
        self.assertEqual(self.jogo._avaliar_situacao_oponente(), 0)

        self.jogo.torre_jogador.hp_atual = 10
        self.assertEqual(self.jogo._avaliar_situacao_oponente(), -3)

    def test_nearest_target_is_cached_until_opponent_turn_ends(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        combatente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Oponente",
        )
        alvo_proximo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo próximo",
        )
        self.adicionar_invocacao(
            combatente,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(
            alvo_proximo,
            10,
            13,
            self.jogo.invocacoes_jogador,
        )
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()

        with patch("src.estados_interface.random.random", return_value=1.0):
            self.assertIs(
                self.jogo._obter_alvo_observado_oponente(combatente),
                alvo_proximo,
            )
        novo_alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Novo alvo mais próximo",
        )
        self.adicionar_invocacao(
            novo_alvo,
            10,
            11,
            self.jogo.invocacoes_jogador,
        )
        self.assertIs(
            self.jogo._obter_alvo_observado_oponente(combatente),
            alvo_proximo,
        )

        self.jogo._encerrar_turno_oponente()
        self.assertEqual(self.jogo.alvos_observados_oponente, {})

    def test_nearest_target_can_be_the_player_wizard(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        posicao_antiga = self.jogo.posicao_feiticeira
        indice_antigo = (
            posicao_antiga.linha * self.jogo.colunas_mapa
            + posicao_antiga.coluna
        )
        self.jogo.mapa_jogo.grid_cartas[indice_antigo] = ""
        feiticeira = self.jogo.celulas_mapa[10 * self.jogo.colunas_mapa + 13]
        self.jogo.posicao_feiticeira = feiticeira
        self.jogo.mapa_jogo.grid_cartas[
            feiticeira.linha * self.jogo.colunas_mapa + feiticeira.coluna
        ] = self.jogo.torre_jogador
        combatente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Oponente",
        )
        self.adicionar_invocacao(
            combatente,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()

        self.assertIs(
            self.jogo._obter_alvo_mais_proximo_oponente(combatente),
            self.jogo.torre_jogador,
        )

    def test_strategy_can_choose_the_player_wizard_as_advance_target(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        combatente = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Oponente",
        )
        self.adicionar_invocacao(
            combatente,
            10,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()

        with patch("src.estados_interface.random.random", return_value=0.0):
            alvo = self.jogo._obter_alvo_observado_oponente(combatente)

        self.assertIs(alvo, self.jogo.torre_jogador)

    def test_full_opponent_invocation_area_uses_a_paid_advance(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        combatente = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Avançante",
        )
        origem = self.adicionar_invocacao(
            combatente,
            3,
            8,
            self.jogo.invocacoes_oponente,
        )
        for linha, coluna in (
            (1, 8),
            (1, 9),
            (1, 10),
            (2, 8),
            (2, 10),
            (3, 9),
            (3, 10),
        ):
            self.ocupar_celula(linha, coluna, "bloqueio")
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 5
        self.jogo._fase_acoes_oponente = "invocacoes"
        self.jogo._invocacoes_oponente_restantes = 1
        self.jogo._movimentos_oponente_restantes = 1
        self.jogo.alvos_observados_oponente[combatente] = self.jogo.torre_jogador

        def escolher_primeiro_candidato(candidatos):
            if combatente in candidatos:
                return combatente
            return candidatos[0]

        indice_origem = 3 * self.jogo.colunas_mapa + 8
        with patch(
            "src.interface.random.choice",
            side_effect=escolher_primeiro_candidato,
        ):
            self.assertTrue(self.jogo._preparar_etapa_oponente())
            self.assertIs(self.jogo.selecao_atual, combatente)
            self.assertIs(
                self.jogo.observador_foco_mapa.celula_focada,
                origem,
            )
            self.jogo._executar_etapa_oponente()

        self.assertEqual(self.jogo.energia_oponente.energia_atual, 4)
        self.assertEqual(self.jogo.mapa_jogo.grid_cartas[indice_origem], "")
        self.assertIsInstance(self.jogo.selecao_atual, celula_mapa)

    def test_empty_opponent_deck_skips_allocated_draw_without_spending_energy(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas.clear()
        self.jogo.baralho_oponente.cartas.clear()
        self.jogo.energia_oponente.energia_atual = 0

        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=1,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(1, 0),
            ),
        ):
            self.jogo._iniciar_turno_oponente()

        self.assertEqual(self.jogo.mao_oponente.cartas, [])
        self.assertEqual(self.jogo.baralho_oponente.quantidade_cartas, 0)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 6)
        self.assertIsInstance(self.jogo.estado_atual, EstadoBatalha_modulo)

    def test_empty_hand_does_not_force_a_draw_without_draw_allocation(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas.clear()
        self.jogo.energia_oponente.energia_atual = 0
        cartas_no_baralho = self.jogo.baralho_oponente.quantidade_cartas

        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=3,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(0, 3),
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_quantidade_invocacoes",
                return_value=0,
            ),
        ):
            self.jogo._iniciar_turno_oponente()

        self.assertEqual(self.jogo.mao_oponente.cartas, [])
        self.assertEqual(
            self.jogo.baralho_oponente.quantidade_cartas,
            cartas_no_baralho,
        )
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 6)
        self.assertIsInstance(self.jogo.estado_atual, EstadoBatalha_modulo)

    def test_empty_hand_does_not_force_a_draw(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas.clear()
        quantidade_baralho = self.jogo.baralho_oponente.quantidade_cartas
        self.jogo.energia_oponente.energia_maxima = 0
        self.jogo.energia_oponente.energia_atual = 0

        self.jogo._iniciar_turno_oponente()

        self.assertEqual(self.jogo.mao_oponente.cartas, [])
        self.assertEqual(
            self.jogo.baralho_oponente.quantidade_cartas,
            quantidade_baralho,
        )
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 0)
        self.assertIsInstance(self.jogo.estado_atual, EstadoBatalha_modulo)

    def test_full_opponent_hand_skips_allocated_draw_without_space(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas = [
            baralho_modulo(0, 0, (1, 1)) for _ in range(self.jogo.limite_cartas_mao)
        ]
        cartas_no_baralho = self.jogo.baralho_oponente.quantidade_cartas
        energia_antes_do_turno = self.jogo.energia_oponente.energia_atual
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()

        with (
            patch.object(self.jogo, "_selecionar_estrategia_oponente"),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=3,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(3, 0),
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_quantidade_invocacoes",
                return_value=0,
            ),
        ):
            self.jogo._iniciar_turno_oponente()

        self.assertEqual(len(self.jogo.mao_oponente.cartas), 7)
        self.assertEqual(self.jogo.baralho_oponente.quantidade_cartas, cartas_no_baralho)
        self.assertEqual(
            self.jogo.energia_oponente.energia_atual,
            min(
                self.jogo.energia_oponente.energia_maxima,
                energia_antes_do_turno + 6,
            ),
        )
        self.assertEqual(self.jogo._saques_oponente_restantes, 0)
        self.assertNotEqual(
            self.jogo._acao_oponente_pendente[0]
            if self.jogo._acao_oponente_pendente
            else None,
            self.jogo.baralho_oponente,
        )

    def test_strategic_purchases_stop_at_opponent_hand_limit(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        for _ in range(2):
            self.jogo.baralho_oponente.comprar_carta(self.jogo.mao_oponente)
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 10
        self.jogo._fase_acoes_oponente = "saques"
        self.jogo._saques_oponente_restantes = 3
        self.jogo._movimentos_oponente_restantes = 0
        self.jogo._invocacoes_oponente_restantes = 0
        cartas_no_baralho = self.jogo.baralho_oponente.quantidade_cartas

        acao_compra = self.jogo._proxima_acao_oponente()
        self.assertIsNotNone(acao_compra)
        self.assertIs(acao_compra[0], self.jogo.baralho_oponente)
        acao_compra[1]()

        self.assertEqual(len(self.jogo.mao_oponente.cartas), 7)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 9)
        self.assertEqual(
            self.jogo.baralho_oponente.quantidade_cartas,
            cartas_no_baralho - 1,
        )

        proxima_acao = self.jogo._proxima_acao_oponente()

        self.assertNotEqual(
            proxima_acao[0] if proxima_acao else None,
            self.jogo.baralho_oponente,
        )
        self.assertEqual(len(self.jogo.mao_oponente.cartas), 7)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 9)
        self.assertEqual(
            self.jogo.baralho_oponente.quantidade_cartas,
            cartas_no_baralho - 1,
        )

    def test_allocated_draws_resume_after_summoning_to_free_hand_space(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        for _ in range(2):
            self.jogo.baralho_oponente.comprar_carta(self.jogo.mao_oponente)
        carta_invocada = self.jogo.mao_oponente.cartas[0]
        cartas_no_baralho = self.jogo.baralho_oponente.quantidade_cartas
        self.jogo.energia_oponente.energia_atual = 10

        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=2,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(2, 0),
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_quantidade_invocacoes",
                return_value=1,
            ) as sortear_invocacoes,
            patch("src.interface.random.choice", return_value=carta_invocada),
        ):
            self.jogo._iniciar_turno_oponente()
            self.assertIs(
                self.jogo._acao_oponente_pendente[0],
                self.jogo.baralho_oponente,
            )
            self.jogo._executar_etapa_oponente()

            self.assertEqual(len(self.jogo.mao_oponente.cartas), 7)
            self.assertEqual(self.jogo.energia_oponente.energia_atual, 11)
            self.assertTrue(self.jogo._preparar_etapa_oponente())
            self.assertIs(self.jogo.selecao_atual, carta_invocada)
            self.jogo._executar_etapa_oponente()

            self.assertEqual(len(self.jogo.invocacoes_oponente), 2)
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 6)
            self.assertTrue(self.jogo._preparar_etapa_oponente())
            self.assertIs(
                self.jogo.selecao_atual,
                self.jogo.baralho_oponente,
            )
            self.jogo._executar_etapa_oponente()

            self.assertEqual(len(self.jogo.mao_oponente.cartas), 7)
            self.assertEqual(self.jogo.energia_oponente.energia_atual, 10)
            self.assertFalse(self.jogo._preparar_etapa_oponente())

        sortear_invocacoes.assert_called_once_with(7, 1)
        self.assertEqual(
            self.jogo.baralho_oponente.quantidade_cartas,
            cartas_no_baralho - 2,
        )

    def test_invocation_quota_is_limited_by_cards_in_hand(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas.clear()
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 5
        self.jogo._fase_acoes_oponente = "invocacoes"
        self.jogo._invocacoes_oponente_restantes = 1
        self.jogo._movimentos_oponente_restantes = 0

        self.assertFalse(self.jogo._preparar_etapa_oponente())
        self.assertEqual(len(self.jogo.invocacoes_oponente), 1)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 5)

    def test_invocation_quota_skips_when_no_valid_cell_or_movement_is_allocated(
        self,
    ) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 5
        self.jogo._fase_acoes_oponente = "invocacoes"
        self.jogo._invocacoes_oponente_restantes = 1
        self.jogo._movimentos_oponente_restantes = 0

        with patch.object(
            self.jogo,
            "_celulas_invocacao_oponente",
            return_value=[],
        ):
            self.assertFalse(self.jogo._preparar_etapa_oponente())

        self.assertEqual(self.jogo.energia_oponente.energia_atual, 5)
        self.assertEqual(len(self.jogo.invocacoes_oponente), 1)

    def test_pending_opponent_purchase_revalidates_hand_capacity(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.observador_audio.reset_mock()
        _, comprar = self.jogo._acao_comprar_carta_oponente()
        self.jogo.mao_oponente.cartas.extend(
            baralho_modulo(0, 0, (1, 1))
            for _ in range(self.jogo.limite_cartas_mao - len(self.jogo.mao_oponente.cartas))
        )
        energia = self.jogo.energia_oponente.energia_atual
        cartas_no_baralho = self.jogo.baralho_oponente.quantidade_cartas

        comprar()

        self.assertEqual(len(self.jogo.mao_oponente.cartas), 7)
        self.assertEqual(self.jogo.energia_oponente.energia_atual, energia)
        self.assertEqual(self.jogo.baralho_oponente.quantidade_cartas, cartas_no_baralho)
        self.observador_audio.notificar_selecao.assert_not_called()

    def test_later_advances_choose_unit_with_fewest_remaining_moves(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        unidade_lenta = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Lenta",
        )
        unidade_rapida = invocação(
            0, 0, (1, 1), hp=8, movimento=3, ataque=1, defesa=0,
            nomeDaCarta="Rápida",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(
            unidade_lenta,
            9,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(
            unidade_rapida,
            11,
            10,
            self.jogo.invocacoes_oponente,
        )
        self.adicionar_invocacao(alvo, 10, 15, self.jogo.invocacoes_jogador)
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 4
        self.jogo._fase_acoes_oponente = "avancos"
        self.jogo._movimentos_oponente_restantes = 1
        self.jogo.alvos_observados_oponente = {
            unidade_lenta: alvo,
            unidade_rapida: alvo,
            self.jogo.torre_oponente: alvo,
        }

        with patch("src.interface.random.choice", side_effect=lambda items: items[0]):
            acao = self.jogo._proxima_acao_oponente()

        self.assertIsNotNone(acao)
        self.assertIs(acao[0], unidade_rapida)

    def test_later_advances_choose_randomly_between_equal_priorities(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        primeira = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Primeira",
        )
        segunda = invocação(
            0, 0, (1, 1), hp=8, movimento=2, ataque=1, defesa=0,
            nomeDaCarta="Segunda",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=8, movimento=1, ataque=1, defesa=0,
            nomeDaCarta="Alvo",
        )
        self.adicionar_invocacao(primeira, 9, 10, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(segunda, 11, 10, self.jogo.invocacoes_oponente)
        self.adicionar_invocacao(alvo, 10, 15, self.jogo.invocacoes_jogador)
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        self.jogo.energia_oponente.energia_atual = 4
        self.jogo._fase_acoes_oponente = "avancos"
        self.jogo._movimentos_oponente_restantes = 1
        self.jogo.alvos_observados_oponente = {
            primeira: alvo,
            segunda: alvo,
            self.jogo.torre_oponente: alvo,
        }

        def escolher_desempate(candidatos):
            if (
                candidatos
                and isinstance(candidatos[0], tuple)
                and len(candidatos[0]) == 3
                and isinstance(candidatos[0][0], invocação)
            ):
                return candidatos[-1]
            return candidatos[0]

        with patch(
            "src.interface.random.choice",
            side_effect=escolher_desempate,
        ):
            acao = self.jogo._proxima_acao_oponente()

        self.assertIsNotNone(acao)
        self.assertIs(acao[0], segunda)

    def test_opponent_strategy_changes_only_when_a_new_turn_starts(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        unidades = [
            invocação(
                0, 0, (1, 1), hp=6, movimento=1, ataque=1, defesa=0,
                nomeDaCarta="Aliada",
            )
            for _ in range(5)
        ]
        celulas = [
            (1, 8),
            (1, 10),
            (3, 8),
            (3, 10),
            (2, 11),
        ]
        for combatente, (linha, coluna) in zip(unidades, celulas):
            self.adicionar_invocacao(
                combatente,
                linha,
                coluna,
                self.jogo.invocacoes_jogador,
            )

        self.jogo._iniciar_turno_oponente()
        estrategia_do_turno = self.jogo.estrategia_oponente
        self.assertIsInstance(estrategia_do_turno, EstadoEstrategiaDefensiva)

        for combatente in unidades:
            coordenadas = self.jogo._coordenadas_da_invocacao(combatente)
            indice = coordenadas[0] * self.jogo.colunas_mapa + coordenadas[1]
            self.jogo.mapa_jogo.grid_cartas[indice] = ""
            self.jogo.invocacoes_jogador.remove(combatente)
        self.assertIs(self.jogo.estrategia_oponente, estrategia_do_turno)

        self.jogo._iniciar_turno_oponente()
        self.assertIsInstance(
            self.jogo.estrategia_oponente,
            EstadoEstrategiaOfensiva,
        )

    def test_first_opponent_turn_invokes_adaptively_and_starts_battle(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta_esperada = self.jogo.mao_oponente.cartas[2]
        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=0,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(0, 0),
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_quantidade_invocacoes",
                return_value=1,
            ),
            patch(
                "src.interface.random.choice",
                return_value=carta_esperada,
            ),
        ):
            self.jogo._iniciar_turno_oponente()
            self.assertIsInstance(
                self.jogo.estado_atual,
                EstadoTurnoOponente_modulo,
            )
            self.assertEqual(self.jogo.turno_atual, 2)
            for _ in range(59):
                self.jogo.avancar_frame_turno()
            self.assertEqual(len(self.jogo.invocacoes_oponente), 1)

            self.jogo.avancar_frame_turno()
            self.assertEqual(len(self.jogo.invocacoes_oponente), 2)
            self.assertEqual(
                self.posicao_selecionada(),
                (1, 8),
            )
            self.assertIs(
                self.jogo.mapa_jogo.grid_cartas[
                    self.jogo.colunas_mapa + 8
                ],
                carta_esperada,
            )
            self.assertEqual(self.jogo.energia_oponente.energia_atual, 6)
            self.jogo.energia_oponente.energia_atual = 3

            for _ in range(59):
                self.jogo.avancar_frame_turno()
            self.jogo.avancar_frame_turno()

        self.assertIsInstance(self.jogo.estado_atual, EstadoBatalha_modulo)
        self.assertEqual(len(self.jogo.mao_oponente.cartas), 3)
        self.assertEqual(self.jogo.baralho_oponente.quantidade_cartas, 20)

    def test_opponent_turn_draws_invokes_advances_and_starts_battle(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta_escolhida = self.jogo.mao_oponente.cartas[0]
        carta_escolhida.movimento = 2
        self.jogo.estrategia_oponente = EstadoEstrategiaNeutra()
        quantidade_baralho = self.jogo.baralho_oponente.quantidade_cartas

        def escolher_carta(candidatas):
            return (
                carta_escolhida
                if carta_escolhida in candidatas
                else candidatas[0]
            )

        with (
            patch.object(self.jogo, "_selecionar_estrategia_oponente"),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=3,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(1, 1),
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_quantidade_invocacoes",
                return_value=1,
            ),
            patch("src.interface.random.choice", side_effect=escolher_carta),
        ):
            self.jogo._iniciar_turno_oponente()
            self.assertIs(
                self.jogo.selecao_atual,
                self.jogo.baralho_oponente,
            )

            for _ in range(60):
                self.jogo.avancar_frame_turno()
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 5)
            self.assertEqual(self.jogo.energia_oponente.energia_atual, 5)
            self.assertEqual(
                self.jogo.baralho_oponente.quantidade_cartas,
                quantidade_baralho - 1,
            )

            for _ in range(60):
                self.jogo.avancar_frame_turno()
            self.assertIs(self.jogo.selecao_atual, carta_escolhida)
            for _ in range(60):
                self.jogo.avancar_frame_turno()
            self.assertEqual(len(self.jogo.invocacoes_oponente), 2)
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 4)

            origem = self.jogo._coordenadas_da_invocacao(carta_escolhida)
            self.assertIsNotNone(origem)
            for _ in range(60):
                self.jogo.avancar_frame_turno()
            self.assertIs(self.jogo.selecao_atual, carta_escolhida)
            for _ in range(60):
                self.jogo.avancar_frame_turno()

            destino = self.jogo._coordenadas_da_invocacao(carta_escolhida)
            self.assertNotEqual(destino, origem)
            self.assertIs(
                self.jogo.observador_foco_mapa.celula_focada,
                self.jogo.celulas_mapa[
                    destino[0] * self.jogo.colunas_mapa + destino[1]
                ],
            )
            self.assertEqual(self.jogo.energia_oponente.energia_atual, 4)

            for _ in range(60):
                self.jogo.avancar_frame_turno()

        self.assertIsInstance(self.jogo.estado_atual, EstadoBatalha_modulo)
        self.assertEqual(self.jogo.estado_atual.dono, "oponente")
        self.assertEqual(self.jogo.estado_atual.fase, "preparacao")

    def test_opponent_turn_blocks_player_inputs(self) -> None:
        estado_inicial = self.jogo.selecao_atual
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo._selecionar(self.jogo.fim_turno)
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo._finalizar_fase_batalha("jogador")
        mao_inicial = list(self.jogo.mao_jogador.cartas)
        baralho_inicial = self.jogo.baralho_jogador.quantidade_cartas

        selecao_oponente = self.jogo.selecao_atual
        for tecla in (
            pygame.K_TAB,
            pygame.K_RETURN,
            pygame.K_w,
            pygame.K_a,
            pygame.K_s,
            pygame.K_d,
        ):
            self.jogo.processar_tecla(tecla)

        self.assertIs(self.jogo.selecao_atual, selecao_oponente)
        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoTurnoOponente_modulo,
        )
        self.assertEqual(self.jogo.mao_jogador.cartas, mao_inicial)
        self.assertEqual(
            self.jogo.baralho_jogador.quantidade_cartas,
            baralho_inicial,
        )
        self.assertIsNot(self.jogo.selecao_atual, estado_inicial)

    def test_opponent_actions_wait_one_second_before_and_after(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas.clear()
        self.jogo.energia_oponente.energia_atual = 0

        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=2,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(2, 0),
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_quantidade_invocacoes",
                return_value=0,
            ),
        ):
            self.jogo._iniciar_turno_oponente()
            self.assertIs(self.jogo.selecao_atual, self.jogo.baralho_oponente)
            for _ in range(59):
                self.jogo.avancar_frame_turno()
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 0)

            self.jogo.avancar_frame_turno()
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 1)
            self.assertEqual(self.jogo.energia_oponente.energia_atual, 5)
            carta_observada = self.jogo.selecao_atual
            for _ in range(59):
                self.jogo.avancar_frame_turno()
            self.assertIs(self.jogo.selecao_atual, carta_observada)
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 1)

            self.jogo.avancar_frame_turno()
            self.assertIs(self.jogo.selecao_atual, self.jogo.baralho_oponente)
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 1)
            for _ in range(59):
                self.jogo.avancar_frame_turno()
            self.jogo.avancar_frame_turno()
            self.assertEqual(len(self.jogo.mao_oponente.cartas), 2)
            self.assertEqual(self.jogo.energia_oponente.energia_atual, 4)
            for _ in range(59):
                self.jogo.avancar_frame_turno()
            self.jogo.avancar_frame_turno()
            self.assertIsInstance(self.jogo.estado_atual, EstadoBatalha_modulo)

    def test_future_opponent_turn_does_not_force_a_draw(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.jogo.mao_oponente.cartas.clear()
        with (
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_orcamento_energia",
                return_value=0,
            ),
            patch.object(
                EstadoEstrategiaOponente,
                "sortear_alocacoes_energia",
                return_value=(0, 0),
            ),
        ):
            self.jogo._iniciar_turno_oponente()
            self.assertEqual(self.jogo.mao_oponente.cartas, [])
            self.assertIsInstance(
                self.jogo.estado_atual,
                EstadoBatalha_modulo,
            )

            self.jogo._iniciar_turno_oponente()
            self.assertEqual(self.jogo.mao_oponente.cartas, [])
            self.assertIsInstance(
                self.jogo.estado_atual,
                EstadoBatalha_modulo,
            )

    def test_end_turn_control_stays_at_hand_right_and_updates_counter(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        turno_inicial = self.jogo.turno_atual

        self.jogo._selecionar(self.jogo.fim_turno)
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(
            self.jogo.estado_atual,
            EstadoBatalha_modulo,
        )
        self.assertEqual(self.jogo.turno_atual, turno_inicial)
        tela = pygame.Surface(self.jogo.tamanho_tela)
        with patch.object(
            self.jogo.componente_recursos,
            "desenhar_turno",
        ) as draw_turno:
            self.jogo.desenhar(tela)
        draw_turno.assert_called_once()

        self.assertEqual(self.jogo.turno_atual, turno_inicial)


    def test_battle_invocation_stores_and_displays_current_hp(self) -> None:
        carta = self.jogo.mao_jogador.cartas
        if not carta:
            self.jogo.processar_tecla(pygame.K_RETURN)
            carta = self.jogo.mao_jogador.cartas
        criatura = carta[0]

        self.assertEqual(criatura.hp_atual, criatura.hp)

        criatura.hp_atual -= 2
        tela = pygame.Surface(self.jogo.tamanho_tela)
        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.componente_maos.desenhar(
                tela,
                self.jogo.mao_jogador,
                self.jogo.tamanho_tela[0],
                "Sua mão",
                set(self.jogo.mao_jogador.cartas),
                self.jogo.deslocamento_titulo_mao_jogador,
            )

        textos = [chamada.args[1] for chamada in draw_text.call_args_list]
        self.assertIn(f"HP {criatura.hp_atual}", textos)

    def test_battle_targets_only_orthogonal_adjacent_invocations(self) -> None:
        atacante = invocação(0, 0, (1, 1), hp=5, movimento=1, ataque=3, defesa=1, nomeDaCarta="Atacante")
        lateral = invocação(0, 0, (1, 1), hp=5, movimento=1, ataque=2, defesa=1, nomeDaCarta="Lateral")
        diagonal = invocação(0, 0, (1, 1), hp=5, movimento=1, ataque=2, defesa=1, nomeDaCarta="Diagonal")
        origem = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 2]
        destino_lateral = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        destino_diagonal = self.jogo.celulas_mapa[3 * self.jogo.colunas_mapa + 3]

        self.jogo.mapa_jogo.grid_cartas[
            origem.linha * self.jogo.colunas_mapa + origem.coluna
        ] = atacante
        self.jogo.mapa_jogo.grid_cartas[
            destino_lateral.linha * self.jogo.colunas_mapa + destino_lateral.coluna
        ] = lateral
        self.jogo.mapa_jogo.grid_cartas[
            destino_diagonal.linha * self.jogo.colunas_mapa + destino_diagonal.coluna
        ] = diagonal
        self.jogo.invocacoes_jogador.add(atacante)
        self.jogo.invocacoes_oponente.update((lateral, diagonal))

        alvos = self.jogo._alvos_laterais(atacante, self.jogo.invocacoes_oponente)

        self.assertEqual(alvos, [lateral])
        self.assertNotIn(diagonal, alvos)

    def test_battle_applies_damage_defense_and_counterattack(self) -> None:
        atacante = invocação(0, 0, (1, 1), hp=8, movimento=1, ataque=5, defesa=2, nomeDaCarta="Atacante")
        receptor = invocação(0, 0, (1, 1), hp=7, movimento=1, ataque=4, defesa=1, nomeDaCarta="Receptor")
        origem = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 2]
        destino = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        self.jogo.mapa_jogo.grid_cartas[
            origem.linha * self.jogo.colunas_mapa + origem.coluna
        ] = atacante
        self.jogo.mapa_jogo.grid_cartas[
            destino.linha * self.jogo.colunas_mapa + destino.coluna
        ] = receptor
        self.jogo.invocacoes_jogador.add(atacante)
        self.jogo.invocacoes_oponente.add(receptor)

        with patch("src.interface.random.choice", return_value=receptor):
            self.assertTrue(self.jogo._preparar_proxima_batalha("jogador", set()))
        self.assertTrue(self.jogo._executar_ataque_inicial())
        self.assertEqual(receptor.hp_atual, 3)
        self.assertEqual(atacante.hp_atual, 8)
        self.jogo._executar_contra_ataque()

        self.assertEqual(receptor.hp_atual, 3)
        self.assertEqual(atacante.hp_atual, 6)

    def test_battle_waits_before_counterattack_and_observes_result(self) -> None:
        atacante = invocação(0, 0, (1, 1), hp=8, movimento=1, ataque=5, defesa=2, nomeDaCarta="Atacante")
        receptor = invocação(0, 0, (1, 1), hp=7, movimento=1, ataque=4, defesa=1, nomeDaCarta="Receptor")
        origem = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 2]
        destino = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        self.jogo.mapa_jogo.grid_cartas[
            origem.linha * self.jogo.colunas_mapa + origem.coluna
        ] = atacante
        self.jogo.mapa_jogo.grid_cartas[
            destino.linha * self.jogo.colunas_mapa + destino.coluna
        ] = receptor
        self.jogo.invocacoes_jogador.add(atacante)
        self.jogo.invocacoes_oponente.add(receptor)
        estado = EstadoBatalha_modulo("jogador", self.jogo.agendador)
        self.jogo.estado_atual = estado
        estado.iniciar(self.jogo)

        def avancar(quadros: int) -> None:
            for _ in range(quadros):
                self.jogo.avancar_frame_turno()

        with patch("src.interface.random.choice", return_value=receptor):
            avancar(120)
            self.assertIs(self.jogo.batalha_atacante, atacante)
            avancar(119)
            self.assertEqual(receptor.hp_atual, 7)
            avancar(1)
            self.assertEqual(receptor.hp_atual, 3)
            self.assertEqual(atacante.hp_atual, 8)
            self.assertEqual(estado.fase, "contra_ataque")
            self.assertIs(self.jogo.selecao_atual, receptor)
            self.assertEqual(
                self.jogo.observador_visual.destaque_atual,
                DestaqueCombate(2, 2, "jogador"),
            )

            avancar(29)
            self.assertEqual(atacante.hp_atual, 8)
            self.assertEqual(
                self.jogo.observador_visual.destaque_atual,
                DestaqueCombate(2, 2, "jogador"),
            )
            avancar(1)
            self.assertEqual(
                self.jogo.observador_visual.destaque_atual,
                DestaqueCombate(2, 3, "oponente"),
            )
            avancar(29)
            self.assertEqual(receptor.hp_atual, 3)
            self.assertEqual(atacante.hp_atual, 8)
            avancar(1)
            self.assertEqual(atacante.hp_atual, 6)
            self.assertEqual(estado.fase, "observacao")
            self.assertEqual(
                self.jogo.observador_visual.destaque_atual,
                DestaqueCombate(2, 3, "oponente"),
            )

            avancar(59)
            self.assertEqual(
                self.jogo.observador_visual.destaque_atual,
                DestaqueCombate(2, 3, "oponente"),
            )
            avancar(1)
            self.assertEqual(
                self.jogo.observador_visual.destaque_atual,
                DestaqueCombate(2, 2, "jogador"),
            )
            avancar(59)
            self.assertEqual(
                self.jogo.observador_visual.destaque_atual,
                DestaqueCombate(2, 2, "jogador"),
            )
            avancar(1)
            self.assertEqual(estado.fase, "preparacao")
            self.assertIsNone(self.jogo.observador_visual.destaque_atual)

    def test_battle_phase_limits_only_turn_owner_attacks(self) -> None:
        primeiro_atacante = invocação(
            0, 0, (1, 1), hp=10, movimento=1, ataque=3, defesa=1,
            nomeDaCarta="Primeiro atacante",
        )
        segundo_atacante = invocação(
            0, 0, (1, 1), hp=10, movimento=1, ataque=3, defesa=1,
            nomeDaCarta="Segundo atacante",
        )
        alvo = invocação(
            0, 0, (1, 1), hp=10, movimento=1, ataque=2, defesa=1,
            nomeDaCarta="Alvo compartilhado",
        )

        for carta, coluna in (
            (primeiro_atacante, 5),
            (alvo, 6),
            (segundo_atacante, 7),
        ):
            indice = 5 * self.jogo.colunas_mapa + coluna
            self.jogo.mapa_jogo.grid_cartas[indice] = carta
        self.jogo.invocacoes_jogador.update(
            (primeiro_atacante, segundo_atacante)
        )
        self.jogo.invocacoes_oponente.add(alvo)

        estado = EstadoBatalha_modulo("jogador")
        self.jogo.estado_atual = estado

        def avancar_intervalo() -> None:
            for _ in range(estado.intervalo_acao):
                estado.avancar_frame(self.jogo)

        with patch("src.interface.random.choice", return_value=alvo):
            avancar_intervalo()
            self.assertIs(self.jogo.batalha_atacante, primeiro_atacante)
            avancar_intervalo()
            avancar_intervalo()
            avancar_intervalo()
            avancar_intervalo()
            self.assertIs(self.jogo.batalha_atacante, segundo_atacante)
            self.assertIs(self.jogo.batalha_receptor, alvo)
            avancar_intervalo()
            avancar_intervalo()
            avancar_intervalo()

        self.assertEqual(alvo.hp_atual, 6)
        self.assertEqual(primeiro_atacante.hp_atual, 9)
        self.assertEqual(segundo_atacante.hp_atual, 9)
        self.assertEqual(
            estado.atacantes_processados,
            {primeiro_atacante, segundo_atacante},
        )
        self.assertFalse(EstadoBatalha_modulo("jogador").atacantes_processados)

    def test_battle_eliminates_receptor_without_counterattack(self) -> None:
        atacante = invocação(0, 0, (1, 1), hp=8, movimento=1, ataque=8, defesa=1, nomeDaCarta="Atacante")
        receptor = invocação(0, 0, (1, 1), hp=5, movimento=1, ataque=99, defesa=0, nomeDaCarta="Receptor")
        origem = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 2]
        destino = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        self.jogo.mapa_jogo.grid_cartas[
            origem.linha * self.jogo.colunas_mapa + origem.coluna
        ] = atacante
        self.jogo.mapa_jogo.grid_cartas[
            destino.linha * self.jogo.colunas_mapa + destino.coluna
        ] = receptor
        self.jogo.invocacoes_jogador.add(atacante)
        self.jogo.invocacoes_oponente.add(receptor)

        with patch("src.interface.random.choice", return_value=receptor):
            self.assertTrue(self.jogo._preparar_proxima_batalha("jogador", set()))
        self.assertFalse(self.jogo._executar_ataque_inicial())
        self.jogo._executar_contra_ataque()

        indice_destino = destino.linha * self.jogo.colunas_mapa + destino.coluna
        self.assertEqual(self.jogo.mapa_jogo.grid_cartas[indice_destino], "")
        self.assertNotIn(receptor, self.jogo.invocacoes_oponente)
        self.assertEqual(atacante.hp_atual, 8)

    def test_battle_elimination_skips_counterattack_and_still_observes(self) -> None:
        atacante = invocação(0, 0, (1, 1), hp=8, movimento=1, ataque=8, defesa=1, nomeDaCarta="Atacante")
        receptor = invocação(0, 0, (1, 1), hp=5, movimento=1, ataque=99, defesa=0, nomeDaCarta="Receptor")
        origem = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 2]
        destino = self.jogo.celulas_mapa[2 * self.jogo.colunas_mapa + 3]
        self.jogo.mapa_jogo.grid_cartas[
            origem.linha * self.jogo.colunas_mapa + origem.coluna
        ] = atacante
        self.jogo.mapa_jogo.grid_cartas[
            destino.linha * self.jogo.colunas_mapa + destino.coluna
        ] = receptor
        self.jogo.invocacoes_jogador.add(atacante)
        self.jogo.invocacoes_oponente.add(receptor)
        estado = EstadoBatalha_modulo("jogador")
        self.jogo.estado_atual = estado

        def avancar(quadros: int) -> None:
            for _ in range(quadros):
                estado.avancar_frame(self.jogo)

        with patch("src.interface.random.choice", return_value=receptor):
            avancar(120)
            avancar(119)
            self.assertEqual(receptor.hp_atual, 5)
            avancar(1)
            self.assertEqual(estado.fase, "observacao")
            self.assertEqual(atacante.hp_atual, 8)
            self.assertNotIn(receptor, self.jogo.invocacoes_oponente)
            avancar(119)
            self.assertEqual(estado.fase, "observacao")
            avancar(1)
            self.assertEqual(estado.fase, "preparacao")

    def test_end_battle_recharges_player_by_six_until_twelve(self) -> None:
        self.jogo.energia_jogador.energia_atual = 5
        self.jogo._finalizar_fase_batalha("oponente")
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 11)

        self.jogo.energia_jogador.energia_atual = 10
        self.jogo._finalizar_fase_batalha("oponente")
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 12)

    def test_end_battle_recharges_opponent_by_six_until_twelve(self) -> None:
        self.jogo.energia_oponente.energia_atual = 5
        self.jogo._iniciar_turno_oponente()
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 11)

        self.jogo.energia_oponente.energia_atual = 10
        self.jogo._iniciar_turno_oponente()
        self.assertEqual(self.jogo.energia_oponente.energia_atual, 12)


if __name__ == "__main__":
    unittest.main()
