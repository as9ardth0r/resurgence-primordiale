# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#0B1229"
ACCENT = "#7C5CFF"
GOLD = "#C9A24B"

fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.6), dpi=200)

def draw_grid_on_surface(ax, kind):
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.2, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    n = 9
    if kind == "flat":
        for v in np.linspace(-1, 1, n):
            ax.plot([-1, 1], [v, v], color=ACCENT, lw=1.1, alpha=0.85)
            ax.plot([v, v], [-1, 1], color=ACCENT, lw=1.1, alpha=0.85)
        ax.text(0, -1.18, "k = 0  \u2014  plat", ha="center", fontsize=11.5,
                color=NAVY, fontweight="bold")
        ax.text(0, 1.12, "g\u00e9od\u00e9siques\nparall\u00e8les", ha="center", fontsize=8.6,
                color="#5B6472", linespacing=1.3)
    elif kind == "closed":
        ell_t = np.linspace(0, 2*np.pi, 200)
        for phase in np.linspace(0, np.pi, n, endpoint=False):
            xs = 0.98*np.cos(ell_t)*np.cos(phase)
            ys = 0.98*np.sin(ell_t)
            ax.plot(xs, ys*0.98, color=GOLD, lw=1.1, alpha=0.85)
        circ = plt.Circle((0,0), 0.98, fill=False, ec=GOLD, lw=1.6, alpha=0.9)
        ax.add_patch(circ)
        ax.text(0, -1.18, "k = +1  \u2014  ferm\u00e9", ha="center", fontsize=11.5,
                color=NAVY, fontweight="bold")
        ax.text(0, 1.12, "g\u00e9od\u00e9siques\nconvergentes", ha="center", fontsize=8.6,
                color="#5B6472", linespacing=1.3)
    else:  # open / saddle
        x = np.linspace(-1.3, 1.3, 200)
        for c in np.linspace(-1.0, 1.0, n):
            y = c + 0.30*(x**2)
            ax.plot(x, y*0.62, color="#B5473A", lw=1.1, alpha=0.85)
        for c in np.linspace(-1.2, 1.2, n):
            yv = np.linspace(-1.1, 1.1, 100)
            xv = c*0.6 - 0.12*(yv**2)*np.sign(c)
            ax.plot(xv*0.9, yv*0.62, color="#B5473A", lw=1.1, alpha=0.55)
        ax.text(0, -1.18, "k = \u22121  \u2014  ouvert", ha="center", fontsize=11.5,
                color=NAVY, fontweight="bold")
        ax.text(0, 1.12, "g\u00e9od\u00e9siques\ndivergentes", ha="center", fontsize=8.6,
                color="#5B6472", linespacing=1.3)

draw_grid_on_surface(axes[0], "open")
draw_grid_on_surface(axes[1], "flat")
draw_grid_on_surface(axes[2], "closed")

fig.suptitle("G\u00e9om\u00e9tries possibles de l\u2019Univers dans la m\u00e9trique FLRW",
             fontsize=13, color=NAVY, fontweight="bold", y=1.04)

plt.tight_layout(pad=0.6)
plt.savefig("/home/claude/assets/fig_flrw.png", dpi=200, transparent=True,
            bbox_inches="tight", pad_inches=0.2)
print("saved fig_flrw.png")
