# B2 — Transformation des moyens sur le rail de contacts

Direction scientifique : Ir Gilbert BEMWIZ. Instrument synthétique, pas expérience matérielle. Moteur partagé : [rail.py](../B1-possibilites-futures/rail.py).

## 23 points
1. **Phénomène.** Une décision peut modifier la topologie et les ressources de reconfiguration du dispositif, sans modifier immédiatement la fonction.
2. **Question.** Quelles possibilités futures disparaissent ou apparaissent quand les moyens changent, et quelles différences entre mécanismes de perte ?
3. **Système.** Rail et curseur B1, segments amovibles, clips de service consommables, nombre maximal hypothétique de mouvements, verrou permanent et verrou temporisé.
4. **Organisation.** Disposition des pads et segments B1 ; un clip de service permet de poser/retirer le segment adjacent au curseur.
5. **État initial.** Tuple position, segments binaires, stock entier de pièces de service, cycles restants, type de verrou, minuterie. Paramètres : plafond de cycles, classes d'actions et restrictions de commande, probabilité conditionnelle de coincement.
6. **Capacité.** Continuité idéale du circuit vers le terminal courant. La demande A peut être nouvellement satisfaite par un déplacement qui dépense le dernier cycle et perd l'accès à B.
7. **Transformations.** Déplacement à un voisin ; pose/retrait d'un segment adjacent ; verrouillage permanent ; maintien temporaire ; attente ; renouvellement de marge.
8. **Moyens.** Les segments, le stock, les cycles et l'état du verrou déterminent les actions matérielles possibles.
9. **Mécanismes modifiant les moyens.** Le déplacement consomme 1 cycle dans le régime fini ; un clip consomme 1 pièce et inverse l'état du segment ; renouveler consomme 1 pièce et restaure les cycles au plafond ; sceller interdit tout mouvement et service prévu par le modèle ; maintien temporaire requiert deux attentes. Les actions physiques admissibles dérivent de l'état, non d'une table de transitions arbitraires.
10. **Lois/idéalisations.** Continuité idéale, voisinage et comptages discrets. Les budgets d'usure et probabilité de coincement sont hypothèses explicites, non lois matériaux. Le coincement, si activé, se produit après mouvement et rend le curseur définitivement bloqué dans le modèle.
11. **Ressources.** Stock et cycles sont des unités distinctes, non additionnées. Coût conventionnel d'une glissade, attente ou verrou = 1 ; service = 2. Aucun calcul énergétique. Perte de marge renouvelable ou consommable selon stock ; renouvellement représente remplacement de composant, pas conservation du composant originel.
12. **Informations.** État et règles complets pour oracle. Fonction observable distincte des moyens cachés ; un verrou peut ne pas changer la sortie courante. Le cas politique modifie seulement un masque de commande, ni stock ni topologie ni verrou.
13. **Demandes.** A,B,C,D, isolées et séquences révélées une à une. Le solveur probabiliste de B2 concerne une tâche d'atteinte avec observation complète des conséquences; ne pas confondre avec garantie séquentielle générale sous observation partielle (B4).
14. **Horizons.** Entiers de transitions ; pour un maintien temporaire, deux attentes consomment deux étapes avant déplacement.
15. **Contraintes/budgets.** Segment présent, voisinage, libre de verrou, réserve de cycles positive en régime fini ; clip/service nécessitent stock et verrou libre. Budget d'effort séparé de l'horizon. Avant/après : horizons futurs frais identiques, coûts d'intervention initiaux séparés.
16. **Tolérances.** Binaire ; p du coincement rationnel hypothétique. La loi du bruit n'est pas estimée.
17. **Préservation.** Fonctions communes au contrat avant/après.
18. **Disparition.** Différence d'ensembles, après absence de chemin dans le contrat. Si disparition liée à un horizon, ne pas la qualifier d'irréversibilité intrinsèque.
19. **Ouverture.** Différence après moins avant, par exemple pose d'un segment donnant accès à C en deux étapes.
20. **Restauration.** Retour de l'état complet distinct du retour fonctionnel. Exemple scellement : fonction B conservée, état complet initial impossible par les actions proposées. Le scellement est « permanent dans ce modèle », pas irréversibilité physique universelle ; une réparation externe non modélisée peut changer le résultat.
21. **Variables.** Pos, masque, stock, cycles, verrou, timer, politique, hypothèse de jam, horizon, budget.
22. **Hypothèses/réfutation.** H0 classique demeure prioritaire ; H3 n'est pas démontrée universellement par une consommation de cycles postulée. Examiner neutralité sans consommation, tests d'invariance de ressource, absence de pertes à horizon/budget relâchés, cas temporaires et contrôles politiques. Aucun résultat original revendiqué.
23. **Limites.** Pas de dynamique continue, usure mesurée, probabilité calibrée, actionnement automatique, coûts physiques, ni diagnostic de défaillance non observée. Les opérations de service sont abstractions de mécanismes civils passifs explicites. Une loi physique ne se déduit pas de ces règles idéales.

## Résultats exécutés
- Dernier cycle consommé : B→A ; réserve 1→0, B perdu sans stock.
- Scellement à position 1 : B maintenue, A/C/D perdues dans H=3 ; retour à B coût 0, retour exact état initial absent.
- Maintien temporaire : fonction B inchangée, récupération de l'état initial après deux attentes ; à H=4 A et C retrouvables à coûts supérieurs de 2, D hors horizon.
- Renouvellement depuis zéro cycle, stock 1→0, cycles 0→3 : ouvre C à H=2, coût de A réduit.
- Pose d'un segment manquant à position1 : ouvre C ; retrait : ferme C, même fonction B.
- Politique interdisant le déplacement à droite : C perdue à H=1 sans modification matérielle.
- Réserve insuffisante : B seule au budget1, A récupérable avec service et déplacement, budget3.
- Loi hypothétique de coincement après glissement p=1/3 : depuis position0, C atteignable en trois déplacements si les deux premiers ne coincent pas ; probabilité optimale 4/9, alors que la possibilité existentielle est vraie et la garantie uniforme fausse. Le coincement au troisième peut préserver C. Vérification analytique et calcul rationnel de la politique optimale.

## Qualification commune
Les oracles sont indépendants dans la génération des transitions et le parcours, non deux moteurs physiques indépendants. Exécution Python 3.12 standard (voir résultat JSON). 23 040 comparaisons de répertoires et coûts exacts, 76 800 comparaisons transitionnelles, 7 968 contrôles de bilans, 640 tests de monotonie au relâchement du budget et de l'horizon, 80 comparaisons causales, zéro divergence. 81 816 labels du parcours par couches, 82 824 nœuds de parcours exhaustif (comptages, pas benchmarks de vitesse). Les ensembles de paramètres comprennent 16 topologies, 5 positions, stocks 0/1, cycles 0–3, quatre configurations de verrou, régimes matériel, politique et probabiliste. Les gammes de tests sont déterministes, pas une sélection après calibration ; aucune calibration n'a lieu. Les scénarios manuels testent les phénomènes et le produit cartésien les variantes.

## Qualification et comparateurs
Lange–Middendorf, 2005 DOI 10.1016/j.jpdc.2005.01.003 : configuration des moyens. Chen–Wei, 2026 DOI 10.1016/j.isatra.2026.09.021 : récupération sous hypothèses d'observation et contraintes ; lecture intégrale toujours inaccessible lors de qualification documentaire précédente, donc filtre d'originalité incomplet. Li et al. 2019 DOI 10.1016/j.cirp.2019.04.065 et Xie et al. 2024 DOI 10.1007/s40436-023-00465-x : dégradation/maintenance des systèmes reconfigurables. L'instrument est adapté à la comparaison future avec des méthodes de robustesse récupérable et de supervision, pas une preuve que celles-ci échouent.

Validation physique nécessiterait les protocoles de continuité, temps de maintien et mouvement réels, nombre de cycles, probabilités d'incident mesurées et coût de remise en état; le répertoire peut être comparé au modèle sur cas civil simple. Aucun matériel ni dépenses engagés.

Verdict : B2 implémenté, exécuté et contrôlé dans son domaine symbolique fini ; non validé physiquement, non qualifié comme contribution originale.
