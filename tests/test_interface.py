import unittest
from unittest.mock import patch

import pygame

from src.elementos_interface import (
    baralho as baralho_modulo,
    celula_mapa as celula_mapa_modulo,
    contador_energias as contador_energias_modulo,
    mao as mao_modulo,
    mapa as mapa_modulo,
)
from src.estados_interface import (
    EstadoPartida as EstadoPartida_modulo,
    EstadoPosicionamento as EstadoPosicionamento_modulo,
    EstadoPosicionamentoInvocacao as EstadoPosicionamentoInvocacao_modulo,
)
from src.interface import EstadoPartida, EstadoPosicionamento, celula_mapa, interface
from src.invocação import invocação


class PlacementStateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.jogo = interface()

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

    def iniciar_posicionamento_invocacao(self) -> invocação:
        self.jogo.processar_tecla(pygame.K_RETURN)
        carta = self.jogo.mao_jogador.cartas[0]
        self.jogo._selecionar(carta)
        self.jogo.processar_tecla(pygame.K_RETURN)
        return carta

    def posicao_selecionada(self) -> tuple[int, int]:
        selecao = self.jogo.selecao_atual
        self.assertIsInstance(selecao, celula_mapa)
        return (selecao.linha, selecao.coluna)

    def test_starts_in_placement_on_first_valid_cell(self) -> None:
        self.assertIsInstance(self.jogo.estado_atual, EstadoPosicionamento)
        self.assertIsInstance(self.jogo.selecao_atual, celula_mapa)
        self.assertEqual(
            self.posicao_selecionada(),
            (self.jogo.linhas_mapa - 2, 0),
        )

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
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 2)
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
                True,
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
                False,
                self.jogo.deslocamento_titulo_mao_oponente,
            )

        textos = [call.args[1] for call in draw_text.call_args_list]
        for carta in self.jogo.mao_oponente.cartas:
            self.assertNotIn(carta.nomeDaCarta, textos)
            self.assertNotIn(f"HP {carta.hp}", textos)
            self.assertNotIn(f"Ataque {carta.ataque}", textos)
            self.assertNotIn(f"Defesa {carta.defesa}", textos)
            self.assertNotIn(f"Movimento {carta.movimento}", textos)

    def test_enter_confirms_position_and_resumes_gameplay(self) -> None:
        posicao = self.jogo.selecao_atual
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIs(self.jogo.posicao_feiticeira, posicao)

        self.jogo._selecionar(self.jogo.baralho_jogador)
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, 19)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 1)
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
                True,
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

        self.jogo.energia_jogador.energia_atual = 2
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
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 2)

    def test_keypad_enter_confirms_position(self) -> None:
        self.jogo.processar_tecla(pygame.K_KP_ENTER)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIs(self.jogo.posicao_feiticeira, self.jogo.selecao_atual)

    def test_wizard_marker_remains_after_selection_changes(self) -> None:
        self.jogo.processar_tecla(pygame.K_RETURN)
        celula_feiticeira = self.jogo.posicao_feiticeira
        if celula_feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")

        outra_celula = self.jogo.celulas_mapa[-self.jogo.colunas_mapa]
        self.jogo._selecionar(outra_celula)
        tela = pygame.Surface(self.jogo.tamanho_tela)
        self.jogo.desenhar(tela)

        raio = max(4, min(celula_feiticeira.tamanho) // 8)
        ponto_rosto = (
            celula_feiticeira.x + celula_feiticeira.tamanho[0] // 2,
            celula_feiticeira.y + celula_feiticeira.tamanho[1] // 2 + raio // 2,
        )
        self.assertEqual(tuple(tela.get_at(ponto_rosto)[:3]), (243, 207, 166))

        centro_outra_celula = (
            outra_celula.x + outra_celula.tamanho[0] // 2,
            outra_celula.y + outra_celula.tamanho[1] // 2,
        )
        self.assertNotEqual(
            tuple(tela.get_at(centro_outra_celula)[:3]),
            (243, 207, 166),
        )

    def test_wasd_moves_only_between_valid_cells_in_bottom_rows(self) -> None:
        for tecla in (pygame.K_d, pygame.K_s, pygame.K_w, pygame.K_a):
            self.jogo.processar_tecla(tecla)

        self.assertEqual(self.posicao_selecionada(), (self.jogo.linhas_mapa - 2, 0))

    def test_upper_rows_and_board_edges_cannot_be_selected(self) -> None:
        self.jogo.processar_tecla(pygame.K_w)
        self.jogo.processar_tecla(pygame.K_a)
        self.assertEqual(self.posicao_selecionada(), (self.jogo.linhas_mapa - 2, 0))

        for _ in range(self.jogo.colunas_mapa - 1):
            self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(
            self.posicao_selecionada(),
            (self.jogo.linhas_mapa - 2, self.jogo.colunas_mapa - 1),
        )
        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(
            self.posicao_selecionada(),
            (self.jogo.linhas_mapa - 2, self.jogo.colunas_mapa - 1),
        )

        self.jogo.processar_tecla(pygame.K_s)
        self.assertEqual(
            self.posicao_selecionada(),
            (self.jogo.linhas_mapa - 1, self.jogo.colunas_mapa - 1),
        )
        self.jogo.processar_tecla(pygame.K_s)
        self.assertEqual(
            self.posicao_selecionada(),
            (self.jogo.linhas_mapa - 1, self.jogo.colunas_mapa - 1),
        )

    def test_cells_without_field_or_with_cards_are_rejected(self) -> None:
        linha = self.jogo.linhas_mapa - 2
        coluna = 1
        indice = linha * self.jogo.colunas_mapa + coluna
        self.jogo.mapa_jogo.grid_atributos[indice] = "agua"
        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(self.posicao_selecionada(), (linha, 0))

        self.jogo.mapa_jogo.grid_atributos[indice] = "campo"
        self.jogo.mapa_jogo.grid_cartas[indice] = "ocupada"
        self.jogo.processar_tecla(pygame.K_d)
        self.assertEqual(self.posicao_selecionada(), (linha, 0))

    def test_initial_placement_highlights_only_valid_cells(self) -> None:
        linha_valida = self.jogo.linhas_mapa - 2
        indice_agua = linha_valida * self.jogo.colunas_mapa + 1
        indice_ocupada = (linha_valida + 1) * self.jogo.colunas_mapa
        self.jogo.mapa_jogo.grid_atributos[indice_agua] = "agua"
        self.jogo.mapa_jogo.grid_cartas[indice_ocupada] = "ocupada"

        tela = pygame.Surface(self.jogo.tamanho_tela)
        self.jogo.desenhar(tela)
        celula_valida = self.jogo.celulas_mapa[linha_valida * self.jogo.colunas_mapa]
        celula_invalida = self.jogo.celulas_mapa[(linha_valida - 1) * self.jogo.colunas_mapa]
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

        self.jogo.mapa_jogo.grid_atributos[indice] = "agua"
        self.assertFalse(self.jogo._celula_valida_invocacao(linha, coluna))

        self.jogo.mapa_jogo.grid_atributos[indice] = "campo"
        self.jogo.mapa_jogo.grid_cartas[indice] = "ocupada"
        self.assertFalse(self.jogo._celula_valida_invocacao(linha, coluna))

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
        self.assertEqual(self.posicao_selecionada(), (feiticeira.linha - 1, 1))
        self.jogo.processar_tecla(pygame.K_s)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha, feiticeira.coluna + 1),
        )
        self.jogo.processar_tecla(pygame.K_w)
        self.jogo.processar_tecla(pygame.K_w)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha - 1, feiticeira.coluna + 1),
        )
        self.jogo.processar_tecla(pygame.K_w)
        self.assertEqual(
            self.posicao_selecionada(),
            (feiticeira.linha - 1, feiticeira.coluna + 1),
        )

    def test_wizard_cell_cannot_be_selected_during_invocation_placement(self) -> None:
        self.iniciar_posicionamento_invocacao()
        feiticeira = self.jogo.posicao_feiticeira
        if feiticeira is None:
            self.fail("A posição da feiticeira não foi registrada.")

        self.assertEqual(self.posicao_selecionada(), (feiticeira.linha - 1, feiticeira.coluna))
        self.jogo.processar_tecla(pygame.K_s)

        self.assertIsNot(self.jogo.selecao_atual, feiticeira)
        self.assertEqual(self.posicao_selecionada(), (feiticeira.linha - 1, feiticeira.coluna))
        self.assertFalse(
            self.jogo._celula_valida_invocacao(feiticeira.linha, feiticeira.coluna)
        )

    def test_escape_cancels_invocation_placement_without_consuming_card(self) -> None:
        carta = self.iniciar_posicionamento_invocacao()
        self.jogo.processar_tecla(pygame.K_ESCAPE)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIs(self.jogo.selecao_atual, carta)
        self.assertIn(carta, self.jogo.mao_jogador.cartas)
        self.assertIn(carta, self.jogo.itens_selecionaveis)
        self.assertTrue(all(not carta_no_campo for carta_no_campo in self.jogo.mapa_jogo.grid_cartas))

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
        self.assertTrue(all(not carta_no_campo for carta_no_campo in self.jogo.mapa_jogo.grid_cartas))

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
        self.assertEqual(
            sum(isinstance(carta_no_campo, invocação) for carta_no_campo in self.jogo.mapa_jogo.grid_cartas),
            1,
        )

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

        cor_normal = cor_interior(self.jogo.celulas_mapa[0])
        self.assertNotEqual(cor_interior(celula_valida), cor_normal)
        self.assertEqual(cor_interior(celula_agua), cor_normal)
        self.assertEqual(cor_interior(celula_ocupada), cor_normal)
        self.assertEqual(cor_interior(celula_feiticeira), cor_normal)
        self.assertNotEqual(
            tuple(tela.get_at((celula_valida.x + 1, celula_valida.y + 1))[:3]),
            cor_interior(celula_valida),
        )

    def test_placed_invocation_draws_all_attributes_inside_its_cell(self) -> None:
        carta = self.iniciar_posicionamento_invocacao()
        celula = self.jogo.selecao_atual
        self.assertIsInstance(celula, celula_mapa)
        self.jogo.processar_tecla(pygame.K_RETURN)
        tela = pygame.Surface(self.jogo.tamanho_tela)

        with patch.object(self.jogo.componente_texto, "desenhar") as draw_text:
            self.jogo.desenhar(tela)

        dados_carta = (
            carta.nomeDaCarta,
            f"HP {carta.hp}",
            f"Ataque {carta.ataque}",
            f"Defesa {carta.defesa}",
            f"Movimento {carta.movimento}",
        )
        chamadas_na_celula = [
            chamada.args
            for chamada in draw_text.call_args_list
            if chamada.args[1] in dados_carta
            and celula.x <= chamada.args[2] < celula.x + celula.tamanho[0]
            and celula.y <= chamada.args[3] < celula.y + celula.tamanho[1]
        ]
        textos_desenhados = {chamada[1] for chamada in chamadas_na_celula}
        self.assertEqual(textos_desenhados, set(dados_carta))

        for chamada in chamadas_na_celula:
            largura_texto, altura_texto = self.jogo.componente_texto.fonte_pequena.size(
                chamada[1]
            )
            self.assertLessEqual(chamada[2] + largura_texto, celula.x + celula.tamanho[0])
            self.assertLessEqual(chamada[3] + altura_texto, celula.y + celula.tamanho[1])


if __name__ == "__main__":
    unittest.main()
