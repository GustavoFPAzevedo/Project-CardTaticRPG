import unittest

import pygame

from src.interface import EstadoPartida, EstadoPosicionamento, celula_mapa, interface


class PlacementStateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.jogo = interface()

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

    def test_enter_confirms_position_and_resumes_gameplay(self) -> None:
        posicao = self.jogo.selecao_atual
        self.jogo.processar_tecla(pygame.K_RETURN)

        self.assertIsInstance(self.jogo.estado_atual, EstadoPartida)
        self.assertIs(self.jogo.posicao_feiticeira, posicao)

        self.jogo._selecionar(self.jogo.baralho_jogador)
        self.jogo.processar_tecla(pygame.K_RETURN)
        self.assertEqual(self.jogo.baralho_jogador.quantidade_cartas, 27)
        self.assertEqual(self.jogo.energia_jogador.energia_atual, 1)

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


if __name__ == "__main__":
    unittest.main()
