"""
La Résurgence Primordiale, version 2 : calculs et figures.

Toutes les figures du document sont produites ici, à partir de formules
explicites. Lancer :  python3 calculs/modele_v2.py
(dépendances : numpy, scipy, matplotlib)
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from scipy.integrate import solve_ivp

ICI = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(ICI, "..", "figures")
os.makedirs(FIG, exist_ok=True)

# --- Style : même famille de caractères que le texte (TeX Gyre Pagella)
for f in font_manager.findSystemFonts():
    if "texgyrepagella" in f.lower():
        font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "TeX Gyre Pagella", "mathtext.fontset": "cm", "font.size": 10.5,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
    "figure.dpi": 150, "savefig.bbox": "tight", "legend.frameon": False,
})
ENCRE, ACCENT, OR, GRIS, ROUGE = "#1b2433", "#3b4cc0", "#b8860b", "#7a8290", "#b22d2d"

# --- Constantes (SI)
G, c, hbar = 6.674e-11, 2.998e8, 1.0546e-34
M_sun = 1.989e30
rho_Pl = c**5 / (hbar * G**2)            # densité de Planck, kg/m^3
GeV_fm3 = 1.602e-10 / 1e-45 / c**2       # 1 GeV/fm^3 en kg/m^3
H0 = 67.4e3 / 3.086e22
rho_crit0 = 3 * H0**2 / (8 * np.pi * G)

def sauver(nom):
    plt.savefig(os.path.join(FIG, nom + ".pdf"))
    plt.close()
    print("figure", nom)

# =====================================================================
# 1. Rebond cosmologique : Friedmann avec saturation
#    H^2 = (8 pi G / 3) rho (1 - rho / rho_s),   rho ∝ a^{-3(1+w)}
#    Solution exacte (univers plat) :
#    a(t) = a_b [1 + 6 pi G rho_s (1+w)^2 t^2]^{1/(3(1+w))}
# =====================================================================
def fig_rebond():
    w = 1 / 3
    t = np.linspace(-3, 3, 1201)          # temps en unités de t_s = 1/sqrt(6 pi G rho_s)
    a = (1 + (1 + w) ** 2 * t**2) ** (1 / (3 * (1 + w)))
    rho = a ** (-3 * (1 + w))             # en unités de rho_s
    tg = np.linspace(0.02, 3, 600)
    a_gr = ((1 + w) * tg) ** (2 / (3 * (1 + w)))
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.8))
    ax[0].plot(t, a, color=ACCENT, lw=2, label="avec saturation")
    ax[0].plot(tg, a_gr, color=GRIS, lw=1.3, ls="--", label="relativité générale")
    ax[0].plot(-tg, a_gr, color=GRIS, lw=1.3, ls="--")
    ax[0].set_xlabel(r"temps  $t\,/\,t_s$"); ax[0].set_ylabel(r"facteur d'échelle  $a/a_b$")
    ax[0].set_ylim(0, 2.2); ax[0].legend(loc="upper center")
    ax[0].set_title("Le rayon ne tombe jamais à zéro", fontsize=10.5)
    ax[1].plot(t, rho, color=OR, lw=2)
    ax[1].axhline(1, color=ENCRE, lw=0.8, ls=":")
    ax[1].text(-2.9, 1.04, r"$\rho_s$ : densité de saturation", fontsize=9.5)
    ax[1].set_xlabel(r"temps  $t\,/\,t_s$"); ax[1].set_ylabel(r"densité  $\rho/\rho_s$")
    ax[1].set_ylim(0, 1.2)
    ax[1].set_title("La densité plafonne au rebond", fontsize=10.5)
    sauver("fig1_rebond")

# =====================================================================
# 2. Dynamique du rebond : H(t) et dH/dt
#    dH/dt = -4 pi G (rho + p)(1 - 2 rho / rho_s)
#    -> phase de « super-inflation » (dH/dt > 0) tant que rho > rho_s / 2
# =====================================================================
def fig_dynamique():
    w = 1 / 3
    t = np.linspace(-2.5, 2.5, 1001)
    u = 1 + (1 + w) ** 2 * t**2
    rho = 1 / u                                         # rho/rho_s
    # en unités où 8 pi G rho_s / 3 = 1 :  H = sign(t) sqrt(rho (1 - rho))
    H = np.sign(t) * np.sqrt(np.clip(rho * (1 - rho), 0, None))
    Hdot = np.gradient(H, t)
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    ax.plot(t, H, color=ACCENT, lw=2, label=r"taux d'expansion $H$")
    ax.plot(t, Hdot / np.abs(Hdot).max() * np.abs(H).max(), color=OR, lw=1.6, ls="-.",
            label=r"$\dot{H}$, accélération de l'expansion (échelle arbitraire)")
    m = rho > 0.5
    ax.fill_between(t, -0.6, 0.6, where=m, color=ACCENT, alpha=0.08, lw=0)
    ax.text(0, -0.55, "super-inflation\n" + r"($\rho > \rho_s/2$)", ha="center", fontsize=9)
    ax.axhline(0, color=ENCRE, lw=0.6)
    ax.set_xlabel(r"temps  $t\,/\,t_s$"); ax.set_ylim(-0.6, 0.6)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=8.8)
    sauver("fig2_dynamique")

# =====================================================================
# 3. Échelle des densités et contraintes sur rho_s
# =====================================================================
DENSITES = [
    ("Densité critique aujourd'hui\n(valeur de ρmax dans la v1)", rho_crit0, ROUGE),
    ("Eau", 1e3, GRIS),
    ("Noyau atomique", 2.3e17, GRIS),
    ("Transition QCD (univers primordial)", 0.5 * GeV_fm3, GRIS),
    ("Cœur d'étoile à neutrons (max.)", 2.0e18, ENCRE),
    ("Plasma quarks-gluons, ALICE (Pb–Pb)", 21.5 * GeV_fm3, ENCRE),
    ("Rebond de la gravité quantique\nà boucles (0,41 ρ_Pl)", 0.41 * rho_Pl, ACCENT),
    ("Densité de Planck", rho_Pl, ACCENT),
]

def fig_densites():
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    lo = np.log10(21.5 * GeV_fm3)
    ax.axvspan(-30, lo, color=ROUGE, alpha=0.07, lw=0)
    ax.text(-28, -0.45, "zone exclue pour ρ_s\n(si le seuil s'applique à toute matière)", color=ROUGE, fontsize=8.8, va="bottom")
    for i, (nom, v, col) in enumerate(DENSITES):
        y = len(DENSITES) - i - 1
        ax.plot(np.log10(v), y, "o", color=col, ms=6)
        ax.text(np.log10(v) + (1.5 if np.log10(v) < 60 else -1.5), y, nom, va="center",
                ha="left" if np.log10(v) < 60 else "right", fontsize=8.8, color=col)
    ax.set_yticks([]); ax.spines["left"].set_visible(False)
    ax.set_xlim(-30, 100); ax.set_ylim(-0.6, len(DENSITES) - 0.3)
    ax.set_xlabel(r"densité (kg/m$^3$), échelle logarithmique : $\log_{10}\rho$")
    sauver("fig3_densites")

# =====================================================================
# 4. Effondrement d'une étoile (modèle d'Oppenheimer–Snyder) avec saturation
#    Rayon de rebond R_b = (3M / 4 pi rho_s)^{1/3}, à comparer à r_s = 2GM/c^2.
#    Le rebond est caché derrière l'horizon si M > M* = sqrt(3 c^6 / (32 pi G^3 rho_s))
# =====================================================================
def M_etoile(rho_s):
    return np.sqrt(3 * c**6 / (32 * np.pi * G**3 * rho_s))

def fig_effondrement():
    M = np.logspace(-40, 40, 400) * M_sun
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    rs = 2 * G * M / c**2
    ax.loglog(M / M_sun, rs, color=ENCRE, lw=2, label=r"rayon de l'horizon $r_s = 2GM/c^2$")
    for rho_s, col, lab in [(0.41 * rho_Pl, ACCENT, r"$\rho_s = 0{,}41\,\rho_{\rm Pl}$"),
                            (21.5 * GeV_fm3 * 2, OR, r"$\rho_s = 4\times10^{19}$ kg/m$^3$")]:
        Rb = (3 * M / (4 * np.pi * rho_s)) ** (1 / 3)
        ax.loglog(M / M_sun, Rb, color=col, lw=1.6, ls="--", label=r"rayon de rebond, " + lab)
        Ms = M_etoile(rho_s)
        ax.axvline(Ms / M_sun, color=col, lw=0.7, ls=":")
    ax.set_xlabel(r"masse de l'objet (masses solaires)"); ax.set_ylabel("rayon (m)")
    ax.set_ylim(1e-40, 1e15); ax.legend(fontsize=8.5, loc="upper left")
    sauver("fig4_effondrement")

def fig_trajectoire():
    # Illustration en unités réduites : on choisit rho_s pour que le rebond soit visible
    M = 10 * M_sun
    rs = 2 * G * M / c**2
    R0 = 3 * rs
    rho_s = 3 * M / (4 * np.pi * (0.25 * rs) ** 3)        # rebond à R = 0,25 r_s (illustratif)
    def f(tau, y):
        R, v = y
        rho = 3 * M / (4 * np.pi * R**3)
        return [v, -G * M / R**2 + 4 * G * M * rho / (rho_s * R**2)]
    T = np.sqrt(R0**3 / (G * M))
    sol = solve_ivp(f, [0, 2.26 * T], [R0, 0.0], rtol=1e-10, atol=1e-9 * R0, max_step=T / 300)
    fig, ax = plt.subplots(figsize=(5.6, 2.9))
    ax.plot(sol.t / T, sol.y[0] / rs, color=ACCENT, lw=2, label="surface de l'étoile (avec saturation)")
    # relativité générale : effondrement jusqu'à R = 0
    eta = np.linspace(0, np.pi, 400)
    ax.plot((eta + np.sin(eta)) / 2 * np.sqrt(R0**3 / (2 * G * M)) / T,
            R0 / 2 * (1 + np.cos(eta)) / rs, color=GRIS, ls="--", lw=1.3, label="relativité générale")
    ax.axhline(1, color=ENCRE, lw=0.8, ls=":")
    ax.text(0.05, 1.08, "horizon", fontsize=9)
    i = np.argmin(sol.y[0]); ax.annotate("rebond", (sol.t[i] / T, sol.y[0][i] / rs), (sol.t[i] / T - 0.55, 0.3),
        fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.7))
    ax.text(1.68, 1.15, "ré-expansion :\nphase « trou blanc »", fontsize=9, color=ACCENT)
    ax.set_xlabel(r"temps propre de l'étoile (unités de $\sqrt{R_0^3/GM}$)")
    ax.set_ylabel(r"rayon / $r_s$"); ax.set_ylim(0, 3.3); ax.legend(fontsize=8.5, loc="upper center")
    sauver("fig5_trajectoire")

# =====================================================================
# 5. Cycle jouet : univers fermé + saturation, avec production d'entropie
#    H^2 = (8 pi G / 3) rho (1 - rho / rho_s) - k / a^2   (k = +1, rayonnement)
#    À chaque rebond, l'entropie (donc la constante de rayonnement C) est
#    multipliée par (1 + eps) : problème de Tolman, les cycles grandissent.
# =====================================================================
def cycle(C, rho_s=1.0, n_cycles=4, eps=0.0):
    # unités : 8 pi G / 3 = 1 ;  rho = C / a^4
    ts, as_ = [], []
    t0 = 0.0
    for n in range(n_cycles):
        a_min = (C / rho_s) ** 0.25
        # expansion de a_min à a_max (là où H^2 = 0), puis contraction symétrique
        aa = np.logspace(np.log10(a_min * 1.0000001), np.log10(10 * np.sqrt(C)), 20000)
        H2 = C / aa**4 * (1 - C / (rho_s * aa**4)) - 1 / aa**2
        ok = H2 > 0
        aa, H2 = aa[ok], H2[ok]
        dt = np.diff(aa) / (aa[:-1] * np.sqrt(H2[:-1]))
        t_up = np.concatenate([[0], np.cumsum(dt)])
        t_seg = np.concatenate([t_up, t_up[-1] + (t_up[-1] - t_up[::-1])[1:]])
        a_seg = np.concatenate([aa, aa[::-1][1:]])
        ts.append(t0 + t_seg); as_.append(a_seg)
        t0 += t_seg[-1]
        C *= (1 + eps)
    return np.concatenate(ts), np.concatenate(as_)

def fig_cycles():
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    t1, a1 = cycle(C=60.0, n_cycles=4, eps=0.0)
    t2, a2 = cycle(C=60.0, n_cycles=4, eps=0.6)
    ax.plot(t2, a2, color=OR, lw=1.6, label="avec production d'entropie (cycles croissants)")
    ax.plot(t1, a1, color=ACCENT, lw=2, label="sans production d'entropie (cycles identiques)")
    ax.set_xlabel("temps (unités arbitraires)"); ax.set_ylabel("facteur d'échelle")
    ax.legend(fontsize=8.8, loc="upper left")
    sauver("fig6_cycles")

# =====================================================================
# 6. Application numérique : récapitulatif imprimé pour le texte
# =====================================================================
def nombres():
    print(f"densité de Planck              : {rho_Pl:.3e} kg/m3")
    print(f"0,41 rho_Pl                    : {0.41*rho_Pl:.3e} kg/m3")
    print(f"1 GeV/fm3                      : {GeV_fm3:.3e} kg/m3")
    print(f"ALICE 21,5 GeV/fm3             : {21.5*GeV_fm3:.3e} kg/m3")
    print(f"transition QCD 0,5 GeV/fm3     : {0.5*GeV_fm3:.3e} kg/m3")
    print(f"densité critique aujourd'hui   : {rho_crit0:.3e} kg/m3")
    print(f"rapport Planck / crit          : 10^{np.log10(rho_Pl/rho_crit0):.1f}")
    print(f"rapport 1e18 / crit            : 10^{np.log10(1e18/rho_crit0):.1f}")
    for rs, nom in [(0.41 * rho_Pl, "0,41 rho_Pl"), (4e19, "4e19")]:
        Ms = M_etoile(rs)
        print(f"M* (rebond caché) pour {nom:12s}: {Ms:.3e} kg = {Ms/M_sun:.3e} M_sun")
    for M in [3, 10, 1e6, 6.5e9]:
        Mk = M * M_sun
        for rs, nom in [(0.41 * rho_Pl, "Planck"), (4e19, "4e19")]:
            Rb = (3 * Mk / (4 * np.pi * rs)) ** (1 / 3)
            print(f"  M = {M:8.3g} Msun, rho_s {nom:6s}: R_b = {Rb:.3e} m ; r_s = {2*G*Mk/c**2:.3e} m")
    t_s = 1 / np.sqrt(6 * np.pi * G * 0.41 * rho_Pl)
    print(f"t_s (Planck)                   : {t_s:.3e} s")
    print(f"rapport Omega_DM/Omega_etoiles : {0.265/0.0027:.0f}")

if __name__ == "__main__":
    fig_rebond(); fig_dynamique(); fig_densites(); fig_effondrement(); fig_trajectoire(); fig_cycles()
    nombres()
