# Notes techniques

Trois notes déposées sur Zenodo (CC BY 4.0), chacune isolant une prédiction falsifiable du modèle et confrontée aux données existantes. Les scripts qui génèrent ces PDF sont dans ce dossier.

## 1. Signature d'énergie manquante au LHC

**A Testable Missing-Energy Signature at the LHC from a Weakly-Coupled Heavy Invisible Mediator**
Zenodo : https://zenodo.org/records/21822046 — DOI: 10.5281/zenodo.21822046

Simulation Monte Carlo PYTHIA8 (ordre dominant) d'un médiateur invisible de 1 TeV à couplage axial-vectoriel (gq = 0,08) contre le bruit de fond pp→Z(→νν)+jet. Significance d'Asimov de 1,36σ à 139 fb⁻¹, projetée à 5σ vers ~1867 fb⁻¹. La note signale explicitement une tension entre ce point de référence et les limites publiées sur les résonances dijet.

→ `build_note_lhc.py`

## 2. Déficit de puissance CMB aux grandes échelles

**A Phenomenological Match to the Planck Low-l Power Deficit from an Entropy-Filtering Mechanism**
Zenodo : https://zenodo.org/records/21820376 — DOI: 10.5281/zenodo.21820376

Calcul CAMB reproduisant le déficit de puissance aux grandes échelles (l = 2-30) rapporté par Planck depuis 2013, via une suppression calibrée du spectre primordial (déficit moyen −7,1%). Contrairement aux deux autres notes, l'échelle de coupure est ici calibrée sur l'anomalie observée plutôt que dérivée du seuil de saturation ρmax du modèle — la note le précise explicitement.

→ `build_note_cmb.py`

## 3. Signature d'ondes gravitationnelles nanohertz

**A Testable Nanohertz Gravitational-Wave Signature from a QCD-Scale Cosmological Saturation Event**
Zenodo : https://zenodo.org/records/21809343 — DOI: 10.5281/zenodo.21809343

Prédit un fond stochastique d'ondes gravitationnelles culminant à f ≈ 22 nHz depuis une transition de saturation à l'échelle QCD, reproduisant l'amplitude NANOGrav (données 15 ans) pour une efficacité de conversion ε ≈ 0,9% — environ deux ordres de grandeur sous la borne δNeff (BBN/CMB).

→ `build_note_nanograv.py`
