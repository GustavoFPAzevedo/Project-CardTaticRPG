import unittest
from unittest.mock import patch

import pygame

from src.agendador_acoes import AgendadorAcoes
from src.compGrafica import compGrafica
from src.componentes_interface import ComponenteDestaqueCombate
from src.observador_visual import DestaqueCombate, ObservadorVisualCombate


class ObservadorVisualCombateTests(unittest.TestCase):
    def test_destaca_atacante_e_alvo_em_sequencia_por_metade_do_intervalo(self) -> None:
        agendador = AgendadorAcoes()
        observador = ObservadorVisualCombate(agendador)

        observador.notificar_ataque(
            (2, 3),
            "jogador",
            (2, 4),
            "oponente",
            30,
        )
        self.assertEqual(
            observador.destaque_atual,
            DestaqueCombate(2, 3, "jogador"),
        )

        for _ in range(14):
            agendador.avancar_frame()
        self.assertEqual(
            observador.destaque_atual,
            DestaqueCombate(2, 3, "jogador"),
        )

        agendador.avancar_frame()
        self.assertEqual(
            observador.destaque_atual,
            DestaqueCombate(2, 4, "oponente"),
        )
        for _ in range(14):
            agendador.avancar_frame()
        self.assertEqual(
            observador.destaque_atual,
            DestaqueCombate(2, 4, "oponente"),
        )

        agendador.avancar_frame()
        self.assertIsNone(observador.destaque_atual)

    def test_novo_combate_cancela_destaques_pendentes(self) -> None:
        agendador = AgendadorAcoes()
        observador = ObservadorVisualCombate(agendador)
        observador.notificar_ataque((1, 1), "jogador", (1, 2), "oponente", 60)
        observador.notificar_ataque((1, 2), "oponente", (1, 1), "jogador", 30)

        for _ in range(15):
            agendador.avancar_frame()

        self.assertEqual(
            observador.destaque_atual,
            DestaqueCombate(1, 1, "jogador"),
        )

    def test_destaque_usa_a_cor_da_equipe(self) -> None:
        tela = pygame.Surface((100, 100))
        retangulo = pygame.Rect(10, 10, 40, 40)
        componente = ComponenteDestaqueCombate(compGrafica())

        for equipe, cor in (
            ("jogador", (0, 255, 0)),
            ("oponente", (255, 0, 0)),
        ):
            with self.subTest(equipe=equipe):
                with patch("pygame.draw.rect") as desenhar_retangulo:
                    componente.desenhar(tela, retangulo, equipe)

                self.assertEqual(desenhar_retangulo.call_args.args[1], cor)
                self.assertEqual(
                    desenhar_retangulo.call_args.args[2],
                    retangulo.inflate(8, 8),
                )
                self.assertGreater(desenhar_retangulo.call_args.kwargs["width"], 0)

    def test_intervalo_curto_demais_falha_explicitamente(self) -> None:
        observador = ObservadorVisualCombate(AgendadorAcoes())

        with self.assertRaisesRegex(ValueError, "2 frames"):
            observador.notificar_ataque(
                (0, 0),
                "jogador",
                (0, 1),
                "oponente",
                1,
            )


if __name__ == "__main__":
    unittest.main()
