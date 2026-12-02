# TP3 - Ejercicio 6: biomasa y riqueza para distintas cantidades de pesca
# (datos exportados con export-plot desde NetLogo, 50 pescadores, regeneracion 0.1)

import csv
import os
import pandas as pd
import matplotlib.pyplot as plt

carpeta = os.path.dirname(os.path.abspath(__file__))
caps = os.path.join(carpeta, "capturas")


def leer_plot(ruta):
    filas = list(csv.reader(open(ruta, encoding="utf-8")))
    i = next(k for k, f in enumerate(filas) if f[:2] == ["x", "y"])
    nombres = [n.strip('"') for n in filas[i - 1][::4]]
    pens = {}
    for j, nombre in enumerate(nombres):
        datos = [(float(f[4 * j]), float(f[4 * j + 1])) for f in filas[i + 1:]
                 if len(f) > 4 * j + 1 and f[4 * j] != ""]
        pens[nombre] = pd.DataFrame(datos, columns=["x", "y"])
    return pens


fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
for c in [10, 20, 30, 40]:
    d = leer_plot(os.path.join(caps, f"biomasa_pesca{c}.csv"))["biomasa"]
    ax[0].plot(d["x"], d["y"], lw=2, label=f"cantidad-pesca = {c} (extrae {50 * c}/tick)")
    print(f"pesca {c}: biomasa al final = {d['y'].iloc[-1]:.1f}%, "
          f"llega a 0 en el tick {d.loc[d['y'] == 0, 'x'].min() if (d['y'] == 0).any() else '-'}")
ax[0].set_xlim(0, 400)
ax[0].set_xlabel("ticks")
ax[0].set_ylabel("biomasa total (% de la capacidad)")
ax[0].set_title("Biomasa del banco de peces")
ax[0].grid(alpha=0.3)
ax[0].legend(fontsize=8)

for c, color in [(10, "tab:blue"), (40, "tab:red")]:
    r = leer_plot(os.path.join(caps, f"riqueza_pesca{c}.csv"))
    ax[1].plot(r["promedio"]["x"], r["promedio"]["y"], color=color, lw=2, label=f"promedio (pesca {c})")
    ax[1].fill_between(r["minima"]["x"], r["minima"]["y"], r["maxima"]["y"], color=color, alpha=0.15)
ax[1].set_xlabel("ticks")
ax[1].set_ylabel("riqueza (franja = minimo a maximo)")
ax[1].set_title("Riqueza de los pescadores")
ax[1].grid(alpha=0.3)
ax[1].legend()
fig.tight_layout()
fig.savefig(os.path.join(carpeta, "grafica_biomasa_riqueza.png"), dpi=150)
plt.show()

# Observaciones:
# - Con pesca 10 (500 por tick) el banco baja y se estabiliza cerca del 88%:
#   la regeneracion logistica alcanza a reponer lo que se saca.
# - Con 20, 30 y 40 la biomasa llega a 0. Lo curioso es que con 20 se extraen
#   1000 por tick, menos que la regeneracion maxima teorica (1562), y aun asi
#   colapsa: como todos van al parche con mas peces, vacian zonas enteras y un
#   parche con biomasa menor a ~5 ya no se recupera (el crecimiento redondeado da 0).
# - Con pesca 40 al principio se enriquecen mas rapido, pero despues del colapso
#   la riqueza se queda congelada: lo racional para cada uno destruye el recurso
#   de todos (tragedia de los comunes).
