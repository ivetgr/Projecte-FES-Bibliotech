HORA_OBERTURA = 8
HORA_TANCAMENT = 21

# Llindars de la classificació (L2, apartat 6.6)
LLINDAR_BAIXA = 40    # menys del 40 % -> baixa
LLINDAR_ALTA = 75     # més del 75 %   -> alta


def registrar(biblioteca):
    """Afegeix a l'historial l'ocupació de l'hora actual: total i per zona.
    Es crida des de simular_hora(), abans d'avançar el rellotge."""
    zones = {}
    for z in biblioteca.zones:
        zones[z["codi"]] = round(biblioteca.ocupacio(z["codi"]), 1)
    registre = {
        "dia": biblioteca.dia_actual,
        "hora": biblioteca.hora_actual,
        "ocupacio": round(biblioteca.ocupacio(), 1),
        "zones": zones,
    }
    biblioteca.historial.append(registre)
    return registre


def mitjana(valors):
    """Mitjana d'una llista de números. Llança ValueError si està buida."""
    if len(valors) == 0:
        raise ValueError("No hi ha dades per calcular la mitjana.")
    return sum(valors) / len(valors)


def valor(registre, zona=None):
    """Ocupació d'un registre: la total, o la d'una zona si se'n dona el codi."""
    if zona is None:
        return registre["ocupacio"]
    return registre["zones"][zona]


def comprovar_historial(historial):
    if len(historial) == 0:
        raise ValueError("Encara no hi ha historial. Simula unes quantes hores primer.")


def mitjana_per_hora(historial, zona=None):
    """Retorna un diccionari {hora: mitjana d'ocupació}, ordenat per hora."""
    comprovar_historial(historial)
    # 1. Agrupem els valors per hora: {8: [20, 10], 10: [60, 80], ...}
    per_hora = {}
    for r in historial:
        hora = r["hora"]
        if hora not in per_hora:
            per_hora[hora] = []
        per_hora[hora].append(valor(r, zona))
    # 2. Calculem la mitjana de cada hora, en ordre
    mitjanes = {}
    for hora in sorted(per_hora):
        mitjanes[hora] = mitjana(per_hora[hora])
    return mitjanes


def mitjana_per_zona(historial, zones):
    """Retorna un diccionari {codi de zona: mitjana d'ocupació}."""
    comprovar_historial(historial)
    mitjanes = {}
    for z in zones:
        valors = []
        for r in historial:
            valors.append(valor(r, z["codi"]))
        mitjanes[z["codi"]] = mitjana(valors)
    return mitjanes


def hora_punta(historial, zona=None):
    """Retorna (hora, mitjana) de l'hora amb més ocupació mitjana."""
    mitjanes = mitjana_per_hora(historial, zona)
    millor_hora = None
    for hora in mitjanes:
        if millor_hora is None or mitjanes[hora] > mitjanes[millor_hora]:
            millor_hora = hora
    return millor_hora, mitjanes[millor_hora]


def hora_tranquilla(historial, zona=None):
    """Retorna (hora, mitjana) de l'hora amb menys ocupació mitjana."""
    mitjanes = mitjana_per_hora(historial, zona)
    millor_hora = None
    for hora in mitjanes:
        if millor_hora is None or mitjanes[hora] < mitjanes[millor_hora]:
            millor_hora = hora
    return millor_hora, mitjanes[millor_hora]


def classificar(percentatge):
    """Classifica una ocupació com a baixa, mitjana o alta."""
    if percentatge < LLINDAR_BAIXA:
        return "baixa"
    elif percentatge <= LLINDAR_ALTA:
        return "mitjana"
    else:
        return "alta"


def predir(historial, hora, zona=None):
    """Predicció de l'ocupació d'una hora: la mitjana dels registres d'aquella hora.
    Retorna (percentatge previst, classificació, nombre de dies amb dades)."""
    if hora < HORA_OBERTURA or hora > HORA_TANCAMENT:
        raise ValueError(f"L'hora ha d'estar entre {HORA_OBERTURA} i {HORA_TANCAMENT}.")
    valors = []
    for r in historial:
        if r["hora"] == hora:
            valors.append(valor(r, zona))
    if len(valors) == 0:
        raise ValueError(f"Encara no hi ha dades de les {hora:02d}:00. "
                         "Simula un dia sencer (opció 8) per tenir-ne.")
    previsio = mitjana(valors)
    return previsio, classificar(previsio), len(valors)
