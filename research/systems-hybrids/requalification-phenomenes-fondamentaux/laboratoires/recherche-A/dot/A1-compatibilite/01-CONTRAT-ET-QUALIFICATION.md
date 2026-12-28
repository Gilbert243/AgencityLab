# A1 — Compatibilité intrinsèque : contrat, qualification et reproduction

Direction scientifique : Ir Gilbert BEMWIZ. 28 décembre 2026.

**Statut : instrument construit, exécuté et vérifié analytiquement/numériquement sous contrat ; aucune expérience matérielle ni contribution originale revendiquée.** Ce laboratoire ne remplace pas l'étude internationale déjà consolidée au commit `34cc10da99059ce4549661e7a1f9cb4215514816`, ni le banc historique de `investigation-approfondie/04-BENCHMARK-SEQUENTIEL.md`. M-SLAB n'est pas réintégré.

## 1. Phénomène et question

Deux capacités peuvent être individuellement réalisables sans être conjointement réalisables. Une modification de domaine, de contraintes ou de tolérance change parfois ce verdict. A1 doit fournir O0, vérité de référence statique, sans attribuer au mécanisme d'acquisition une impossibilité intrinsèque. Sur des cas entièrement connus, il sert de contrôle pour H0/H2 ; il ne tranche pas à lui seul H1-H5.

## 2. Contrat scientifique explicite

| Élément | Contrat A1 |
|---|---|
| Système | Deux coordonnées continues bornées, variantes grille finie et deux réseaux résistifs passifs idéaux. |
| État | Point (x,y) dans un rectangle compact rationnel ; grille des entiers 0…4 pour les cas finis ; tensions normalisées (U,V) et conductances positives finies pour les circuits. |
| État initial | Sans effet sur O0 : aucune hypothèse d'accessibilité depuis un état initial. |
| Capacité | Réponse satisfaisant une bande affine l ≤ s(ax+cy) ≤ h, s>0, coefficients rationnels représentés par entiers BigInt. Pour circuits x=U et y=V ; a,c désignent des poids de lecture idéaux, non des mécanismes physiques ajoutés. |
| Satisfaction | Exacte au sens des inégalités fermées, tolérance donnée par l et h ; pas de seuil flottant caché. |
| Transformations admissibles | Pour O0 seul, sélection d'une configuration entière admissible dans le domaine ; aucune trajectoire n'est supposée possible. |
| Lois | Affinité/géométrie convexe ; lois d'Ohm et Kirchhoff pour circuits DC linéaires idéaux. |
| Acquisition/commande | Aucune règle d'apprentissage ; O0 doit être indépendant de leur succès. |
| Information | Toutes les tâches, paramètres et contraintes sont connus. Cela n'est pas un comparateur équitable à information partielle. |
| Ressources | Bornes des conductances et contraintes de configuration, aucune énergie de reconfiguration, usure ou écriture simulée. Les compteurs d'opérations du solveur sont distincts. |
| Horizon | Instant statique après choix d'une configuration ; nombre de tâches généré et enregistré. |
| Incertitude | Aucune dans le contrat exact, sauf variation explicite des bandes ; aucun bruit de mesure simulé. |
| Variables indépendantes | Topologie, résistances fixes, bornes des conductances, orientations/centres/largeurs des bandes, alphabet des paramètres ; graines fixées. |
| Variables dépendantes | Faisabilités individuelle, paire, conjointe ; témoin rationnel ; changement du verdict sous variation de contraintes. |
| Contrôles | Arithmétique exacte, deux oracles indépendants, cas analytiques, grille indépendante, invariance monotone; aucun apprentissage des paramètres sur le corpus. |
| Conservation terminale et continue | Non qualifiées ici : O0 est nécessaire pour la terminale mais ne garantit ni restauration, ni accessibilité, ni conservation continue. |
| Restauration | Hors périmètre ; relève de O1/O2, avec un état initial et transformations explicites. |
| Hypothèses testables | O0 répond indépendamment de l'ordre et du mécanisme; deux oracles concordent; restriction de domaine ou élargissement inverse de la tolérance respectent la monotonie. |
| Critères de réfutation | Toute divergence d'oracle, contre-exemple analytique, témoin violant une inégalité, KCL ou bilan de puissance hors égalité invalide l'instrument. |
| Limites | Pas de circuit général multiphysique, dynamique, réseau élastique, bruit, mémoire, apprentissage, dépense réelle, ou extrapolation universelle. |

La lettre b demeure réservée à l'agencité. Elle n'intervient pas.

## 3. Lois et géométrie des deux moteurs O0

Pour une liste d'inégalités A x + C y ≤ R et un domaine compact, O0 vrai signifie existence d'un point satisfaisant simultanément chaque inégalité. Un polytope compact non vide de R² possède un sommet, même s'il est un segment ou point. Le premier oracle énumère les intersections de paires de frontières linéairement indépendantes, par règle de Cramer, et vérifie toutes les inégalités par multiplication exacte. Une configuration vide n'est déclarée impossible qu'après test de toutes les paires. Les cas de domaine dégénéré restent couverts par les frontières du rectangle.

Le second oracle utilise l'élimination de Fourier–Motzkin. Une ligne avec C>0 et une autre avec C'<0 sont combinées avec les facteurs positifs −C' et C, éliminant y. Les lignes C=0 sont reprises. Le système unidimensionnel restant donne bornes inférieure et supérieure rationnelles de x ; une borne contradictoire ou 0≤R fausse implique infeasibilité. Les deux méthodes ne reposent sur aucun échec de convergence ni aucune initialisation.

En domaine fini, une première méthode énumère directement les configurations et une seconde intersecte les ensembles admissibles de chaque tâche. Elle vérifie les ensembles conjoints, le nombre de configurations individuelles admissibles et la compatibilité par paire. Il est possible qu'un point continu soit admissible, mais aucun point de grille.

Coût maximal pour m demi-plans, en comptages abstraits : énumération des sommets O(m³) tests arithmétiques ; élimination O(m²) paires et inégalités ; grille S configurations, O(Sm) tests, espace O(S) pour l'intersection explicite. La taille des entiers et leur multiplication ne sont pas gratuites ; aucun coût matériel n'est déduit de ces asymptotiques. Les deux oracles sont des références scientifiques, pas des algorithmes optimisés.

## 4. Réseaux résistifs minimaux : équivalence exacte, non validation physique

### D — deux diviseurs indépendants

```
     1 V              1 V
      |                |
      g1               g2
      | U              | V
      h1               h2
      |                |
     0 V              0 V
```

Conductances ajustables g1, g2 et constantes positives h1,h2, en siemens. Source 1 V, référence 0 V, mesures idéales sans charge. KCL impose

U=g1/(g1+h1), V=g2/(g2+h2).

Leurs domaines de gains sont exactement les intervalles définis par les bornes des conductances, car chaque relation est strictement croissante et inversible : g1=h1 U/(1−U), g2=h2 V/(1−V). O0 géométrique en (U,V) est donc équivalent au contrat électrique statique. Chaque témoin est reconverti en conductances et vérifié par KCL et bilan de puissance DC.

### T — nœud commun et prise fixe

```
 1 V --- g1 --- U --- h --- V --- k --- 0 V
                |
                g2
                |
               0 V
```

Pour h,k strictement positifs, KCL impose V=αU avec α=h/(h+k) et U=g1/(g1+g2+d), d=hk/(h+k).
Si g1∈[L1,H1], g2∈[L2,H2], les extrema exacts de U sont L1/(L1+H2+d) et H1/(H1+L2+d). Le domaine est compact et connexe, U continu ; son image est l'intervalle entre les extrema. Pour tout U admissible, le programme retrouve

g1=max(L1,U(L2+d)/(1−U)),
g2=g1(1−U)/U−d.

Ces deux valeurs satisfont les bornes par les conditions d'intervalle. Les sorties respectent V=αU, KCL aux deux nœuds et le bilan de puissance résistive totale avec la source idéale à 1 V. Ce bilan est une vérification logicielle des lois établies, pas une mesure d'énergie, rendement ou latence.

Exemple P06 : U=1/2 et V=1/3 sont réalisables séparément, mais impossibles ensemble pour h=k=1 puisque V=U/2. Pour P07, h=2,k=1, toutes les autres bornes identiques, les deux tâches deviennent conjointement réalisables. P08 conserve l'ancienne topologie h=k=1 et laisse V dans [1/4,1/3], devenant réalisable. Les cas P01/P02 montrent la perte d'une capacité individuelle due à une borne matérielle. Ne pas déduire une impossibilité cumulative de l'échec d'un gradient lorsque ces conditions ne sont pas établies.

## 5. Méthode de qualification

1. Cas explicitement analytiques E01–E12 : intersection, bandes disjointes, contact limite, incompatibilité d'ordre trois malgré faisabilité par paires, incompatibilité de grille, tâche nulle/vide, domaine ponctuel.
2. Cas exacts E13–E15 avec coefficients jusqu'à 10^24 : deux rationnels distincts même lorsque Binary64 ne permet pas de les distinguer. L'oracle ne dépend pas de cette représentation flottante.
3. 96 tâches/familles de calibration et 96 familles de test aux orientations exclues de calibration ; graines 69017 et 84509. Aucun ajustement de modèle à ces données, la séparation sert à éprouver l'ouverture du banc.
4. 8 contrôles électriques analytiques et 128 familles aléatoires non conditionnées, avec tâches susceptibles d'être impossibles individuellement ; graines 17417 et 20911.
5. 192 familles électriques supplémentaires : chacune des tâches est engendrée à partir d'un état physique indépendant et d'une tolérance rationnelle 0, 1/20 ou 1/5 ; **aucun témoin conjoint n'est imposé**, aucun rejet selon le résultat conjoint. Ce sous-corpus teste précisément le phénomène individuel/conjoint. Graines 91837 (D) et 28451 (T), topologie et orientations distinctes.
6. Tests monotones : widening conserve la faisabilité existante ; resserrement de boîte ne crée pas un témoin. Les cas physiques P07/P08 vérifient les changements physiques ou de tolérance. Aucun test de convergence itérative : les oracles sont exacts et finis.
7. Vérification du témoin individuel, par paire et conjoint via les lois physiques, distincte de l'oracle.

Les graines LCG 32-bit et la sélection modulo ne sont pas un échantillonnage statistiquement représentatif des populations de circuits/tâches ; les effectifs décrivent seulement le corpus de qualification. Les contrôles analytiques sont construits intentionnellement. Les familles non conditionnées préservent les échecs individuels. Les familles conditionnées ne justifient aucune affirmation sur les fréquences en dehors de leur générateur.

## 6. Résultats effectifs

| Groupe | Cas | Conjoints | Individuels seulement | Au moins un impossible |
|---|---:|---:|---:|---:|
| analytic | 12 | 7 | 2 | 3 |
| exact_edge | 3 | 1 | 2 | 0 |
| calibration | 96 | 23 | 49 | 24 |
| heldout | 96 | 18 | 63 | 15 |
| dividers | 68 | 3 | 0 | 65 |
| tap | 68 | 4 | 2 | 62 |
| dividers_individual | 96 | 48 | 48 | 0 |
| tap_individual | 96 | 36 | 60 | 0 |
Lattice O0 : 204 configurations de tâches, 40 faisables conjointement, 121 intrinsèquement incompatibles avec toutes les tâches individuelles faisables, 43 avec au moins une tâche impossible. 8 cas de faisabilité continue sans témoin entier (E05, 1 calibration, 6 heldout).
Par élargissement des bandes : 23 bascules calibration, 6 heldout ; 42 diviseurs et 24 prises dans les groupes physiques individuellement faisables. Par resserrement du domaine : 13 bascules calibration, 15 heldout. Aucune divergence des deux oracles ni de la grille.

Compteurs (unités distinctes) : `{"vertices":119718,"vertexInequalities":483584,"fmPairs":71711,"fm1D":80306,"gridPoints":5100,"gridTaskChecks":47054,"kclChecks":4316,"powerBalanceChecks":3338,"oracles":8177}`. Les vérifications DC ne sont pas des mesures de matériel. Exécution effective de la version finale dans V8 : 506 ms d'horloge locale pour programme et sérialisation ; mesure unique non généralisable, pas benchmark de performance ni coût de préparation scientifique.

## 7. Reproductibilité et antériorités

- `node a1.mjs > resultat.json` (Node ≥18, sans dépendance). Le programme est déterministe ; le JSON conserve domaines, tâches, témoins rationnels, contrôles, paramètres, graines et sorties. Les entiers BigInt sont sérialisés en chaînes décimales pour éviter leur perte de précision. L'exécution de référence de ce fichier s'est faite dans un isolat V8 via Function, console capturée. Aucun test Node externe n'est revendiqué avant reproduction par le coordinateur.
- `resultat.json` : résultats bruts complets ; aucune donnée réelle ni simulation matérielle.
- Antériorités d'orientation déjà qualifiées dans `qualification-internationale-ciblee/02-PROGRAMME-ET-ARBITRAGE.md` : distinction O0/O1/O2/O3 ; `investigation-approfondie/00-RAPPORT-ORIENTATION.md` : contrôles structurels et comparaison apprentissage séquentiel. Les mécanismes de faisabilité, géométrie polyédrique, Fourier–Motzkin, Cramer, lois Ohm/Kirchhoff sont classiques. Stern, Pinson, Murugan (2020, DOI 10.1103/PhysRevX.10.031044) et Ibrahim (2026, DOI 10.1103/584w-2mxq) servent à orienter les futures comparaisons de plasticité; aucune méthode spécifique de ces articles n'est implémentée ou prétendument reproduite dans A1. Leur qualification documentaire antérieure n'est pas recommencée.

## 8. Verdict et limites restantes

Instrument exact pour domaines polyédriques bornés de dimension deux et les deux topologies explicitement modélisées. Une preuve de faisabilité O0 est une condition statique, pas un résultat de recherche sur l'accessibilité. Sur supports réels, il faudra calibrage des conductances/mesures, capteurs haute impédance, vérification de KCL, tolérances instrumentales, dissipation, dynamique, stabilité et règles de modification physiques. Une différence de rang due à la prise fixe est un contrôle négatif attendu, non une découverte. Ne pas appliquer cet oracle sans modification à des topologies dont les relations en tensions ne sont pas affines ou dont l'image accessible n'est pas le polytope calculé.

La méthode partage une géométrie exacte avec de futurs moteurs, mais aucun comportement de A2/A3/A4 n'est attribué par A1. Le laboratoire peut servir à la qualification scientifique et aux comparaisons croisées sous contrats spécifiés. Il doit rester ouvert aux cas contradictoires et aux classes plus complexes. 
