# La Résurgence Primordiale

### Manifestation d'un trou blanc sous l'action d'un moteur quantique 4D

**Auteur :** Joël Broutin
**Domaine :** Physique théorique — cosmologie, dimensions supplémentaires

> « Rien ne se crée, rien ne se perd, tout se transfère. »

Travail de recherche indépendant, mené avec des outils de simulation réels (PYTHIA8, CAMB) et soumis à relecture externe. Ce n'est ni un article publié ni une théorie établie : c'est un programme de recherche spéculatif qui documente aussi bien ses résultats que ses limites.

## Le modèle en bref

L'univers observable est modélisé comme une membrane 3D plongée dans un espace-temps à 4 dimensions spatiales (le *bulk*). Cinq idées portent l'ensemble :

- **Moteur 4D** — une classe de particules natives de la 4D qui médient le transfert de masse/énergie entre la membrane 3D et le bulk, à la manière d'un photon ou d'un gluon pour leurs interactions respectives.
- **Seuil d'activation Ec** — le couplage 3D-4D reste nul en dessous d'une densité d'énergie critique, et ne s'active qu'au cœur des effondrements gravitationnels ou des collisions ultra-énergétiques.
- **Signature Quantique Topologique** — l'information engloutie par un trou noir n'est pas détruite : elle est encodée sous forme d'un invariant topologique (nombre de Chern-Simons) conservé à l'interface dimensionnelle, préservant l'unitarité quantique.
- **Seuil de saturation ρmax** — le réservoir 4D a une capacité finie. Une fois saturé, le système subit une inversion de phase gravitationnelle : la gravité attractive devient répulsive.
- **Cycle cosmologique en 5 phases** — expansion 3D → transfert 3D→4D → accumulation en 4D → inversion de phase → expulsion (la Résurgence Primordiale = trou blanc), sur un cycle éternel de l'ordre de 10¹⁰-10¹¹ ans.

## Ce que le modèle propose de reformuler

| Problème du modèle standard (ΛCDM) | Piste proposée |
|---|---|
| Singularité initiale | Seuil de saturation ρmax fini |
| Paradoxe de l'information de Hawking | Transfert 3D→4D encodé par la Signature Quantique |
| Faible entropie initiale | Réinitialisation par le filtre de la Signature |
| Matière noire (~27%) | Ombre gravitationnelle de masse résiduelle stockée en 4D |
| Énergie noire (~68%) | Pression mécanique de la membrane 4D sur la 3D |
| Problème de hiérarchie | Échelle de Planck comme seuil de couplage Ec |

## Simulations réelles

- **PYTHIA8.317** — génération Monte Carlo à l'ordre dominant d'un médiateur lourd invisible (Z' à 1 TeV, couplage axial-vectoriel) contre le bruit de fond pp→Z(→νν)+jet à √s = 13 TeV. Significance d'Asimov de 1,36σ à 139 fb⁻¹ (Run 2 ATLAS complet), projetée à 5σ vers ~1867 fb⁻¹ — à la portée du HL-LHC.
- **CAMB** (code de Boltzmann utilisé par la collaboration Planck) — calcul du spectre de puissance du CMB pour un spectre primordial modifié par le mécanisme de filtrage entropique, reproduisant le déficit de puissance aux grandes échelles (l = 2-30) documenté par Planck depuis 2013.
- **Étude de stabilité dynamique** — modélisation du cycle cosmologique comme application discrète de premier retour ; selon la nature du mécanisme de purification, le système converge soit vers un équilibre unique, soit vers une bistabilité genuine (deux destins possibles selon l'état initial).

## Limites et tensions assumées

Plutôt que de les lisser, la thèse documente explicitement ses propres failles (Annexe A) :

- Incohérence dimensionnelle non résolue dans l'équation du seuil Ec — vérification symbolique en Annexe A.8.2d, corrigée depuis pas encore trouvée.
- Circularité identifiée entre ρmax et la constante de Hubble H0 : une erreur de construction reconnue comme telle, pas un simple réglage fin à discuter (Annexe A.8.2a).
- Contradiction interne entre l'unitarité stricte affirmée au Chapitre III et le formalisme dissipatif (équation de Lindblad) utilisé pour décrire le filtrage entropique (Annexe A.8.1).
- Quatre tensions distinctes dans l'hypothèse unificatrice matière noire / énergie noire / cycle cosmologique, dont deux jugées sévères par l'auteur lui-même (Annexe A.7.5).
- L'exposant n de la loi de puissance σ ∝ (E/Ec)ⁿ, prédite pour le LHC, reste un paramètre libre non dérivé de la théorie sous-jacente — donc pas encore une prédiction pleinement falsifiable.

## Retours externes intégrés

Relecture critique par le **Dr Ulrich Haisch** (Institut Max Planck de Physique), auteur de travaux de référence sur la sensibilité des modèles simplifiés de matière noire. Ses remarques ont conduit à revoir la structure de couplage utilisée dans la simulation LHC (passage à un couplage purement axial-vectoriel pour éviter l'exclusion par détection directe) et à intégrer les contraintes de résonance dijet manquantes.

## Contenu du dépôt

```
paper/                   # document complet (PDF, ~77 pages)
notes-techniques/        # scripts générant les 3 notes déposées sur Zenodo
simulations/
├── pythia8/              # simulation Monte Carlo réelle (signature LHC)
└── camb/                 # calcul du spectre CMB (déficit low-l)
analyse/                  # vérifications dimensionnelles, marges de largeur Z/top, redshift NANOGrav
figures/                  # scripts matplotlib de toutes les figures de la thèse
```

## Zenodo

| Note | DOI |
|---|---|
| [A Testable Missing-Energy Signature at the LHC from a Weakly-Coupled Heavy Invisible Mediator](https://zenodo.org/records/21822046) | 10.5281/zenodo.21822046 |
| [A Phenomenological Match to the Planck Low-l Power Deficit from an Entropy-Filtering Mechanism](https://zenodo.org/records/21820376) | 10.5281/zenodo.21820376 |
| [A Testable Nanohertz Gravitational-Wave Signature from a QCD-Scale Cosmological Saturation Event](https://zenodo.org/records/21809343) | 10.5281/zenodo.21809343 |

Détail de chaque note : voir `notes-techniques/README.md`.

## Note sur la provenance du code

Les scripts de `notes-techniques/`, `simulations/`, `analyse/` et `figures/` sont fournis tels quels. Le script assemblant le document complet de 77 pages (`build_full.py`) n'est pas inclus dans cette archive — seul son résultat (le PDF dans `paper/`) est garanti fidèle.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0) — cohérent avec la licence déjà appliquée aux trois notes techniques sur Zenodo. Voir `LICENSE`.

© 2026 Joël Broutin
