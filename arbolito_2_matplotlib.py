import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig = plt.figure(figsize=(7, 7), facecolor="#0b1020")
ax = fig.add_axes([0, 0, 1, 1], projection="3d", facecolor="#0b1020")

# 1. Ramas: 4000 puntos verdes al azar dentro de un cono
h = 1 - np.sqrt(np.random.rand(4000))
giro = np.random.rand(4000) * 2 * np.pi
radio = (1 - h) * np.random.uniform(0.6, 1, 4000)
ax.scatter(radio * np.cos(giro), radio * np.sin(giro), h,
           c=1 - h, cmap="Greens", vmin=-0.6, s=9, alpha=0.55)

# 2. Luces: una espiral que sube por el cono
z = 1 - np.sqrt(np.linspace(1, 0.002, 260))
vuelta = z * 2 * np.pi * 8
x, y = 1.08 * (1 - z) * np.cos(vuelta), 1.08 * (1 - z) * np.sin(vuelta)
halo = ax.scatter(x, y, z, s=170, alpha=0.25, linewidths=0)
luces = ax.scatter(x, y, z, s=30, alpha=1, linewidths=0)

# 3. Estrella
ax.scatter(0, 0, 1.06, marker="*", s=900, color="#fbbf24")

ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(0, 1.05))
ax.set_box_aspect((1, 1, 1.25), zoom=1.17)
ax.axis("off")

# 4. En cada cuadro: gira la cámara y corren los colores
def animar(i):
    ax.view_init(elev=12, azim=i * 2)
    colores = plt.cm.hsv((z * 3 + i / 60) % 1)
    halo.set_color(colores)
    luces.set_color(colores)

anim = FuncAnimation(fig, animar, frames=180, interval=40)
plt.show()
