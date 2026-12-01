# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#0B1229"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"

f_peak = 22e-9
Omega_peak = 3.6e-9

def S4D(f, fpk=f_peak):
    x = f/fpk
    return x**3 * (7/(4+3*x**2))**3.5

f = np.logspace(-10, -6.3, 500)
Omega = Omega_peak * S4D(f)

fig, ax = plt.subplots(figsize=(6.6, 4.0), dpi=200)
ax.loglog(f, Omega, color=ACCENT_DK, lw=2.6, zorder=3)
ax.axvline(f_peak, color=GOLD, ls="--", lw=1.4, zorder=2)
ax.text(f_peak*1.25, Omega_peak*0.5, "f$_{peak}$ \u2248 22 nHz",
        fontsize=9.5, color="#8A6D1F", va="center")

ax.axvspan(2e-9, 2e-7, color="#EDEBF7", alpha=0.55, zorder=0)
ax.text(1.0e-8, Omega_peak*1.55, "PTA sensitivity band (NANOGrav 15yr)", fontsize=8.7,
        color=ACCENT_DK, ha="center", fontweight="bold")

ax.set_xlabel("Frequency f (Hz)", fontsize=10.5)
ax.set_ylabel(r"$\Omega_{GW}h^2$", fontsize=10.5)
ax.set_title("Predicted spectrum for a QCD-scale saturation event",
             fontsize=11, color=NAVY, fontweight="bold", pad=10)
ax.grid(alpha=0.25, which="both")
for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)

plt.tight_layout(pad=0.4)
plt.savefig("/home/claude/assets/fig_gw_note_en.png", dpi=200, transparent=True,
            bbox_inches="tight", pad_inches=0.15)
print("saved")
