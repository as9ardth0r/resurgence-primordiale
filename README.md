# La Résurgence Primordiale

### Le rebond gravitationnel, des trous noirs à l'origine de l'Univers

**Auteur :** Joël Broutin
**Domaine :** physique théorique, cosmologie
**Version actuelle :** 2 (décembre 2026) · [version 1 (août 2026)](archives/v1/)

> « Rien ne se crée, rien ne se perd, tout se transfère. »

Essai de physique théorique, travail indépendant non évalué par les pairs.
Ce n'est ni un article publié ni une théorie établie : c'est un **programme de
recherche**, dont chaque étape peut être vérifiée, contestée ou réfutée.

📄 **[Lire le document (PDF, 31 pages)](paper/la_resurgence_primordiale_v2.pdf)**
📄 **[Note technique n° 1 — Ce que le rebond laisse dans le ciel (PDF, 6 pages)](paper/note_technique_1_rebond_dans_le_ciel.pdf)**

## L'idée en une équation

Tout repose sur un postulat unique : il existe une **densité maximale ρs**
au-delà de laquelle la gravité devient répulsive. Dans l'équation de Friedmann :

```
H² = (8πG/3) · ρ · (1 − ρ/ρs) − k c²/a²
```

Loin de ρs, on retrouve la relativité générale. À ρs, l'effondrement s'arrête
et rebondit : plus de singularité, ni au début de l'Univers ni au centre des
trous noirs.

## Ce que montre la version 2

- **Un rebond exact.** Pour un Univers plat, l'équation s'intègre :
  a(t) = a_b [1 + 6πGρs(1+w)² t²]^(1/(3(1+w))), suivi d'une brève phase de
  « super-inflation ».
- **Une réalisation « 4D ».** La même équation apparaît dans les mondes-branes
  à dimension supplémentaire de type temps (Shtanov & Sahni, 2003) et en
  cosmologie quantique à boucles.
- **Le trou noir comme rebond caché.** Appliqué à l'effondrement d'une étoile
  (modèle d'Oppenheimer–Snyder), le postulat donne un rebond derrière l'horizon,
  suivi d'une phase trou blanc (dans l'esprit de Haggard & Rovelli, 2015).
- **Les observations fixent l'échelle.** Étoiles à neutrons et collisions
  plomb–plomb d'ALICE imposent **ρs ≳ 4×10¹⁹ kg/m³** ; l'échelle naturelle est
  la densité de Planck.
- **Le rebond dans le ciel (note technique n° 1).** Calculé sans paramètre
  ajusté : avec des états initiaux simples, le rebond produit un *excès* de
  puissance aux grandes échelles du fond diffus, pas le déficit observé par
  Planck. L'échelle du rebond doit donc être aujourd'hui au-delà de
  ~7 à 14 milliards de parsecs ; un déficit exigerait un état initial
  particulier.
- **Le cycle exige une énergie noire qui faiblit**, ce que les données DESI
  (2025) suggèrent sans le démontrer.
- Matière noire, énergie noire et information sont rangées dans un chapitre
  **« Pistes spéculatives »**, avec les tests que chacune doit passer.

## Ce qui a changé depuis la version 1

| Version 1 | Version 2 |
|---|---|
| Cinq mécanismes (particules-moteurs 4D, seuil Ec, seuil ρmax, signature topologique, inversion de phase) | Un seul paramètre, ρs |
| Ec ≈ 10¹⁸ kg/m³ et ρmax ≈ 10⁻²⁶ kg/m³ (44 ordres de grandeur d'écart) | Un seuil unique, contraint par les observations |
| Équation du seuil non homogène à une énergie | Densité de Planck c⁵/(ħG²), dimensionnellement correcte |
| Matière noire et énergie noire « résolues » | Pistes spéculatives, avec leurs tests |
| Travaux voisins peu cités | Positionnement face à la LQC, Popławski, Haggard–Rovelli, Shtanov–Sahni, Steinhardt–Turok |

## Les notes techniques de la version 1

Déposées sur Zenodo (CC BY 4.0) et réévaluées au chapitre 8 de la version 2 :

| Note | Statut dans la version 2 |
|---|---|
| [Missing-energy signature at the LHC](https://zenodo.org/records/21822046) | Découplée du modèle : le LHC n'atteint pas ρs |
| [Planck low-ℓ power deficit](https://zenodo.org/records/21820376) | Recalculée sans ajustement (note n° 1) : non confirmée avec des états initiaux simples |
| [Nanohertz gravitational-wave signature](https://zenodo.org/records/21809343) | En tension avec la contrainte des étoiles à neutrons |

Les scripts de ces notes (PYTHIA8, CAMB) sont conservés dans
[`archives/v1/`](archives/v1/), avec la thèse originale.

## Contenu du dépôt

```
paper/      document v2 et notes techniques (PDF)
tex/        sources LaTeX (latexmk -xelatex resurgence_v2.tex)
calculs/    modele_v2.py (figures de la v2), etape1_*.py (note n° 1)
figures/    figures générées
archives/v1 version 1 complète (thèse de 77 pages, notes, simulations)
```

Reproduire les figures :

```bash
pip install numpy scipy matplotlib camb
python3 calculs/modele_v2.py        # figures de la version 2
python3 calculs/etape1_spectre.py   # note n° 1 : spectre primordial (2 min)
python3 calculs/etape1_cmb.py       # note n° 1 : fond diffus avec CAMB
```

## Programme de travail

1. ~~Calculer le spectre primordial à travers le rebond, puis le fond diffus avec CAMB, sans paramètre ajusté.~~ **Fait** (note n° 1). Suite : quel état initial les fluctuations héritent-elles de la contraction ?
2. Choisir un cadre théorique pour la saturation (LQC, Einstein–Cartan ou branes de Shtanov–Sahni).
3. Modéliser le rebond d'une étoile réaliste (pression, rotation) et la phase trou blanc.
4. Trancher la question de l'information (conservation ou remise à zéro).
5. Relier énergie noire variable et recontraction.
6. Faire le bilan de masse de la piste « matière noire » sur plusieurs cycles.

## Transparence

La version 2 a été restructurée et rédigée avec l'aide d'un assistant d'IA
(Claude, Anthropic), à partir de la version 1 et sous la direction de l'auteur.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0). Voir `LICENSE`.

© 2026 Joël Broutin
