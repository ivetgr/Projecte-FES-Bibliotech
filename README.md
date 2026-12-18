# Projecte-FES-Bibliotech
Projecte final de Fonaments d'Enginyeria del Software (FES)
Autores: Itziar Segalés, Ivet Garcia

# Descripció
Aplicació que simula l'ocupació dels seients d'una biblioteca amb dues zones (silenci i treball en grup). Permet veure el mapa de la biblioteca, reservar i alliberar seients, simular una hora amb sensors IoT simulats (afluència aleatòria i caducitat de reserves) i desar l'estat en un fitxer JSON.

# Estat del projecte
- Opcions 1-5 i 0 del menú: funcionen
- Opcions 6 i 7: pendents per la entrega final.

# Estructura
main.py          Menú i interacció amb l'usuari
models.py        Classes Seient i Biblioteca
sensors.py       Simulació d'una hora i caducitat de reserves
dades.py         Lectura i escriptura del JSON
estadistiques.py Estadístiques i predicció (pendent)
tests/           Proves automàtiques
dades.json       Estat desat (es genera en executar)

# Decisions
- Probabilitat d'arribada d'una reserva: 0,5. Es pot canviar a les constants del principi de 'sensors.py'
- A les 21h el rellotge torna a les 8h del dia següent i la biblioteca es buida.
- Només es poden alliberar seients reservats.