# The Primordial Resurgence

### Manifestation of a white hole under a 4D quantum engine

**Author:** Joël Broutin
**Field:** Theoretical physics — cosmology, extra dimensions

> "Nothing is created, nothing is lost, everything is transferred."

Independent research work, carried out with real simulation tools
(PYTHIA8, CAMB) and submitted for external review. This is neither a
published paper nor an established theory: it's a speculative research
program that documents its results as thoroughly as its limitations.

## The model in brief

The observable universe is modeled as a 3D membrane embedded in a
4-spatial-dimension spacetime (the *bulk*). Five ideas carry the whole
framework:

- **4D engine** — a class of particles native to 4D that mediate
  mass/energy transfer between the 3D membrane and the bulk, the way a
  photon or gluon mediates their respective interactions.
- **Activation threshold Ec** — 3D-4D coupling stays at zero below a
  critical energy density, activating only at the core of
  gravitational collapses or ultra-high-energy collisions.
- **Topological Quantum Signature** — information swallowed by a black
  hole isn't destroyed: it's encoded as a topological invariant
  (Chern-Simons number) conserved at the dimensional interface,
  preserving quantum unitarity.
- **Saturation threshold ρmax** — the 4D reservoir has finite capacity.
  Once saturated, the system undergoes a gravitational phase
  inversion: attractive gravity becomes repulsive.
- **5-phase cosmological cycle** — 3D expansion → 3D→4D transfer → 4D
  accumulation → phase inversion → expulsion (the Primordial
  Resurgence = white hole), over an eternal cycle on the order of
  10¹⁰-10¹¹ years.

## What the model proposes to reformulate

| Standard model (ΛCDM) problem | Proposed approach |
|---|---|
| Initial singularity | Finite saturation threshold ρmax |
| Hawking information paradox | 3D→4D transfer encoded by the Quantum Signature |
| Low initial entropy | Reset via the Signature's filtering |
| Dark matter (~27%) | Gravitational shadow of residual mass stored in 4D |
| Dark energy (~68%) | Mechanical pressure of the 4D membrane on 3D |
| Hierarchy problem | Planck scale as the coupling threshold Ec |

## Real simulations

- **PYTHIA8.317** — leading-order Monte Carlo generation of a heavy
  invisible mediator (1 TeV Z', axial-vector coupling) against the
  pp→Z(→νν)+jet background at √s = 13 TeV. Asimov significance of
  1.36σ at 139 fb⁻¹ (full ATLAS Run 2), projected to 5σ at ~1867 fb⁻¹
  — within reach of the HL-LHC.
- **CAMB** (the Boltzmann code used by the Planck collaboration) —
  calculation of the CMB power spectrum for a primordial spectrum
  modified by the entropy-filtering mechanism, reproducing the
  large-scale power deficit (l = 2-30) documented by Planck since
  2013.
- **Dynamical stability study** — modeling the cosmological cycle as a
  discrete first-return map; depending on the nature of the
  purification mechanism, the system converges either to a single
  equilibrium or to genuine bistability (two possible fates depending
  on initial conditions).

## Acknowledged limits and tensions

Rather than smoothing them over, the thesis explicitly documents its
own flaws (Appendix A):

- Unresolved dimensional inconsistency in the Ec threshold equation —
  symbolic check in Appendix A.8.2d, corrected but not yet found.
- Identified circularity between ρmax and the Hubble constant H0: an
  acknowledged construction error, not a minor fine-tuning point up
  for discussion (Appendix A.8.2a).
- Internal contradiction between the strict unitarity claimed in
  Chapter III and the dissipative formalism (Lindblad equation) used
  to describe entropic filtering (Appendix A.8.1).
- Four distinct tensions in the unifying dark matter / dark energy /
  cosmological cycle hypothesis, two of which the author himself
  judges severe (Appendix A.7.5).
- The exponent n of the power law σ ∝ (E/Ec)ⁿ, predicted for the LHC,
  remains a free parameter not derived from the underlying theory —
  so not yet a fully falsifiable prediction.

## External feedback incorporated

Critical review by **Dr. Ulrich Haisch** (Max Planck Institute for
Physics), author of reference work on the sensitivity of simplified
dark matter models. His comments led to revising the coupling
structure used in the LHC simulation (switching to a purely
axial-vector coupling to avoid exclusion by direct detection) and to
incorporating missing dijet resonance constraints.

## Repository contents

```
paper/                   # full document (PDF, ~77 pages)
notes-techniques/        # scripts generating the 3 notes deposited on Zenodo
simulations/
├── pythia8/              # real Monte Carlo simulation (LHC signature)
└── camb/                 # CMB spectrum calculation (low-l deficit)
analyse/                  # dimensional checks, Z/top width margins, NANOGrav redshift
figures/                  # matplotlib scripts for every figure in the thesis
```

## Zenodo

| Note | DOI |
|---|---|
| [A Testable Missing-Energy Signature at the LHC from a Weakly-Coupled Heavy Invisible Mediator](https://zenodo.org/records/21822046) | 10.5281/zenodo.21822046 |
| [A Phenomenological Match to the Planck Low-l Power Deficit from an Entropy-Filtering Mechanism](https://zenodo.org/records/21820376) | 10.5281/zenodo.21820376 |
| [A Testable Nanohertz Gravitational-Wave Signature from a QCD-Scale Cosmological Saturation Event](https://zenodo.org/records/21809343) | 10.5281/zenodo.21809343 |

Details on each note: see `notes-techniques/README.md`.

## Note on code provenance

The scripts in `notes-techniques/`, `simulations/`, `analyse/`, and
`figures/` are provided as-is. The script that assembles the full
77-page document (`build_full.py`) is not included in this archive —
only its output (the PDF in `paper/`) is guaranteed faithful.

## License

Creative Commons Attribution 4.0 International (CC BY 4.0) —
consistent with the license already applied to the three technical
notes on Zenodo. See `LICENSE`.

© 2026 Joël Broutin
