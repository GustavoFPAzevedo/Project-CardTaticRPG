import unittest
from unittest.mock import Mock, patch

import pygame

from main import handle_input
from src.entrada_teclado import EntradaTeclado


class KeyboardRepeatTests(unittest.TestCase):
    def setUp(self) -> None:
        self.jogo = Mock()
        self.jogo.selecao_atual = object()
        self.entrada = EntradaTeclado(self.jogo)
        self.jogo.processar_tecla.side_effect = self._processar_tecla

    def _processar_tecla(self, tecla: int) -> None:
        if tecla in self.entrada.teclas_movimento:
            self.jogo.selecao_atual = object()

    def processar_eventos(self, *eventos: pygame.event.Event) -> bool:
        with patch("src.entrada_teclado.pygame.event.get", return_value=eventos):
            return handle_input(self.entrada)

    def test_movement_is_immediate_then_repeats_every_twelve_frames(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_d)
        )
        self.jogo.processar_tecla.assert_called_once_with(pygame.K_d)

        for _ in range(11):
            self.entrada.avancar_frame()
        self.jogo.processar_tecla.assert_called_once_with(pygame.K_d)

        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 2)
        for _ in range(11):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 2)
        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 3)

    def test_separate_inputs_inside_cooldown_are_discarded_without_queueing(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_d),
            pygame.event.Event(pygame.KEYUP, key=pygame.K_d),
        )
        for _ in range(11):
            self.entrada.avancar_frame()

        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_s),
            pygame.event.Event(pygame.KEYUP, key=pygame.K_s),
        )
        self.assertEqual(self.jogo.processar_tecla.call_count, 1)

        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 1)
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)
        )
        self.assertEqual(self.jogo.processar_tecla.call_count, 2)

    def test_blocked_movement_does_not_start_global_cooldown(self) -> None:
        self.jogo.processar_tecla.side_effect = None
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_d),
            pygame.event.Event(pygame.KEYUP, key=pygame.K_d),
        )
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_s)
        )

        self.assertEqual(self.jogo.processar_tecla.call_count, 2)

    def test_fast_repeat_starts_after_sixty_frames_and_repeats_every_seven(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_d)
        )

        for _ in range(11):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 1)
        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 2)
        for _ in range(12):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 3)
        for _ in range(35):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 5)
        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 6)

        for _ in range(6):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 6)
        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 7)

    def test_other_key_resets_fast_repeat_and_held_key_reactivates_it(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_d)
        )
        for _ in range(24):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 3)

        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN)
        )
        self.assertEqual(self.jogo.processar_tecla.call_count, 4)
        for _ in range(59):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 8)
        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 9)
        for _ in range(6):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 9)
        self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 10)

    def test_key_release_stops_repeated_movement(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)
        )
        for _ in range(60):
            self.entrada.avancar_frame()
        self.assertEqual(self.jogo.processar_tecla.call_count, 6)

        self.processar_eventos(
            pygame.event.Event(pygame.KEYUP, key=pygame.K_w)
        )
        for _ in range(60):
            self.entrada.avancar_frame()

        self.assertEqual(self.jogo.processar_tecla.call_count, 6)

    def test_duplicate_keydown_does_not_repeat_initial_movement(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_s),
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_s),
        )

        self.jogo.processar_tecla.assert_called_once_with(pygame.K_s)

    def test_non_movement_key_is_not_repeated(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN)
        )
        for _ in range(14):
            self.entrada.avancar_frame()

        self.jogo.processar_tecla.assert_called_once_with(pygame.K_RETURN)

    def test_losing_window_focus_clears_held_movement_keys(self) -> None:
        self.processar_eventos(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_a)
        )

        self.processar_eventos(
            pygame.event.Event(pygame.WINDOWFOCUSLOST)
        )
        for _ in range(60):
            self.entrada.avancar_frame()

        self.jogo.processar_tecla.assert_called_once_with(pygame.K_a)


if __name__ == "__main__":
    unittest.main()
