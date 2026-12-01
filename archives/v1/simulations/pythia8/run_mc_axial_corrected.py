# -*- coding: utf-8 -*-
"""
Simulation corrigee suite au retour du Dr Ulrich Haisch (Max Planck Institute
for Physics) : couplage purement axial-vectoriel (composante vectorielle
annulee), qui evite l'exclusion forte par detection directe (diffusion
independante du spin) a laquelle un mediateur vectoriel serait soumis.

Deux canaux calcules :
1. Mono-jet (desintegration invisible du Z' via proxy neutrinos)
2. Dijet (desintegration visible Z' -> qqbar), verification de la
   contrainte de resonance dijet que la version initiale avait omise.
"""
import numpy as np
import pythia8mc as p8
import pickle

M_ZP = 1000.0       # GeV
GQ = 0.08            # couplage axial aux quarks (pres de la limite dijet
                      # 0.04-0.11 trouvee dans arXiv:2509.01219)
GCHI = 1.0            # couplage axial au secteur invisible (proxy neutrinos)

def base_cmds(extra):
    return [
        "Beams:eCM = 13000.",
        f"32:m0 = {M_ZP}.",
        # couplage purement axial-vectoriel (composante vectorielle = 0)
        # note : le couplage neutrino est lie au couplage leptonique ve/ae
        # dans le module Zprime integre de PYTHIA8 (pas de particule DM
        # dediee sans modele UFO/LHE personnalise)
        "Zprime:vd = 0.", f"Zprime:ad = {GQ}",
        "Zprime:vu = 0.", f"Zprime:au = {GQ}",
        "Zprime:ve = 0.", f"Zprime:ae = {GCHI}",
        "Random:setSeed = on",
    ] + extra

def run_generation(commands, n_events, met_min_store=100.0, seed=1):
    pythia = p8.Pythia()
    for c in commands:
        pythia.readString(c)
    pythia.readString(f"Random:seed = {seed}")
    pythia.readString("Print:quiet = on")
    ok = pythia.init()
    if not ok:
        raise RuntimeError("PYTHIA init failed")
    mets = []
    n_success = 0
    for i in range(n_events):
        if not pythia.next():
            continue
        n_success += 1
        px, py = 0.0, 0.0
        for prt in pythia.event:
            if not prt.isFinal():
                continue
            if abs(prt.id()) in (12, 14, 16):
                continue
            px += prt.px(); py += prt.py()
        met = np.hypot(px, py)
        if met > met_min_store:
            mets.append(met)
    sigma_pb = pythia.infoPython().sigmaGen() * 1e9
    return np.array(mets), sigma_pb, n_success

# =====================================================================
# 1. Canal mono-jet (Z' -> invisible), couplage axial pur corrige
# =====================================================================
sig_cmds = base_cmds([
    "NewGaugeBoson:ffbar2gmZZprime = on",
    "32:onMode = off", "32:onIfAny = 12 14 16",
    "PhaseSpace:mHatMin = 700.",
])
print("Generating signal (axial-vector Z', 1 TeV, invisible)...")
met_sig, sigma_sig_pb, n_sig = run_generation(sig_cmds, 4500, seed=21)
print(f"  {n_sig} events, sigma(invisible) = {sigma_sig_pb:.4g} pb, "
      f"{len(met_sig)} pass MET>100 GeV")

# =====================================================================
# 2. Canal dijet (Z' -> q qbar), resonance visible, verification NOUVELLE
# =====================================================================
dijet_cmds = base_cmds([
    "NewGaugeBoson:ffbar2gmZZprime = on",
    "32:onMode = off",
    "32:onIfAny = 1 2 3 4 5",   # desintegration uniquement en paires de quarks
    "PhaseSpace:mHatMin = 700.", "PhaseSpace:mHatMax = 1300.",
])
pythia_d = p8.Pythia()
for c in dijet_cmds:
    pythia_d.readString(c)
pythia_d.readString("Random:seed = 33")
pythia_d.readString("Print:quiet = on")
pythia_d.init()
n_ok = 0
for i in range(500):
    if pythia_d.next():
        n_ok += 1
sigma_dijet_pb = pythia_d.infoPython().sigmaGen() * 1e9
print(f"Dijet (visible) cross section: sigma = {sigma_dijet_pb:.4g} pb "
      f"({n_ok}/500 events)")

with open("/home/claude/mc_results_axial.pkl", "wb") as f:
    pickle.dump({
        "met_sig": met_sig, "sigma_sig_pb": sigma_sig_pb, "n_sig": n_sig,
        "sigma_dijet_pb": sigma_dijet_pb, "M_ZP": M_ZP, "GQ": GQ, "GCHI": GCHI,
    }, f)
print("Saved mc_results_axial.pkl")
