# Arbitrage des expertises indépendantes — R03, R06, R07
Direction scientifique : Ir Gilbert BEMWIZ — 28 décembre 2026.
Statut : consolidation des problématiques, non lancement d'investigations. Voir [qualification conceptuelle antérieure](QUALIFICATION-CONCEPTUELLE-ET-HYPOTHESES.md). Les expertises communiquées sont des avis d'IA, non une validation par des chercheurs humains ni des évaluations par les pairs.

## Décision méthodologique
Conserver les domaines de recherche qui offrent un potentiel substantiel, sans être obligé de choisir une seule thèse, de fusionner les trois axes, d'imposer une borne ou de commencer les simulations. Les expertises convergent vers R06 mais cette convergence n'établit pas une lacune ni un classement objectif. Les formulations générales connues deviennent des acquis, non des découvertes. Une difficulté de prédiction peut être scientifique, algorithmique ou pratique ; il faut les distinguer. Une anomalie systématique n'établit pas à elle seule l'insuffisance d'une théorie (paramètres, observations ou hypothèses peuvent être erronés). Une contribution utile n'a pas besoin d'une anomalie expérimentale.

## Rectifications bibliographiques
- Knoblauch & Diethe, Optimal continual learning, revisited (2026), https://arxiv.org/abs/2612.28835 : prépublication d'audit en Lean qui rapporte des résultats de dureté vides/triviaux sous la définition originale et des résultats de mémoire faux ; sous optimalité faible, les conclusions sont rétablies pour certaines classes expressives et non pour des classes structurées telles que les intervalles. Ne plus invoquer le résultat ICML 2020 comme borne générale. Résumé vérifié, preuve Lean non réexécutée ici. Cela renforce la nécessité de distinguer coût de l'apprentissage séquentiel et complexité hors ligne, structure des tâches et représentation.
- Bartlett, Causal Leverage Density (2024), https://arxiv.org/abs/2407.07335 : extension du cadre de Kolchinsky-Wolpert étudiant les changements de trajectoires par interventions informationnelles, sans imposer un critère de viabilité. Prépublication repérée ; ne pas assimiler sa mesure à toutes les formes d'efficacité fonctionnelle, ni présumer sa suffisance prédictive à coût borné.
- Les affirmations d'absence de cadre unifié et de séparation étanche des disciplines dans les avis reçus ne sont pas des preuves exhaustives. La théorie des systèmes hybrides peut déjà incorporer structure, mémoire, énergie et reconfiguration dans un état augmenté. Roofline et Landauer ne déterminent pas à eux seuls tous les coûts d'un système numérique.

## R03 — Conserver comme axe indépendant sous qualification
Acquis à ne pas redécouvrir : quantité/utilité, dépendance au récepteur, redondance/synergie, information causalement pertinente, estimation de l'effet dans des classes données. Retirer H03.1 comme hypothèse originale. H03.3 reste prospective.
Problématiques distinctes à conserver :
1. Prédictibilité de l'effet fonctionnel d'une information sous connaissance partielle du récepteur, sans exécuter intégralement la transformation : conditions de possibilité, coût et limites. Ne pas réduire d'emblée à la seule sélection de données, ni adopter une impossibilité sublinéaire sans modèle d'accès.
2. Conditions du passage de l'information disponible à l'effet réalisable à travers des mécanismes matériels et computationnels ; comparer aux cadres intégrés (information sémantique, contrôle, thermodynamique, Causal Leverage Density). Chercher un surplus explicatif/prédictif ou une méthode utile ; aucune lacune fondamentale certifiée.
Hypothèses possibles : des propriétés observables du récepteur peuvent suffire à caractériser certains effets ; d'autres classes pourraient exiger des connaissances ou des coûts comparables à l'exécution. Ces alternatives restent à qualifier.

## R06 — Conserver comme axe prioritaire, non exclusif
Acquis : adaptation, reconfiguration, apprentissage continu, atteignabilité, viabilité, empowerment, plasticité, évolvabilité ; équivalence fonctionnelle présente ne garantit pas égalité des possibilités futures. Toute faculté de reconfiguration préexistante fait partie du système complet.
Problématiques à conserver :
1. Acquisition et conservation conjointes de capacités sous ressources bornées : rôle des structures des familles de tâches et des représentations, mémoire et organisation.
2. Transformation des mécanismes de transformation eux-mêmes : conditions de fermeture/ouverture de possibilités futures, et contraintes de viabilité durant les transitions.
3. Irréversibilité et restauration fonctionnelles conjointes : quelles relations entre matière, configuration, mémoire et information doivent être conservées pour restaurer des capacités ? La restauration de toutes les données et pièces séparées n'implique pas celle de leurs relations ; ce principe est déjà connu. Si l'état physique et informationnel complet, les règles et les conditions externes sont réellement restaurés, la dynamique de référence ne permet pas de postuler mystérieusement une fonction perdue. Distinguer accès limité, impossibilité sous budget et impossibilité absolue. La question est de caractériser précisément les relations indispensables, la suffisance de la restauration et son coût.
Famille de tâches et horizon explicites ; une distribution n'est requise que pour une version probabiliste, non pour un ensemble accessible ou une garantie. Ne pas imposer une mesure universelle ou une hiérarchie d'opérateurs sans nécessité. H06.1 est acquis ; H06.2/3 exigent une proposition spécifique ; H06.4 est un objectif tant qu'aucune condition n'est proposée.

## R07 — Déclasser la question générale, conserver les phénomènes résiduels
Acquis : amélioration organisationnelle, substitution de ressources, valeur du calcul, fraîcheur et coût de l'information, coordination, commande optimale, co-conception. Retirer H07.1 comme hypothèse nouvelle et l'idée que plus de calcul peut être défavorable comme découverte.
Problématiques à conserver sous qualification :
1. Interactions non linéaires et réciproques entre calcul, action physique, thermique, énergie et temporalité, lorsque le traitement modifie les conditions matérielles de la tâche.
2. Viabilité simultanée de fonctions hétérogènes quand une ressource ou une transformation bénéfique à l'une compromet une autre, notamment dans des systèmes biohybrides si le phénomène s'y manifeste. Ne pas y introduire la biologie artificiellement ni présumer un manque théorique.
Comparer aux modèles intégrés de commande et co-conception, et non aux seules théories isolées. Les seuils communs ou changements de régime sont des pistes, pas des hypothèses établies avant identification des conditions. Une question applicative substantielle demeure légitime même sans nouvelle loi.
R07 peut fournir des contraintes et terrains de comparaison à R03/R06, mais n'est pas automatiquement absorbée par eux : des architectures fixes peuvent interagir avec leurs ressources sans se reconfigurer.

## Conseils retenus et écartés
Retenus : comparabilité des entrées, état et mécanismes explicités, famille de tâches adaptée, distinctions entre phénomène, modèle et limite, recherche d'antériorités intégrées, correction des résultats historiques, coûts complets, hypothèses concurrentes, falsifiabilité future.
Écartés : obligation de choisir un seul axe maintenant ; limiter R03 à ML ou aux seules bornes ; éliminer R07 au motif qu'une nouvelle loi n'est pas démontrée ; absorber les axes dans R06 par commodité ; passer déjà au protocole chiffré ; supposer que la complexité suffit à démontrer une lacune fondamentale ou que seules des anomalies permettent une contribution.

## Bilan
Trois territoires, sept problématiques résiduelles de travail (2+3+2), ni sept programmes ni sept lacunes certifiées. Le potentiel de R06 est prioritaire selon l'appréciation qualitative actuelle. Maintenir les hypothèses nulles : les connaissances intégrées peuvent suffire. Préserver les anciens documents comme historique ; les références à Knoblauch 2020 doivent être lues à la lumière de la correction ci-dessus. Aucun test, simulation ou nouvelle démonstration engagé.
