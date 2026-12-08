"""Visual de Python para Power BI: tarta multinivel (anillo interior = profundidad, exterior = magnitud).
Sin etiquetas en el grafico; porcentajes y descripciones en la leyenda de la derecha.
Campos a arrastrar: ID, Depth_Class, Mag_Class"""
import matplotlib.pyplot as plt
import pandas as pd

LOCAL = "dataset" not in globals()   # True = prueba fuera de Power BI
if LOCAL:
    import sys, matplotlib; matplotlib.use("Agg"); dataset = pd.read_csv(sys.argv[1])
df = dataset
inner = df.groupby("Depth_Class")["ID"].count()
outer = df.groupby(["Depth_Class", "Mag_Class"])["ID"].count()
tot = inner.sum()
nombres_in = [i.split(" ", 1)[1].split(" (")[0] for i in inner.index]

fig, ax = plt.subplots(figsize=(11, 6.5))
c_in = ["#4c78a8", "#f58518", "#e45756"]
ax.pie(inner, radius=1.0, colors=c_in, startangle=90, counterclock=False,
       wedgeprops=dict(width=0.40, edgecolor="white", linewidth=1.5))

cols = [plt.cm.Blues, plt.cm.Oranges, plt.cm.Reds]
colors, ley_out = [], []
for i, g in enumerate(inner.index):
    n = len(outer[g])
    for k, (m, v) in enumerate(outer[g].items()):
        c = cols[i](0.30 + 0.6 * k / max(n - 1, 1)); colors.append(c)
        ley_out.append((c, f"{nombres_in[i]}  |  {m.split(' ', 1)[1]}:  {v / tot:.1%}  ({v:,})"))
ax.pie(outer, radius=1.42, colors=colors, startangle=90, counterclock=False,
       wedgeprops=dict(width=0.42, edgecolor="white", linewidth=1.5))
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5); ax.set_aspect("equal")

box = lambda c: plt.Rectangle((0, 0), 1, 1, color=c)
leg1 = ax.legend([box(c) for c in c_in],
                 [f"{n}:  {v / tot:.1%}  ({v:,})" for n, v in zip(nombres_in, inner)],
                 title="Anillo interior: profundidad", loc="upper left", bbox_to_anchor=(1.12, 0.95),
                 fontsize=9, title_fontsize=10, frameon=False, alignment="left")
ax.add_artist(leg1)
ax.legend([box(c) for c, _ in ley_out], [t for _, t in ley_out],
          title="Anillo exterior: profundidad | magnitud", loc="upper left", bbox_to_anchor=(1.12, 0.62),
          fontsize=9, title_fontsize=10, frameon=False, alignment="left")
fig.suptitle("Sismos: profundidad (anillo interior) y magnitud (anillo exterior)", fontsize=13, y=0.98)
plt.subplots_adjust(left=0.0, right=0.60, top=0.92, bottom=0.02)
plt.savefig("preview_tarta.png", dpi=100) if LOCAL else plt.show()
