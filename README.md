# TP3 - Simulación Basada en Agentes (ABS)

Simulación y Modelado - Ingeniería de Sistemas, Universidad Católica Boliviana.

Los modelos están hechos en **NetLogo 7.0.4** (por eso los archivos tienen extensión `.nlogox`, que es el formato de esta versión) y el análisis de datos en **Python 3.10** con pandas y matplotlib.

## Contenido

| Carpeta | Modelo | Archivos |
|---|---|---|
| `ej1_schelling/` | Segregación espacial (Schelling) | `schelling.nlogox`, `resultados_schelling.csv`, `analisis_schelling.py` |
| `ej2_trafico/` | Tráfico Nagel-Schreckenberg | `trafico_nasch.nlogox`, `resultados_trafico.csv`, `analisis_trafico.py` |
| `ej3_incendio/` | Incendio forestal (percolación) | `incendio_forestal.nlogox`, `resultados_incendio.csv`, `resultados_cortafuegos.csv`, `analisis_incendio.py` |
| `ej4_hormigas/` | Forrajeo de hormigas (estigmergia) | `hormigas.nlogox`, `resultados_hormigas.csv`, `analisis_hormigas.py` |
| `ej5_innovacion/` | Difusión de una innovación (ODD) | `difusion_innovacion.nlogox`, `graficas_innovacion.py` |
| `ej6_comunes/` | Tragedia de los comunes (ODD) | `tragedia_comunes.nlogox`, `graficas_comunes.py` |
| `ej7_boids/` | Flocking (Boids) | `boids.nlogox`, `resultados_boids.csv`, `resultados_tension.csv`, `analisis_boids.py` |
| `informe/` | Informe final en PDF | |

En cada carpeta:
- `resultados_*.csv`: salida de BehaviorSpace en formato Table.
- `resumen_*.csv`: media y desviación estándar por nivel (lo genera el script).
- `grafica*.png`: gráficas generadas con Python.
- `capturas/`: imágenes de la vista del mundo en distintos momentos y datos de los gráficos de NetLogo (`export-view` y `export-plot`).

Las respuestas a las preguntas de cada ejercicio están al final de su script de Python.

## Cómo reproducir

1. Abrir el `.nlogox` en NetLogo 7, `setup` y `go`.
2. Los experimentos están guardados en el modelo (Herramientas > BehaviorSpace). También se pueden correr desde consola:

```
"C:\Program Files\NetLogo 7.0.4\NetLogo_Console.exe" --headless --model ej1_schelling/schelling.nlogox --experiment barrido_umbral --table ej1_schelling/resultados_schelling.csv
```

| Modelo | Experimento(s) |
|---|---|
| Schelling | `barrido_umbral` |
| Tráfico | `diagrama_fundamental` |
| Incendio | `barrido_probabilidad`, `cortafuegos` |
| Hormigas | `evaporacion` |
| Boids | `barrido_alineacion`, `tension_reglas` |

3. Correr el script de análisis:

```
pip install pandas matplotlib
python ej1_schelling/analisis_schelling.py
```
"# tp3-abs-netlogo" 
