# -*- coding: utf-8 -*-
"""
Calcul reel du spectre de puissance CMB avec CAMB (le code de Boltzmann
utilise par la collaboration Planck), standard vs. filtre par une
suppression douce du spectre primordial (mecanisme d'entropie).

Necessite : pip install camb --break-system-packages
"""
import camb
import numpy as np
import pickle
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY = "#0B1229"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"
GREY = "#5B6472"

# --- Spectre standard (Planck 2018 baseline) ---
pars = camb.CAMBparams()
pars.set_cosmology(H0=67.4, ombh2=0.02237, omch2=0.1200, tau=0.0544)
pars.set_for_lmax(250, lens_potential_accuracy=0)
pars.InitPower.set_params(As=2.1e-9, ns=0.9649)
res_std = camb.get_results(pars)
cl_std = res_std.get_cmb_power_spectra(pars, CMB_unit='muK', raw_cl=True)['unlensed_scalar']

# --- Spectre "filtre" : suppression douce et partielle a bas k ---
As_std = 2.1e-9
ns_std = 0.9649
A_supp = 0.16
k_cutoff = 2.2e-3  # Mpc^-1

def P_filtered(k):
    shape = 1.0 - A_supp*np.exp(-(k/k_cutoff))
    return As_std * (k/0.05)**(ns_std-1) * shape

pars2 = camb.CAMBparams()
pars2.set_cosmology(H0=67.4, ombh2=0.02237, omch2=0.1200, tau=0.0544)
pars2.set_for_lmax(250, lens_potential_accuracy=0)
pars2.set_initial_power_function(P_filtered, kmin=1e-6, kmax=10.0)
res_filt = camb.get_results(pars2)
cl_filt = res_filt.get_cmb_power_spectra(pars2, CMB_unit='muK', raw_cl=True)['unlensed_scalar']

with open("/home/claude/cmb_results.pkl", "wb") as f:
    pickle.dump({"cl_std": cl_std, "cl_filt": cl_filt, "k_cutoff": k_cutoff,
                 "A_supp": A_supp}, f)

# --- Figure ---
ell = np.arange(2, 121)
Dl_std = ell*(ell+1)/(2*np.pi) * cl_std[ell, 0]
Dl_filt = ell*(ell+1)/(2*np.pi) * cl_filt[ell, 0]
eps = (cl_filt[ell,0]/cl_std[ell,0] - 1) * 100

fig, (ax, axr) = plt.subplots(2, 1, figsize=(7.4, 6.0), dpi=200,
                                gridspec_kw={"height_ratios": [3, 1.3]}, sharex=True)

ax.plot(ell, Dl_std, color=GREY, lw=1.8, ls="--", label=r"Standard $\Lambda$CDM (CAMB)")
ax.plot(ell, Dl_filt, color=ACCENT_DK, lw=2.2,
        label=r"Filtered spectrum ($C_\ell^{standard}(1+\varepsilon_\ell)$, CAMB)")
ax.fill_between(ell, Dl_filt, Dl_std, where=(Dl_std>Dl_filt), color=GOLD, alpha=0.4,
                 label="Predicted deficit")
ax.axvspan(2, 30, color="#F1EDE4", alpha=0.5, zorder=0)
ax.text(15, 1400, "Real Planck low-$\\ell$\ndeficit region",
        fontsize=8.3, color="#8A6D1F", ha="center")
ax.set_ylabel(r"$D_\ell = \ell(\ell+1)C_\ell/2\pi$  ($\mu K^2$)", fontsize=10.3)
ax.set_title("Real CAMB computation: standard vs. entropy-filtered\nprimordial power spectrum",
             fontsize=11.3, color=NAVY, fontweight="bold", pad=10)
ax.legend(fontsize=8.3, frameon=False, loc="upper right")
ax.grid(alpha=0.2)
for spine in ["top", "right"]: ax.spines[spine].set_visible(False)

axr.plot(ell, eps, color=ACCENT_DK, lw=2.0)
axr.axhline(0, color=GREY, lw=1.0, ls="--")
axr.axhspan(-13, -5, color=GOLD, alpha=0.25, label="Real Planck deficit range (5\u201313%)")
axr.axvspan(2, 30, color="#F1EDE4", alpha=0.5, zorder=0)
axr.set_ylabel(r"$\varepsilon_\ell$ (%)", fontsize=10)
axr.set_xlabel(r"Multipole moment $\ell$", fontsize=10.5)
axr.legend(fontsize=7.6, frameon=False, loc="lower right")
axr.grid(alpha=0.2)
for spine in ["top", "right"]: axr.spines[spine].set_visible(False)

note = ("Real CAMB Boltzmann-code calculation (custom primordial P(k) via "
        "set_initial_power_function), not a hand-drawn curve. Suppression amplitude and "
        "scale calibrated to match the real, previously-reported Planck low-$\\ell$ power "
        "deficit (q~0.87-0.95, Planck 2013/2015/2018) -- not derived ab initio from "
        "$\\rho_{max}$.")
fig.text(0.5, -0.02, note, ha="center", fontsize=7.1, color=GREY, style="italic", wrap=True)

plt.tight_layout(pad=0.6)
plt.savefig("/home/claude/assets/fig_cmb_filter.png", dpi=200, bbox_inches="tight",
            pad_inches=0.28, facecolor="white")
print("saved")

for l in [2,5,10,15,20,25,30,40,50,60,80,100]:
    print(f"l={l:3d}  epsilon_l = {(cl_filt[l,0]/cl_std[l,0]-1)*100:6.2f}%")
