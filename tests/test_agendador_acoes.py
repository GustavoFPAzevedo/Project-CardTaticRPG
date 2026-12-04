import unittest

from src.agendador_acoes import AgendadorAcoes


class AgendadorAcoesTests(unittest.TestCase):
    def test_agendamento_unico_dispara_no_frame_previsto(self) -> None:
        agendador = AgendadorAcoes()
        disparos: list[int] = []
        agendador.agendar(3, lambda: disparos.append(agendador.quadro_atual))

        for _ in range(2):
            agendador.avancar_frame()
        self.assertEqual(disparos, [])

        agendador.avancar_frame()
        self.assertEqual(disparos, [3])

        for _ in range(5):
            agendador.avancar_frame()
        self.assertEqual(disparos, [3])

    def test_agendamento_repetido_pode_ser_cancelado(self) -> None:
        agendador = AgendadorAcoes()
        disparos: list[int] = []
        identificador: int | None = None

        def registrar_disparo() -> None:
            disparos.append(agendador.quadro_atual)
            if len(disparos) == 2 and identificador is not None:
                agendador.cancelar(identificador)

        identificador = agendador.agendar(
            2,
            registrar_disparo,
            repetir=True,
        )
        for _ in range(10):
            agendador.avancar_frame()

        self.assertEqual(disparos, [2, 4])

    def test_intervalo_nao_positivo_e_rejeitado(self) -> None:
        agendador = AgendadorAcoes()

        for intervalo in (0, -1):
            with self.subTest(intervalo=intervalo):
                with self.assertRaises(ValueError):
                    agendador.agendar(intervalo, lambda: None)


if __name__ == "__main__":
    unittest.main()
