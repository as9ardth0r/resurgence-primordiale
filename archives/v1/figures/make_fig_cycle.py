# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#0B1229"
ACCENT = "#7C5CFF"
GOLD = "#C9A24B"

fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=200)
ax.set_xlim(-1.55, 1.55)
ax.set_ylim(-1.55, 1.55)
ax.set_aspect("equal")
ax.axis("off")

R = 1.05
N = 5
phase_colors = ["#4B2FCC", "#7C5CFF", "#C9A24B", "#B5473A", "#13224A"]
phase_labels = [
    "1. Expansion 3D\n(~10\u00b9\u2070 ans)",
    "2. Transfert\n3D \u2192 4D",
    "3. Accumulation\nen 4D",
    "4. Inversion\nde phase",
    "5. Expulsion\n4D \u2192 3D",
]

theta_full = np.linspace(0, 2*np.pi, 400)
ax.plot(R*np.cos(theta_full), R*np.sin(theta_full), color="#D9D5EE", lw=1.2, zorder=1)

start_angle = 90
arc_span = 360/N
for i in range(N):
    a0 = start_angle - i*arc_span
    a1 = a0 - arc_span
    theta = np.linspace(np.radians(a0), np.radians(a1), 60)
    x = R*np.cos(theta)
    y = R*np.sin(theta)
    ax.plot(x, y, color=phase_colors[i], lw=9, solid_capstyle="round",
            zorder=3, alpha=0.92)
    mid = np.radians((a0+a1)/2)
    lx, ly = 1.34*np.cos(mid), 1.34*np.sin(mid)
    ax.text(lx, ly, phase_labels[i], color="#1B1F2A", fontsize=10.3,
            ha="center", va="center", fontweight="bold",
            linespacing=1.35, zorder=5)
    dx, dy = R*np.cos(mid), R*np.sin(mid)
    ax.scatter([dx], [dy], s=210, color=phase_colors[i], zorder=4,
               edgecolors="white", linewidths=1.6)
    ax.text(dx, dy, str(i+1), color="white", fontsize=10.5, fontweight="bold",
            ha="center", va="center", zorder=6)

ax.text(0, 0.10, "CYCLE\nCOSMOLOGIQUE", ha="center", va="center",
        fontsize=13.5, fontweight="bold", color=NAVY, linespacing=1.4)
ax.text(0, -0.16, "\u00c9ternel : 3D \u2192 4D \u2192 3D", ha="center", va="center",
        fontsize=9.5, color="#5B6472", style="italic")

plt.tight_layout(pad=0.4)
plt.savefig("/home/claude/assets/fig_cycle.png", dpi=200, transparent=True,
            bbox_inches="tight", pad_inches=0.15)
print("saved fig_cycle.png")
