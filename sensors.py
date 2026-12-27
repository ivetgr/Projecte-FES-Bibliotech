import random
from estadistiques import registrar

LIMIT_HORES_SENSE_PRESENCIA = 1
PROBABILITAT_ARRIBADA_RESERVA = 0.5

# (hora_inici, hora_fi, probabilitat), taula de l'apartat 5.3 de la L2
TAULA_AFLUENCIA = [(8, 8, 0.2), (9, 9, 0.4), (10, 12, 0.8), (13, 14, 0.45), (15, 15, 0.6), (16, 18, 0.85), (19, 19, 0.55), (20, 21, 0.3),]


def probabilitat_hora(h):
    for inici, fi, p in TAULA_AFLUENCIA:
        if inici <= h <= fi:
            return p
    raise ValueError(f"L'hora {h} està fora de l'horari (8-21).")


def caducar_reserves(biblioteca):
    """Allibera les reserves que porten massa temps sense presència.
    Retorna la llista d'ids alliberats."""
    caducades = []
    for s in biblioteca.seients.values():
        if s.estat == "reservat" and s.hores_sense_presencia >= LIMIT_HORES_SENSE_PRESENCIA:
            s.estat = "lliure"
            s.hores_sense_presencia = 0
            caducades.append(s.id)
    return caducades


def simular_hora(biblioteca):
    """Simula una hora de sensors, la registra a l'historial i avança el rellotge.
    Retorna la llista de reserves caducades."""
    p = probabilitat_hora(biblioteca.hora_actual)
    for s in biblioteca.seients.values():
        r = random.random()          # un sol nombre per seient
        if s.estat == "lliure":
            if r < p:
                s.estat = "ocupat"
        elif s.estat == "ocupat":
            if r < 1 - p:
                s.estat = "lliure"
        elif s.estat == "reservat":
            if r < PROBABILITAT_ARRIBADA_RESERVA:
                s.estat = "ocupat"
                s.hores_sense_presencia = 0
            else:
                s.hores_sense_presencia += 1
    caducades = caducar_reserves(biblioteca)
    registrar(biblioteca)            # ocupació d'aquesta hora, abans d'avançar
    biblioteca.avancar_hora()
    return caducades


def simular_dia(biblioteca):
    """Simula hora a hora fins al tancament (21 h). El rellotge acaba a les 8 h
    del dia següent. Retorna (hores simulades, llista de reserves caducades)."""
    dia = biblioteca.dia_actual
    hores = 0
    caducades = []
    while biblioteca.dia_actual == dia:
        caducades += simular_hora(biblioteca)
        hores += 1
    return hores, caducades
