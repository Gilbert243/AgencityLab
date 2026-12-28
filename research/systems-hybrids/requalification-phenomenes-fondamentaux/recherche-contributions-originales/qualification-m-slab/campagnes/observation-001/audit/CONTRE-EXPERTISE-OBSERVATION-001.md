# M-SLAB — contre-expertise ciblée de l'observation 001

Direction scientifique : Ir Gilbert BEMWIZ. Protocole 096547e ; instruments qualifiés b91c2dd. Audit indépendant des sorties gelées, sans réexécuter les générateurs ni modifier les instruments. Les deux scripts Python utilisent exclusivement les données enregistrées, des ensembles d'entiers, une affectation par backtracking des histoires aux classes, et une fermeture BFS indépendante à voisins explicites. Ils n'importent ni L1 ni L2.

## 1. L1 : une baisse de classes peut être une baisse du contrat à satisfaire

Corpus : 1 536 entrées (128 scénarios × 6 préfixes × 2 ensembles de suffixes), 1 508 optimums exacts rapportés et 28 préfixes non éligibles. 67 950 cellules histoire-suffixe vérifiées sur les histoires éligibles, 33 810 admissibles et 34 140 impossibles, hors promesse. Les 33 810 témoins admissibles de décodage ont été comparés directement aux intersections d'ensembles.

| Contrôle sur préfixes adjacents | Résultat |
|---|---:|
| Baisses de classes observées parmi comparaisons avec éligibilité non vide aux deux bouts | 286 |
| Baisses effectives de largeur du code fixe | 215 |
| Baisses avec disparition d'au moins une histoire admissible | 225 |
| Baisses avec exactement les mêmes histoires admissibles | 61 |
| Baisses avec disparition d'au moins une cellule de promesse | 286 |
| Baisses persistant à histoires et cellules promises finales maintenues constantes | **0** |

Sur chacune des 286 baisses, la partition optimale des deux préfixes a été recalculée par affectation indépendante (572 optimums). Une troisième résolution (286 optimums) reconstitue l'ancien problème sur les histoires et seules cellules admissibles **du nouveau** préfixe, puis compare à la partition nouvelle. Une quatrième résolution conditionnelle vérifie la largeur extra sous l'observation déclarée au nouveau préfixe. Aucune divergence de minima ni renversement à promesse commune.

Explication. Les anciennes régions sont les intersections cumulées, donc décroissent en inclusion. À univers d'histoires et cellules promises fixés, une classe admissible pour les ensembles plus étroits reste admissible pour les ensembles plus larges ; le nombre minimal de classes ne peut donc diminuer quand on ajoute une contrainte. Mais le contrat L1 écarte les cellules devenues infaisables : on retire ainsi des obligations de décodage. Les 61 baisses à histoires constantes ne sont **pas** un contre-exemple : elles sont précisément accompagnées d'une disparition de cellules. Cela révèle un risque de mesure, pas une nouvelle loi de mémoire.

### Taille de code, configuration, stockage

Le codage global porte un message fixe de largeur ceil(log₂(k)). Le témoin configuration a au plus 3 bits pour cet alphabet N=8 ; le masque de l'intersection exacte demande 8 bits. Sur les 1 508 cas admissibles, 1 441 messages sont plus courts que 3 bits, mais ceci ne compte ni la construction ni l'encodage en ligne ni le décodeur. Une table explicite de témoins compte k × nombre de suffixes × 3 bits, sans même compter index d'histoires, programme, métadonnées ou scratch ; elle dépasse 8 bits dans 1 075 cas. Une autre représentation du décodeur peut la compresser : ce n'est pas une borne de tous codebooks ni de mémoire matérielle.

Le cas à ancre commune est un contrôle de contrat : suffixe universel → 1 classe ; singletons → 1 classe aussi, puisque le singleton révèle déjà le seul témoin demandé dans chaque cellule réalisable ; suffixe excluant l'ancre → 7 classes ; tous suffixes → 7 classes. L'histoire qui ne contient que l'ancre devient hors promesse pour le suffixe qui l'exclut. Le témoin adversarial T=4 donne 16 classes, 4 bits de message et 3 bits de configuration, 192 bits de table explicite. Il illustre le contrat relationnel ancien, non une preuve de stockage dynamique minimal : le cas est structuré, non une fréquence du corpus.

## 2. L2 : le franchissement d'une contrainte n'est pas sa préservation

2 304 paires approx/full comparées sur les mêmes scénarios, rounds, contrats et plafonds. Sur chacun des modes terminal et continu, 1 152 lignes appariées, dont 800 les deux politiques éligibles, 352 seulement approx éligible. Les 352 ne sont pas des gains de réussite sur full : full ne tient pas alors sa représentation, en particulier sous plafonds 64/128. Les répétitions sur plusieurs budgets ne sont pas indépendantes.

En continu discret, parmi les 800 paires où les deux méthodes sont éligibles, **675** sorties approx sont conjointes au seul point terminal contre **672** full. En exigeant également la satisfaction de toutes les anciennes contraintes au départ et à chaque état, les deux obtiennent **672** réussites ; zéro gain strict de l'une contre l'autre. Les trois différences correspondent à **une seule** transition reproduite aux budgets sans plafond, 128 et 256, pas trois observations indépendantes. Contrôles Python : 12 comparaisons d'oracles terminal/continu (les deux départs sur les 3 répétitions), tous concordants.

Témoin : calibration-confirmation-1, round 1 (première ronde index 0), K=7, cap=14, H=10, état initial commun (6,4). Ancienne exigence y−x=−2 ; nouvelle x+y=8. Approx suit (6,4) → (5,4) → (5,3). La première et dernière positions respectent l'ancienne exigence, l'intermédiaire donne −1 et la viole. Full ne change pas d'état. Exact continu = NO : toute écriture atomique ±1 sur une seule coordonnée quitte la diagonale y−x=−2. Exact terminal = YES en 2 écritures. L'approximation de blocs 2×2 n'a donc pas amélioré la préservation : elle a accepté puis restauré une violation. Une transition simultanée des deux paramètres modifierait le contrat physique. Coût de ce témoin : 22 vs 75 bits locaux ; 613 vs 629 estimation logique du workspace ; 2 vs 0 écritures ; aucune énergie mesurée. Ces ressources ne rendent pas le contrat identique si le chemin n'est pas admissible.

### Comparateurs compétitifs et coûts, mêmes états initiaux à chaque ronde

Sans plafond, mode continu, 282 des 288 paires approx/full ont le même départ. Les 6 autres sont des divergences historiques, exclues de la comparaison instantanée. Approx et full réussissent conjointement et continûment 237 sur 282 chacun ; mêmes résultats qu'approx/region sur les 282 mêmes départs.

| Coûts (282 paires de départ égal) | Approx | Region exacte | Full |
|---|---:|---:|---:|
| Pic de bits locaux logiques | 22 | 70 | 203 |
| Somme bits locaux par ronde (pas pic matériel) | 5 399 | 13 470 | 30 750 |
| Pic workspace logique | 2 553 | 2 649 | 2 563 |
| Prédicats (préparation incluse) | 23 556 | 23 556 | 36 576 |
| Opérations de masque (préparation incluse) | 35 616 | 282 | 582 |
| Écritures de paramètres | 16 | 10 | 10 |
| Arêtes évaluées | 13 642 | 10 641 | 10 641 |

Aucune mémoire externe pour ces trois politiques. Les coûts ne sont pas additionnables comme une énergie : opérations masque et prédicat n'ont pas une même unité matérielle. Le masque exact Region et Adaptive répliquent les 288 chemins Full sans plafond, indépendamment en mode terminal et continu ; 1 152 comparaisons de chemins (2 méthodes × 2 modes × 288), égalité totale. Les 288 comparaisons Region/Full en continu donnent 237 réalisations conformes chacun, 70/203 bits de pic local, 2 649/2 563 bits de pic workspace estimé, 24 144/37 752 prédicats et 288/600 opérations de masque. Ceci illustre la conservation de l'intersection sur grille finie, un comparateur classique.

Au plafond 64, approx/region sont toutes deux éligibles sur 240/288 et même départ sur 234. Conformité 189/234 chacune, aucun gain de réalisation sur départ égal. Approx reste éligible seule sur 48 lignes, mais c'est un régime de représentations différents ; une implémentation exacte spécialisée ou une autre grille est un comparateur à étudier, pas une impossibilité générale.

Le coût transitoire est une estimation logique déclarée et non une mesure du heap, RAM physique, latence ni énergie. Aucune extrapolation industrielle, physique ni biologique. Le contrôle ne réexécute pas l'oracle sur toute la campagne et ne certifie pas L3.

## 3. Antériorités et verdict

- H. S. Witsenhausen, 1976, *The zero-error side information problem and chromatic numbers*, [DOI 10.1109/TIT.1976.1055607](https://doi.org/10.1109/TIT.1976.1055607), metadata et résumé éditeur consultés ; texte complet non accessible sur l'éditeur dans cette session. Le contrat de codage fixe avec information latérale tardive est classique quand la sortie est déterminée. L1 accepte un ensemble de sorties : il s'agit du modèle relationnel unidirectionnel, où la compatibilité de classes exige une sortie commune par suffixe admissible. Les graphes de conflits binaires ne suffisent pas en général ; une coloration d'hypergraphe des sous-ensembles incompatibles exprime exactement la contrainte par définition. Pas de nouvelle priorité revendiquée.
- Luo, Yi, Cheng et al., 2015, [*Piecewise Linear Approximation of Streaming Time Series Data with Max-error Guarantees*, PDF auteurs](https://home.cse.ust.hk/~yike/icde15.pdf), DOI 10.1109/ICDE.2015.7113282 ; introduction et démonstration section VI consultées. Optimisation véritable du nombre de paramètres d'une représentation par morceaux sous erreur maximale, et borne en Ω(n) pour le problème en ligne d'une seule droite via INDEX. Ici, L1 optimise seulement un message terminal pour un alphabet et une promesse finis ; cette distinction ne constitue pas par elle-même un surplus scientifique. L'antériorité M-SLAB déjà qualifiée n'est pas rouverte par les fréquences.
- Patrick et Radhia Cousot, 1977, [*Abstract interpretation: a unified lattice model…*, résumé étendu d'auteurs et lien primaire](https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml), DOI 10.1145/512950.512973. Une abstraction correcte peut sur-approximer et perdre une précision de décision ; elle n'autorise pas à qualifier un état abstrait possible de réalisation physique établie. Comparaison de principe, pas identité des modèles.
- Clarke, Grumberg, Jha, Lu, Veith, 2000, [*Counterexample-Guided Abstraction Refinement*, DOI 10.1007/10722167_15](https://doi.org/10.1007/10722167_15), [version journal primaire consultée, notamment §3 et §4.4](https://www.cs.cmu.edu/~emc/papers/Papers%20In%20Refereed%20Journals/Counterexample-guided%20abstraction%20refinement.pdf). Leur méthode identifie des traces abstraitement possibles sans réalisation admissible concrète et raffine la représentation. Le témoin L2 est une variante qualitative de ce risque : le chemin géométrique existe mais est interdit par l'ancien invariant, et l'audit concret détecte la fausse conformité.

**Verdict :** la campagne fournit de bonnes observations de discrimination des contrats. Les deux interprétations séduisantes (diminution intrinsèque de mémoire et supériorité en conservation continue par approximation) ne résistent pas. Les mécanismes sont classiques ; conserver les corpus et le témoin de perte temporaire, sans nouvelle découverte revendiquée. Une future investigation devrait fixer ensemble de promesses et ressources totales, inclure le coût de décodeur/encodage et utiliser des stratégies abstraites dont les garanties intermédiaires sont certifiées sur le système concret. Aucune mesure matérielle ni effet d'agencité spécifique.

**Reproduction :** `python3 audit/audit_observations.py`, puis `python3 audit/audit_costs.py`. Sorties JSON et logs en annexe. Ne pas compter les budgets répétés comme de nouvelles observations. Ces contrôles ne changent pas le préenregistrement.
