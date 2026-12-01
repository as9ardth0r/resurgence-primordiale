# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#0B1229"
ACCENT = "#7C5CFF"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"

fig, ax = plt.subplots(figsize=(7.6, 5.2), dpi=200)
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.6)
ax.set_aspect("equal")
ax.axis("off")

bulk_color = "#EFEAFB"
ax.add_patch(plt.Rectangle((0.6, 0.8), 8.8, 5.0, facecolor=bulk_color,
                            edgecolor="none", zorder=1))
ax.text(1.7, 5.55, "Volume 4D (le \u00ab\u00a0bulk\u00a0\u00bb)", fontsize=11, color=ACCENT_DK,
        fontweight="bold", ha="left")

x = np.linspace(0.9, 9.1, 400)
y0 = 3.4
wave = 0.10*np.sin(x*1.3)
ax.plot(x, y0 + wave, color=NAVY, lw=4.2, zorder=3, solid_capstyle="round")
ax.text(9.15, y0 + 0.35, "Membrane 3D\n(notre Univers)", fontsize=10.3,
        color=NAVY, fontweight="bold", ha="left", va="center", linespacing=1.3)

ax.fill_between(x, y0+wave, 5.8, color="#E7E2F9", alpha=0.35, zorder=0.5)
ax.fill_between(x, 0.8, y0+wave, color="#DCD5F3", alpha=0.35, zorder=0.5)

ax.annotate("", xy=(1.0, 5.9), xytext=(1.0, 0.55),
            arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=2.2, mutation_scale=20))
ax.text(1.35, 0.6, "y  (dimension transverse)", fontsize=9.5, color="#8A6D1F",
        ha="left", va="bottom", style="italic")
ax.plot([1.0], [y0], marker="o", color=GOLD, ms=7, zorder=4)
ax.text(0.78, y0, "y=0", fontsize=8.7, color="#8A6D1F", ha="right", va="center")

fx = 6.3
for dx in np.linspace(-0.55, 0.55, 7):
    ax.plot([fx+dx, fx], [y0+np.interp(fx+dx, x, wave), 1.15],
            color=ACCENT, lw=1.3, alpha=0.55, zorder=2)
ax.scatter([fx], [1.15], s=140, color=NAVY, zorder=5)
ax.text(fx, 0.92, "Trou noir\n(conduit vers la 4D)", fontsize=9, color="#1B1F2A",
        ha="center", va="top", linespacing=1.25)

ax.scatter([fx], [y0+np.interp(fx,x,wave)], s=55, color=ACCENT_DK, zorder=6,
           edgecolors="white", linewidths=1)

ax.text(5.0, 6.15,
        r"$ds^2 = e^{2A(y)}\,g_{\mu\nu}(x)\,dx^{\mu}dx^{\nu} + dy^2$",
        fontsize=12, color=NAVY, ha="center", va="center")

plt.tight_layout(pad=0.3)
plt.savefig("/home/claude/assets/fig_membrane.png", dpi=200, transparent=True,
            bbox_inches="tight", pad_inches=0.18)
print("saved fig_membrane.png")
