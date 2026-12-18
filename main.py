import dades
from sensors import simular_hora

FITXER = "dades.json"


def carregar_biblioteca():
    #Intenta carregar el JSON; si no es pot, crea una biblioteca nova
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
    print("5. Simular sensors IoT")
    print("6. Consultar estadístiques")
    print("7. Predir ocupació")
    print("0. Sortir")
    print()


def demanar_opcio():
    #Retorna l'opció com a enter, o None si no és un número.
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
        elif opcio in (6, 7):
            print("Aquesta opció encara no està disponible (entrega final).")
        elif opcio == 0:
            desar_biblioteca(biblioteca)
            print("Fins aviat!")
            break
        else:
            print("Opció no vàlida. Escriu un número del menú.")


if __name__ == "__main__":
    main()