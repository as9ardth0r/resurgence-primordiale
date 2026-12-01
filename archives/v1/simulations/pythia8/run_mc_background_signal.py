# -*- coding: utf-8 -*-
"""
Reelle simulation Monte Carlo (PYTHIA8.317) : matrice element + gerbe partonique.
NECESSITE : pip install pythia8mc --break-system-packages

Fond   : pp -> Z(->nu nu) + jet   (processus 2->2 reel, recul dur)
Signal : pp -> Z'(1 TeV) -> nu nu (boson de jauge lourd, invisible)
"""
import numpy as np
import pythia8mc as p8
import pickle

LUMI_FB = 139.0  # fb^-1, luminosite totale Run 2 ATLAS


def run_generation(commands, n_events, met_min_store=100.0):
    pythia = p8.Pythia()
    for c in commands:
        pythia.readString(c)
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
            # neutrinos (et la resonance invisible elle-meme) exclus du calcul
            # de MET -- tout le reste (visible) entre dans le bilan calorimetrique
            if abs(prt.id()) in (12, 14, 16):
                continue
            px += prt.px()
            py += prt.py()
        met = np.hypot(px, py)
        if met > met_min_store:
            mets.append(met)

    sigma_pb = pythia.infoPython().sigmaGen() * 1e9  # mb -> pb
    return np.array(mets), sigma_pb, n_success


# --- Fond : pp -> Z(->nu nu) + jet, processus 2->2 reel (recul dur) ---
bkg_cmds = [
    "Beams:eCM = 13000.",
    "WeakBosonAndParton:qqbar2gmZg = on",
    "WeakBosonAndParton:qg2gmZq = on",
    "23:onMode = off",
    "23:onIfAny = 12 14 16",
    "PhaseSpace:pTHatMin = 100.",
    "Random:setSeed = on", "Random:seed = 7",
]
print("Generating background (pp -> Z(->nu nu) + jet)...")
met_bkg, sigma_bkg_pb, n_bkg = run_generation(bkg_cmds, 9000)
print(f"  {n_bkg} events, sigma = {sigma_bkg_pb:.4g} pb, "
      f"{len(met_bkg)} pass MET>100 GeV")

# --- Signal : pp -> Z'(1 TeV) -> nu nu (resonance lourde invisible) ---
sig_cmds = [
    "Beams:eCM = 13000.",
    "NewGaugeBoson:ffbar2gmZZprime = on",
    "32:m0 = 1000.",
    "32:onMode = off",
    "32:onIfAny = 12 14 16",
    "PhaseSpace:mHatMin = 700.",
    "Random:setSeed = on", "Random:seed = 11",
]
print("Generating signal (pp -> Z'(1 TeV) -> nu nu)...")
met_sig, sigma_sig_pb, n_sig = run_generation(sig_cmds, 4500)
print(f"  {n_sig} events, sigma = {sigma_sig_pb:.4g} pb, "
      f"{len(met_sig)} pass MET>100 GeV")

with open("/home/claude/mc_results.pkl", "wb") as f:
    pickle.dump({
        "met_bkg": met_bkg, "sigma_bkg_pb": sigma_bkg_pb, "n_bkg": n_bkg,
        "met_sig": met_sig, "sigma_sig_pb": sigma_sig_pb, "n_sig": n_sig,
        "lumi_fb": LUMI_FB,
    }, f)
print("Saved mc_results.pkl")
