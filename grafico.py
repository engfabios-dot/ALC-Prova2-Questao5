"""Gera a figura tridimensional do exemplo, sem exigir interface gráfica."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from imagem_espelhada import imagem_espelhada

v = np.array([[1.], [2.], [2.]])
a = np.array([[1.], [0.], [1.]])
b = np.array([[1.], [1.], [0.]])
r = imagem_espelhada(v, a, b).ravel()
v, a, b = v.ravel(), a.ravel(), b.ravel()
p = (v + r) / 2
s, t = np.meshgrid(np.linspace(-0.65, 2.2, 15), np.linspace(-0.65, 2.2, 15))
X, Y, Z = [s*a[i] + t*b[i] for i in range(3)]
fig = plt.figure(figsize=(9, 7.3), layout='constrained')
ax = fig.add_subplot(projection='3d')
ax.plot_surface(X, Y, Z, color='#80abc6', alpha=0.24, edgecolor='#91a9b9', linewidth=.22, shade=False)
for q, label, cor in [(v, 'v = (1, 2, 2)', '#173c70'), (r, "v′ = (3, 0, 0)", '#b83232'), (a, 'a', '#21774a'), (b, 'b', '#21774a')]:
    ax.quiver(0, 0, 0, *q, color=cor, linewidth=2.2, arrow_length_ratio=.11)
    offset = np.array([.06,.06,.08])
    ax.text(*(q+offset), label, color=cor, fontsize=10, weight='bold')
ax.plot(*np.array([[0,0,0],p]).T, linestyle='--', color='#333333', linewidth=1.7)
ax.plot(*np.array([v,r]).T, linestyle=':', color='#333333', linewidth=2)
ax.scatter(*p, color='#333333', s=25)
ax.text(*(p + np.array([.08,.1,.12])), 'p = (2, 1, 1)', fontsize=10)
ax.scatter(0,0,0,color='#333333',s=20)
ax.set(xlabel='x', ylabel='y', zlabel='z', xlim=(-1.4,4.5), ylim=(-1,2.7), zlim=(-1,2.7))
ax.set_box_aspect((5.9,3.7,3.7))
ax.view_init(elev=24, azim=-62)
ax.set_title('Plano espelho: x = y + z', fontsize=13, pad=12)
fig.suptitle('Reflexão ortogonal em um plano inclinado', fontsize=17, weight='bold')
fig.savefig(Path(__file__).with_name('exemplo.png'), dpi=180, facecolor='white')
