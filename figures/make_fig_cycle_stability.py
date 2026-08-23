# -*- coding: utf-8 -*-
"""
Modele dynamique du cycle accumulation/expulsion 4D<->3D, comme application
de premier retour R_(n+1) = epsilon(R_n) x M_max.
Deux cas : retroaction lineaire (stable, preuve analytique) et retroaction
non lineaire raide (bistable).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY = "#0B1229"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"
RED = "#B5473A"

M_max = 1.0

def iterate_map(eps_func, R0, n_cycles=40):
    Rs = [R0]
    for _ in range(n_cycles):
        Rs.append(eps_func(Rs[-1]) * M_max)
    return np.array(Rs)

# Cas 1 : retroaction lineaire -- toujours stable analytiquement
# epsilon(R) = eps0 + (eps1-eps0)*(R/M_max)
eps0, eps1 = 0.05, 0.85
eps_linear = lambda R: eps0 + (eps1-eps0)*(R/M_max)

# Cas 2 : retroaction non lineaire raide (sigmoide) -- bistable
def eps_nonlinear(R, steepness=15, midpoint=0.5, eps_lo=0.05, eps_hi=0.95):
    sig = 1/(1+np.exp(-steepness*(R/M_max - midpoint)))
    return eps_lo + (eps_hi-eps_lo)*sig

R0_values = [0.0, 0.5, 0.99]
colors = [ACCENT_DK, GOLD, RED]
results_linear = [iterate_map(eps_linear, R0) for R0 in R0_values]
results_nonlinear = [iterate_map(lambda R: eps_nonlinear(R), R0) for R0 in R0_values]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 4.3), dpi=200)

for R0, Rs, c in zip(R0_values, results_linear, colors):
    ax1.plot(Rs, marker='o', ms=3.2, lw=1.5, label=f"$R_0$={R0}", color=c)
ax1.axhline(0.25, color="#5B6472", ls="--", lw=1.0, alpha=0.7)
ax1.set_title("R\u00e9troaction douce (lin\u00e9aire)\n\u2192 un seul \u00e9quilibre, quel que soit le d\u00e9part",
              fontsize=10.8, color=NAVY, fontweight="bold")
ax1.set_xlabel("Num\u00e9ro de cycle n", fontsize=10)
ax1.set_ylabel("R\u00e9sidu $R_n$ / $M_{max}$", fontsize=10)
ax1.legend(fontsize=8.3, frameon=False)
ax1.grid(alpha=0.2)

for R0, Rs, c in zip(R0_values, results_nonlinear, colors):
    ax2.plot(Rs, marker='o', ms=3.2, lw=1.5, label=f"$R_0$={R0}", color=c)
ax2.set_title("R\u00e9troaction abrupte (seuil raide)\n\u2192 deux destins possibles (bistabilit\u00e9)",
              fontsize=10.8, color=NAVY, fontweight="bold")
ax2.set_xlabel("Num\u00e9ro de cycle n", fontsize=10)
ax2.legend(fontsize=8.3, frameon=False)
ax2.grid(alpha=0.2)

for ax in [ax1, ax2]:
    ax.set_ylim(-0.05, 1.05)
    for spine in ["top","right"]:
        ax.spines[spine].set_visible(False)

plt.tight_layout(pad=0.7)
plt.savefig("/home/claude/assets/fig_cycle_stability.png", dpi=200, bbox_inches="tight",
            pad_inches=0.22, facecolor="white")
print("saved")

# Point fixe theorique du cas lineaire, pour verification
Rstar_theory = eps0*M_max/(1-(eps1-eps0))
print(f"Point fixe theorique (cas lineaire) : R* = {Rstar_theory:.4f}")
