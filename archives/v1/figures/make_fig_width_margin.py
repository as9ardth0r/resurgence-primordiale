# -*- coding: utf-8 -*-
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY = "#0B1229"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"
GREY = "#5B6472"

fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=200)

particles = ["Boson Z\n(LEP, 0,09%)", "Quark top\n(LHC, ~15%)"]
margins = [0.184, 30.0]  # % de marge disponible pour Gamma_4D, 95% CL
colors = [ACCENT_DK, GOLD]

bars = ax.bar(particles, margins, color=colors, width=0.5, alpha=0.85,
              edgecolor="white", linewidth=1.5)

ax.set_yscale("log")
ax.set_ylabel(r"Marge maximale pour $\Gamma_{4D}/\Gamma_{total}$ (%, 95% CL)", fontsize=10.5)
ax.set_title("Marge disponible pour une largeur de d\u00e9sint\u00e9gration\nvers la 4D, selon la pr\u00e9cision de mesure",
             fontsize=11.5, color=NAVY, fontweight="bold", pad=12)

for bar, val in zip(bars, margins):
    ax.text(bar.get_x()+bar.get_width()/2, val*1.3, f"< {val:g}%",
            ha="center", fontsize=10.5, fontweight="bold", color=NAVY)

ax.set_ylim(0.05, 100)
ax.grid(alpha=0.25, axis="y", which="both")
for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)

note = ("Le boson Z (mesur\u00e9 au LEP \u00e0 0,09% pr\u00e8s) exclut d\u00e9j\u00e0 tout couplage universel \u00e0 la 4D. "
        "Le quark top, bien moins pr\u00e9cis\u00e9ment mesur\u00e9, reste une cible ouverte.")
fig.text(0.5, -0.02, note, ha="center", fontsize=7.8, color=GREY, style="italic", wrap=True)

plt.tight_layout(pad=0.6)
plt.savefig("/home/claude/assets/fig_width_margin.png", dpi=200, bbox_inches="tight",
            pad_inches=0.25, facecolor="white")
print("saved")

# Calculs de reference (LEP + LHC), pour tracabilite
hbar = 6.582e-25  # GeV.s
Gamma_Z, sigma_Gamma_Z = 2.4952, 0.0023
print(f"Boson Z : tau = {hbar/Gamma_Z:.4e} s, marge Gamma_4D/Gamma < "
      f"{2*sigma_Gamma_Z/Gamma_Z*100:.3f}% (95% CL)")
Gamma_top_SM = 1.42
sigma_rel_top = 0.15
print(f"Quark top : marge Gamma_4D/Gamma < {2*sigma_rel_top*100:.0f}% (95% CL)")
