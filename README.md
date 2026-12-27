# BiblioTech

Simulador d'ocupació d'una biblioteca amb sensors IoT simulats.
Projecte final de Fonaments d'Enginyeria de Software (UAB, 2026–2027).
Autores: Itziar Segalés i Ivet Garcia.

## Requisits

Python 3. No cal cap llibreria externa.

## Com executar-lo

```
python main.py
```

En la primera execució es crea `dades.json`. Si el fitxer no existeix o està danyat,
el programa avisa i crea una biblioteca nova.

## Com executar les proves

Des de la carpeta del projecte:

```
python -m unittest discover -v
```

## Estructura

| Fitxer | Contingut |
| --- | --- |
| `main.py` | Menú del terminal (l'únic fitxer amb `input()` i `print()`) |
| `models.py` | Classes `Seient` i `Biblioteca`: reserves, ocupació, mapa i rellotge simulat |
| `sensors.py` | Simulació dels sensors (una hora o un dia sencer) i caducitat de reserves |
| `estadistiques.py` | Registre d'ocupació, estadístiques, predicció i classificació |
| `dades.py` | Biblioteca inicial i lectura/escriptura del JSON |
| `tests/` | Proves automàtiques amb `unittest` |

## Funcionalitats

1. Veure el mapa de la biblioteca
2. Consultar l'ocupació (global i per zona)
3. Reservar un seient
4. Alliberar un seient
5. Simular els sensors durant una hora
6. Consultar estadístiques (mitjana per hora i per zona, hora punta i hora més tranquil·la)
7. Predir l'ocupació d'una hora, global o per zona, classificada com a baixa, mitjana o alta
8. Simular un dia sencer (genera historial ràpidament)

Per provar les estadístiques i la predicció, simuleu primer un o dos dies sencers (opció 8).
