# TP3 - Ejercicio 4: efecto de la tasa de evaporacion en el forrajeo

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

carpeta = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(carpeta, "resultados_hormigas.csv"), skiprows=6)

resumen = df.groupby("tasa_evaporacion").agg(
    comida_media=("comida_recolectada", "mean"),
    comida_std=("comida_recolectada", "std"),
    pctA_media=("porcentaje_A", "mean"),
    pctA_std=("porcentaje_A", "std"),
    viajesA=("viajes_A", "mean"),
    viajesB=("viajes_B", "mean"),
).reset_index()
resumen["pctB_media"] = 100 - resumen["pctA_media"]

print(resumen.round(2).to_string(index=False))
resumen.to_csv(os.path.join(carpeta, "resumen_hormigas.csv"), index=False)

# Grafica 1: tasa vs comida recolectada
plt.figure(figsize=(7, 5))
plt.errorbar(resumen["tasa_evaporacion"], resumen["comida_media"], yerr=resumen["comida_std"],
             fmt="o-", capsize=4)
plt.xlabel("tasa_evaporacion")
plt.ylabel("comida recolectada en 1000 ticks (media ± DE)")
plt.title("Hormigas: recoleccion segun la evaporacion")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica1_comida.png"), dpi=150)

# Grafica 2: barras % de explotacion fuente A vs fuente B
x = np.arange(len(resumen))
ancho = 0.38
plt.figure(figsize=(8, 5))
plt.bar(x - ancho / 2, resumen["pctA_media"], ancho, yerr=resumen["pctA_std"], capsize=3,
        label="Fuente A (cercana)", color="tab:cyan")
plt.bar(x + ancho / 2, resumen["pctB_media"], ancho, yerr=resumen["pctA_std"], capsize=3,
        label="Fuente B (lejana)", color="tab:blue")
plt.xticks(x, [f"{t:.2f}" for t in resumen["tasa_evaporacion"]])
plt.axhline(50, color="gray", ls=":")
plt.xlabel("tasa_evaporacion")
plt.ylabel("% de viajes")
plt.ylim(0, 110)
plt.title("Explotacion de cada fuente")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica2_fuentes.png"), dpi=150)
plt.show()

# ---------------------------------------------------------------------------
# RESPUESTAS
# ---------------------------------------------------------------------------
# 1) Evaporacion optima:
#    La mejor tasa fue 0.05, con 935 unidades en 1000 ticks (DE 57), seguida de
#    0.10 (830). Con 0.01 se recolecto menos (769): la feromona dura demasiado,
#    se acumula en casi todos los caminos que se usaron alguna vez (incluidos los
#    rastros viejos y el de la fuente lejana) y como la regla es seguir cualquier
#    parche con mas de 0.1, las hormigas siguen rastros que ya no sirven en lugar
#    de los mejores; el sistema "no olvida". Con 0.50 es todavia peor (312): un
#    deposito de 15 baja de 0.1 en unos 8 ticks, el rastro desaparece antes de que
#    otra hormiga lo encuentre y la busqueda termina siendo casi aleatoria. La
#    evaporacion tiene que ser lo bastante baja para que el camino dure y lo
#    bastante alta para borrar los caminos malos.
#
# 2) Emergencia del camino mas corto:
#    En todas las tasas la fuente A recibe mas viajes que la B (entre 60% y 75%).
#    Ninguna hormiga sabe donde esta la comida, la preferencia sale de la feromona:
#    un viaje de ida y vuelta a A es mas corto, entonces en el mismo tiempo el
#    camino a A recibe mas depositos que el de B, y cada celda de ese camino se
#    refuerza mas seguido de lo que se evapora. El camino a B es mas largo, sus
#    celdas pasan mas tiempo sin refuerzo y se debilitan. Ademas A esta mas cerca
#    del nido y las exploradoras la encuentran antes. Mas feromona atrae mas
#    hormigas, que depositan mas feromona (retroalimentacion positiva), y el camino
#    corto termina ganando. Con evaporacion 0.20 la preferencia es la mas fuerte
#    (75%) porque el camino largo se borra mas facil.
