import unittest
from collections import Counter
from unittest.mock import patch

from src.baralhos_criaturas import criar_baralho_criaturas
from src.elementos_interface import baralho, mao
from src.entidades import entidades
from src.invocação import invocação


class CreatureDeckTests(unittest.TestCase):
    def test_deck_has_two_cards_with_each_requested_profile(self) -> None:
        deck = criar_baralho_criaturas()

        self.assertEqual(len(deck.cartas), 24)
        self.assertTrue(all(isinstance(card, invocação) for card in deck.cartas))
        self.assertEqual(
            Counter(card.nomeDaCarta for card in deck.cartas),
            Counter(
                {
                    "E1": 2,
                    "C1": 2,
                    "A1": 2,
                    "F1": 2,
                    "E2": 2,
                    "C2": 2,
                    "A2": 2,
                    "F2": 2,
                    "E3": 2,
                    "C3": 2,
                    "A3": 2,
                    "F3": 2,
                }
            ),
        )

    def test_deck_profiles_keep_the_requested_attributes(self) -> None:
        expected = {
            "E1": (6, 2, 0, 3),
            "C1": (5, 2, 0, 3),
            "A1": (4, 1, 0, 2),
            "F1": (5, 3, 0, 4),
            "E2": (3, 2, 0, 5),
            "C2": (4, 2, 0, 4),
            "A2": (3, 0, 0, 4),
            "F2": (5, 2, 0, 4),
            "E3": (6, 2, 0, 0),
            "C3": (4, 2, 0, 3),
            "A3": (3, 1, 0, 2),
            "F3": (5, 1, 0, 4),
        }

        for card in criar_baralho_criaturas().cartas:
            with self.subTest(nome=card.nomeDaCarta):
                self.assertEqual(
                    (
                        card.hp,
                        card.ataque,
                        card.defesa,
                        card.movimento,
                    ),
                    expected[card.nomeDaCarta],
                )

    def test_two_decks_have_independent_cards_and_each_is_shuffled(self) -> None:
        with patch("src.baralhos_criaturas.random.shuffle") as shuffle:
            first = criar_baralho_criaturas()
            second = criar_baralho_criaturas()

        self.assertEqual(shuffle.call_count, 2)
        self.assertIsNot(first.cartas, second.cartas)
        self.assertTrue(set(first.cartas).isdisjoint(second.cartas))

    def test_shared_purchase_moves_the_top_card_to_either_hand(self) -> None:
        for lado in ("jogador", "oponente"):
            with self.subTest(lado=lado):
                primeira = entidades(0, 0, (0, 0))
                segunda = entidades(0, 0, (0, 0))
                deck = baralho(0, 0, (0, 0), [primeira, segunda])
                hand = mao(0, 0, (0, 0))

                comprada = deck.comprar_carta(hand)

                self.assertIs(comprada, primeira)
                self.assertEqual(hand.cartas, [primeira])
                self.assertEqual(deck.cartas, [segunda])

    def test_purchase_from_empty_deck_leaves_hand_unchanged(self) -> None:
        hand = mao(0, 0, (0, 0))
        deck = baralho(0, 0, (0, 0))

        self.assertIsNone(deck.comprar_carta(hand))
        self.assertEqual(hand.cartas, [])
        self.assertEqual(deck.cartas, [])
        self.assertEqual(deck.quantidade_cartas, 0)


if __name__ == "__main__":
    unittest.main()
