# -*- coding: utf-8 -*-
"""
Calcul de la marge disponible pour une largeur de desintegration "cachee"
vers la 4D (Gamma_4D), pour le boson Z (mesure LEP tres precis) et le
quark top (mesure LHC beaucoup moins precise). Section A.7.8 de la these.
"""
import numpy as np

hbar = 6.582e-25  # GeV.s

print("="*70)
print("BOSON Z -- la particule la mieux mesuree en physique des particules")
print("="*70)
Gamma_Z = 2.4952       # GeV
sigma_Gamma_Z = 0.0023  # GeV (LEP)

tau_Z = hbar/Gamma_Z
print(f"Gamma_Z = {Gamma_Z} +/- {sigma_Gamma_Z} GeV "
      f"(precision relative {sigma_Gamma_Z/Gamma_Z*100:.3f}%)")
print(f"tau_Z = {tau_Z:.4e} s")

Gamma_4D_max_2sigma = 2*sigma_Gamma_Z
print(f"Marge max pour Gamma_4D (95% CL) : < {Gamma_4D_max_2sigma*1000:.2f} MeV")
print(f"soit Gamma_4D/Gamma_total < {Gamma_4D_max_2sigma/Gamma_Z*100:.3f}%")

print()
print("="*70)
print("QUARK TOP -- mesure bien moins precise")
print("="*70)
Gamma_top_SM = 1.42     # GeV (prediction NLO du Modele Standard)
sigma_Gamma_top_rel = 0.15   # ~15%, ordre de grandeur des mesures directes
sigma_Gamma_top = Gamma_top_SM*sigma_Gamma_top_rel

tau_top = hbar/Gamma_top_SM
print(f"Gamma_top ~ {Gamma_top_SM} GeV (precision typique ~{sigma_Gamma_top_rel*100:.0f}%)")
print(f"tau_top ~ {tau_top:.4e} s")

Gamma_4D_max_top_2sigma = 2*sigma_Gamma_top
print(f"Marge max pour Gamma_4D (95% CL) : < {Gamma_4D_max_top_2sigma*1000:.0f} MeV")
print(f"soit Gamma_4D/Gamma_total < {Gamma_4D_max_top_2sigma/Gamma_top_SM*100:.0f}%")

print()
ratio = (Gamma_4D_max_top_2sigma/Gamma_top_SM)/(Gamma_4D_max_2sigma/Gamma_Z)
print(f"Marge relative du top ~{ratio:.0f}x plus large que celle du Z")
