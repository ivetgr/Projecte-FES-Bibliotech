import unittest
from unittest.mock import patch
from models import Biblioteca
from dades import ZONES_INICIALS
from sensors import caducar_reserves, simular_hora, simular_dia, probabilitat_hora


class TestSensors(unittest.TestCase):
    def setUp(self):
        self.b = Biblioteca("Test", ZONES_INICIALS)

    def test_caduca_amb_1_hora_sense_presencia(self):
        self.b.reservar("S-A1")
        self.b.seients["S-A1"].hores_sense_presencia = 1
        self.assertEqual(caducar_reserves(self.b), ["S-A1"])
        self.assertEqual(self.b.seients["S-A1"].estat, "lliure")

    def test_reserva_recent_no_caduca(self):
        self.b.reservar("S-A1")
        caducar_reserves(self.b)
        self.assertEqual(self.b.seients["S-A1"].estat, "reservat")

    @patch("sensors.random.random", return_value=0.1)   # arriba la persona
    def test_reserva_amb_arribada_passa_a_ocupat(self, _):
        self.b.reservar("S-A1")
        simular_hora(self.b)
        self.assertEqual(self.b.seients["S-A1"].estat, "ocupat")

    @patch("sensors.random.random", return_value=0.9)   # no arriba ningú
    def test_reserva_sense_arribada_caduca(self, _):
        self.b.reservar("S-A1")
        caducades = simular_hora(self.b)
        self.assertIn("S-A1", caducades)
        self.assertEqual(self.b.seients["S-A1"].estat, "lliure")

    def test_simular_avanca_l_hora(self):
        simular_hora(self.b)
        self.assertEqual(self.b.hora_actual, 9)

    def test_simular_hora_ho_registra_a_l_historial(self):
        simular_hora(self.b)
        self.assertEqual(len(self.b.historial), 1)
        self.assertEqual(self.b.historial[0]["hora"], 8) #l'hora simulada, no la següent

    def test_simular_dia_sencer(self):
        hores, _ = simular_dia(self.b)                       # comença a les 8 h
        self.assertEqual(hores, 14)                          # de 8 a 21 h
        self.assertEqual((self.b.dia_actual, self.b.hora_actual), (2, 8))
        self.assertEqual([r["hora"] for r in self.b.historial], list(range(8, 22)))

    def test_hora_fora_d_horari(self):
        with self.assertRaises(ValueError):
            probabilitat_hora(7)


if __name__ == "__main__":
    unittest.main()
    