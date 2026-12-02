# TP3 - Ejercicio 3: umbral critico del incendio (no lo pide el enunciado,
# pero lo hice para responder la pregunta 1 con datos y no solo probando a mano)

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


df = pd.read_csv(os.path.join(carpeta, "resultados_incendio.csv"), skiprows=6)
df["cruzo"] = df["cruzo?"].astype(str).str.lower() == "true"

resumen = df.groupby("probabilidad_propagacion").agg(
    quemado_media=("porcentaje_quemado", "mean"),
    quemado_std=("porcentaje_quemado", "std"),
    prob_cruzar=("cruzo", "mean"),
    ticks_media=("ticks", "mean"),
).reset_index()
print(resumen.round(2).to_string(index=False))
resumen.to_csv(os.path.join(carpeta, "resumen_incendio.csv"), index=False)

fig, ax1 = plt.subplots(figsize=(7, 5))
ax1.errorbar(resumen["probabilidad_propagacion"], resumen["quemado_media"],
             yerr=resumen["quemado_std"], fmt="o-", capsize=3, color="tab:red",
             label="% del bosque quemado")
ax1.set_xlabel("probabilidad_propagacion (%)")
ax1.set_ylabel("% bosque quemado (media ± DE)")
ax1.grid(alpha=0.3)
ax2 = ax1.twinx()
ax2.plot(resumen["probabilidad_propagacion"], resumen["prob_cruzar"] * 100, "s--",
         color="tab:green", label="% de corridas que cruzan")
ax2.set_ylabel("% de corridas en que el fuego llega al otro lado")
ax1.set_title("Incendio: transicion de percolacion (20 replicas por valor)")
fig.legend(loc="upper left", bbox_to_anchor=(0.12, 0.88))
fig.tight_layout()
fig.savefig(os.path.join(carpeta, "grafica_umbral_critico.png"), dpi=150)

# cortafuegos
cf = pd.read_csv(os.path.join(carpeta, "resultados_cortafuegos.csv"), skiprows=6)
cf["cruzo"] = cf["cruzo?"].astype(str).str.lower() == "true"
tabla = cf.groupby(["cortafuegos?", "%_huecos", "probabilidad_propagacion"]).agg(
    quemado=("porcentaje_quemado", "mean"), cruza=("cruzo", "mean")).reset_index()
print("\nCortafuegos:")
print(tabla.round(2).to_string(index=False))
tabla.to_csv(os.path.join(carpeta, "resumen_cortafuegos.csv"), index=False)

# Patches quemados a lo largo del tiempo (lo mismo que el grafico del modelo)
plt.figure(figsize=(7, 5))
for p in [45, 50, 55, 60, 70]:
    d = leer_plot(os.path.join(carpeta, "capturas", f"quemados_prob{p}.csv"))["quemados"]
    plt.plot(d["x"], d["y"], lw=2, label=f"p = {p}%")
plt.xlabel("ticks")
plt.ylabel("patches quemados (negros)")
plt.title("Patches quemados en el tiempo (una corrida por valor)")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica_quemados_tiempo.png"), dpi=150)
plt.show()

# ---------------------------------------------------------------------------
# RESPUESTAS
# ---------------------------------------------------------------------------
# 1) Umbral critico:
#    Con el foco en toda la fila izquierda (bosque de 101x101, 20 replicas por
#    valor) la transicion es muy brusca. Hasta 46% el fuego se apaga enseguida
#    (menos del 10% quemado y nunca cruza). En 50% cruza en 8 de 20 corridas y
#    quema 38% en promedio con mucha dispersion; en 52% ya cruza el 95% de las
#    veces y quema 73%, y desde 54% cruza siempre. Para quemar "casi todo" el
#    bosque (90% o mas) hace falta alrededor de 56-58%. Entonces el umbral
#    critico esta cerca de 50-52%, que coincide con el valor teorico de
#    percolacion de enlaces en una grilla cuadrada (p_c = 0.5).
#
# 2) Cortafuegos:
#    Los cortafuegos son celdas que nunca pueden pasar a rojo, o sea que cortan
#    los caminos por los que se propaga el fuego (bajan la conectividad del
#    bosque). En el modelo agregue un switch "cortafuegos?" que pone dos franjas
#    verticales en x = -17 y x = 17. Si la franja es completa el fuego se frena en
#    la primera y solo se quema la zona izquierda (~31-33% del bosque) aunque la
#    probabilidad sea 80%, y nunca cruza. Pero si la franja tiene huecos el efecto
#    casi desaparece: con 10% de huecos y p = 70 se quema el 97% y cruza en 19 de
#    20 corridas, y con 30% de huecos es igual que no tener nada. O sea que un
#    cortafuegos solo sirve si es continuo, porque basta un camino abierto para
#    que el fuego pase cuando p esta por encima del umbral critico.
