# L2 — Acquisition, conservation et adaptation
Direction scientifique : Ir Gilbert BEMWIZ | 28 décembre 2026
**Statut : qualifié sous conditions pour un modèle fini déterministe**. Qualification d'instrument, pas une campagne originale ni preuve d'insuffisance informationnelle universelle. Aucune mesure physique. La qualification indépendante du coordinateur reste distincte.

## 1. Références et réutilisation effective
- Conception scientifique 0ede7eea9bcaa3019c00a904ead860ae6117dc40 et rapport M-SLAB 33847a6f231605d2244bc24c24c1241f7630b5f4 consultés; le cas M-SLAB relève de L1, pas de population biaisée L2.
- Recherche A consolidée 7e9befae01c45a5931b3e795927b6f88794c1f56. A3 `laboratoire.mjs` blob caf76e119385e80bb7e028a221def5c3028888c6 et audit f6d58d90c185760a8791edba14a9d68bcd8db422 consultés. **Réutilisation directe de l'élément edges(c,p)**, coordonnées 1..K, une écriture ±1, options fixed/upOnly conservées mais non activées dans L2; ajout du filtre matériel cap, nouveau modèle de tâche affine. `verify_a3_edges.mjs` compare uniquement la petite fonction historique épinglée, sans relancer A3 : 3894 comparaisons exhaustives K2..12, trois états fixed et deux directions, zéro divergence. Adaptation du BFS et de la conservation terminale/continue A3/A2 aux nouveaux prédicats et horizons. L'oracle indépendant utilise une fermeture par paires distincte sans réutiliser edges ni bitsets.
- Les pertes du gradient et le KCL du circuit A3 ne correspondent pas à la calibration affine; pas de copie de ses règles de gradient ni de l'ensemble du moteur. A1 exact réel/rationnel est complémentaire (L1); ici tous les prédicats sont exacts entiers sur grille, pas d'équivalence imposée au domaine continu.
- A4 `a4-causal-oracle.mjs` blob 9c88a56ffb7db116310111d7b336a34f33fe9e77 et contrat consolidation c785b2f5a0540368e86f8179cf72ae7237ff929c consultés. Réutilisation du contrat d'accès explicite et du contrôle séparation des états; son rappel parfait après observation ne représente pas la mémoire totale bornée de L2. Ne pas utiliser son verdict comme oracle M-SLAB ni comme borne de mémoire pour L2.
- Antériorités consultées: Luo, Yi, Cheng et al. (2015), *Piecewise linear approximation of streaming time series data with max-error guarantees*, ICDE DOI [10.1109/ICDE.2015.7113282](https://doi.org/10.1109/ICDE.2015.7113282), [PDF primaire](https://www.cse.ust.hk/~yike/icde15.pdf), déjà analysé dans qualification M-SLAB: tolérance max, résultat de décision/approximation segmentée, différent d'adaptation physique et conservation continue. [Zinkevich 2003](https://www.cs.cmu.edu/afs/cs.cmu.edu/Web/People/maz/publications/ICML03.pdf), online convex programming sur ensemble faisable fixe et pertes successives; le contrat de préservation des exigences cumulatives est différent. Le choix de comparateurs exacts par intersection de contraintes/directions, élimination de redondance et géométrie finie répond au besoin sans prétendre surpasser ces travaux; aucune bibliographie de priorité nouvelle.

## 2. Contrat scientifique
| Objet | Définition / conditions |
|---|---|
| Système | Grille finie q=(q₁,q₂) ∈ {1,…,K}², K≤12. Aucune assertion sur tous les rationnels/réels. |
| Calibration | Gain g=q₁/4, décalage δ=(q₂−(K+1)/2)/4 ; entrée entière x en unité d'observable; sortie affine g·x+δ. La tâche y en quarts d'unité encode a=(x,1) et lo≤a·q≤hi ; origine d'offset publique. Bruit synthétique entier, dérive de cible explicite et tolérances en ticks, pas métrologie réelle. |
| Allocation | Deux quantités de ressources en unités abstraites; q₁+q₂≤cap. Obligations successives lo≤a·q≤hi avec a parmi (1,0),(0,1),(1,1),(1,−1). Ressources matérielles simulées, aucune entreprise. |
| Entrée | Chaque cycle reçoit seulement la nouvelle tâche, cap courant, horizon H et état q ; le programme, la grille et l'horloge de cycle sont publics. Tâche future inconnue. |
| Histoire | Toutes les tâches antérieures, réussies ou non, sont les exigences du contrat. Le sous-ensemble déjà réalisé est audité séparément; ne pas effacer silencieusement une demande non satisfaite. |
| Actions | Une modification ±1 d'une coordonnée; q reste dans domaine et cap; H≤24 par cycle. Arrêt libre. Pas de transfert simultané ni interpolation physique. |
| Cap révisé | Si q initial viole cap, INVALID_MATERIAL_START, aucun chemin normal. Ne pas conclure impossibilité globale : un autre modèle de récupération peut exister. |
| Conservation terminale | Satisfaire toutes les anciennes et la nouvelle au terme du chemin. Violation temporaire possible. |
| Conservation continue | Toutes les anciennes satisfaites au départ et à chaque état du chemin discret; INVALID_RETAINED_START distingue le point de départ non admissible. Continu au sens des états observés, pas entre deux instants matériels. |
| Oracles | O0 cardinalités old/new/joint sur grille sous cap; O1 terminal et continu via BFS sur vrai historique; second oracle par fermeture exhaustive des paires avec prédicats indépendants. Oui si témoin, non à horizon fini seulement, UNKNOWN hors domaine; aucune non-convergence assimilée à non. |
| Politique | Ne reçoit jamais les oracles/old/acquired, sauf archive explicitement autorisée et comptée. Planifie au mieux d'après la représentation conservée et choisit priorité conjointe > nouvelle seule > vieille seule > aucune ; distance minimale puis ordre lexicographique. |
| Comparaison | Même q initial, scénarios, H, matériau, précision, modes terminal/continu et plafond local pour chaque comparaison; états divergent causalement et leurs O1 sont recalculés à l'état propre. Les archives constituent un autre régime d'accès et coût, non un stockage gratuit. |
| Budget | Sans plafond ou 128 bits locaux (q/auxiliaire); une politique qui ne tient plus le plafond devient OVERFLOW puis INELIGIBLE, pas considérée comme échouant à trouver une solution ni comme impossible théoriquement. |
| Réalisation | oldSAT/newSAT prédicats numériques; oldRealized/newRealized intègrent la faisabilité cap. joint exige les 3. Compter violations en ticks, magnitude max/somme; retenir une tâche nouvelle n'implique pas toutes les anciennes. |
| Restauration | restored = une violation suivie d'une satisfaction; initialRecovery et temporaryLossRestored distincts (peuvent coexister selon phase). Chemins entiers disponibles pour analyse. |
| Précision | Entiers exacts, pas d'arrondi flottant pour faisabilité; hors domaine inconnu ou entrée rejetée. Quantification physique et incertitude analogique non traitées. |
| Générateurs | Contrôles 9 (neutres, incompatibilité, borne horizon, maintien terminal≠continu, dérive matérielle, tolérance); 12 calibration + 12 allocation, seeds 101/202, stable/dérive/bruit/précision; 4+4 validation seeds 9031/9032; sans filtrage après résultat. |
| Campagne future réservée | seeds 61001–61004 enregistrés mais jamais générés/exécutés pour cette recette, ni ajustements futurs des politiques à ces scénarios; préciser les lois avant campagne. |
| Données | JSON scénarios, JSONL trajectoires, JSON synthèse, gzip déterministe. Mesures synthétiques reproductibles. |
| Limites | Deux paramètres, grille petite, actions discrètes, horizon explicite, contraintes affines; politiques exactes sur historique connu ne constituent pas optimum global sur états informationnels ni borne tous algorithmes; aucune conséquence matérielle démontrée. |

## 3. Stratégies effectivement exécutées
1. **params** : uniquement q, plan optimal pour nouvelle tâche au niveau du modèle connu. Référence compétitive, pas refuser d'adapter.
2. **summary** : regrouper normales égales, intersection des intervalles lo/hi, résumé exact pour la famille; pas de prétention de compression optimale arbitraire.
3. **region** : intersection exacte des ensembles sur grille, masque fixe K² bits.
4. **redundant** : éliminer une contrainte seulement si l'ensemble faisable ne change pas sur cette grille, recalcul complet et coût de préparation.
5. **limited** : deux contraintes les plus restrictives par cardinalité faisable; ordre de tie-break explicite et aucun historique caché.
6. **approx** : masque de blocs 2×2; sur-approximation conservative de région (peut accepter des violations réelles); auditer exact, aucune promesse d'approximation universelle.
7. **full** : toutes les contraintes (recalcul exact à chaque cycle, comparator full history); coût élevé compté.
8. **archive** : historique complet, archive append-only séparée, relecture des records, préparation/recalcul.
9. **archive-limited** : au plus 2 derniers records relus par cycle, copie intégrale non effectuée lors de l'append (défaut initial détecté et corrigé).
10. **adaptive** : passer de records exacts au masque exact lorsque plus compact, jamais reconstruire records supprimés, coût de transformation compté.
Les politiques non archive n'ont aucun droit de relecture externe, et aucune ne connaît la graine dépendante de l'histoire. Les archives sont simulées dans la RAM, pas latence réseau.

## 4. Comptabilité précise
Encodage logique et non taille mémoire du moteur Node. q occupe 2 ceil(log₂K) bits, état de politique records = 5 bits nombre + 32 bits par record (2 coefficients et 2 bornes signés sur un octet) ; masque region K² bits; approx ceil(K/2)²; mode adaptive 2 bits avec état respectif. Nombre maximal de rounds=24, contrôlé. La politique params ne transporte aucun record. Archive externe 5+32*n bits; append 37 bits (header + nouveau record), relecture 5+32*n bits selon quota. Archive simulée en RAM, pas stockage réel; aucune taille cache ou temps I/O réel revendiqués. 
Les champs `predicates` et `prepPredicates` comptent tests de contraintes exactes; `maskOps/prepMaskOps` certaines intersections et expansión des blocs; `policyMaskReads` lectures de masque dans sélection et plan, `materialChecks` comparaisons cap et `edges` arêtes évaluées, `sortComparisons/prepSortComparisons` comparaisons classement. Les coûts d'évaluation/oracle restent séparés. Pas comptage instruction machine, pas de prétention décompte complet du heap. La mémoire transitoire `workspaceLogicalEstimate` additionne les structures d'encodage du modèle de planification (masques, index, parents, profondeurs, ranking, chemin), d'entrée, mémoire précédente et nouvelle, préparation et buffer archive. Enveloppe logique déclarée, pas mémoire temporaire mesurée ni borne sur l'implémentation JS. L'horloge, grille, politique et cap public ne sont pas encodages historiques. 
`benchmark_l2.mjs` exécute 3 répétitions (60 rounds chacun) par famille/politique, warm-up séparé, durée de la boucle politique seule (hors oracle/audit), terminal sans plafond, archive simulée mémoire. `out/timing.json` : temps wall-clock Node, non comparable au matériel réel, variations conservées. Pas d'énergie estimée.

## 5. Qualification effective
Node v24.24.0 Linux; 41 scénarios, 7240 traces par stratégies, modes/horizons/brackets. 432 oracles indépendants distincts, 167116 assertions, 10 défauts injectés/10 détectés (faux compte faisable, union, omission bits q, saut interdit, terminal=continu, fuite historique, archive non comptée, fuite du futur, changement précision, horizon invalide). Vérification supplémentaire exacte A3 3894 comparaisons. Tests indépendants de témoin et de budget chaque trace, contrôle encodage/metadata et archivage, prédicats old/new/joint, conservation et restauration, cardinalités, comparaison stratégie exacte et oracle. Reproduction native : scénarios et traces bit-identiques; synthèse identique hors temps elapsedMs variable. Les mutations prouvées ciblent les défauts injectés, pas couverture universelle.
 
Exemple d'observations d'instrument (pas conclusions de recherche), politique terminale sans plafond, dénominateurs calibration 92, allocation 89 étapes éligibles:
| Politique | Calibration nouvelle réelle / conjointe | Allocation nouvelle réelle / conjointe | Pic bits locaux calibration/allocation |
|---|---:|---:|---:|
| params | 87/74 | 77/58 | 6/6 |
| summary | 87/75 | 77/62 | 171/139 |
| region | 87/75 | 77/62 | 55/55 |
| redundant | 87/75 | 77/62 | 107/107 |
| limited | 87/75 | 77/62 | 75/75 |
| approx | 87/75 | 76/61 | 22/22 |
| full | 87/75 | 77/62 | 171/171 |
| archive | 87/75 | 77/62 | 6/6 locaux + archive |
| archive-limited | 87/75 | 77/62 | 6/6 locaux + archive |
| adaptive | 87/75 | 77/62 | 57/57 |
Ces écarts ne constituent pas une découverte, ni une comparaison à coût identique avec archive. Les politiques compactes atteignent souvent le comparator full, ce qui est attendu dans des tâches simples; les jeux de qualification incluent volontairement des contrôles et ne représentent pas une fréquence de phénomènes dans le monde. En continu strict, full obtient 74 conjointe sur 92 en calibration, 61/89 allocation; paramètres seuls peuvent satisfaire plus de nouvelles demandes mais n'offrent pas garantie ancienne. L'épreuve terminal-only analytique a O1 terminal YES et continu NO. Les contraintes contradictoires et les ressources insuffisantes sont distinctes. 92 OVERFLOW et 76 INELIGIBLE sur tous régimes sont des limites de budget de la représentation, pas des NO oracle. 

## 6. Reproductibilité
Dans L2 (Node ≥18, testé 24.24.0, sans autre dépendance):
```
node l2.mjs out
gzip -n -c out/traces.jsonl > out/traces.jsonl.gz
node benchmark_l2.mjs out/timing.json
node verify_a3_edges.mjs /chemin/vers/recherche-A/dot/A3-acquisition/laboratoire.mjs
```
Ne pas confluer les données de qualification et la campagne future réservée. `out/traces.jsonl.gz` est le même brut compressé sans date gzip; si le brut non compressé n'est pas versé à Git, régénérer ou décompresser. La durée de qualification et le benchmark varient. Le matériel L3 n'est pas testé et son protocole séparé ne retarde pas L2. Aucune affirmation d'originalité.
