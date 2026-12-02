# TP3 - Ejercicio 1: analisis del barrido de umbral (Schelling)
# Lee la salida de BehaviorSpace (formato Table) y saca media y desviacion
# estandar de la similitud real y de los ticks de convergencia.

import csv
import os
import pandas as pd
import matplotlib.pyplot as plt

carpeta = os.path.dirname(os.path.abspath(__file__))


def leer_plot(ruta):
    """lee un csv de export-plot de NetLogo -> {pen: DataFrame(x, y)}"""
    filas = list(csv.reader(open(ruta, encoding="utf-8")))
    i = next(k for k, f in enumerate(filas) if f[:2] == ["x", "y"])
    nombres = [n.strip('"') for n in filas[i - 1][::4]]
    pens = {}
    for j, nombre in enumerate(nombres):
        datos = [(float(f[4 * j]), float(f[4 * j + 1])) for f in filas[i + 1:]
                 if len(f) > 4 * j + 1 and f[4 * j] != ""]
        pens[nombre] = pd.DataFrame(datos, columns=["x", "y"])
    return pens


# las primeras 6 filas del csv son metadatos de NetLogo
df = pd.read_csv(os.path.join(carpeta, "resultados_schelling.csv"), skiprows=6)

resumen = df.groupby("umbral_similitud").agg(
    similitud_media=("%_similitud_real", "mean"),
    similitud_std=("%_similitud_real", "std"),
    ticks_media=("ticks", "mean"),
    ticks_std=("ticks", "std"),
    felices_media=("%_felices", "mean"),
    corridas_sin_converger=("%_felices", lambda s: (s < 100).sum()),
).reset_index()

pd.set_option("display.width", 120)
print("Resumen por umbral (30 replicas cada uno)")
print(resumen.round(2).to_string(index=False))
resumen.to_csv(os.path.join(carpeta, "resumen_schelling.csv"), index=False)

# Grafica 1: umbral vs similitud real con barras de error y la recta y = x
plt.figure(figsize=(7, 5))
plt.errorbar(resumen["umbral_similitud"], resumen["similitud_media"],
             yerr=resumen["similitud_std"], fmt="o-", capsize=4, label="similitud real (media ± DE)")
plt.plot([0, 100], [0, 100], "k--", label="y = x (lo que pide cada agente)")
plt.xlabel("umbral_similitud (%)")
plt.ylabel("% similitud real promedio")
plt.title("Schelling: umbral individual vs similitud real")
plt.xlim(0, 90)
plt.ylim(0, 100)
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica1_similitud.png"), dpi=150)

# Grafica 2: umbral vs ticks de convergencia
plt.figure(figsize=(7, 5))
plt.errorbar(resumen["umbral_similitud"], resumen["ticks_media"],
             yerr=resumen["ticks_std"], fmt="s-", color="tab:red", capsize=4)
plt.axhline(500, color="gray", ls=":", label="limite de 500 ticks")
plt.xlabel("umbral_similitud (%)")
plt.ylabel("ticks promedio hasta converger")
plt.title("Schelling: tiempo de convergencia")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica2_convergencia.png"), dpi=150)

# Extra: evolucion de una corrida para umbral 30, 70 y 80 (exportado de NetLogo)
fig, ax = plt.subplots(1, 3, figsize=(13, 4), sharey=True)
for a, u in zip(ax, [30, 70, 80]):
    d = leer_plot(os.path.join(carpeta, "capturas", f"evolucion_umbral{u}.csv"))
    a.plot(d["% felices"]["x"], d["% felices"]["y"], label="% felices")
    a.plot(d["% similitud"]["x"], d["% similitud"]["y"], label="% similitud real")
    a.set_title(f"umbral = {u}%")
    a.set_xlabel("ticks")
    a.grid(alpha=0.3)
ax[0].set_ylabel("%")
ax[0].legend()
fig.tight_layout()
fig.savefig(os.path.join(carpeta, "grafica_evolucion.png"), dpi=150)
plt.show()

# ---------------------------------------------------------------------------
# RESPUESTAS
# ---------------------------------------------------------------------------
# 1) Con umbral del 30%:
#    Con umbral 30% la similitud real promedio fue de 74.3% (DE 0.9 en las
#    30 replicas), o sea mas del doble de lo que cada agente pide. Pasa porque las
#    mudanzas se encadenan: cuando un agente insatisfecho se va, su antiguo barrio
#    pierde un vecino distinto y los que quedan ahi suben su similitud, y en el
#    barrio al que llega puede dejar insatisfecho a alguien del otro grupo, que
#    tambien se muda. Este efecto domino va formando bloques homogeneos aunque
#    nadie quiera vivir solo con los suyos. Como referencia, con umbral 10% casi
#    nadie se mueve y la similitud queda en 52%, que es mas o menos lo que da una
#    distribucion al azar con dos grupos iguales. Lo que se ve a nivel macro no se
#    puede deducir mirando solo la regla individual (es un fenomeno emergente).
#
# 2) Colapso del sistema:
#    Hasta 50% converge en menos de 17 ticks. En 60% y 70% ya tarda bastante mas
#    (34 y 61 ticks en promedio) pero igual llega al 100% de felices y la
#    segregacion es casi total (99.5% con umbral 70). El colapso esta en 80%:
#    ninguna de las 30 corridas convergio en 500 ticks, solo el ~12% de los agentes
#    queda feliz y la similitud cae a 52%, igual que al azar. Con un umbral tan
#    exigente casi nadie encuentra un lugar que le sirva, todos se mueven todo el
#    tiempo y los grupos no alcanzan a formarse, el sistema se queda en un estado
#    de agitacion permanente.
