# -*- coding: utf-8 -*-
"""
Verifications dimensionnelles rigoureuses (calcul symbolique avec sympy)
menees au fil de la these :
1. L'equation 2.3 (E_c = hc^5/(G^2 M_crit)) n'est PAS dimensionnellement
   une energie -- erreur confirmee, documentee en Annexe A.8.2d.
2. Le rayon de courbure d'un univers ferme (S^3), et pourquoi il ne peut
   PAS reparer la circularite rho_max/H0 (ecart de 24 ordres de grandeur
   avec l'echelle de M_crit).
"""
import sympy as sp
import numpy as np

kg, m, s = sp.symbols('kg m s', positive=True)

print("="*70)
print("1. VERIFICATION DE L'EQUATION 2.3 : E_c = hc^5/(G^2 . M_crit)")
print("="*70)
hbar_dim = kg*m**2/s
c_dim = m/s
G_dim = m**3/(kg*s**2)
M_dim = kg

Ec_dim = hbar_dim * c_dim**5 / (G_dim**2 * M_dim)
print("Dimension de E_c telle qu'ecrite :", sp.simplify(Ec_dim))
energy_dim = kg*m**2/s**2
print("Dimension attendue (energie) :", energy_dim)
print("Ratio (doit valoir 1 si correct) :", sp.simplify(Ec_dim/energy_dim))
print("=> INCOHERENT (facteur kg/m d'ecart) -- ERRATUM NON RESOLU (A.8.2d)")

print()
print("Candidate dimensionnellement correcte testee (et ecartee) :")
Ec_fixed = hbar_dim * c_dim**3 / (G_dim * M_dim)
print("hc^3/(G.M_crit) :", sp.simplify(Ec_fixed), "-> ratio vs energie :",
      sp.simplify(Ec_fixed/energy_dim))
# valeur numerique -- physiquement invraisemblable
hbar, c, G = 1.0546e-34, 2.998e8, 6.674e-11
M_sun = 1.989e30
M_crit = 3*M_sun
Ec_num = hbar*c**3/(G*M_crit)
print(f"Valeur numerique : {Ec_num:.3e} J = {Ec_num/1.602e-19:.3e} eV")
print("=> ~4.5e-11 eV, invraisemblable comme seuil de couplage -> candidate ecartee")

print()
print("="*70)
print("2. RAYON DE COURBURE D'UN UNIVERS FERME (tentative de lien avec rho_max)")
print("="*70)
H0_dim = 1/s
R_dim = c_dim / H0_dim
print("Dimension de R = c/H0 :", sp.simplify(R_dim), "(doit etre une longueur, m)")

# Valeurs numeriques
H0 = 67.4*1000/3.0857e22   # s^-1
Mpc = 3.0857e22
Omega_k_planck = -0.0007
Omega_total = 1 - Omega_k_planck
R_courbure = c/(H0*np.sqrt(Omega_total-1))
print(f"R_courbure (Planck, Omega_k central) = {R_courbure:.3e} m = "
      f"{R_courbure/Mpc/1000:.1f} Gpc")

R_schwarzschild = 2*G*M_crit/c**2
print(f"Rayon de Schwarzschild pour M_crit~3 M_sol = {R_schwarzschild:.3e} m")

ratio = R_courbure/R_schwarzschild
print(f"Ecart d'echelle : {ratio:.3e} (soit {np.log10(ratio):.1f} ordres de grandeur)")
print("=> Piste ecartee : R_courbure (echelle cosmique) et M_crit (echelle")
print("   stellaire) sont des regimes physiques trop differents pour etre relies.")
