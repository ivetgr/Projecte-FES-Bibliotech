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

### Dades d'exemple

`dades_exemple.json` conté una biblioteca amb dos dies d'historial ja simulats, per provar
directament les estadístiques (opció 6) i la predicció (opció 7). Per fer-lo servir:

```
cp dades_exemple.json dades.json
python main.py
```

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
| `experiment_200_dies.py` | Simula 200 dies i compara l'ocupació amb la taula d'afluència (memòria, apartat 5.3) |
| `dades_exemple.json` | Dades d'exemple amb dos dies d'historial |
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

Per provar les estadístiques i la predicció, simuleu primer un o dos dies sencers (opció 8),
o feu servir les dades d'exemple.