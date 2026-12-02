# TP3 - Ejercicio 2: diagrama fundamental del trafico (Nagel-Schreckenberg)
# Se usan los promedios desde el tick 101 hasta el 300 (se descarta el calentamiento),
# que en el modelo son vel_estacionaria y flujo_estacionario.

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


df = pd.read_csv(os.path.join(carpeta, "resultados_trafico.csv"), skiprows=6)

resumen = df.groupby(["p_frenado", "num_coches"]).agg(
    densidad=("densidad", "first"),
    velocidad_media=("vel_estacionaria", "mean"),
    velocidad_std=("vel_estacionaria", "std"),
    flujo_media=("flujo_estacionario", "mean"),
    flujo_std=("flujo_estacionario", "std"),
).reset_index()

pd.set_option("display.width", 120)
print(resumen.round(3).to_string(index=False))
resumen.to_csv(os.path.join(carpeta, "resumen_trafico.csv"), index=False)

etiquetas = {0.0: "p_frenado = 0.0 (ideales)", 0.3: "p_frenado = 0.3 (reales)"}

# Grafica 1: densidad vs velocidad promedio
plt.figure(figsize=(7, 5))
for p, g in resumen.groupby("p_frenado"):
    plt.errorbar(g["densidad"], g["velocidad_media"], yerr=g["velocidad_std"],
                 fmt="o-", capsize=4, label=etiquetas.get(p, p))
plt.xlabel("densidad (coches / celda)")
plt.ylabel("velocidad promedio (celdas / tick)")
plt.title("Diagrama fundamental: velocidad")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica1_velocidad.png"), dpi=150)

# Grafica 2: densidad vs flujo
plt.figure(figsize=(7, 5))
for p, g in resumen.groupby("p_frenado"):
    plt.errorbar(g["densidad"], g["flujo_media"], yerr=g["flujo_std"],
                 fmt="o-", capsize=4, label=etiquetas.get(p, p))
plt.xlabel("densidad (coches / celda)")
plt.ylabel("flujo vehicular (densidad x velocidad)")
plt.title("Diagrama fundamental: flujo")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica2_flujo.png"), dpi=150)

# Extra: diagrama espacio-tiempo de una corrida con 30 coches (exportado del plot de NetLogo)
fig, ax = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
for a, (tag, titulo) in zip(ax, [("p00", "p_frenado = 0.0"), ("p03", "p_frenado = 0.3")]):
    d = leer_plot(os.path.join(carpeta, "capturas", f"espacio_tiempo_{tag}.csv"))["coches"]
    a.scatter(d["x"], d["y"], s=1, c="k")
    a.set_title(f"30 coches, {titulo}")
    a.set_xlabel("posicion (celda)")
ax[0].invert_yaxis()   # el tiempo avanza hacia abajo (con sharey basta invertir uno)
ax[0].set_ylabel("tiempo (ticks)")
fig.suptitle("Diagrama espacio-tiempo: las franjas oscuras que van hacia atras son los atascos")
fig.tight_layout()
fig.savefig(os.path.join(carpeta, "grafica_espacio_tiempo.png"), dpi=150)
plt.show()

# maximos de flujo de cada escenario
for p, g in resumen.groupby("p_frenado"):
    fila = g.loc[g["flujo_media"].idxmax()]
    print(f"p_frenado={p}: flujo maximo {fila['flujo_media']:.3f} en densidad {fila['densidad']:.2f}")

# ---------------------------------------------------------------------------
# RESPUESTAS
# ---------------------------------------------------------------------------
# 1) Capacidad critica:
#    Con p_frenado = 0 el flujo maximo medido fue 0.80 en densidad 0.20
#    (20 coches). Con las densidades del experimento ese es el pico; la teoria del
#    modelo determinista dice que el maximo exacto esta en rho = 1/(vmax+1) = 1/6
#    = 0.167 (flujo 0.83), justo entre 0.1 y 0.2. Antes de ese punto todos van a
#    velocidad 5 y el flujo crece lineal (rho * 5); despues ya no hay espacio para
#    ir a vmax, aparecen colas y el flujo baja como 1 - rho. Con p_frenado = 0.3
#    el maximo es 0.46 y aparece en la densidad mas baja probada (0.10): ya con 20
#    coches los frenazos aleatorios generan atascos fantasma (se ven en el
#    diagrama espacio-tiempo como franjas que se mueven hacia atras).
#
# 2) Impacto humano:
#    La aleatoriedad baja la capacidad de la via de 0.80 a 0.46 (casi 42% menos)
#    y adelanta la densidad critica (de ~0.17-0.20 a 0.10 o menos). A cualquier
#    densidad la velocidad es menor, incluso con pocos coches (4.64 en vez de 5).
#    En variabilidad la diferencia es total: con p = 0 las 30 replicas dan
#    exactamente el mismo valor (DE = 0, el sistema es determinista y siempre llega
#    al mismo estado estable), mientras que con p = 0.3 hay dispersion entre
#    replicas, mas grande cerca de la densidad critica (DE 0.018 del flujo en
#    densidad 0.2) que es donde los atascos se forman y se disuelven solos.
