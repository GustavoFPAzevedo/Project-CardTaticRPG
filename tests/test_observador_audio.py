import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch

import pygame

from src.observador_audio import ObservadorAudio


class ObservadorAudioTests(unittest.TestCase):
    def test_assets_sao_carregados_uma_vez_e_notificacoes_reproduzem_som(self) -> None:
        sons = [Mock(), Mock(), Mock()]
        with (
            patch("pygame.mixer.get_init", return_value=(44100, -16, 2)),
            patch("pygame.mixer.Sound", side_effect=sons) as carregar_som,
        ):
            observador = ObservadorAudio()

        self.assertEqual(carregar_som.call_count, 3)
        self.assertEqual(
            [Path(chamada.args[0]).name for chamada in carregar_som.call_args_list],
            ["move_Tic.wav", "select_Tic.wav", "atk_Tic.wav"],
        )

        observador.notificar_movimento(3)
        observador.notificar_selecao()
        observador.notificar_ataque()

        self.assertEqual(sons[0].play.call_args_list, [call(), call(), call()])
        sons[1].play.assert_called_once_with()
        sons[2].play.assert_called_once_with()

    def test_mixer_nao_inicializado_falha_explicitamente(self) -> None:
        with patch("pygame.mixer.get_init", return_value=None):
            with self.assertRaisesRegex(RuntimeError, "mixer"):
                ObservadorAudio()

    def test_asset_ausente_informa_o_caminho(self) -> None:
        with tempfile.TemporaryDirectory() as pasta_temporaria:
            with patch(
                "pygame.mixer.get_init",
                return_value=(44100, -16, 2),
            ):
                with self.assertRaisesRegex(FileNotFoundError, "move_Tic.wav"):
                    ObservadorAudio(Path(pasta_temporaria))

    def test_falha_ao_carregar_audio_preserva_a_causa_e_o_nome(self) -> None:
        with (
            patch("pygame.mixer.get_init", return_value=(44100, -16, 2)),
            patch("pygame.mixer.Sound", side_effect=pygame.error("decode")),
        ):
            with self.assertRaisesRegex(RuntimeError, "move_Tic.wav") as erro:
                ObservadorAudio()

        self.assertIsInstance(erro.exception.__cause__, pygame.error)


if __name__ == "__main__":
    unittest.main()
