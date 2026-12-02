# TP3 - Ejercicio 5: curvas de adopcion exportadas desde NetLogo (export-plot)
# El enunciado solo pide el modelo, esto es para mostrar la curva en S en el informe
# y comparar que pasa al cambiar el umbral o sin publicidad.

import csv
import os
import pandas as pd
import matplotlib.pyplot as plt

carpeta = os.path.dirname(os.path.abspath(__file__))
caps = os.path.join(carpeta, "capturas")


def leer_plot(ruta):
    """Lee un csv de export-plot y devuelve {pen: DataFrame(x, y)}"""
    filas = list(csv.reader(open(ruta, encoding="utf-8")))
    i = next(k for k, f in enumerate(filas) if f[:2] == ["x", "y"])
    nombres = [n.strip('"') for n in filas[i - 1][::4]]
    pens = {}
    for j, nombre in enumerate(nombres):
        datos = [(float(f[4 * j]), float(f[4 * j + 1])) for f in filas[i + 1:]
                 if len(f) > 4 * j + 1 and f[4 * j] != ""]
        pens[nombre] = pd.DataFrame(datos, columns=["x", "y"])
    return pens


escenarios = {
    "umbral 0.1": "curva_umbral01.csv",
    "umbral 0.3 (base)": "curva_umbral03.csv",
    "umbral 0.5": "curva_umbral05.csv",
    "umbral 0.3 sin publicidad": "curva_sin_publicidad.csv",
}

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
base = leer_plot(os.path.join(caps, "curva_umbral03.csv"))["adoptantes"]
nuevos = leer_plot(os.path.join(caps, "nuevos_umbral03.csv"))["nuevos"]
ax[0].plot(base["x"], base["y"], color="green", lw=2, label="% adoptantes")
ax0b = ax[0].twinx()
ax0b.bar(nuevos["x"], nuevos["y"], color="orange", alpha=0.5, label="nuevos por tick")
ax[0].set_xlabel("ticks")
ax[0].set_ylabel("% adoptantes")
ax0b.set_ylabel("nuevos adoptantes")
ax[0].set_title("Curva de adopcion (umbral 0.3, publicidad 0.01)")
ax[0].grid(alpha=0.3)

for nombre, archivo in escenarios.items():
    d = leer_plot(os.path.join(caps, archivo))["adoptantes"]
    ax[1].plot(d["x"], d["y"], lw=2, label=nombre)
ax[1].set_xlim(0, 150)
ax[1].set_xlabel("ticks")
ax[1].set_ylabel("% adoptantes")
ax[1].set_title("Comparacion de escenarios")
ax[1].grid(alpha=0.3)
ax[1].legend()
fig.tight_layout()
fig.savefig(os.path.join(carpeta, "grafica_curva_S.png"), dpi=150)
print("ticks hasta 100% (base):", int(base["x"].max()))
plt.show()

# Observaciones:
# - Con umbral 0.3 la curva tiene forma de S: al principio solo adoptan los
#   innovadores y los que convence la publicidad, despues se forman grupos donde
#   la fraccion de vecinos supera el umbral y la adopcion se acelera (el pico de
#   nuevos adoptantes), y al final quedan pocos por convencer y se satura.
# - Con umbral 0.1 casi todos adoptan en los primeros ticks (basta un vecino).
# - Con umbral 0.5 la fase lenta es mas larga porque depende mas de la publicidad.
# - Sin publicidad y umbral 0.3 la difusion se queda estancada en los grupos
#   cercanos a los innovadores: la publicidad es la que "enciende" nuevos focos.
