# TP3 - Ejercicio 7: transicion orden-desorden en Boids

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


df = pd.read_csv(os.path.join(carpeta, "resultados_boids.csv"), skiprows=6)

resumen = df.groupby("peso_alineacion").agg(
    polarizacion_media=("polarizacion", "mean"),
    polarizacion_std=("polarizacion", "std"),
    vecinos_media=("vecinos_promedio", "mean"),
    vecinos_std=("vecinos_promedio", "std"),
).reset_index()
print("Separacion 1.5, cohesion 1.0")
print(resumen.round(3).to_string(index=False))
resumen.to_csv(os.path.join(carpeta, "resumen_boids.csv"), index=False)

# Grafica 1: alineacion vs polarizacion
plt.figure(figsize=(7, 5))
plt.errorbar(resumen["peso_alineacion"], resumen["polarizacion_media"],
             yerr=resumen["polarizacion_std"], fmt="o-", capsize=4)
plt.axhline(0.85, color="gray", ls=":", label="polarizacion = 0.85")
plt.xlabel("peso_alineacion")
plt.ylabel("polarizacion (media ± DE)")
plt.ylim(0, 1.05)
plt.title("Boids: transicion orden-desorden")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica1_polarizacion.png"), dpi=150)

# Grafica 2: alineacion vs vecinos promedio
plt.figure(figsize=(7, 5))
plt.errorbar(resumen["peso_alineacion"], resumen["vecinos_media"],
             yerr=resumen["vecinos_std"], fmt="s-", color="tab:red", capsize=4)
plt.xlabel("peso_alineacion")
plt.ylabel("vecinos promedio en radio 5 (media ± DE)")
plt.title("Boids: agrupamiento")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica2_vecinos.png"), dpi=150)

# Escenario de la pregunta 2: separacion 3, cohesion 3, alineacion 0
t = pd.read_csv(os.path.join(carpeta, "resultados_tension.csv"), skiprows=6)
print("\nSeparacion 3, cohesion 3, alineacion 0 (30 replicas)")
print(f"polarizacion: {t['polarizacion'].mean():.3f} ± {t['polarizacion'].std():.3f}")
print(f"vecinos promedio: {t['vecinos_promedio'].mean():.2f} ± {t['vecinos_promedio'].std():.2f}")

# Extra: polarizacion en el tiempo para algunos pesos (una corrida cada uno)
plt.figure(figsize=(7, 4.5))
for tag, wa in [("00", 0.0), ("03", 0.3), ("10", 1.0), ("25", 2.5)]:
    d = leer_plot(os.path.join(carpeta, "capturas", f"polarizacion_al{tag}.csv"))["polarizacion"]
    plt.plot(d["x"], d["y"], label=f"peso_alineacion = {wa}")
plt.xlabel("ticks")
plt.ylabel("polarizacion")
plt.ylim(0, 1.05)
plt.title("Evolucion de la polarizacion")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica_polarizacion_tiempo.png"), dpi=150)
plt.show()

# ---------------------------------------------------------------------------
# RESPUESTAS
# ---------------------------------------------------------------------------
# 1) Transicion de fase:
#    Con separacion 1.5 y cohesion 1.0 la polarizacion pasa de 0.12 (sin
#    alineacion) a 0.53 con 0.3 y 0.80 con 0.6. Supera 0.85 desde
#    peso_alineacion = 1.0 (0.90 +- 0.04), y con 1.5 y 2.5 ya es 0.95-0.97 con muy
#    poca dispersion. La transicion de movimiento caotico a bandada sincronizada
#    esta entonces entre 0.6 y 1.0. Al mismo tiempo los vecinos promedio suben de
#    5 a 26-29, o sea que alinearse tambien hace que el grupo se mantenga junto.
#
# 2) Tension entre reglas:
#    Con separacion 3, cohesion 3 y alineacion 0 se forman grupitos sueltos que
#    no van a ningun lado: cada agente es atraido al centro del grupo y empujado
#    cuando se acerca mucho, y como no copia el rumbo de los demas termina dando
#    vueltas alrededor del centro (parecido al milling o remolino) con los rumbos
#    apuntando para cualquier lado. En las metricas: la polarizacion queda en
#    0.118 +- 0.058, igual de baja que el caso sin alineacion, porque los rumbos se
#    cancelan; y los vecinos promedio suben poco, 6.5 +- 1.0 contra 5.0, muy lejos
#    de los 26-29 de una bandada alineada. Hay agrupamiento local pero no orden.
