# -*- coding: utf-8 -*-
"""
Calcul complet de la chaine NANOGrav : frequence de redshift, amplitude
requise, verification Delta N_eff. Reproduit les chiffres de la note
technique NANOGrav et de la section A.7.2 de la these.
"""
import numpy as np

Mpl = 1.22e19      # masse de Planck, GeV
T0 = 2.348e-13      # temperature du CMB aujourd'hui, GeV
gstar0 = 3.91

def redshift_factor(T_prod_GeV, gstar_prod):
    return (gstar0/gstar_prod)**(1/3) * (T0/T_prod_GeV)

def H_prod(T_prod_GeV, gstar_prod):
    return 1.66*np.sqrt(gstar_prod)*T_prod_GeV**2/Mpl

def f0_horizon(T_prod_GeV, gstar_prod):
    H = H_prod(T_prod_GeV, gstar_prod)
    az = redshift_factor(T_prod_GeV, gstar_prod)
    return H * 1.519e24 * az  # GeV -> Hz puis redshift

print("="*70)
print("FREQUENCE DU PIC SELON L'ECHELLE DE PRODUCTION")
print("="*70)
benchmarks = [
    ("Echelle de Planck",     1.22e19, 106.75),
    ("Echelle GUT",            1e16,    106.75),
    ("FCC (~10 TeV)",          1e4,     106.75),
    ("LHC (~1-5 TeV)",         5e3,     106.75),
    ("Electrofaible (100 GeV)",100,     106.75),
    ("Transition QCD (~180 MeV)", 0.18, 15.0),
    ("BBN (~1 MeV, limite)",   1e-3,    10.75),
]
for name, T, g in benchmarks:
    f0 = f0_horizon(T, g)
    print(f"{name:32s} T={T:10.2e} GeV  ->  f0 = {f0:.3e} Hz")

print()
print("="*70)
print("AMPLITUDE ET EFFICACITE (cible : signal NANOGrav 15 ans)")
print("="*70)
H0 = 67.4*1000/3.0857e22
h = 0.674
f_yr = 1/(365.25*24*3600)
A_GWB = 2.4e-15
gamma = 13/3

def hc(f):
    return A_GWB*(f/f_yr)**((3-gamma)/2)

def Omega_GW_h2(f):
    hc_f = hc(f)
    Omega = (2*np.pi**2/3)*f**2*hc_f**2/H0**2
    return Omega*h**2

Om_h2 = Omega_GW_h2(f_yr)
Omega_r_h2 = 4.15e-5
epsilon = np.sqrt(Om_h2/Omega_r_h2)
print(f"Omega_GW h^2 (a f_yr) = {Om_h2:.3e}")
print(f"Efficacite requise epsilon = {epsilon*100:.2f}%")

print()
print("="*70)
print("VERIFICATION DELTA N_EFF")
print("="*70)
dNeff_bound = 0.3
Omega_GW_bound = 5.6e-6*dNeff_bound
Omega_GW_integrated_estimate = Om_h2*5  # facteur ~5 (etalement spectral typique)
print(f"Borne : Omega_GW,total h^2 < {Omega_GW_bound:.2e}")
print(f"Estimation (modele) : Omega_GW,total h^2 ~ {Omega_GW_integrated_estimate:.2e}")
print(f"Marge : facteur {Omega_GW_bound/Omega_GW_integrated_estimate:.0f} sous l'exclusion")
