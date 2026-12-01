# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#0B1229"
ACCENT = "#7C5CFF"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"

fig, ax = plt.subplots(figsize=(7.4, 5.0), dpi=200)
ax.set_xlim(-1.4, 8.4)
ax.set_ylim(-3.4, 2.6)
ax.axis("off")
ax.set_aspect("equal")

x = np.linspace(-1, 8, 400)
def sheet(xx):
    dip = -1.55*np.exp(-((xx-3.5)**2)/1.6)
    return dip

y = sheet(x)
ax.plot(x, y, color=NAVY, lw=3.4, zorder=5, solid_capstyle="round")
ax.fill_between(x, y, 0.35, color="#EFEAFB", alpha=0.55, zorder=1)
ax.text(-1.1, 0.55, "Membrane 3D (notre Univers)", color=NAVY, fontsize=10.7,
        fontweight="bold", ha="left")

mx, my = 3.5, -2.55
ax.scatter([mx], [my], s=900, color="#B9A7EA", alpha=0.35, zorder=2)
ax.scatter([mx], [my], s=900, facecolors="none", edgecolors=ACCENT_DK,
           lw=1.6, ls=(0, (4, 3)), zorder=2)
ax.text(mx, my-0.05, "Masse cach\u00e9e\nen 4D", color=ACCENT_DK, fontsize=9.3,
        ha="center", va="center", fontweight="bold", linespacing=1.3, zorder=3)
for ang in np.linspace(200, 340, 5):
    a = np.radians(ang)
    x0, y0 = mx+0.55*np.cos(a), my+0.55*np.sin(a)
    ax.plot([x0, mx + (x0-mx)*0.1 + 0], [y0, sheet(mx)-0.05], color=ACCENT,
             lw=0.9, alpha=0.4, ls=":", zorder=1)

bx = np.linspace(0.4, 6.8, 26)
by = sheet(bx) + 0.14
ax.plot(bx, by, color=GOLD, lw=1.6, ls="--", alpha=0.85, zorder=6)
ax.scatter([bx[-3]], [by[-3]], s=170, color=GOLD, zorder=7, edgecolors="white", lw=1.4)
ax.text(bx[-3]+0.35, by[-3]+0.55, "Trajectoire d\u00e9vi\u00e9e\n(effet \u00ab mati\u00e8re noire \u00bb)",
        color="#8A6D1F", fontsize=9.3, ha="left", va="center", linespacing=1.3,
        fontweight="bold")
ax.scatter([bx[0]], [by[0]], s=90, color=GOLD, zorder=7, alpha=0.5)

ax.set_title("La mati\u00e8re noire comme ombre gravitationnelle de la 4D",
             fontsize=12.5, color=NAVY, fontweight="bold", pad=10)

plt.tight_layout(pad=0.4)
plt.savefig("/home/claude/assets/fig_matiere_noire.png", dpi=200, transparent=True,
            bbox_inches="tight", pad_inches=0.18)
print("saved fig_matiere_noire.png")
