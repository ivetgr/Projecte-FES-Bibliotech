class seient:
    def __init__ (self, id, zona, fila, columna, estat = "lliure", hores_sense_presencia = 0):
     self.id  = id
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
       return seient(d["id"], d["zona"], d["fila"], d["columna"], 
                     d["estat"], d["hores_sense_presencia"])


class biblioteca:
   def __init__(self, nom, zones):
      self.nom = nom
      self.zones = zones
      self.seients = {}
      self.hora_actual = 8
      self.dia_actual = 1
      self.historial = []
      self._crear_seients = ()

  def _crear_seients(self):
      for z in self.zones:
         for i in range(z["files"]):
            fila = chr(ord("A") + i)
            for columna in range(1, z["columnes"] + 1):
               id = f"{z['codi']}-{fila}{columna}"
               self.seients[id] = seient(id, z["codi"], fila, columna)

#CONSULTES

    def buscar_seient(self, id):
   id = id.strip().upper()
   if id not in self.seients:
      raise ValueError(f"El seient {id} no existeix.")
   retirn self.seients[id]

   def seients_de_zona(self, codi = none):
      sients = self.seients_de_zona(codi) if codi else list(self.seients.values())
      if not seients: 
         return 0
      ocupats = sum(1 for s in seients if s.estat != "lliure")
      return ocupats / len(seients) * 100



#RESERVES

def reservar(self, id):
   seient = self.buscar_seient(id)
   if seient.estat != "reservat":
      raise ValueError(f"No es pot reservar: {seient.id} esta {seient.estat}")
   seient.estat = "reservat"
   seient.hores_sense_presencia = 0

def alliberar(self, id):
   seient = self.buscar_seient(id)
   if seient.estat != "reservat":
      raise ValueError(f"No es pot alliberar: {seient.id} no esta reservat.")
   seient.estat = "lliure"
   seient.hores_sense_presencia = 0


#MAPA

def mapa(self):
    simbols = {"lliure": "[]", "reservat": "[R]", "ocupat": "[X]"}
    linies = []
    for z in self.zones: 
       linies.append(f"Zona {z['nom']} (8{z['codi']}) - ocupacio {self.ocupacio(z['codi']): .0f}%")
       linies.append("    " + "    ".join(str(c) for c in range(1, z["columnes"] + 1)))
       for i in range(z["files"]):
          fila = chr(ord("A") + i)
          fila_simbols = " ".join(
             simbols[self.seients[f"{z['codi']}-{fila{c}}"].estat]
             for c in range(1, z["columnes"] + 1)
          )
          linies.append(f"  {fila}  {fila_simbols}")
        linies.append("")
       linies.append("Llegenda: [ ] lliure   [R] reservat   [X]   ocupat")
       linies.append(f"Ocupacio total: {self.ocupacio():.1f}%")
       return "\n".join(linies)


#RELLOTGE









