"""
Étape 1 du programme : que laisse le rebond dans le spectre primordial ?

Fond : cosmologie avec saturation (forme effective de la LQC),
    H^2 = (8 pi / 3) rho (1 - rho / rho_s),
    dH/dt = -4 pi phi_dot^2 (1 - 2 rho / rho_s),
rempli d'un champ scalaire phi de potentiel V = m^2 phi^2 / 2.
Unités de Planck : G = hbar = c = 1.

Perturbations : variable de Mukhanov-Sasaki v = a Q, en temps conforme,
    v'' + (k^2 + a^2 m_eff^2 - a''/a) v = 0,     a''/a = a^2 (dH/dt + 2 H^2),
avec m_eff^2 = V'' + f V + 2 sqrt(3 kappa / rho) phi_dot V' et f = 3 kappa phi_dot^2 / rho
(forme non singulière au rebond, du type « métrique habillée » ; elle redonne
exactement l'équation de la relativité générale en expansion).

Méthode : on fixe un état initial, on intègre chaque mode à travers le rebond
jusqu'à la phase dominée par l'énergie cinétique, où le mode redevient
adiabatique, puis on projette sur les modes de fréquence positive
(coefficients de Bogoliubov alpha, beta). Le spectre au moment de l'inflation
est alors modifié en moyenne d'un facteur 1 + 2|beta|^2 par rapport au spectre
standard (les oscillations rapides en k se moyennent dans le ciel).

Deux états initiaux :
  A. vide de Minkowski instantané au rebond ;
  B. vide de Minkowski dans le passé de la contraction (t = -T), où tous les
     modes étudiés sont bien à l'intérieur de l'horizon.

Lancer :  python3 calculs/etape1_spectre.py
"""
import os
import json
import numpy as np
from scipy.integrate import solve_ivp

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "resultats_etape1.json")

KAPPA = 8 * np.pi
RHO_S = 0.41          # densité de saturation, en unités de densité de Planck
M = 1.21e-6           # masse de l'inflaton (valeur usuelle en LQC)
PHI_B = 1.15          # valeur du champ au rebond
T_ADIA = 500.0       # instant (après le rebond) où l'on projette sur les modes adiabatiques
T_PASSE = 500.0      # pour l'état B : on part de t = -T_PASSE


def V(p): return 0.5 * M**2 * p**2
def dV(p): return M**2 * p
def d2V(p): return M**2 + 0 * p


# ---------------------------------------------------------------- fond + modes
# Variables : [ln a, H, phi, phi_dot, Re v, Im v, Re v', Im v']  (v' = dv/d eta)
# On intègre H par son équation d'évolution (et non par la contrainte H^2 = ...),
# ce qui permet de traverser le rebond (H = 0) sans difficulté.
def derivees(k):
    def f(t, y):
        lna, H, p, pd = y[:4]
        a = np.exp(lna)
        rho = 0.5 * pd**2 + V(p)
        Hdot = -KAPPA / 2 * pd**2 * (1 - 2 * rho / RHO_S)
        out = [H, Hdot, pd, -3 * H * pd - dV(p)]
        if k is None:
            return out
        vr, vi, dr, di = y[4:]
        fr = 3 * KAPPA * pd**2 / rho
        m2 = d2V(p) + fr * V(p) + 2 * np.sqrt(3 * KAPPA / rho) * pd * dV(p)
        w2 = k**2 + a**2 * m2 - a**2 * (Hdot + 2 * H**2)
        return out + [dr / a, di / a, -w2 * vr / a, -w2 * vi / a]
    return f


def etat_rebond():
    return [0.0, 0.0, PHI_B, np.sqrt(2 * (RHO_S - V(PHI_B)))]


def fond_en(t):
    """État du fond à l'instant t (intégration depuis le rebond)."""
    sol = solve_ivp(derivees(None), [0.0, t], etat_rebond(), method="DOP853", rtol=1e-12, atol=1e-14)
    return list(sol.y[:, -1])


def omega2(k, y):
    lna, H, p, pd = y[:4]
    a = np.exp(lna)
    rho = 0.5 * pd**2 + V(p)
    Hdot = -KAPPA / 2 * pd**2 * (1 - 2 * rho / RHO_S)
    fr = 3 * KAPPA * pd**2 / rho
    m2 = d2V(p) + fr * V(p) + 2 * np.sqrt(3 * KAPPA / rho) * pd * dV(p)
    return k**2 + a**2 * m2 - a**2 * (Hdot + 2 * H**2)


def mode(k, etat):
    t0 = 0.0 if etat == "A" else -T_PASSE
    y_fond = etat_rebond() if etat == "A" else fond_en(t0)
    v0 = 1 / np.sqrt(2 * k)
    dv0 = -1j * k * v0
    y0 = y_fond + [v0.real, v0.imag, dv0.real, dv0.imag]
    pas = 0.3 / k
    sol = solve_ivp(derivees(k), [t0, T_ADIA], y0, method="DOP853", rtol=1e-9, atol=1e-12,
                    first_step=min(pas, 1e-3))
    y = sol.y[:, -1]
    v, dv = y[4] + 1j * y[5], y[6] + 1j * y[7]
    W2 = omega2(k, y)
    W = np.sqrt(W2)
    u, du = 1 / np.sqrt(2 * W), -1j * W / np.sqrt(2 * W)
    alpha = 1j * (np.conj(du) * v - np.conj(u) * dv)
    beta = -1j * (du * v - u * dv)
    return abs(alpha)**2, abs(beta)**2, W2 / k**2


def spectre(etat, ks):
    res = []
    for k in ks:
        a2, b2, adia = mode(k, etat)
        res.append({"k": float(k), "beta2": float(b2), "norme": float(a2 - b2), "adiabaticite": float(adia)})
        print(f"  état {etat}  k = {k:8.3f}   |beta|^2 = {b2:10.4g}   |a|^2-|b|^2 = {a2-b2:.6f}   W2/k2 = {adia:.4f}", flush=True)
    return res


def echelle_rebond():
    """Échelle caractéristique du rebond : k_s = a_B sqrt(R_B / 6), R le scalaire de Ricci."""
    # R = 6 (Hdot + 2 H^2) ; au rebond H = 0 et Hdot = -kappa/2 phidot^2 (1 - 2) = kappa/2 phidot^2
    pdot2 = 2 * (RHO_S - V(PHI_B))
    R = 6 * (KAPPA / 2 * pdot2)
    return float(np.sqrt(R / 6))


if __name__ == "__main__":
    ks = np.geomspace(0.1, 60, 160) if len(__import__("sys").argv) < 2 else np.array([float(x) for x in __import__("sys").argv[1:]])
    kB = echelle_rebond()
    print(f"échelle du rebond k_s = {kB:.3f} (unités de Planck, a_B = 1)")
    out = {"k_s": kB, "rho_s": RHO_S, "m": M, "phi_B": PHI_B, "t_adia": T_ADIA,
           "A": spectre("A", ks), "B": spectre("B", ks)}
    json.dump(out, open(SORTIE, "w"), indent=1)
    print("résultats :", SORTIE)
