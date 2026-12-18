import json
from models import Biblioteca

ZONES_INICIALS = [
    {"codi": "S", "nom": "Silenci", "files": 3, "columnes": 6},
    {"codi": "G", "nom": "Treball en grup", "files": 2, "columnes": 4},
]


def crear_biblioteca_inicial():
    return Biblioteca("BiblioTech", ZONES_INICIALS)


def desar(biblioteca, ruta="dades.json"):
    try:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(biblioteca.a_diccionari(), f, indent=2, ensure_ascii=False)
    except OSError as e:
        raise ValueError(f"No s'han pogut desar les dades: {e}")


def carregar(ruta="dades.json"):
    try:
        with open(ruta, encoding="utf-8") as f:
            return Biblioteca.des_de_diccionari(json.load(f))
    except FileNotFoundError:
        raise ValueError("No existeix el fitxer de dades.")
    except (ValueError, KeyError, TypeError):
        # ValueError inclou json.JSONDecodeError i els errors de validació de models.py
        raise ValueError("El fitxer de dades està danyat.")
    