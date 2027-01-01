# Vérifications et reproductibilité

Les preuves analytiques figurent dans les sept rapports ; les scripts ne remplacent pas ces démonstrations. Les exécutions sont des calculs de modèles, non observations physiques. La coordination a rejoué les sept programmes le 1er janvier 2027 dans le même environnement scientifique. Tous passent et les SHA256 des sept sorties JSON sont identiques avant/après.

| Territoire | Contrôles exécutés |
|---|---|
| T01 | Cinq familles de réserves, sept horizons, 35 couples de profils (rejeu fractionnaire du JavaScript indépendant). |
| T02 | 2 187 cas rationnels : 1 296 non-commutations, 891 égalités, conservation, entropie, bornes et quotients. |
| T03 | 33 permutations exactes et identités symboliques/diffusion. |
| T04 | Trois cas, quadrature 40 000 points/cycle ; concordance meilleure que 1,3×10⁻¹⁵ J dans le modèle. |
| T05 | 1 728 cas rationnels du bilan et quotient symétrique, 5 témoins de rigidité/perte, contre-témoin sélectif. |
| T06 | 126 réseaux exacts, 102 corrections non nulles ; comparaison élimination directe et frontières binaires. |
| T07 | Symbolique et intégrations de système concentré : 401 points/course, écart full-réduit 2,27×10⁻¹¹, résidu énergétique 1,44×10⁻¹⁰ J. |

Rejouer depuis ce dossier : `for d in T0{1..7}; do (cd "$d" && python verify.py) || exit 1; done`. Python avec SymPy, NumPy et SciPy pour les scripts qui en nécessitent ; aucune donnée externe ou service payant. Les unités réduites des exemples ne sont pas des mesures. Voir `PREUVES-SHA256.txt` pour les sorties vérifiées ; versions et paramètres dans les scripts/rapports.

Les antériorités primaires sont référencées par les rapports indépendants, avec le niveau de consultation (texte, passage ou résumé) lorsque nécessaire. L'exécution n'établit ni l'originalité internationale, ni le fonctionnement d'un appareil réel. Elle démontre les implications mathématiques des contrats et permet de reproduire des contre-exemples.

Environnement du rejeu coordination : Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5, SciPy 1.17.0. La confrontation 02 comporte un script et une sortie JSON supplémentaires. Les autres confrontations contiennent leurs preuves analytiques et calculs témoins ; ce ne sont pas des expériences indépendantes sur appareils.
