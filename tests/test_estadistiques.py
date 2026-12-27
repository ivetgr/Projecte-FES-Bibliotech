import unittest
from models import Biblioteca
from dades import ZONES_INICIALS
import estadistiques as est


def registre(dia, hora, total, s, g):
    """Crea un registre de l'historial a mà, per a les proves."""
    return {"dia": dia, "hora": hora, "ocupacio": total, "zones": {"S": s, "G": g}}


# Historial conegut: dos dies, tres hores cadascun
HISTORIAL = [
    registre(1, 8, 20, 22, 16),
    registre(1, 10, 60, 70, 40),
    registre(1, 14, 40, 45, 30),
    registre(2, 8, 10, 12, 6),
    registre(2, 10, 80, 90, 60),
    registre(2, 14, 50, 55, 40),
]


class TestEstadistiques(unittest.TestCase):

    def test_registrar_guarda_l_ocupacio_actual(self):
        b = Biblioteca("Test", ZONES_INICIALS)
        b.seients["G-A1"].estat = "ocupat"
        b.seients["G-A2"].estat = "ocupat"           # 2 de 8 a G = 25 %
        r = est.registrar(b)
        self.assertEqual(r, {"dia": 1, "hora": 8, "ocupacio": 7.7,
                             "zones": {"S": 0.0, "G": 25.0}})
        self.assertEqual(b.historial, [r])

    def test_mitjana_per_hora(self):
        self.assertEqual(est.mitjana_per_hora(HISTORIAL), {8: 15, 10: 70, 14: 45})

    def test_mitjana_per_hora_d_una_zona(self):
        self.assertEqual(est.mitjana_per_hora(HISTORIAL, "G"), {8: 11, 10: 50, 14: 35})

    def test_mitjana_per_zona(self):
        mitjanes = est.mitjana_per_zona(HISTORIAL, ZONES_INICIALS)
        self.assertAlmostEqual(mitjanes["S"], (22 + 70 + 45 + 12 + 90 + 55) / 6)
        self.assertAlmostEqual(mitjanes["G"], (16 + 40 + 30 + 6 + 60 + 40) / 6)

    def test_hora_punta_i_tranquilla(self):
        self.assertEqual(est.hora_punta(HISTORIAL), (10, 70))
        self.assertEqual(est.hora_tranquilla(HISTORIAL), (8, 15))

    def test_historial_buit_dona_error(self):
        with self.assertRaises(ValueError):
            est.mitjana_per_hora([])
        with self.assertRaises(ValueError):
            est.hora_punta([])

    def test_classificar_als_llindars(self):
        self.assertEqual(est.classificar(39.9), "baixa")
        self.assertEqual(est.classificar(40), "mitjana")
        self.assertEqual(est.classificar(75), "mitjana")
        self.assertEqual(est.classificar(75.1), "alta")

    def test_predir(self):
        # a les 10 h: 60 % i 80 % -> 70 %, mitjana, amb 2 dies de dades
        self.assertEqual(est.predir(HISTORIAL, 10), (70, "mitjana", 2))

    def test_predir_una_zona(self):
        # zona S a les 10 h: 70 % i 90 % -> 80 %, alta
        self.assertEqual(est.predir(HISTORIAL, 10, "S"), (80, "alta", 2))

    def test_predir_hora_sense_dades_dona_error(self):
        with self.assertRaises(ValueError):
            est.predir(HISTORIAL, 12)

    def test_predir_hora_fora_d_horari_dona_error(self):
        with self.assertRaises(ValueError):
            est.predir(HISTORIAL, 23)


if __name__ == "__main__":
    unittest.main()
