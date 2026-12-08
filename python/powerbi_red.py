"""Visual de Python para Power BI: diagrama de red Pais -> Clase de magnitud (disposicion en dos columnas).
Campos a arrastrar: ID, Country, Mag_Class"""
import matplotlib.pyplot as plt
import pandas as pd

LOCAL = "dataset" not in globals()   # True = prueba fuera de Power BI
if LOCAL:
    import sys, matplotlib; matplotlib.use("Agg"); dataset = pd.read_csv(sys.argv[1])
df = dataset

top = df["Country"].value_counts().head(12)             # 12 paises con mas sismos
paises = list(top.index)
clases = sorted(df["Mag_Class"].unique())
e = df[df["Country"].isin(paises)].groupby(["Country", "Mag_Class"])["ID"].count()

ypais = {p: i for i, p in enumerate(reversed(paises))}                      # el mayor arriba
yclas = {c: (i + 0.5) * len(paises) / len(clases) - 0.5 for i, c in enumerate(reversed(clases))}
colores = {c: col for c, col in zip(clases, ["#4c78a8", "#f58518", "#e45756", "#54a24b"])}

fig, ax = plt.subplots(figsize=(11, 7))
for (p, c), v in e.items():                              # aristas: grosor = cantidad de sismos
    ax.plot([0, 1], [ypais[p], yclas[c]], color=colores[c], alpha=0.45, lw=0.4 + (v ** 0.5) / 4, solid_capstyle="round")
for p in paises:                                         # nodos de paises
    ax.scatter(0, ypais[p], s=40 + top[p] / 5, color="#555", zorder=3)
    ax.text(-0.03, ypais[p], f"{p}  ({top[p]:,})", ha="right", va="center", fontsize=9)
tot = df["Mag_Class"].value_counts()
for c in clases:                                         # nodos de clases de magnitud
    ax.scatter(1, yclas[c], s=300 + tot[c] / 10, color=colores[c], zorder=3)
    ax.text(1.04, yclas[c], f"{c.split(' ', 1)[1]}\n({tot[c]:,})", ha="left", va="center", fontsize=10)
ax.set_xlim(-0.55, 1.35); ax.axis("off")
ax.set_title("Red: paises con mas sismos (izquierda) y clase de magnitud (derecha)\nGrosor de la linea = cantidad de sismos", fontsize=12)
plt.tight_layout()
plt.savefig("preview_red.png", dpi=90) if LOCAL else plt.show()
