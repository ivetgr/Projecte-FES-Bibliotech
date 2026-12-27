import dades
import estadistiques as est
from sensors import simular_hora, simular_dia

FITXER = "dades.json"


def carregar_biblioteca():
    """Intenta carregar el JSON; si no es pot, crea una biblioteca nova."""
    try:
        return dades.carregar(FITXER)
    except ValueError as e:
        print(f"Avís: {e} Es crea una biblioteca nova.")
        return dades.crear_biblioteca_inicial()


def desar_biblioteca(biblioteca):
    try:
        dades.desar(biblioteca, FITXER)
    except ValueError as e:
        print(f"Avís: {e}")


def mostrar_menu(biblioteca):
    print()
    print(f"===== BIBLIOTECH ===== Dia {biblioteca.dia_actual}, "
          f"{biblioteca.hora_actual:02d}:00")
    print()
    print("1. Veure el mapa de la biblioteca")
    print("2. Consultar l'ocupació")
    print("3. Reservar un seient")
    print("4. Alliberar un seient")
    print("5. Simular sensors IoT (una hora)")
    print("6. Consultar estadístiques")
    print("7. Predir ocupació")
    print("8. Simular un dia sencer")
    print("0. Sortir")
    print()


def demanar_opcio():
    """Retorna l'opció com a enter, o None si no és un número."""
    text = input("Tria una opció: ").strip()
    try:
        return int(text)
    except ValueError:
        return None


def consultar_ocupacio(biblioteca):
    seients = list(biblioteca.seients.values())
    lliures = sum(1 for s in seients if s.estat == "lliure")
    reservats = sum(1 for s in seients if s.estat == "reservat")
    ocupats = sum(1 for s in seients if s.estat == "ocupat")
    print(f"Seients totals: {len(seients)}")
    print(f"Lliures: {lliures}  Reservats: {reservats}  Ocupats: {ocupats}")
    print(f"Ocupació total: {biblioteca.ocupacio():.1f}%")
    for z in biblioteca.zones:
        print(f"  Zona {z['nom']} ({z['codi']}): "
              f"{biblioteca.ocupacio(z['codi']):.0f}%")


def reservar_seient(biblioteca):
    codi = input("Codi del seient (p. ex. S-B3): ")
    try:
        biblioteca.reservar(codi)
        print(f"Seient {codi.strip().upper()} reservat correctament.")
        desar_biblioteca(biblioteca)
    except ValueError as e:
        print(e)


def alliberar_seient(biblioteca):
    codi = input("Codi del seient (p. ex. S-B3): ")
    try:
        biblioteca.alliberar(codi)
        print(f"Seient {codi.strip().upper()} alliberat correctament.")
        desar_biblioteca(biblioteca)
    except ValueError as e:
        print(e)


def simular_sensors(biblioteca):
    hora_simulada = biblioteca.hora_actual
    try:
        caducades = simular_hora(biblioteca)
    except ValueError as e:
        print(e)
        return
    print(f"Simulada l'hora de les {hora_simulada:02d}:00.")
    if caducades:
        print("Reserves caducades: " + ", ".join(caducades))
    else:
        print("No ha caducat cap reserva.")
    print()
    print(biblioteca.mapa())
    desar_biblioteca(biblioteca)


def simular_dia_sencer(biblioteca):
    dia = biblioteca.dia_actual
    hora_inici = biblioteca.hora_actual
    hores, caducades = simular_dia(biblioteca)
    registres_del_dia = biblioteca.historial[-hores:]
    mitjana_dia = est.mitjana([r["ocupacio"] for r in registres_del_dia])
    print(f"Simulat el dia {dia}: {hores} hores, de les {hora_inici:02d}:00 a les 21:00.")
    print(f"Ocupació mitjana del dia: {mitjana_dia:.1f}%")
    print(f"Reserves caducades: {len(caducades)}")
    print(f"Ara és el dia {biblioteca.dia_actual} a les 08:00 "
          f"i la biblioteca torna a estar buida.")
    desar_biblioteca(biblioteca)


def noms_zones(biblioteca):
    noms = {}
    for z in biblioteca.zones:
        noms[z["codi"]] = z["nom"]
    return noms


def text_dies(n):
    return "1 dia" if n == 1 else f"{n} dies"


def barra(percentatge):
    """Barra de text: un # per cada 5 %."""
    return "#" * round(percentatge / 5)


def consultar_estadistiques(biblioteca):
    historial = biblioteca.historial
    try:
        mitjanes = est.mitjana_per_hora(historial)
    except ValueError as e:
        print(e)
        print("Pots simular un dia sencer amb l'opció 8.")
        return
    dies_diferents = []
    for r in historial:
        if r["dia"] not in dies_diferents:
            dies_diferents.append(r["dia"])
    dies = len(dies_diferents)
    print(f"Dades de {len(historial)} hores simulades ({text_dies(dies)}).")
    print()
    print("Ocupació mitjana per hora:")
    for hora, m in mitjanes.items():
        print(f"  {hora:02d}:00  {barra(m):<20} {m:5.1f}%")
    print()
    print("Ocupació mitjana per zona:")
    noms = noms_zones(biblioteca)
    for codi, m in est.mitjana_per_zona(historial, biblioteca.zones).items():
        print(f"  {noms[codi]} ({codi}): {m:.1f}%")
    print()
    hora, m = est.hora_punta(historial)
    print(f"Hora punta: {hora:02d}:00 ({m:.0f}%)")
    hora, m = est.hora_tranquilla(historial)
    print(f"Hora més tranquil·la: {hora:02d}:00 ({m:.0f}%)")


def predir_ocupacio(biblioteca):
    text = input("Hora a predir (8-21): ").strip()
    try:
        hora = int(text)
    except ValueError:
        print("Introdueix l'hora com un número, per exemple 10.")
        return
    if hora < est.HORA_OBERTURA or hora > est.HORA_TANCAMENT:
        print(f"L'hora ha d'estar entre {est.HORA_OBERTURA} i {est.HORA_TANCAMENT}.")
        return
    noms = noms_zones(biblioteca)
    codis = ", ".join(noms)
    zona = input(f"Zona ({codis}) o Enter per a tota la biblioteca: ").strip().upper()
    if zona == "":
        zona = None
    elif zona not in noms:
        print(f"La zona {zona} no existeix.")
        return
    try:
        previsio, classe, dies = est.predir(biblioteca.historial, hora, zona)
    except ValueError as e:
        print(e)
        return
    lloc = f"la zona {noms[zona]}" if zona else "tota la biblioteca"
    print(f"Previsió per a les {hora:02d}:00 a {lloc}: {previsio:.0f}% "
          f"(ocupació {classe.upper()})")
    print(f"Calculada amb {text_dies(dies)} de dades.")
    if classe == "alta":
        hora_t, m = est.hora_tranquilla(biblioteca.historial, zona)
        print(f"Consell: costarà trobar lloc. L'hora més tranquil·la és "
              f"les {hora_t:02d}:00 ({m:.0f}%).")
    elif classe == "mitjana":
        print("Consell: hi haurà lloc, però és recomanable reservar.")
    else:
        print("Consell: hi trobaràs lloc fàcilment.")


def main():
    biblioteca = carregar_biblioteca()
    try:
        bucle_menu(biblioteca)
    except (EOFError, KeyboardInterrupt):
        # Ctrl+C o Ctrl+D: desem i sortim sense mostrar cap error
        desar_biblioteca(biblioteca)
        print("\nFins aviat!")


def bucle_menu(biblioteca):
    while True:
        mostrar_menu(biblioteca)
        opcio = demanar_opcio()

        if opcio == 1:
            print(biblioteca.mapa())
        elif opcio == 2:
            consultar_ocupacio(biblioteca)
        elif opcio == 3:
            reservar_seient(biblioteca)
        elif opcio == 4:
            alliberar_seient(biblioteca)
        elif opcio == 5:
            simular_sensors(biblioteca)
        elif opcio == 6:
            consultar_estadistiques(biblioteca)
        elif opcio == 7:
            predir_ocupacio(biblioteca)
        elif opcio == 8:
            simular_dia_sencer(biblioteca)
        elif opcio == 0:
            desar_biblioteca(biblioteca)
            print("Fins aviat!")
            break
        else:
            print("Opció no vàlida. Escriu un número del menú.")


if __name__ == "__main__":
    main()