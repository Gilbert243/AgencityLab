# Exécution, vérifications et reproductibilité

Sept constructions indépendantes de la coordination et de six agents, puis six contre-expertises croisées. Chaque construction contient un rapport, un programme et une sortie. Les sept programmes ont été rejoués par la coordination; les sept sorties sont identiques aux empreintes d'après les premières exécutions. Les preuves analytiques sont indépendantes de ces vérifications. Les cas sont synthétiques, rationnels, symboliques ou simulations de modèles déclarés, non observations d'appareils physiques.

| Candidat | Vérification exécutée |
|---|---|
| A | 65 536 jointures exactes ; ODE 101 points, résidu énergétique 2,79×10⁻¹³ dans le modèle nominal. |
| B | 588 contrôles exacts relatifs aux relèvements et frontières géométriques. |
| C | 81 préparations de 4 canaux, 16 choix d'interventions ; signatures 15/30/54/81/81. |
| D | 5 832 automates, 21 horizons, 16 tables, 81 grilles de bornes. |
| E | 3 906 mots signés, 22 461 coupes, 109 368 contrôles, 13 776 répétitions; 2 460 cas affines, 9 534 coupes, 12 300 contrôles, 12 744 supports. |
| F | Test de covariance de fenêtre/normalisation (2 048 points), témoin d'angle signé et observable constante, capacité mécanique non identifiable. |
| G | 729 cas exacts, 1 458 variations compatibles d'énergie plus trois contre-exemples. |

La confrontation A/E a un script séparé : 702 paires de trajectoires exactes. Les autres confrontations contiennent preuves et témoins analytiques, dont le calcul de rang empilé A/D/G. Aucun total artificiel n'est formé de ces effectifs hétérogènes.

Rejeu depuis le dossier : `for d in [A-G]-*; do (cd "$d" && python verify.py) || exit 1; done`. Puis `python CONFRONTATIONS/04-A-E-verify.py` selon son emplacement et sa sortie. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 et SymPy 1.14.0 lorsque nécessaires. Les scripts ne nécessitent ni action sur un dispositif physique, ni service payant. Les empreintes sont dans PREUVES-SHA256.txt. Les antériorités sont reliées à chaque rapport, avec contexte du résultat et niveau d'accès lorsque nécessaire. Ne pas confondre état théorique établi, construction ou spécialisation interne, conjecture et découverte originale internationale.
