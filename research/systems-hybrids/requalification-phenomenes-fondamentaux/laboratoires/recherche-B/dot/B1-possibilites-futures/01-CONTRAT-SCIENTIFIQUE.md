# B1 — Rail de contacts : possibilités futures

Direction scientifique : Ir Gilbert BEMWIZ. Instrument synthétique, pas expérience matérielle. Contrat : Python 3.10+, bibliothèque standard.

## 23 points
1. **Phénomène.** Une transformation présente change les fonctions accessibles ultérieurement, même quand le nombre d'états accessibles demeure identique.
2. **Question.** Pour un horizon et un budget donnés, quelles fonctions sont préservées, perdues, ouvertes ou deviennent plus coûteuses ?
3. **Système.** Un curseur conducteur, cinq positions sur un rail et quatre bornes de sortie A,B,C,D ; source commune.
4. **Organisation.** Les positions 0 et 2 sont câblées à A, 1 à B, 3 à C, 4 à D. Quatre segments mécaniques relient deux positions voisines chacun.
5. **État initial.** Position dans {0,…,4}, masque des segments, stock, cycles, verrou et temporisation. Scénarios B1 : segments tous présents, stock nul, cycles sans consommation, verrou libre.
6. **Capacité.** Continuité idéale d'un seul circuit source-sortie. Fonction actuelle = terminal alimenté ; identité distincte des états de curseur. Pas de puissance ni modèle analogique.
7. **Transformations.** Glisser à gauche/droite d'une position, si segment présent, sans franchir une extrémité.
8. **Moyens.** Rail et curseur, segments disponibles. État de moyens gelé dans B1.
9. **Modification des moyens.** Exclue en B1 pour isoler l'effet de position ; étudiée séparément en B2 avec le même moteur.
10. **Lois.** Loi de continuité idéale et contraintes géométriques de voisinage explicitement modélisées. Hypothèse contact parfait et pas d'inertie. Transition déduite des règles, pas table d'atteignabilité imposée.
11. **Ressources.** Coût conventionnel 1 par déplacement ; pas d'équivalence énergie/temps. Le régime sans consommation des cycles est un contrôle.
12. **Informations.** Les oracles connaissent l'état complet. Le diagnostic de fonction actuelle ne voit que le terminal ; le témoin positions 0/2 illustre une signature ambiguë. La garantie d'une politique commune n'est pas déduite de l'intersection des répertoires individuels.
13. **Demandes.** A,B,C,D. Répertoire = union des fonctions atteignables par demandes considérées une à une ; ce n'est pas une capacité conjointe. Politique séquentielle distincte : la prochaine demande est révélée avant chaque phase ; ressources physiques conservées.
14. **Horizon.** Nombre entier de transitions futures, zéro autorisé. Il est distinct du budget.
15. **Budget.** Coût conventionnel additif, entier non négatif ; comparaisons avant/après à horizon et budget futurs frais identiques. Coût de l'intervention initiale séparé (ne pas interpréter l'ouverture comme gain total gratuit).
16. **Tolérance.** Fonction binaire idéale, sans bruit : circuit alimenté ou non. Toute fuite, résistance de contact et charge électrique réelle sont hors modèle.
17. **Préservation.** Intersection exacte des ensembles de fonctions accessibles avant/après à même contrat.
18. **Disparition.** Différence avant moins après, relative au contrat. Aucun verdict absolu extrapolé.
19. **Ouverture.** Différence après moins avant.
20. **Restauration.** Coût minimal à retrouver fonction de l'état initial, et indépendamment coût de retour exact à cet état complet. Null dans JSON = absent dans l'oracle à horizon/budget donnés, pas infini physique universel.
21. **Variables.** Position, masque, horizon, budget, demandes, ordre, résultat et nombre d'états.
22. **Hypothèses/réfutation.** H0 : oracle classique suffit dans ce modèle ; H1/H4/H5 ne sont pas imposées. Contrôles identifiés, comparaison indépendante des transitions et des coûts. Toute divergence entre oracles, incohérence au relâchement du budget/horizon ou répertoire déduit du seul nombre d'états invaliderait l'instrument. Pas d'étude de gains de nouvelles méthodes.
23. **Limites.** Modèle symbolique déterministe, une source et un curseur ; pas de chocs, charges, métrologie, topologie continue. Les résultats de contrôle ne sont pas des observations matérielles.

## Reproduction et oracles
Le moteur commun est `rail.py`. Exécuter `python3 rail.py > resultat.json` (Python standard, sans paquet). Les scénarios sont dans run(). Oracle 1 : plus petit coût par état à chaque couche d'horizon ; en conservant le coût le plus faible, on ne supprime aucune continuation admissible (coûts positifs et état augmenté complet). Oracle 2 : transition déclarée indépendamment et énumération exhaustive de toutes les suites d'actions, y compris branches positives d'un noyau probabiliste dans B2. Minima et ensembles sont comparés. L'oracle causal impose une politique choisissant une réponse après la demande courante mais avant toute demande suivante. Un autre arbre exhaustif sur le deuxième moteur vérifie son booléen.

Les données brutes communes sont dans `resultat-brut.json`. Null désigne absence d'une trajectoire dans le contrat fini, jamais une panne de calcul.

## Résultats B1 (exécutés)
- position 0→1, H=1 : {A,B} préservées, coûts changés ; 2→3 états accessibles sans augmentation fonctionnelle.
- 1→2 : ouvre C, aucune perte ; nombre d'états avant/après = 3.
- 2→1 : ferme C ; même nombre d'états.
- 2→3 : perd B et ouvre D.
- 0→1, H=5 : A,B,C,D préservés, coût minimal vers A +1, B/C/D −1.
- positions 0 et 2 : même fonction A, répertoires différents à H=1.
- positions 0 et 1 : fonctions différentes, répertoires équivalents à H=5 (coûts non égaux).

## Comparateurs et validation
Ces résultats sont des contrôles classiques d'atteignabilité; le modèle permet de confronter ultérieurement une abstraction de répertoire aux cadres de viabilité et robustesse récupérable (Liebchen et al. DOI 10.1007/978-3-642-05465-5_1), feedback refinement (Reissig et al. DOI 10.1109/TAC.2016.2593947) et politique préservant les futures tâches (Krakovna et al. 2020, NeurIPS). Chen–Wei 2026 DOI 10.1016/j.isatra.2026.09.021 reste le comparateur crucial en récupération sous diagnostic partiel ; le texte intégral n'a pas été accessible lors de sa qualification, les extraits d'éditeur sont acquis. Aucun des résultats ne prétend dépasser ces méthodes.

Aucune validation physique. Une validation demanderait un contact à basse tension, mesure de continuité avec erreurs, géométrie et rail documentés, et comparaison du coût/délai mesuré. Aucun achat ou test matériel n'a été engagé.
