import random
from dades import crear_biblioteca_inicial
from sensors import simular_dia, probabilitat_hora
import estadistiques as est

DIES = 200
random.seed(2027)      # llavor fixa: cada execució dona els mateixos resultats

biblioteca = crear_biblioteca_inicial()
for i in range(DIES):
    simular_dia(biblioteca)

historial = biblioteca.historial
print(f"Dies simulats: {DIES}  -  Registres: {len(historial)}")
print()
print("Hora   p(h)   Ocupació mitjana   Classificació")
for hora, mitjana in est.mitjana_per_hora(historial).items():
    p = probabilitat_hora(hora)
    print(f"{hora:4d}   {p:4.2f}   {mitjana:13.1f}%   {est.classificar(mitjana)}")

print()
hora, m = est.hora_punta(historial)
print(f"Hora punta: {hora}:00 ({m:.1f}%)")
hora, m = est.hora_tranquilla(historial)
print(f"Hora més tranquil·la: {hora}:00 ({m:.1f}%)")
for codi, m in est.mitjana_per_zona(historial, biblioteca.zones).items():
    print(f"Mitjana de la zona {codi}: {m:.1f}%")