"""
Étape 1, suite : du spectre primordial au fond diffus cosmologique.

On lit le facteur de modification 1 + 2|beta(k)|^2 calculé par etape1_spectre.py,
on le place dans le ciel d'aujourd'hui grâce à un paramètre libre, k_s0 :
l'échelle du rebond étirée jusqu'à aujourd'hui (en Mpc^-1). Elle dépend du nombre
total d'e-folds d'expansion depuis le rebond, que le modèle ne fixe pas.

Le spectre primordial devient P(k) = A_s (k/k_*)^(n_s - 1) x [1 + 2|beta(k/k_s0 * k_s)|^2]
et CAMB calcule le spectre de température du fond diffus.

Lancer :  python3 calculs/etape1_cmb.py
"""
import os
import json
import numpy as np
import camb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ICI = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(ICI, "..", "figures")
for f in font_manager.findSystemFonts():
    if "texgyrepagella" in f.lower():
        font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "TeX Gyre Pagella", "mathtext.fontset": "cm", "font.size": 10.5,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
    "figure.dpi": 150, "savefig.bbox": "tight", "legend.frameon": False,
})
ENCRE, ACCENT, OR, GRIS, ROUGE = "#1b2433", "#3b4cc0", "#b8860b", "#7a8290", "#b22d2d"

d = json.load(open(os.path.join(ICI, "resultats_etape1.json")))
KS = d["k_s"]
AS, NS, KPIV = 2.1e-9, 0.9649, 0.05


def facteur(etat):
    """Renvoie une fonction x = k/k_s -> 1 + 2|beta|^2 (moyenne glissante sur les oscillations),
    prolongée en loi de puissance aux plus petits x."""
    x = np.array([r["k"] for r in d[etat]]) / KS
    r = 1 + 2 * np.array([r["beta2"] for r in d[etat]])
    lx, lr = np.log(x), np.log(r)
    # moyenne glissante en log k (les oscillations rapides se moyennent dans le ciel)
    lrs = np.convolve(lr, np.ones(7) / 7, mode="same")
    lrs[:3], lrs[-3:] = lr[:3], lr[-3:]
    pente = np.polyfit(lx[:10], lrs[:10], 1)
    def F(xx):
        xx = np.atleast_1d(xx)
        out = np.exp(np.interp(np.log(xx), lx, lrs, right=0.0))
        bas = xx < x[0]
        out[bas] = np.exp(np.polyval(pente, np.log(xx[bas])))
        return out
    return F, x, r, pente[0]


def cl_tt(k_s0=None, F=None):
    pars = camb.CAMBparams()
    pars.set_cosmology(H0=67.4, ombh2=0.02237, omch2=0.1200, tau=0.0544)
    pars.set_for_lmax(220, lens_potential_accuracy=0)
    if F is None:
        pars.InitPower.set_params(As=AS, ns=NS)
    else:
        k = np.geomspace(1e-7, 10.0, 3000)
        pars.set_initial_power_table(k, AS * (k / KPIV) ** (NS - 1) * F(k / k_s0))
    res = camb.get_results(pars)
    return res.get_cmb_power_spectra(pars, CMB_unit="muK", raw_cl=False)["total"][:, 0]


def main():
    FA, xA, rA, pA = facteur("A")
    FB, xB, rB, pB = facteur("B")
    print(f"pente du facteur aux grandes échelles : état A {pA:.2f}, état B {pB:.2f}")

    # --- Figure 7 : facteur primordial
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    ax.loglog(xA, rA, color=ACCENT, lw=0.8, alpha=0.35)
    ax.loglog(xB, rB, color=OR, lw=0.8, alpha=0.35)
    xx = np.geomspace(0.02, 20, 400)
    ax.loglog(xx, FA(xx), color=ACCENT, lw=2, label="état A : vide fixé au rebond")
    ax.loglog(xx, FB(xx), color=OR, lw=2, label="état B : vide dans la contraction")
    ax.axhline(1, color=ENCRE, lw=0.7, ls=":")
    ax.axvline(1, color=GRIS, lw=0.7, ls="--")
    ax.text(1.1, 3.0, r"$k = k_s$" + "\n(échelle du rebond)", fontsize=9, color=GRIS)
    ax.set_xlabel(r"nombre d'onde, en unités de l'échelle du rebond : $k/k_s$")
    ax.set_ylabel(r"$P(k)\,/\,P_{\rm standard}(k)$")
    ax.set_ylim(0.8, 60); ax.legend(fontsize=9, loc="lower left")
    plt.savefig(os.path.join(FIG, "fig7_spectre_primordial.pdf")); plt.close()
    print("figure fig7_spectre_primordial")

    # --- Figure 8 : effet sur le fond diffus
    ref = cl_tt()
    ell = np.arange(len(ref))
    choix = [3e-5, 1e-4, 3e-4, 1e-3]
    couleurs = ["#9aa3d6", "#6c78cc", ACCENT, ENCRE]
    fig, ax = plt.subplots(figsize=(6.6, 3.3))
    resume = {}
    for ks0, col in zip(choix, couleurs):
        cl = cl_tt(ks0, FA)
        rap = cl[2:51] / ref[2:51]
        resume[str(ks0)] = {"moyenne_2_30": float(np.mean(cl[2:31] / ref[2:31])),
                            "l2": float(cl[2] / ref[2]), "l10": float(cl[10] / ref[10]), "l30": float(cl[30] / ref[30])}
        ax.plot(ell[2:51], rap, color=col, lw=1.8, label=fr"$k_{{s,0}} = {ks0:.0e}$ Mpc$^{{-1}}$".replace("e-0", r"\times10^{-").replace("$ Mpc", "}$ Mpc"))
        print(f"  k_s0 = {ks0:.0e} : C_l/C_l(ΛCDM) moyen sur l = 2-30 : {resume[str(ks0)]['moyenne_2_30']:.3f}")
    ax.axhline(1, color=ENCRE, lw=0.7, ls=":")
    ax.fill_between(ell[2:51], 1 - np.sqrt(2 / (2 * ell[2:51] + 1)), 1 + np.sqrt(2 / (2 * ell[2:51] + 1)),
                    color=GRIS, alpha=0.12, lw=0, label="variance cosmique (1σ)")
    ax.set_xlabel(r"multipôle $\ell$ (grands angles à gauche)")
    ax.set_ylabel(r"$C_\ell\,/\,C_\ell^{\Lambda\mathrm{CDM}}$")
    ax.set_xlim(2, 50); ax.set_ylim(0.4, 3.0); ax.legend(fontsize=8.5, loc="upper right", ncol=1)
    plt.savefig(os.path.join(FIG, "fig8_cmb.pdf")); plt.close()
    print("figure fig8_cmb")

    # --- Borne : plus grand k_s0 tel que l'excès moyen (l = 2-30) reste sous 10 %
    grille = np.geomspace(1e-5, 3e-3, 18)
    bornes, moyennes = {}, {}
    for etat, F in (("A", FA), ("B", FB)):
        moy = np.array([float(np.mean(cl_tt(ks0, F)[2:31] / ref[2:31])) for ks0 in grille])
        moyennes[etat] = list(map(float, moy))
        bornes[etat] = float(np.interp(1.10, moy, grille)) if moy.max() > 1.10 else None
        print(f"état {etat} : excès moyen l=2-30 :", " ".join(f"{g:.1e}:{m:.3f}" for g, m in zip(grille, moy)))
        print(f"état {etat} : k_s0 max (excès < 10 %) : {bornes[etat]}")
    borne, moy = bornes, moyennes
    json.dump({"pente_A": pA, "pente_B": pB, "choix": resume,
               "grille": list(map(float, grille)), "moyenne_2_30": moy, "borne_10pc": borne},
              open(os.path.join(ICI, "resultats_etape1_cmb.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
