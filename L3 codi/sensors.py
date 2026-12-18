import random

limit_hores_sense_presencia = 1
prob_arribada = 0.5

taula_afluencia = [
    (8, 8, 0.2), (9, 9, 0.5), (10, 12, 0.8), (13, 14, 0.45), 
    (15, 15, 0.6), (16, 18, 0.95), (19, 19, 0.7), (20, 21, 0.3)
]

def prob_hora(h):
    for inici, fi, p in taula_afluencia:
        if inici <= h <= fi:
            return p
        raise ValueError(f"L'hora {h} esta fora de l'horari d'obertura de la biblioteca (8h-21h).")


def caducar_reserves(biblioteca):
    caducades = []
    for s in biblioteca.seients.values():
        if s.estat == "reservat" and s.hores_sense_presencia >= limit_hores_sense_presencia:
            s.estat = "lliure"
            s.hores_sense_presencia = 0
            caducades.append(s.id)
    return caducades


def simular_hora(biblioteca):
    p = prob_hora(biblioteca.hora_actual)
    for s in biblioteca.seients.values():
        r = random.random()
        if s.estat == "lliure":
            if r < p:
                s.estat = "ocupat"
        elif s.estat == "ocupat":
                if r < 1 - p:
                    s.estat == "lliure"
        elif s.estat == "reservat":
                if r < prob_arribada:
                    s.estat = "ocupat"
                    s.hores_sense_presencia = 0
                else:
                    s.hores_sense_presencia += 1
    caducades = caducar_reserves(biblioteca)
    biblioteca.avancar_hora()
    return caducades
    
