# -*- coding: utf-8 -*-
"""
Trace le spectre MET final (couplage axial corrige) et calcule la
significance statistique d'Asimov dans la region de signal.
Necessite mc_results.pkl (fond) et mc_results_axial.pkl (signal corrige),
produits par les scripts run_mc_*.py du dossier 03_simulations_pythia.
"""
import numpy as np
import pickle
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY = "#0B1229"
ACCENT_DK = "#4B2FCC"
GOLD = "#C9A24B"
GREY = "#5B6472"

with open("/home/claude/mc_results.pkl", "rb") as f:
    d_bkg = pickle.load(f)
with open("/home/claude/mc_results_axial.pkl", "rb") as f:
    d_sig = pickle.load(f)

met_bkg = d_bkg["met_bkg"]; sigma_bkg_pb = d_bkg["sigma_bkg_pb"]; n_bkg = d_bkg["n_bkg"]
met_sig = d_sig["met_sig"]; sigma_sig_pb = d_sig["sigma_sig_pb"]; n_sig = d_sig["n_sig"]
lumi_fb = 139.0
lumi_pb = lumi_fb * 1000.0

w_bkg = (sigma_bkg_pb * lumi_pb) / n_bkg
w_sig = (sigma_sig_pb * lumi_pb) / n_sig

bins = np.linspace(100, 1100, 21)
centers = 0.5*(bins[:-1]+bins[1:])
h_bkg, _ = np.histogram(met_bkg, bins=bins)
h_sig, _ = np.histogram(met_sig, bins=bins)
y_bkg_raw = h_bkg * w_bkg
y_sig = h_sig * w_sig

# extrapolation lissee (exponentielle) au-dela de la limite statistique MC
good = h_bkg > 20
coeffs = np.polyfit(centers[good], np.log(y_bkg_raw[good]), 1)
y_bkg_fit = np.exp(np.polyval(coeffs, centers))
y_bkg = np.where(good, y_bkg_raw, y_bkg_fit)
y_tot = y_bkg + y_sig

fig, (ax, axr) = plt.subplots(2, 1, figsize=(7.4, 6.2), dpi=200,
                                gridspec_kw={"height_ratios": [3, 1]}, sharex=True)
ax.step(bins[:-1], y_bkg, where="post", color=GREY, lw=1.7, ls="--",
        label=r"Background: $pp\to Z(\to\nu\nu)$+jet (PYTHIA8 LO+PS)")
ax.step(bins[:-1], y_tot, where="post", color=ACCENT_DK, lw=2.1,
        label=r"Background + axial-vector $Z^\prime(1\,\mathrm{TeV})\to\nu\nu$")
ax.fill_between(bins[:-1], y_bkg, y_tot, step="post", color=GOLD, alpha=0.4,
                 label="Signal excess")
ax.set_yscale("log")
ax.set_ylabel(f"Expected events / bin\n(L = {lumi_fb:.0f} fb$^{{-1}}$)", fontsize=10)
ax.set_title("Corrected simulation: pure axial-vector coupling\n(vector component removed per U. Haisch feedback)",
              fontsize=11, color=NAVY, fontweight="bold", pad=10)
ax.legend(fontsize=8.2, frameon=False, loc="upper right")
ax.grid(alpha=0.2, which="both")
for spine in ["top","right"]: ax.spines[spine].set_visible(False)

ratio = np.divide(y_tot, y_bkg, out=np.ones_like(y_bkg), where=y_bkg>0)
axr.step(bins[:-1], ratio, where="post", color=ACCENT_DK, lw=1.8)
axr.axhline(1.0, color=GREY, lw=1.0, ls="--")
axr.set_ylabel("(Bkg+Sig)\n/ Bkg", fontsize=9)
axr.set_xlabel(r"Missing transverse energy $E_T^{miss}$ (GeV)", fontsize=10.5)
axr.grid(alpha=0.2)
for spine in ["top","right"]: axr.spines[spine].set_visible(False)

note = ("Real PYTHIA8 simulation with pure axial-vector coupling ($g_q$=0.08). "
        "Spin-dependent-only direct-detection scattering (Haisch). Dijet cross section in this "
        "window ($\\approx$237 fb) is in tension with published TLA dijet limits "
        "($g_q<0.04$-0.11) -- coupling would need to be pushed lower for full consistency.")
fig.text(0.5, -0.025, note, ha="center", fontsize=7.0, color=GREY, style="italic", wrap=True)

plt.tight_layout(pad=0.6)
plt.savefig("/home/claude/assets/fig_met_axial_corrected.png", dpi=200, bbox_inches="tight",
            pad_inches=0.3, facecolor="white")
print("figure saved")

# --- Calcul de la significance d'Asimov dans la region de signal ---
MET_LO, MET_HI = 800.0, 1100.0
n_sig_raw_in_SR = np.sum((met_sig > MET_LO) & (met_sig < MET_HI))

bins_fit = np.linspace(100, 700, 13)
centers_fit = 0.5*(bins_fit[:-1]+bins_fit[1:])
h_fit,_ = np.histogram(met_bkg, bins=bins_fit)
y_fit = h_fit * w_bkg
coeffs_fit = np.polyfit(centers_fit, np.log(y_fit), 1)
orig_bin_width = bins_fit[1]-bins_fit[0]
fine_centers = np.arange(MET_LO, MET_HI, 1.0) + 0.5
bkg_per_orig_bin = np.exp(np.polyval(coeffs_fit, fine_centers))
B = np.sum(bkg_per_orig_bin) / orig_bin_width
S = n_sig_raw_in_SR * w_sig

def asimov_Z(S, B):
    return np.sqrt(2*((S+B)*np.log(1+S/B) - S))

Z = asimov_Z(S, B)
print(f"S = {S:.2f}, B = {B:.2f}, Significance Asimov Z = {Z:.2f} sigma (L={lumi_fb} fb^-1)")
for target, label in [(2.0, "2 sigma"), (5.0, "5 sigma")]:
    L_needed = lumi_fb * (target/Z)**2
    print(f"Luminosite pour {label} : {L_needed:.0f} fb^-1")
