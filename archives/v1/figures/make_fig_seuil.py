# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#0B1229"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"
TEXT_DARK = "#1B1F2A"
GREY = "#5B6472"

fig, ax = plt.subplots(figsize=(7.4, 4.6), dpi=200)

E = np.linspace(0, 10, 800)
Ec = 5.0
g = 1/(1+np.exp(-6*(E-Ec)))
ax.plot(E, g, color=ACCENT_DK, lw=3.2, zorder=3)

ax.axvline(Ec, color=GOLD, lw=1.8, ls="--", zorder=2)
ax.text(Ec+0.35, 0.80, "$E_c$\n(seuil critique)", color="#8A6D1F", fontsize=10.5,
        ha="left", va="top", fontweight="bold", linespacing=1.3)

ax.axvspan(0, Ec, color="#EDEBF7", alpha=0.6, zorder=0)
ax.axvspan(Ec, 10, color="#F4EEDD", alpha=0.6, zorder=0)
ax.text(Ec/2, 0.55, "Couplage 3D-4D\ninactif\n\u00ab dormant \u00bb", ha="center", va="center",
        fontsize=10, color=NAVY, linespacing=1.4)
ax.text(Ec + (10-Ec)/2, 0.30, "Couplage actif\n(transfert dimensionnel)",
        ha="center", va="center", fontsize=10, color="#7A5A12", linespacing=1.4)

ax.set_xlim(0, 10)
ax.set_ylim(-0.05, 1.15)
ax.set_xlabel("\u00c9nergie locale  E", fontsize=11, color=TEXT_DARK)
ax.set_ylabel("Couplage  $g_c$", fontsize=11, color=TEXT_DARK)
ax.set_xticks([])
ax.set_yticks([])
for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
for spine in ["left", "bottom"]:
    ax.spines[spine].set_color(GREY)

ax.set_title("Seuil d\u2019activation \u00e9nerg\u00e9tique du Moteur 4D", fontsize=12.5,
             color=NAVY, fontweight="bold", pad=14)

plt.tight_layout(pad=0.5)
plt.savefig("/home/claude/assets/fig_seuil.png", dpi=200, transparent=True,
            bbox_inches="tight", pad_inches=0.15)
print("saved fig_seuil.png")
