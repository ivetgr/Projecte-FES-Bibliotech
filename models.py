ESTATS = ("lliure", "reservat", "ocupat")
CLAUS_REGISTRE = ("dia", "hora", "ocupacio", "zones")   # format d'un registre de l'historial


class Seient:
    def __init__(self, id, zona, fila, columna, estat="lliure",
                 hores_sense_presencia=0):
        self.id = id
        self.zona = zona
        self.fila = fila
        self.columna = columna
        self.estat = estat
        self.hores_sense_presencia = hores_sense_presencia

    def a_diccionari(self):
        return {
            "id": self.id,
            "zona": self.zona,
            "fila": self.fila,
            "columna": self.columna,
            "estat": self.estat,
            "hores_sense_presencia": self.hores_sense_presencia,
        }

    @staticmethod
    def des_de_diccionari(d):
        return Seient(d["id"], d["zona"], d["fila"], d["columna"],
                      d["estat"], d["hores_sense_presencia"])


class Biblioteca:
    def __init__(self, nom, zones):
        self.nom = nom
        self.zones = zones   # [{"codi": "S", "nom": "Silenci", "files": 3, "columnes": 6}, ...]
        self.seients = {}    # id -> Seient
        self.hora_actual = 8
        self.dia_actual = 1
        self.historial = []
        self._crear_seients()

    def _crear_seients(self):
        for z in self.zones:
            for i in range(z["files"]):
                fila = chr(ord("A") + i)
                for columna in range(1, z["columnes"] + 1):
                    id = f"{z['codi']}-{fila}{columna}"
                    self.seients[id] = Seient(id, z["codi"], fila, columna)

    # ---------- Consultes ----------

    def buscar_seient(self, id):
        id = id.strip().upper()
        if id not in self.seients:
            raise ValueError(f"El seient {id} no existeix.")
        return self.seients[id]

    def seients_de_zona(self, codi):
        return [s for s in self.seients.values() if s.zona == codi]

    def ocupacio(self, codi=None):
        """Percentatge d'ocupació (ocupats + reservats) de la zona o de tota la biblioteca."""
        seients = self.seients_de_zona(codi) if codi else list(self.seients.values())
        if not seients:
            return 0
        ocupats = sum(1 for s in seients if s.estat != "lliure")
        return ocupats / len(seients) * 100

    # ---------- Reserves ----------

    def reservar(self, id):
        seient = self.buscar_seient(id)
        if seient.estat != "lliure":
            raise ValueError(f"No es pot reservar: {seient.id} està {seient.estat}.")
        seient.estat = "reservat"
        seient.hores_sense_presencia = 0

    def alliberar(self, id):
        seient = self.buscar_seient(id)
        if seient.estat != "reservat":
            raise ValueError(f"No es pot alliberar: {seient.id} no està reservat.")
        seient.estat = "lliure"
        seient.hores_sense_presencia = 0

    # ---------- Mapa ----------

    def mapa(self):
        """Retorna el mapa de totes les zones com a text."""
        simbols = {"lliure": "[ ]", "reservat": "[R]", "ocupat": "[X]"}
        linies = []
        for z in self.zones:
            linies.append(f"Zona {z['nom']} ({z['codi']}) - ocupació {self.ocupacio(z['codi']):.0f}%")
            linies.append("      " + "   ".join(str(c) for c in range(1, z["columnes"] + 1)))
            for i in range(z["files"]):
                fila = chr(ord("A") + i)
                fila_simbols = " ".join(
                    simbols[self.seients[f"{z['codi']}-{fila}{c}"].estat]
                    for c in range(1, z["columnes"] + 1)
                )
                linies.append(f"  {fila}  {fila_simbols}")
            linies.append("")
        linies.append("Llegenda: [ ] lliure   [R] reservat   [X] ocupat")
        linies.append(f"Ocupació total: {self.ocupacio():.1f}%")
        return "\n".join(linies)

    # ---------- Rellotge simulat ----------

    def avancar_hora(self):
        """Avança el rellotge simulat una hora (de 8 a 21)."""
        if self.hora_actual >= 21:
            self.hora_actual = 8
            self.dia_actual += 1
            # decisió nostra: a la nit la biblioteca es buida
            for s in self.seients.values():
                s.estat = "lliure"
                s.hores_sense_presencia = 0
        else:
            self.hora_actual += 1

    # ---------- JSON ----------

    def a_diccionari(self):
        return {
            "nom": self.nom,
            "zones": self.zones,
            "seients": [s.a_diccionari() for s in self.seients.values()],
            "hora_actual": self.hora_actual,
            "dia_actual": self.dia_actual,
            "historial": self.historial,
        }

    @staticmethod
    def des_de_diccionari(d):
        b = Biblioteca(d["nom"], d["zones"])
        ids_esperats = set(b.seients)   # els que toquen segons les zones
        b.seients = {}
        for sd in d["seients"]:
            s = Seient.des_de_diccionari(sd)
            if s.estat not in ESTATS:
                raise ValueError(f"Estat incorrecte al seient {s.id}: {s.estat}")
            b.seients[s.id] = s
        if set(b.seients) != ids_esperats:
            raise ValueError("Els seients del fitxer no coincideixen amb les zones.")
        for r in d["historial"]:
            for clau in CLAUS_REGISTRE:
                if clau not in r:
                    raise ValueError("L'historial té registres incorrectes.")
            for z in d["zones"]:
                if z["codi"] not in r["zones"]:
                    raise ValueError("L'historial té registres incorrectes.")
        b.hora_actual = d["hora_actual"]
        b.dia_actual = d["dia_actual"]
        b.historial = d["historial"]
        return b