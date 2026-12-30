# Dynamic Memory Frontier — investigation complémentaire du pouvoir prédictif

Direction scientifique : Ir Gilbert BEMWIZ. 30 décembre 2026. Référence scientifique : *Optimal Organization of Linear Dynamic Memory under Contraction and Limited-Rank Writing*, Gilbert BEMWIZ, 7 pages, PDF remis le 29 décembre. Archive gelée [73bac982](https://github.com/Gilbert243/AgencityLab/tree/73bac9828477ae6190f764a1677dfaf05b692526/research/systems-hybrids/organisation-memoire-physique). Parent documentaire bc4c341fbfc2fd8376a54a537bbb75389448f0a4. Ce complément ne modifie ni le manuscrit ni les conclusions historiques; aucune publication externe, aucun essai matériel.

## 1. Réappropriation et méthode

Lecture intégrale des sept pages du manuscrit, du [manuscrit préparatoire](../../axe-math/preprint-internal.md), du [rapport mathématique](../../axe-math/README.md), du [rapport général](../../README.md) et des résultats archivés [principaux](../../axe-math/resultats.json) et [complémentaires](../../axe-math/resultats-complements.json). Les preuves sont celles de l'article; les 123 412 comparaisons historiques (34 156 partitions admissibles sur 52 340 inspectées, 8640 comparaisons aléatoires, 2160 constructions, 52728 réciproques, 24000 interlacements inverses et 1728 constructions fini/deux plafonds) ne sont ni des mesures physiques ni des exécutions de cette investigation. Deux passages intellectuels successifs, construction puis critique des contre-exemples, sont ici documentés; pas d'indépendance simulée entre deux chercheurs. Une vérification arithmétique légère (sommes géométriques, fermeture de deux modes, bissection déterministe) a été effectuée dans l'investigation actuelle; aucun échantillonnage expérimental. Les sources externes et limites sont en §5.

Contrat : état instantané x de dimension n, écriture G de rang au plus m, entrées u centrées indépendantes et standardisées, bruit indépendant blanc η, propagateur constant A, norme opérateur ≤ α < 1, s=α². Une fois le bruit stationnaire blanchi, Cov(η)=I−AAᵀ, signal S=ASAᵀ+GGᵀ, Q=tr S et q=tr GGᵀ. L'estimation est linéaire à partir du seul état courant; C_H=tr[(I+S)⁻¹S_H], où S_H somme les contributions des H dernières entrées, retard zéro inclus. C∞=Σ λ/(1+λ). Ce score sans unité additionne des fractions de variance reconstruite; ni bits, ni durée, ni taux de réussite, ni énergie complète.

Les résultats effectivement démontrés:
- T1 : tout spectre décroissant admissible vérifie λ_(i+m)≤s λ_i, réciproquement réalisable dans la classe, et q_min=(1−s)Q.
- Allocation F : chaînes géométriques équilibrées et optimisation concave. Les amplitudes des chaînes de même longueur coïncident.
- T2 : C∞*=F(n,m,s,min(Q̄,q̄/(1−s))), réalisable par cycles.
- T3 : sous le seul stockage C_H*=F(min(n,mH),m,s,Q̄), réalisable par chaînes ouvertes. Avec les deux plafonds et n≥mH, C_H*=F(mH,m,s,min(Q̄,q̄ Z_H)), Z_H=Σ_{k<H}s^k. Pas de prétention de résolution n<mH avec les deux plafonds.
- Deux modes réciproques positifs : obstruction stricte à l'optimum algébrique. Les briques interlacement, registre à décalage, mémoire linéaire et relaxation sont classiques. L'originalité internationale de la composition exacte des contraintes reste non certifiée.

Mécanisme central : une mémoire n'a pas simplement une quantité d'information stockée; la distribution des traces entre directions indépendantes importe, et sa forme dépend du chemin qui transporte le signal. La quantité stockée n'autorise pas arbitrairement toute distribution. Le but n'est pas de transformer cette observation en loi thermodynamique.

## 2. Registre et qualification

| ID | Prédiction | Nature | Sort |
|---|---|---|---|
| DMF-01 | Spectre incompatible avec une unique voie, diagnostic inverse sous bruit calibré | conséquence directe et modèle conditionnel | majeure |
| DMF-02 | Plafond fini de dimension utile | conséquence directe, spécialisée | secondaire |
| DMF-03 | Renversement du choix ouvert/cyclique quand l'horizon change, à injection égale | conséquence calculable, modèle conditionnel | majeure |
| DMF-04 | Écart mesurable entre relaxation positive réciproque et circulation | conséquence directe, antériorité classique | majeure comme contrôle physique |
| DMF-05 | Au-delà de huit modes, presque aucun bénéfice à une seule voie | conséquence calculable, réduction spécialisée | secondaire |
| DMF-06 | Saturation du bénéfice de l'injection au seuil de stockage | conséquence directe, déjà structurée par T2 | secondaire |
| DMF-07 | Un oubli plus rapide améliore la lecture de la dernière entrée | conséquence directe classique | secondaire |
| DMF-08 | Invariance par blanchiment, et impossibilité de comparer naïvement deux échelles de mesure | conséquence conditionnelle, classique | secondaire |
| DMF-09 | Transfert à la mémoire d'un matériau souple | conjecture d'application conditionnelle | réserve |
| DMF-10 | Énergie stockée/écriture vs dépense complète | prédiction thermodynamique universelle non justifiée, témoin conditionnel | rejet de l'universalité |

Aucune priorité mondiale certifiée. Les trois majeures sont retenues pour leur capacité à discriminer des mécanismes et non parce que leurs éléments mathématiques seraient nouveaux. DMF-04 est volontairement un contrôle classique et non une nouvelle découverte. DMF-01 et DMF-03 sont préférées à la répétition du tableau de capacité déjà dans l'article.

## 3. Fiches scientifiques (14 champs)

### DMF-01 — Détecter une voie de transmission manquante
1. Situation : un électricien observe les tensions de quatre modes d'un petit banc analogique échantillonné. Le banc annonce une seule entrée indépendante; on observe toutes les quatre coordonnées.
2. Phénomène : spectre stationnaire du signal incompatible avec une injection de rang un, malgré une décroissance rapide de chaque perturbation.
3. Intuition : une voie qui agit longtemps peut distribuer arbitrairement la trace.
4. Connu : les équations de Stein, interlacements et structures de faible rang permettent déjà des bornes matricielles [S1,S2,S3]. L'intérêt du présent contrat est la caractérisation exacte dans la classe et son inversion en diagnostic mesurable, sans chercher une matrice.
5. Résultat : T1.
6. Correspondance : vecteur des modes observés x, petite excitation externe blanche u, A estimé par impulsions, bruit stationnaire N mesuré à excitation coupée; S est la différence de covariances signal+bruit et bruit, puis blanchi par N⁻¹/². Le rang concerne G, pas le nombre de connecteurs.
7. Raisonnement : pour un m proposé, chaque paire i,i+m doit passer le test spectral. Si ||Ŝ−S||≤ε et s≤s_U, une violation certifiée intervient si λ̂_(i+m)−ε>s_U(λ̂_i+ε). On obtient un rang minimal compatible, pas une estimation causale unique.
8. Prédiction : s_U=.5, λ̂=(2,1.3,.65,.29), ε=.05. Pour m=1, 1.25>1.025; rang un exclu. m=2 passe les inégalités nominales (.65≤1 et .29≤.65), donc la classe m≥2 reste compatible; m=2 n'est pas démontré réel. Le spectre nominal est réalisable avec m=2 dans la classe T1, sans garantie du cablage observé.
9. Conditions : bruit/capteurs calibrés, A fixe contractant dans la métrique blanchie, séries stationnaires, entrées blanches indépendantes, état complet, ε couvre incertitude de blanchiment et estimation; aucune dérive de phase.
10. Contradiction : une seule voie confirmée et un spectre qui viole encore l'inégalité après mesures d'A, de N et de l'erreur; signifie au minimum modèle inadéquat.
11. Concurrents : forçage caché, couplage du bruit et du signal, variation temporelle de la direction d'écriture, états non observés, anisotropie non blanchie, excitation colorée.
12. Départager : test d'innovation et réponse impulsionnelle, intervention voie coupée/active, contrôle de phase, comparaison du rang de GGᵀ calculé indépendamment depuis les gains mesurés et de S−ASAᵀ. Voir §4.
13. Conséquences : auditer une description trop pauvre par une mesure stationnaire, orienter les essais sans confondre dimension physique et dimension effectivement écrite; portée potentielle en instrumentation de matériaux/électronique.
14. Limites : échec à rejeter m=1 ne prouve pas m=1, covariance ne permet pas d'identifier A/G; le diagnostic n'est pas un détecteur universel de causes ou d'agencité. Originalité de l'usage inverse reste à vérifier; l'inégalité est classique.

### DMF-02 — Des modes supplémentaires ne servent pas nécessairement à la mémoire demandée
1. Situation : un module d'acquisition analogique à m voies doit restituer les H dernières observations, sans archive auxiliaire.
2. Phénomène : au-delà de mH coordonnées, le score optimum fini ne progresse plus sous seul plafond Q.
3. Intuition : plus de cellules améliore toujours la mémoire.
4. Connu : les bornes de dimension et rang dans les réservoirs et les registres sont classiques [S1,S4]; la valeur optimale exacte est plus restrictive que min(n,mH).
5. Résultat : T3.
6. Correspondance : modes mesurés n, voies m, H instants de lecture, Q excès de variance blanchie.
7. Raisonnement : rank(S_H)≤mH, reste ancien pénalisant le décodeur, optimum chaîne ouverte.
8. Prédiction : m=1,H=3,s=.5,Q̄=8, sans plafond d'écriture, C_H*=2.0494983278 pour n=3, n=8 ou n=16. Une cellule supplémentaire ne relève pas ce plafond.
9. Conditions : voir contrat; H inclut l'instant courant; budget Q constant; la chaîne choisie est réalisable dans modèle, pas nécessairement matériel passif.
10. Contradiction : score indépendant de test au-dessus de 2.0494983 malgré les caps et le contrat validés, au-delà des incertitudes.
11. Concurrents : lecteur accède aux mesures passées, objectifs non linéaires, entrées corrélées, augmentation Q quand n croît.
12. Protocole : mesurer le même flux, même H, Q et s, comparer construction optimale à un tampon digital de référence (coût séparé), et aux n=1,2,3,8. Ne pas sommer les R² d'entraînement.
13. Conséquences : dimensionner pour une tâche plutôt que reproduire le slogan « plus de mémoire ».
14. Limites : le nombre de fonctions non linéaires calculables ou la qualité de contrôle ne sont pas bornés ici par ce score. Pas d'égalité générale avec n<mH et double plafond. Conséquence déjà accessible dans l'article, secondaire.

### DMF-03 — Retenir davantage peut faire perdre la mémoire la plus récente
1. Situation : deux modules échantillonnés, une voie chacun; le premier transporte le signal de la première à la seconde case puis l'abandonne; le second recircule de la seconde à la première.
2. Phénomène : même quantité injectée par pas, même contraction maximale, même plafond de stockage; préférence entre architectures qui change entre deux et trois instants à restituer.
3. Intuition : garder plus de traces est toujours favorable.
4. Connu : décalages, cycles, optimum de temps d'oubli et interférences anciennes [S1,S5,S6]; le phénomène de mémoire avec interférence n'est pas une découverte. Le résultat fournit une comparaison chiffrée sous métrique stationnaire et caps conjoints, avec optimum global au moins pour H=2 et horizon infini.
5. Résultat : T2, corollaire T3, formule du score fini.
6. Correspondance : deux tensions (ou deux états logiciels), impulsion de variance q=.75, s=.5, Q̄=1.5, une source scalaire; bruit stationnaire I dans chacun, ce qui impose une covariance d'innovation différente pour le décalage ouvert et le cycle.
7. Raisonnement : ouvert A=[[0,0],[√.5,0]], G=(√.75,0); S=diag(.75,.375). Cycle A=[[0,√.5],[√.5,0]], même G; S=diag(1,.5). Pour ouvert, C_H fixe quand H≥2. Pour cycle, ajouter le retard j contribue .75(.5)^j/(1+λ_{j mod 2}). La différence est donc monotone en H≥2.
8. Prédiction : H=1 : ouvert 0.4285714, cycle .375; H=2 : .7012987 contre .625. H=3 : .7012987 contre .71875; H→∞ : .7012987 contre .8333333. **Le renversement se produit à H=3 pour ces deux architectures.** Q_ouvert=1.125, Q_cycle=1.5; égalité du plafond et q, non de Q réalisé. Au H=2 le corollaire certifie l'optimum ouvert; à l'infini T2 certifie l'optimum cycle. À H=3, n<mH, pas de revendication d'optimum global entre toutes matrices.
9. Conditions : A constants, q et caps identiques, pas d'historique auxiliaire, entrées blanches, bruit stationnaire identique I, lecture linéaire et stationnarité.
10. Contradiction : après calibration le classement ne se renverse pas entre H=2 et 3, ou scores s'écartent significativement des valeurs. Il faut d'abord vérifier les deux S et les innovations.
11. Concurrents : bruit d'innovation isotrope identique plutôt que bruit stationnaire (autre contrat White), saturation, erreurs de temporisation/routage, coût de reset; mémoire numérique directe peut faire mieux hors classe.
12. Départager : afficher les scores par retard sur mêmes flux de test, inspecter matrice A et bruit; comparer aussi le bruit d'innovation identique dans un bras séparé sans imposer la prédiction à ce bras. §4.
13. Conséquences : dans une mémoire industrielle, l'oubli contrôlé de certaines traces peut préférer une organisation au stockage supplémentaire; le changement d'horizon suffit à renverser le choix même sans changer le matériel disponible.
14. Limites : exemple synthétique exact, pas résultat mesuré; budgets quadratiques, coût réel du routage/effacement non comparé. Priorité de la composition précise encore incertaine.

### DMF-04 — Même contraction, deux modes et une voie : la mécanique réciproque peut être moins capable
1. Situation : comparer deux petites cellules de relaxation linéaire, à couplage réciproque positif, à une circulation échantillonnée; pensée mécanique : deux ressorts amortis après normalisation énergétique et capteurs adéquats, ou deux tensions de réseau RC passif sous conditions de réciprocité.
2. Phénomène : plafond plus bas dans la relaxation positive que pour une circulation générale, à même dimension, contraction, stockage et plafond d'injection.
3. Intuition : seules les constantes de temps visibles et le volume de signal déterminent la mémoire.
4. Connu : Penzl [S2] donne des décroissances spectrales fortes pour Lyapunov symétrique, antériorité classique reconnue dans l'article; la réciprocité physique est à justifier expérimentalement. Nous ne revendiquons pas de résultat original propre à ce contrôle.
5. Résultat : section 6, borne déterminant et croissance de C∞ à trace fixée.
6. Correspondance : états blanchis/normalisés, propagateur symétrique positif A avec facteurs ℓ=.1 et α=√.5, Q=2, m=1, q̄=2; choisir dans les modes g_i²=(Q/2)(1−a_i²). Le cycle général de deux états a Q=2 et q=1; q pour la relaxation saturante est 1.49. Les deux respectent q̄=2, pas même q effectif.
7. Raisonnement : D=det S≤(Q²/4)((α−ℓ)/(1−αℓ))², C=(Q+2D)/(1+Q+D). Pour classe générale spectre (4/3,2/3), D=8/9.
8. Prédiction : relaxation positive ≤0.8327315372; cycle général 0.9714285714, écart de score .1386970342. Le contrôle réciproque atteint son plafond avec diagonales de S égales mais termes hors diagonale non nuls. À ℓ=.3, plafond .7756347997; à ℓ=.5, .7107759948, à Q et α constants.
9. Conditions : A aux valeurs propres dans [ℓ,α], symétrique après blanchiment, relaxation linéaire, pas d'inertie non représentée, bruit I stationnaire, mesure de tout état, pas de réinjection extérieure cachée.
10. Contradiction : un système dont ces conditions sont validées dépasse la borne; un dispositif oscillatoire/non symétrique n'est pas un contre-exemple.
11. Concurrents : nonnormalité, underdamped dynamics avec variables impaires sous inversion temporelle, non-réciprocité active, capteurs incomplets, normalisation physique différente.
12. Départager : mesurer A, S et N séparément, examiner symétrie dans métrique blanchie et relaxation positive; tester la construction témoin réciproque et cycle échantillonné. Ne pas déduire réciprocité de la seule isotropie du bruit. §4.
13. Conséquences : séparer un plafond dicté par la dissipation/route admissible d'un plafond de ressources; éviter de dimensionner un matériau passif depuis un optimum irréalisable.
14. Limites : constater l'écart n'identifie pas une énergie, une nouvelle loi, ni une causalité microscopique; le contrôle mathématique est déjà classique et les deux architectures peuvent avoir coûts différents.

### DMF-05 — Ajouter indéfiniment des modes ne suffit pas à retrouver les entrées anciennes
1. Situation : instrument à une entrée et beaucoup de modes faiblement excités, Q et s plafonnés.
2. Phénomène : la somme des gains de modes d'ordre supérieur devient très petite.
3. Intuition : le nombre de modes peut compenser sans limite la contraction.
4. Connu : décroissance des valeurs propres de Gramien et rang numérique [S2,S3]; mémoire extensive sous d'autres budgets [S1,S5].
5. Résultat : T1, formule F pour m=1.
6. Correspondance : mode = direction propre normalisée du signal; pas forcément composant physique.
7. Raisonnement : pour n→∞, spectre géométrique de tête Q(1−s). La différence F∞(Q)−F(n,1,s,Q)≤Q s^n : dans la somme infinie, la tête est plus petite que celle de la somme finie, et la queue est bornée par sa masse, f(z)≤z. L'écart est aussi non négatif par prolongement avec des zéros.
8. Prédiction : à s=.5,Q=8, scores n=4 2.3549327653, n=8 2.7049275300, n=16 2.7310631265; limite ≈2.7311664470. Pour n=8, gain maximal de dimension supplémentaire ≤.03125, et limite calculée donne ≈.026238917.
9. Conditions : seule voie, Q et s constants, score stationnaire, bruit fixe, dimension et état lus intégralement.
10. Contradiction : gain supérieur à .03125 au-dessus de l'optimum à huit modes dans la classe.
11. Concurrents : ajout de modes augmente le stockage, multiplie les voies, ou s rapproché de 1; sans maintien du budget, le résultat n'est pas applicable.
12. Protocole : balayage de dimension d'une chaîne idéale (simulation puis banc); confirmer que l'excès de covariance et le bruit sont réellement constants.
13. Conséquences : dimensionnement à rendement marginal; donner priorité aux canaux d'écriture ou à la contraction avant ajout de modes.
14. Limites : une prédiction marginale de capacité optimale, pas de temps de calcul ni rendement énergétique. Antériorité possible de la borne de queue élémentaire, pas de priorité.

### DMF-06 — Seuil où injecter plus ne relève plus le plafond stationnaire
1. Situation : contrôle de qualité d'un système analogique de mémoire, l'amplitude d'entrée autorisée augmente alors que la variance stockée admissible ne change pas.
2. Phénomène : saturation de l'optimum sous deux budgets, avant toute saturation matérielle.
3. Intuition : augmenter la source permet toujours d'améliorer la mémoire.
4. Connu : trace de Stein et Wiener sont classiques [S1]; le plafond F conjoint précise l'optimum.
5. Résultat : T2.
6. Correspondance : n=8,m=1,s=.5, Q̄=8, q̄ plafond réglable, pas q obligatoirement consommé.
7. Raisonnement : Q effectif=min(8,2q̄); le seuil est q̄=4, le cycle permet d'atteindre ce Q; F strictement croissant sur Q accessible.
8. Prédiction : q̄=.5,1,2,4,6 donne .7629201,1.2599923,1.9197461,2.7049275,2.7049275. Aucun gain optimal au-dessus de 4.
9. Conditions : horizon infini, stationnarité, caps et classe constants; pas de contrôle adaptatif.
10. Contradiction : C∞>2.7049275 à q̄=6 tout en respectant Q≤8 et autres hypothèses.
11. Concurrents : baisse du bruit quand amplitude augmente, lecture non linéaire, décalage de l'échelle de Q, détérioration du matériel.
12. Protocole : mesures après régime stationnaire, calibrer séparément le bruit, comparer à construction cycle, éviter de confondre q utilisé et cap.
13. Conséquences : éviter un surdimensionnement de l'amplification, chercher un autre goulot.
14. Limites : plafond de variances, pas de puissance en watts; conséquence directe déjà dans T2.

### DMF-07 — Oublier vite peut améliorer le dernier échantillon même avec une seule cellule
1. Situation : un capteur analogique dont une cellule conserve le passé et doit deviner seulement l'observation actuelle.
2. Phénomène : l'ancienne trace parasitaire réduit la lecture instantanée si injection et bruit stationnaire sont fixés.
3. Intuition : une cellule ayant une meilleure rétention est nécessairement meilleure.
4. Connu : contamination des entrées anciennes dans mémoire linéaire et optimisation oubli [S1,S5], simple régression.
5. Résultat : expression de C_H, H=1.
6. Correspondance : n=m=1, G²=q=1, A=a, s=a² effectivement réalisé; bruit stationnaire 1, aucun plafond Q actif.
7. Raisonnement : Q=q/(1−s), C_1=q/(1+Q); C∞=Q/(1+Q). C_1 décroît et C∞ croît avec s; c'est une comparaison à q réalisé constant, non une diminution de l'optimum où l'on peut choisir A=0.
8. Prédiction : s=0,.5,.9 donne C_1=.5,.333333,.090909 et C∞=.5,.666667,.909091.
9. Conditions : bruit stationnaire maintenu, signal blanc; le dernier échantillon est inclus. A=0 admis dans la classe discrète.
10. Contradiction : C_1 augmente avec s dans le dispositif calibré qui respecte ces hypothèses.
11. Concurrents : entrées autocorrélées, le passé aide à prédire présent; débruitage du capteur, bruit d'innovation fixé au lieu de stationnaire.
12. Protocole : comparer flux blanc puis autocorrélé comme contrôle hors contrat, mesurer S et rendement par retard.
13. Conséquences : clarifier la différence entre filtrage du signal présent et reconstruction d'un passé.
14. Limites : phénomène classique; ne pas recommander l'oubli d'un élève ou d'un organisme sur cette base.

### DMF-08 — Changer d'unités ne doit pas changer le score, mais peut changer une borne mal posée
1. Situation : un laboratoire combine deux capteurs de précision et d'unités différentes.
2. Phénomène : deux descriptions d'un même état ont même rappel linéaire, mais leur contraction et Q bruts peuvent varier.
3. Intuition : une coordonnée au plus grand nombre numérique a plus de mémoire.
4. Connu : covariance, changement de coordonnées et estimation linéaire [S1], propriété classique.
5. Résultat : contrat blanchi et T1.
6. Correspondance : état physique y=Cx avec C inversible; N=CCᵀ covariance du bruit stationnaire; U=Cov(signal y), A_y=CAC⁻¹.
7. Raisonnement : B=N⁻¹/² C est orthogonal, S'=N⁻¹/² U N⁻¹/²=B S Bᵀ. Norme de A'=B A Bᵀ, trace et spectre invariants; score inchangé. C_y n'est pas un budget physique brut.
8. Prédiction : pour N=diag(100,1), U=diag(100,.5), on obtient λ=(1,.5), score 5/6≈.833333, et non f(100)+f(.5)≈1.323432. Ce dernier serait un artefact de mesure.
9. Conditions : N définie positive indépendante du signal, transformation linéaire inversible, plein état; incertitudes dans N quantifiées.
10. Contradiction : changement d'unités réversible altérant le score de reconstruction optimal du même jeu de données hors erreur d'estimation, sans saturation ni quantification nouvelle.
11. Concurrents : perte de précision ou quantification dans la transformation, capteurs non linéaires, N singulière.
12. Protocole : même observations réexprimées en deux unités; calculer la covariance blanchie et mesurer les scores sur séquence réservée.
13. Conséquences : contrôle nécessaire avant comparaison entre dispositifs physiques; éviter fausses violations de T1.
14. Limites : blanchiment ne transforme pas automatiquement une norme énergétique physique en norme statistique; si N est mal conditionnée, incertitudes amplifiées; propriété classique.

### DMF-09 — Matériau souple, trace des déformations
1. Situation : bras souple ou bande silicone soumise à une perturbation de faible amplitude, dont on relève synchroniquement les déformations à plusieurs endroits.
2. Phénomène : existence éventuelle d'une frontière spectrale analogique si les déformations linéarisées forment un état Markov complet.
3. Intuition : plus de capteurs suffit à reconstituer toutes les anciennes forces.
4. Connu : Nakajima et al. ont démontré la mémoire et le traitement de signaux dans un bras silicone [S7], dans un contrat non linéaire, sans notre normalisation/contraintes.
5. Résultat : T1/T2 seulement si une représentation valide satisfait le contrat.
6. Correspondance candidate : coordonnées modales de déformation, u = impulsion mécanique scalaire, N covariance au repos, A identifié en régime de petite déformation; pas de réduction affirmée a priori.
7. Raisonnement : identifier état, tester fermeture, blanchir N, estimer s. Si une voie, les λ décroissent au moins d'un facteur s chaque rang. En l'absence de fermeture Markov, T1 ne s'applique pas à ces capteurs seuls.
8. Prédiction conditionnelle : si s_U=.7 en métrique blanchie, alors λ_2≤.7 λ_1 et λ_4≤.343 λ_1. Aucune valeur s mesurée.
9. Conditions : Markov, linéarité, stationnarité, bruit blanc indépendant, impulsions indépendantes; viscoélasticité à mémoire cachée potentiellement incompatible.
10. Contradiction : pas de modèle stable sur des séries de validation ou non-respect spectral malgré modèle confirmé, alors retirer cette application plutôt que contester le théorème.
11. Concurrents : modes cachés, hystérésis, dynamique non linéaire, bruit coloré, réponses du capteur.
12. Protocole : identification petite amplitude versus large amplitude, test de blanchiment des résidus et prédiction multi-pas, comparaison ordre d'état; ensuite seulement essai spectral indépendant.
13. Conséquences : un outil de qualification de la mémoire des matériaux si les conditions sont effectivement remplies.
14. Limites : aucun corpus brut actuel analysé, aucun matériel, originalité non attestée. Réserve; pas de preuve que la matière souple répond à la classe.

### DMF-10 — Le coût en énergie n'est pas le score de variance
1. Situation : examiner l'idée que q d'un cycle plus faible pour même S entraîne automatiquement une dépense moindre.
2. Phénomène : différence entre excès d'énergie potentielle moyenne et énergie totale consommée.
3. Intuition : si chaque saut ajoute moins de variance, la machine utilise nécessairement moins d'énergie.
4. Connu : les coûts de mesure et effacement sont dépendants du protocole thermodynamique [S8], et bruit stationnaire ne démontre pas équilibre ni absence de courant. Le dossier d'origine exclut coût de circulation.
5. Résultat : q_min=(1−s)Q, section 6 interprétation conditionnelle U(x)=k_BT||x||²/2.
6. Correspondance : exige un état normalisé ayant exactement énergie quadratique, impulsion additive indépendante, température connue; le travail et la dissipation complets demandent modèle séparé.
7. Raisonnement : pour L=2,s=.5,Q=2, tête a=4/3, ouvert q=4/3, cycle q=1; variation moyenne de U au saut =k_BTq/2, différence k_BT/6. Mais on peut ajouter un coût de commande indépendant à la circulation sans modifier S ni q.
8. Prédiction conditionnelle valide : le saut idéal du cycle ajoute en moyenne 25 % moins de potentiel que celui de l'ouvert pour même S, si le modèle ci-dessus est réalisé. **Prédiction « consommation complète 25 % plus faible » rejetée** : coût de circulation au-delà de k_BT/6 par pas suffit à renverser le classement si tous les autres coûts sont égaux.
9. Conditions : relation énergie-statistique spécifiée, égalité du spectre et non de l'horizon fini, aucun travail non mesuré supposé nul.
10. Contradiction : pour un saut conforme, variation de potentiel calibrée contraire à k_BTq/2 hors incertitude; une consommation totale supérieure n'est pas une réfutation de cette expression.
11. Concurrents : coût électronique, bruit thermique non conforme, réinitialisation, actionnement, pertes, lecture.
12. Protocole : bilan calorimétrique/mécanique ou électrique complet, mesures séparées du saut et de la commande, même tâche et horizon avant comparaison d'efficacité. Une simulation sans coût physique ne départage pas l'efficacité.
13. Conséquences : empêcher une inférence énergétique erronée; possible intérêt du résultat comme benchmark de ressources abstraites.
14. Limites : aucun laboratoire ni mesure d'énergie. Pas de loi thermodynamique, ni de nouvelle grandeur proposée. Conserver le contre-exemple.

## 4. Dossier approfondi et protocoles discriminants (proposés, non exécutés)

Précondition commune : distinguer étalonnage et test indépendant. Fixer pas de temps, m,n, plages de bruit et amplitude avant observation. Mesurer d'abord N en régime sans signal, prévoir une séquence blanche dédiée, toutes les voies indépendantes, résidus et validation hors échantillon, A via plusieurs directions lorsque possible. Les instruments minimaux d'un banc basse tension sont un générateur de séquences, un dispositif d'échantillonnage à deux/quatre mesures synchrones et un support linéaire à couplages connus; l'acquisition ne doit pas être une mémoire auxiliaire pour le décodeur. On peut réaliser un modèle discret logiciel en premier (ce n'est pas une expérience physique). Aucun montage, achat ou campagne lancé. En matériel, les gains et bruits cibles sont des critères d'étalonnage, non instructions de fabrication universelles. Les limites de capteurs réels et la stabilité du bain/bruit doivent être testées.

### DMF-01
- Niveau pensée : une seule direction écrite par pas doit alimenter tous les modes; même avec mélange, le spectre témoigne de l'impossibilité de certaines distributions. L'exemple est exactement λ=(2,1.3,.65,.29), avec marge certifiée .225 pour m=1.
- Niveau math : a priori borne indépendante ε sur ||Ŝ−S||₂ incluant N; s_U issu de mesure de A' et incertitude. Contrôler aussi Cov(η)=I−AAᵀ et le résidu de Stein; utiliser inégalités spectrales, pas un test de rang numérique arbitraire.
- Niveau numérique proposé : constructif m=2 du T1, contrôle m=1 (spectre admissible), témoin temporel alternant deux directions d'écriture et témoin entrée colorée. Retirer une voie et reprendre stationnarité. Ne pas choisir ε après avoir vu la violation.
- Niveau physique accessible proposé : banc à quatre coordonnées et une ou deux excitations indépendantes; calibrage A avec impulsions dans les directions mesurables, covariances évaluées sans et avec source, validation par série réservée. Mesures : λ_i, borne s_U, ε et marge, rang indépendant déduit de réponse immédiate. Seuil cible ε=.05,s_U=.5 et spectre indiqué, avec validation des incertitudes par répétitions et propagation d'erreur. Si ε réel supérieur, recalculer la marge, déclarer indéterminé si ≤0.
- Niveau spécialisé : modes d'une structure mécanique linéaire et bruit calibré sous petites amplitudes; vérifier d'abord complétude de l'état (déplacements et vitesses nécessaires selon régime). Si impossible, réserver. La covariance temporelle moyennée d'un système cyclostationnaire est un témoin négatif: pour A=αI, G_t alternant e1/e2, la covariance moyenne est isotrope et viole le test m=1; ce n'est pas un contre-exemple à A,G fixes.
- Critère : rejeter le **modèle à une voie** seulement si λ̂₂−ε>s_U(λ̂₁+ε) et toutes hypothèses contrôlées; sinon abstention. Le rang supplémentaire ne prouve pas une cause précise.

### DMF-03
- Niveau pensée : deux cases, mémoire qui efface la trace ancienne et mémoire qui la laisse circuler; demande de deux ou trois dernières impulsions.
- Niveau math et arithmétique déjà vérifiées : Q ouvert 1.125, cycle 1.5; q=.75 identique, s=.5. Valeurs exactes ouvertes H≥2 : 3/7+3/11=54/77; cycle H2 5/8, H3 23/32, H∞5/6. Vérification des scores par somme des impulsions, calcul fini H=1,2,3,4,5,10,100; pas de simulation stochastique.
- Niveau numérique proposé : même flux pseudo-aléatoire indépendant (graines préfixées) pour les deux modèles, phases de chauffe distinctes, innovation de covariance diag(1,.5) pour ouvert et .5 I pour cycle; lectures par régression apprises sur lot de calibration, score externe par délai sur séries indépendantes, estimation de l'intervalle conjoint de différence (blocs tenant compte des corrélations). Mesurer Q, q, s et N d'abord, sans conditionner la sélection sur le résultat.
- Banc accessible proposé : système échantillonné deux états linéaires, routage ouvert/circulant contrôlé. Instruments : source d'essai, lectures synchrones, enregistrement des perturbations et de l'effort électrique séparément. Calibration séparée des deux bruits d'innovation pour obtenir N=I. Comparer à un témoin où ces innovations sont au contraire identiques; vérifier que le modèle différent n'est pas mal qualifié.
- Niveau spécialisé : dispositif physique linéaire échantillonné dont routage et reset sont réalisables; comparer aussi tampon direct conventionnel avec latence, précision, horizon et coût complet. Une chaîne ouverte nilpotente ne peut être assimilée à un propagateur ODE autonome, donc la chaîne de relaxation RC passive continue n'est pas automatiquement un candidat.
- Critère : différences Δ_2=C_ouvert−C_cycle=47/616≈.0762987 et Δ_3=C_ouvert−C_cycle=−43/2464≈−.0174513 (petit effet). Pour discrimination conjointe prévoir précision sur chaque différence meilleure que .008, estimée sur pilote indépendant, et intervalle 95 % excluant zéro dans les deux sens, mesures de Q et q dans caps avec marge d'incertitude; si calibration modifie les paramètres, produire valeurs prédictives avant test et ne pas accepter rétrospectivement un autre seuil. Aucun n d'échantillons fixé sans variabilité observée. H=3 ne prouve pas optimalité générale du cycle.

### DMF-04
- Niveau pensée : deux modes relaxants indépendants de facteurs positifs .1 et √.5. La source les excite ensemble, conservant une corrélation; une circulation peut au contraire distribuer plus uniformément.
- Niveau math : D_max=0.4268037965, C_max=.8327315372; cycle idéal .9714285714, même Q=2. Référence Penzl classique, contrôle de faisabilité.
- Niveau numérique proposé : tirer des propagateurs SPD avec facteurs dans intervalle, calibrer G pour Q=2, vérifier déterminant et score via régression; comparer le point de bord et une matrice cyclique signée. Une simulation contrôlée pourra tester sensibilité aux paramètres.
- Niveau physique accessible proposé : mesurer les réponses de deux éléments passifs de relaxation à excitation commune, comparer à routage discret sur autre banc à bruit stationnaire normalisé. Vérifier A'=A'ᵀ positif et sa plage spectrale, mesurer N et S. Contrôler le même plafond de q, ici 2; pas de comparaison énergétique strictement équitable par ce seul fait. Distinguer vraie réciprocité mécanique/électrique et symétrie statistique.
- Niveau spécialisé : vérifier facteurs ℓ,α en fonction du pas, modélisation dissipative et coût des dispositifs actifs, réciprocité/variables sous renversement de temps. Ne pas extrapoler à un oscillateur inertiel sans état complet.
- Critère : intervalle d'estimation C∞ qui reste sous plafond SPD calculé avec borne supérieure d'incertitude et accord avec le point de bord dans une marge fixée. Pour C∞ on ne peut mesurer une infinité de retards : reste ≤Q_tail≤q s^H/(1−s), car ||(I+S)^−1||≤1. À H=16,q≤2,s=.5, reste ≤.0000610352. Choisir H selon s mesuré. Un dépassement fiable après contrôle du modèle exige réexamen mathématique; un échec du matériel à atteindre le maximum n'invalide pas la borne.

## 5. Antériorités et niveaux réels de consultation

Les références suivantes sont primaires, sources d'articles ou prépublications des auteurs. Niveau P=passages consultés; A=résumé/métadonnées; H=consultation historique dans le dossier, non relue intégralement ici. Les liens donnent accès aux références; aucune équivalence mondiale revendiquée. Le corpus historique plus large est maintenu dans l'axe mathématique (notamment Ganguli/Huh/Sompolinsky et Ma/Chen/Wei/Yu).

- S1 White, Lee, Sompolinsky (2004), *Short-Term Memory in Orthogonal Neural Networks*, [DOI](https://doi.org/10.1103/PhysRevLett.92.148102), [PDF auteur](https://arxiv.org/pdf/cond-mat/0402452). P : équations 1–5 et début du registre, bruit d'innovation isotrope, mémoire linéaire calculée. Comparateur prioritaire de DMF-02/03/05/06/07/08.
- S2 Penzl (2000), *Eigenvalue decay bounds for solutions of Lyapunov equations: the symmetric case*, [éditeur](https://www.sciencedirect.com/science/article/pii/S0167691100000104), [DOI](https://doi.org/10.1016/S0167-6911(00)00010-4). P/A : extraits éditeur équation CALE, motivation de l'approximation à faible rang; transformation de Cayley et comparaison exacte de deux modes déjà analysées dans dossier historique H. DMF-01/04/05 : antériorité forte.
- S3 Beckermann & Townsend (2017), *On the Singular Values of Matrices with Displacement Structure*, [DOI](https://doi.org/10.1137/16M1096426), [PDF auteur](https://arxiv.org/pdf/1609.09494). P : introduction, équations 1.1 et 1.2, bornes décalées par rang de déplacement et Zolotarev. Très proche du type de contrainte spectrale; ne pas présenter l'interlacement comme neuf. DMF-01/05.
- S4 Dambre et al. (2012), *Information Processing Capacity of Dynamical Systems*, [article](https://www.nature.com/articles/srep00514), [texte indexé](https://pmc.ncbi.nlm.nih.gov/articles/PMC3400147/). P : résumé et introduction de texte primaire; capacité en fonctions indépendantes, dimension et bruit. Son objectif est plus large que le nôtre, et n'est pas la frontière de caps de l'article. DMF-02.
- S5 Frady, Kleyko, Sommer (2018), *A Theory of Sequence Indexing and Working Memory in Recurrent Neural Networks*, [DOI](https://doi.org/10.1162/neco_a_01084), [prépublication](https://arxiv.org/abs/1803.00412). A/P : résumé, métadonnées et passage indexé §2.3, lecture PDF éditeur/auteur non obtenue intégralement ici. Théorie de mémoire séquentielle, interférences, oubli optimal et lecture Wiener déjà présents. Ne pas attribuer notre renversement à un manque de connaissance.
- S6 Ma, Chen, Wei, Yu (2014), *Direct model of memory properties and the linear reservoir topologies in echo state networks*, [éditeur](https://www.sciencedirect.com/science/article/abs/pii/S1568494614002142), [DOI](https://doi.org/10.1016/j.asoc.2014.04.038). A/P : résumé, extraits d'introduction; lien inverse topologie et mémoire connu, texte complet non consulté. Vérifier avant toute priorité DMF-03.
- S7 Nakajima et al., *Information processing via physical soft body*, [DOI](https://doi.org/10.1038/srep10487), [article](https://www.nature.com/articles/srep10487); *Exploiting short-term memory in soft body dynamics as a computational resource*, [article primaire](https://pmc.ncbi.nlm.nih.gov/articles/PMC4191087/). A/P : extraits de résumés/introductions indexés, ouverture PMC bloquée par CAPTCHA, pas de données brutes disponibles dans cette passe. Ils ont déjà testé un bras silicone; DMF-09 n'est pas une nouvelle idée de mémoire du corps. On ignore si leur modèle satisfait notre contrat.
- S8 Sagawa & Ueda (2009), *Minimal Energy Cost for Thermodynamic Information Processing: Measurement and Information Erasure*, [DOI](https://doi.org/10.1103/PhysRevLett.102.250602); Bérut et al. (2012), [DOI](https://doi.org/10.1038/nature10872). H : dans rapport historique, résumé/texte arXiv indexé pour Sagawa–Ueda et dispositif double puits pour Bérut. Non nouvellement relus; ne constituent pas preuve de l'interprétation physique ici. DMF-10.
- S9 Rodan & Tiňo (2011), [DOI](https://doi.org/10.1109/TNN.2010.2089641); Ganguli, Huh, Sompolinsky (2008), [DOI](https://doi.org/10.1073/pnas.0804451105). H : articles discutés dans le manuscrit/dossier historique. Cycles classiques; Fisher mémoire et amplification transitoire distincts du score et de la norme opérateur contraints. Qualification exhaustive de ces antériorités reste requise.

## 6. Registre des échecs, limites et décisions

| Tentative / objection | Statut et raison |
|---|---|
| Le score C∞ mesure tous les bits | rejet : variance reconstruite linéaire, pas information mutuelle, possibilité de non-gaussianité. |
| A stable implique ||A||<1 | faux; A=[[.5,2],[0,.5]] stable au sens spectral, mais norme>2; amplification transitoire hors contrat. |
| Une seule voie donne nécessairement un spectre non isotrope moyenné, même si écriture change de direction | faux : témoin cyclostationnaire DMF-01, moyenne S isotrope. Ne pas confondre m instantané et règle constante. |
| Une matrice de covariance révèle exactement nombre de sources ou causalité | faux : T1 permet un rang minimum compatible; plusieurs couples A/G réalisent le même S. |
| Réseau RC ou ressort passif réalise automatiquement l'architecture optimale | faux en général : relaxation positive, pas d'équivalence chaîne ODE nilpotente; coût circulation non modélisé. |
| Prévision du comportement d'une personne, classe scolaire ou économie via plus ou moins d'oubli | analogie pédagogique seulement; pas de modèle, de métrique, ni de falsifiabilité. |
| H=3 et n=2 donne un optimum global déjà résolu | non justifié : DMF-03 compare deux architectures, cas à deux caps hors corollaire. |
| Qualité en tâche non linéaire/entrées colorées | réserve hors contrat : le présent score n'évalue pas ces fonctions. |
| Champ biologique complet lu par quelques capteurs | non justifié : états cachés et mémoire intrinsèque possible; DMF-09 nécessite test de fermeture. |
| Toute circulation consomme moins | rejet : DMF-10, budget q n'est pas bilan physique; une circulation peut coûter plus. |

### Appréciation des trois majeures

DMF-01 est la plus intéressante pour l'investigation fondamentale : on peut utiliser des grandeurs observées (spectre, décroissance) pour contester une description des mécanismes d'écriture sans supposer le détail de leur organisation. L'inégalité est classique, la valeur scientifique réside dans son usage exact et la confrontation aux limites de validité. DMF-03 est la plus accessible et opérationnelle : conserver plus de traces peut réduire la mémoire requise; la tâche suffit à inverser une préférence. Le phénomène est connu en mémoire linéaire, mais la comparaison donne des valeurs et un seuil précis sous notre contrat. DMF-04 est le meilleur contrôle physique : il montre qu'une impossibilité mathématique de réaliser une organisation optimale dans une classe peut être confrontée aux contraintes matérielles, sans réclamer une nouvelle physique. Ce dernier résultat est classique et n'est pas une priorité scientifique autonome.

Pour un non-spécialiste :
1. Quatre capteurs observent les traces. Si la trace est trop également répartie au regard de la vitesse d'oubli, le modèle « une seule voie fixe d'écriture » ne peut suffire. Il faut une meilleure description, pas nécessairement un nouveau câble.
2. Dans deux cellules qui gardent exactement la même injection par pas, la cellule qui oublie après le second instant restitue mieux les deux dernières valeurs. Si l'on demande trois valeurs, le système qui fait circuler les anciennes traces devient préférable. Le seuil est calculé, pas observé dans un objet.
3. Deux systèmes dissipatifs peuvent avoir le même volume de signal et même contraction autorisée sans disposer des mêmes possibilités de rappel. La manière dont le signal est transféré entre modes limite ce qui est possible. Ce n'est pas une annonce d'économie d'énergie.

Bilan : dix fiches effectivement construites, trois prioritaires dont un contrôle classique, six pistes secondaires ou en réserve, une extrapolation énergétique universelle explicitement écartée (avec témoin valide). Aucun résultat matériel, aucune découverte nouvelle certifiée, aucune nouvelle campagne proposée sans validation. Le résultat prédictif scientifiquement défendable est un ensemble de relations conditionnelles, quantitatives et falsifiables, et non une nouvelle théorie universelle.
