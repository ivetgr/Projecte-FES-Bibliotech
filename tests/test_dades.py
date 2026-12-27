import os
import json
import tempfile
import unittest
import dades


class TestDades(unittest.TestCase):
    def setUp(self):
        # Fem servir una carpeta temporal per no tocar el dades.json de veritat
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = os.path.join(self.carpeta.name, "dades.json")

    def tearDown(self):
        self.carpeta.cleanup()

    def test_desar_i_carregar_recupera_l_estat(self):
        b = dades.crear_biblioteca_inicial()
        b.reservar("S-B3")
        b.seients["G-A1"].estat = "ocupat"
        b.hora_actual = 15
        dades.desar(b, self.ruta)

        b2 = dades.carregar(self.ruta)
        self.assertEqual(b2.seients["S-B3"].estat, "reservat")
        self.assertEqual(b2.seients["G-A1"].estat, "ocupat")
        self.assertEqual(b2.hora_actual, 15)

    def test_l_historial_es_desa_i_es_recupera(self):
        b = dades.crear_biblioteca_inicial()
        b.historial.append({"dia": 1, "hora": 8, "ocupacio": 15.4, "zones": {"S": 16.7, "G": 12.5}})
        dades.desar(b, self.ruta)
        self.assertEqual(dades.carregar(self.ruta).historial, b.historial)
        
    def test_historial_incorrecte_dona_error(self):
        b = dades.crear_biblioteca_inicial()
        d = b.a_diccionari()
        d["historial"] = [{"dia": 1, "hora": 8}]
        with open(self.ruta, "w") as f:
            json.dump(d, f)
        with self.assertRaises(ValueError):
            dades.carregar(self.ruta)

    def test_fitxer_inexistent_dona_error(self):
        with self.assertRaises(ValueError):
            dades.carregar(self.ruta)

    def test_json_mal_escrit_dona_error(self):
        with open(self.ruta, "w") as f:
            f.write('{"nom": "x", ')
        with self.assertRaises(ValueError):
            dades.carregar(self.ruta)

    def test_estat_incorrecte_dona_error(self):
        b = dades.crear_biblioteca_inicial()
        d = b.a_diccionari()
        d["seients"][0]["estat"] = "Ocupat"          # amb majúscula: no és vàlid
        with open(self.ruta, "w") as f:
            json.dump(d, f)
        with self.assertRaises(ValueError):
            dades.carregar(self.ruta)


if __name__ == "__main__":
    unittest.main()
