# Révision critique des expériences de pensée et état des connaissances
Direction scientifique : Ir Gilbert BEMWIZ — 27 décembre 2026.
Statut : qualification préalable, non une revendication de découverte.
Antécédents : [référentiel](REFERENTIEL-TROIS-QUESTIONS-FONDAMENTALES.md), [douze expériences initiales](EXPERIENCES-DE-PENSEE-TROIS-QUESTIONS.md). Les documents historiques restent intacts.

## Arbitrage
Les trois contre-expertises communiquées par Gilbert convergent : les scènes initiales sont surtout pédagogiques. Identifier un cadre disciplinaire ne démontre pas sa suffisance pour toutes les questions envisagées ; néanmoins, aucune insuffisance générale n'a été démontrée. Une expérience de pensée n'a pas besoin d'être un paradoxe, mais elle doit isoler une conséquence non triviale ou une comparaison décisive. Ne pas fabriquer de contradiction en omettant l'état interne.
- R03-E1 (bouton/livre) : retirer ; les entrées ne sont pas comparables. Remplacer par 100 observations contre 2.
- R03-E2 : reformuler avec une tâche et des observables communes.
- R03-E3 : renforcer les contrôles, regrouper avec le remplacement de E1.
- R03-E4 : archiver comme exemple classique de dépendance à l'état.
- R06-E1 : reformuler ; une reconfiguration préprogrammée est une capacité préexistante au niveau du système complet, pas une création ex nihilo.
- R06-E2 et E4 : conserver avec contraintes explicites.
- R06-E3 : archiver comme exemple classique de résilience.
- R07-E1 et E2 : archiver comme illustrations d'optimisation et de localité.
- R07-E3 : conserver, examiner les interactions entre fonctions et non le seul réglage des horaires.
- R07-E4 : reformuler en comparaison de méthodes optimisées.

## R03 — Qu'est-ce qui détermine le pouvoir de transformation d'une information dans un système matériel ?
### R03-V2-1 — Cent observations contre deux
Dupliquer exactement un modèle d'IA avant apprentissage. Lui présenter, par la même interface et avec la même règle d'apprentissage, soit cent observations dont aucune n'améliore sa précision hors échantillon, soit deux observations qui l'améliorent. Les deux ensembles proviennent d'un même réservoir et sont correctement étiquetés. C'est une hypothèse à tester, non une mesure.
Question : peut-on identifier les observations capables de produire une amélioration déterminée avant de les utiliser pour entraîner, à un coût inférieur à celui des meilleures méthodes existantes ?
Contrôles : préciser si les deux font partie des cent ; égaliser les budgets ou établir les courbes de coût, vérifier redondance, représentativité, bruit, ordre et nombre de mises à jour, comparer au choix aléatoire et aux sélecteurs performants, mêmes poids, ensemble de test indépendant, réplications. Inclure coût de sélection, savoir préalable et préparation. Un apprenant autorisé à ignorer sans coût les observations supplémentaires ne peut pas avoir un optimum inférieur en disposant d'un sur-ensemble de données : une perte observée est alors propre à la procédure/contrainte, et non à une loi générale de l'information.
### R03-V2-2 — Les trois robots recevant la même leçon
Trois robots doivent réaliser le même tri, à qualité égale ; ils ont des acquis différents mais des performances initiales comparables. Ils reçoivent une même démonstration. Leurs progrès peuvent différer. Quel test bon marché permettrait de prévoir quelle démonstration est utile à chacun, ou de choisir une démonstration transférable à plusieurs systèmes ? Comparer à l'apprentissage par démonstration, aux approches de transfert et à la sélection conditionnelle des données. Une différence de modèles internes n'est pas mystérieuse en soi.
### Connaissances et limite candidate
Shannon ne mesure pas l'effet fonctionnel d'un symbole ; l'automatique et les interventions causales caractérisent des effets relatifs à un système. Kolchinsky et Wolpert (2018) proposent déjà une théorie informationnelle et thermodynamique de pertinence causale pour la viabilité. La valeur marginale des exemples est étudiée par Data Shapley (2019). La machine teaching définit le nombre minimal d'exemples pour un modèle cible et un apprenant donné (Liu et al., 2016). La distillation de données (Wang et al., 2018) présente des cas de compression massive sur des données synthétiques. Blackwell compare les expériences informationnelles dans un cadre décisionnel.
Résidu candidat et non établi : un critère de prédiction ou de sélection de l'information efficace transférable entre systèmes, à coût complet avantageux et sous observations limitées. Abandonner si méthodes existantes le fournissent déjà. Ne pas affirmer qu'il manque une grandeur intrinsèque à l'information.

## R06 — Qu'est-ce qui détermine la capacité d'un système matériel à transformer ses propres capacités ?
### R06-V2-1 — Les deux machines et le deuxième métier
Deux machines maîtrisent le tri par couleur. Elles doivent acquérir le tri par forme sans matériel supplémentaire ni accès aux anciennes données complètes et dans les mêmes budgets. Tester si elles peuvent conserver simultanément les deux compétences, plutôt que supposer une réussite. Mesurer les performances sur tests indépendants avant et après, incluant la mémoire, le calcul, le temps et les sources de connaissances.
Question : étant donné un système, peut-on prévoir les nouvelles fonctions accessibles sans sacrifier les anciennes, et la quantité de ressources nécessaires pour les rendre compatibles ?
### R06-V2-2 — Les deux robots prêts pour demain
Deux robots modulaires réussissent les mêmes tâches actuelles, ont les mêmes pièces, la même énergie et le même temps disponible. Ils sont libres de se réorganiser maintenant. Demain, une tâche tirée d'une famille annoncée, mais inconnue individuellement, leur sera proposée. Les configurations peuvent offrir des possibilités d'évolution différentes sans différence de performance aujourd'hui.
Question : comment anticiper les capacités futures accessibles et le coût de conservation de ces possibilités, sans énumérer toutes les reconfigurations ? Comparer au planificateur optimal sur petits cas, aux méthodes de conception robuste et reconfigurable, et évaluer le coût d'incertitude. Ne pas identifier égalité des performances actuelles à égalité d'états complets.
### Connaissances et limite candidate
La robotique modulaire étudie explicitement les transformations structurelles autonomes (Dai et al., 2024). L'apprentissage continu possède des résultats théoriques (Knoblauch et al., 2020 : sous leur formulation, optimalité généralement NP-difficile et mémoire parfaite nécessaire). La théorie des systèmes dynamiques, l'atteignabilité, la commande adaptative, la conception robuste et la résilience permettent déjà de raisonner sur de nombreuses transitions.
Résidu candidat : caractérisation utile de l'accessibilité, de la compatibilité et de la conservation de capacités sous contraintes physiques et computationnelles, sans reconstruire toute la dynamique. La propriété doit dépasser les résultats existants dans au moins un domaine et être transférable si une portée générale est revendiquée. Une description complète peut déjà contenir toutes les capacités de reconfiguration ; ne pas parler de création à partir de rien.

## R07 — Comment l'organisation d'un système matériel détermine-t-elle les capacités réalisables avec des ressources données ?
### R07-V2-1 — Le robot qui doit réfléchir et avancer
Deux robots identiques ont la même batterie et doivent parcourir le même parcours, sans collision et avant une échéance. Le calcul de perception/planification et les moteurs utilisent la même réserve. Comparer allocation et coordination fixes à des stratégies conjointes adaptatives, puis aux meilleures allocations conjointes existantes, sans présumer d'avantage. Une amélioration du calcul peut coûter de l'énergie et réduire l'énergie motrice, mais peut aussi éviter des trajets inutiles.
Question : peut-on prédire les régimes dans lesquels ajouter du calcul diminue le coût total de la tâche, et les frontières où ce n'est plus avantageux ? Mesurer le travail accompli et le coût complet, incluant erreurs, inférence, capteurs, actionnement, préparation et délais. Analogues possibles : serre (chauffage, eau, régulation), système de traitement de données (calcul et déplacements).
### R07-V2-2 — Deux ordinateurs déjà optimisés
Deux programmes corrects et optimisés sur le même ordinateur effectuent le même calcul avec les mêmes ressources disponibles. L'un privilégie le stockage de résultats intermédiaires, l'autre leur recomputation ou une autre représentation. La mémoire disponible, le délai et l'énergie sont des contraintes simultanées.
Question : dans quels régimes une dépense supplémentaire d'une ressource réduit-elle le coût total ou rend-elle possible un résultat auparavant inaccessible sous contraintes ? La simple existence de compromis est connue. Comparer aux meilleurs algorithmes de pebbling, bornes d'entrées-sorties, modèles Roofline et méthodes pertinentes du patrimoine lobi. Ne pas rouvrir C1/C2 ou CDI à l'identique ; vérifier le résidu avant toute campagne.
### Connaissances et limite candidate
Hong et Kung (1981) formalisent les compromis de communication/calcul par le jeu de galets rouge-bleu. Choi et al. (2013) articulent opérations, trafic mémoire, énergie et temps avec une extension du Roofline. La co-conception robotique traite déjà les interactions entre morphologie et commande et leurs coûts (2017 et travaux ultérieurs).
Résidu candidat : règle prédictive de substitution/complémentarité entre ressources hétérogènes qui améliore les méthodes intégrées existantes sous contraintes simultanées, à qualité équivalente. Cette direction ne réclame pas de nouvelle loi énergétique ; toute amélioration doit respecter les lois physiques et comptabiliser le coût complet.

## Bibliographie initiale effectivement repérée (métadonnées/résumés et extraits consultés, non revue exhaustive)
- Kolchinsky, A. et Wolpert, D. H. (2018), Semantic information, autonomous agency and non-equilibrium statistical physics. https://doi.org/10.1098/rsfs.2018.0041
- Ghorbani, A. et Zou, J. (2019), Data Shapley. https://proceedings.mlr.press/v97/ghorbani19c.html
- Liu, J., Zhu, X. et Ohannessian, H. (2016), The Teaching Dimension of Linear Learners. https://proceedings.mlr.press/v48/liua16.html
- Wang et al. (2018), Dataset Distillation. https://arxiv.org/abs/1811.10959
- Knoblauch, J., Husain, H. et Diethe, T. (2020), Optimal Continual Learning has Perfect Memory and is NP-hard. https://proceedings.mlr.press/v119/knoblauch20a.html
- Dai et al. (2024), Research on Reconfiguration Strategies for Self-reconfiguring Modular Robots: A Review. https://doi.org/10.1007/s10846-024-02067-6
- Hong et Kung (1981), I/O Complexity: The Red-blue Pebble Game. https://books.google.com/books/about/I_O_Complexity.html?id=05ZFGwAACAAJ
- Choi et al. (2013), A Roofline Model of Energy. https://jeewhanchoi.github.io/publication/pdf/energy_roofline.pdf
- The trade-off between morphology and control in the co-optimized design of robots (2017). https://doi.org/10.1371/journal.pone.0186107
- Co-design is powerful and not free (2025, prépublication). https://arxiv.org/abs/2510.08368

## Décision
Conserver six scènes révisées comme instruments d'investigation ; ne pas prétendre qu'elles constituent six problèmes nouveaux. Aucune lacune fondamentale certifiée. R03 : acquisition d'information utile ; R06 : devenir et conservation des capacités ; R07 : compromis des ressources. Les questions restent distinctes ; une unification n'est pertinente que si elle produit une propriété supplémentaire vérifiable. Priorité méthodologique : identifier une prédiction incompatible avec un modèle de référence, une frontière non couverte ou un gain concret par rapport aux meilleures méthodes ; vérifier l'antériorité avant de dépenser des ressources. Aucun test ni mesure effectué. 
