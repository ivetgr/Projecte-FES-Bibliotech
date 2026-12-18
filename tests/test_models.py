import unittest
from models import Biblioteca
from dades import ZONES_INICIALS


class TestModels(unittest.TestCase):
    def setUp(self):
        self.b = Biblioteca("Test", ZONES_INICIALS)

    def test_crear_biblioteca(self):
        # 3x6 (Silenci) + 2x4 (Treball en grup) = 26 seients, tots lliures
        self.assertEqual(len(self.b.seients), 26)
        self.assertTrue(all(s.estat == "lliure" for s in self.b.seients.values()))

    def test_reservar_seient_lliure(self):
        self.b.reservar("S-B3")
        self.assertEqual(self.b.seients["S-B3"].estat, "reservat")

    def test_codi_en_minuscules_i_amb_espais(self):
        self.b.reservar("  s-b3 ")
        self.assertEqual(self.b.seients["S-B3"].estat, "reservat")

    def test_reservar_seient_no_lliure_dona_error(self):
        self.b.reservar("S-A1")
        with self.assertRaises(ValueError):
            self.b.reservar("S-A1")                  # ja reservat
        self.b.seients["S-A2"].estat = "ocupat"
        with self.assertRaises(ValueError):
            self.b.reservar("S-A2")                  # ocupat

    def test_alliberar_seient_reservat(self):
        self.b.reservar("S-A1")
        self.b.alliberar("S-A1")
        self.assertEqual(self.b.seients["S-A1"].estat, "lliure")

    def test_alliberar_seient_no_reservat_dona_error(self):
        with self.assertRaises(ValueError):
            self.b.alliberar("S-A1")                 # lliure
        self.b.seients["S-A2"].estat = "ocupat"
        with self.assertRaises(ValueError):
            self.b.alliberar("S-A2")                 # ocupat

    def test_codi_inexistent_dona_error(self):
        with self.assertRaises(ValueError):
            self.b.reservar("Z-99")

    def test_ocupacio(self):
        # 2 ocupats + 1 reservat a la zona G (8 seients) = 37,5 %
        self.b.seients["G-A1"].estat = "ocupat"
        self.b.seients["G-A2"].estat = "ocupat"
        self.b.reservar("G-B1")
        self.assertAlmostEqual(self.b.ocupacio("G"), 37.5)
        self.assertAlmostEqual(self.b.ocupacio(), 3 / 26 * 100)

    def test_a_les_21h_canvia_de_dia_i_es_buida(self):
        self.b.hora_actual = 21
        self.b.reservar("S-A1")
        self.b.avancar_hora()
        self.assertEqual((self.b.dia_actual, self.b.hora_actual), (2, 8))
        self.assertEqual(self.b.seients["S-A1"].estat, "lliure")


if __name__ == "__main__":
    unittest.main()
