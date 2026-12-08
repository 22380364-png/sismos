"""Visual de Python para Power BI: barras 3D Decada x Clase de magnitud.
Campos a arrastrar: ID, Decade, Mag_Class"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

LOCAL = "dataset" not in globals()   # True = prueba fuera de Power BI
if LOCAL:
    import sys, matplotlib; matplotlib.use("Agg"); dataset = pd.read_csv(sys.argv[1])
df = dataset
t = df.pivot_table(index="Decade", columns="Mag_Class", values="ID", aggfunc="count", fill_value=0)
fig = plt.figure(figsize=(10, 7)); ax = fig.add_subplot(111, projection="3d")
xs, ys = np.meshgrid(range(len(t.index)), range(len(t.columns)), indexing="ij")
z = t.values.ravel()
ax.bar3d(xs.ravel(), ys.ravel(), np.zeros_like(z), 0.6, 0.6, z,
         color=plt.cm.inferno(np.interp(z, (z.min(), z.max()), (0.15, 0.9))), shade=True)
ax.set_xticks(np.arange(len(t.index)) + 0.3); ax.set_xticklabels(t.index)
ax.set_yticks(np.arange(len(t.columns)) + 0.3); ax.set_yticklabels([c.split(" ")[1] for c in t.columns])
ax.set_xlabel("Decada"); ax.set_ylabel("Clase"); ax.set_zlabel("Sismos")
ax.view_init(elev=28, azim=-140)
plt.tight_layout()
plt.savefig("preview_barras3d.png", dpi=90) if LOCAL else plt.show()
