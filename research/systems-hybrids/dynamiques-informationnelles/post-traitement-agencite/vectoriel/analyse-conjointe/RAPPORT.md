# Analyse conjointe des grandeurs physiques et de l'agencité
Direction scientifique : Ir Gilbert BEMWIZ — 31 décembre 2026.

## Périmètre et qualification
Campagnes 001 et 002 ; observable unique : position vectorielle, calcul stabilisé précédemment publié. Ceci ne vaut pas pour une autre sélection d'observables (position et vitesse, thermodynamique, etc.). Aucune modification des équations ni étude des paramètres caractéristiques. Les 194 472 observations et 112 colonnes du Parquet unifié proviennent d'une jointure un-à-un par campagne, expérience, robot, instant ; aucune ligne perdue, aucun doublon de clé. L'horodatage agencité original est conservé séparément (écart max 4,55e-13 s). Les colonnes spécifiques de la campagne 002 restent nulles en 001. Le contrôle aller-retour Parquet a réussi sous pandas actuel, avec avertissement sur la représentation des valeurs manquantes (None/NaN). Les archives sources restent inchangées. Pour les analyses : historique complet, dérivée centrée, exclure Long (témoin Short) et F01_repetition : 55 trajectoires, 150 705 observations. Les expériences ne constituent pas 150 705 réalisations indépendantes ; autres similitudes possibles non dédupliquées. 45 634 observations (30,28 %) ont un écart de b supérieur à 1e-6 W·nat sous AU MOINS UN des deux tests de perturbation des entrées (translation float64 +100 m, arrondi 1e-10 m). Ce filtre sert à la robustesse numérique, non à la qualification métrologique ni à la modification des formules. 
Les identités S=hypot(M,O), J=ln((e+D)/(e+S)), |b|=6|J| pour S>0, module complexe sont vérifiées à 9e-16 près. Ne pas compter ces identités comme découvertes.

## Résultats principaux
Les corrélations sont des médianes de Spearman calculées séparément par trajectoire, non des corrélations globales ni des tests de significativité.

| Relation | 001 toutes | 002 toutes | 001 conduite stable au test | 002 conduite stable au test |
|---|---:|---:|---:|---:|
| D / vitesse | 0,936 | 0,806 | 0,840 | 0,789 |
| M / accélération longitudinale | 0,243 | -0,468 | -0,937 | -0,726 |
| module b / puissance Joule | 0,761 | 0,158 | 0,222 | 0,00044 |
| module b / puissance électrique | 0,541 | 0,092 | 0,236 | 0,017 |
| module b / température | -0,030 | 0,036 | 0,044 | 0,003 |

M/accélération est négatif sur les 45 trajectoires 001 et les 10 trajectoires 002 dans le sous-ensemble de conduite stable au test. Interquartiles [-0,952;-0,924], [-0,755;-0,695]. Conséquence : signature conditionnelle de la cinématique récente, pas preuve que M mesure une mémoire interne indépendante. D dépend des dérivées de position ; sa relation à la vitesse est attendue, pas une nouvelle loi.
Le module b est très différent d'une mesure de puissance : son association brute aux pertes Joule en 001 s'effondre après restriction au régime de conduite stable au test, et elle est quasi nulle dans ce régime en 002. Le mélange des régimes et la sélection numérique peuvent tous deux expliquer ce changement ; il ne s'agit pas d'un test causal ou d'une preuve d'indépendance.
Sur la conduite stable, corrélations partielles de rang (résidualisation quadratique sur vitesse, accélération, vitesse et accélération angulaire, pente) : O/puissance électrique +0,234 [0,020;0,318] en 001 et +0,263 [0,247;0,277] en 002, 43 et 10 trajectoires. C'est une piste conditionnelle au modèle de contrôle, pas une preuve d'information nouvelle. Module b/puissance électrique après contrôle : -0,00053 et -0,125.
A vitesse classée 1,25–1,50 m/s et accélération -0,05 à 0,05 m/s², les modules b stables au test vont de 0,152 à 0,689 W·nat (P10–P90, 19 709 instants, 4 robots) en 001 et 0,048 à 0,575 (10 104, 5 robots) en 002. Classes relativement larges ; ne pas prétendre à des états physiques identiques ou à une causalité.

## Régimes et orientation
Rotation sur place : médianes brutes 2,304 et 1,960 W·nat contre 0,322 et 0,616 en translation. Mais 92,4 % et 79,1 % des instants de rotation sont sensibles au test. Même au sein des cas stables (224 et 544 instants), médianes 0,988 et 1,462 ; une fenêtre peut inclure la translation précédente et les dérivées sont rétrospectives à échantillon futur. La position seule ne mesure pas directement une rotation autour de son centre. Pas d'attribution de ces valeurs à un mécanisme rotatoire ou à une capacité interne.
Theta est analysé circulairement (sinus/cosinus et association circulaire-linéaire), uniquement lorsque S>0. Lorsque J<0, l'argument de b est décalé de pi par rapport à Theta ; ne pas les confondre.
Décalages temporels : pics de valeur absolue de la corrélation médiane |b|/vitesse à -5 s (0,729 et 0,387). Convention : décalage négatif = variable physique antérieure à b. O/vitesse : -2 s (0,729 et 0,333). Leur historique de position explique plausiblement cette asymétrie. Ces profils descriptifs ne démontrent aucune anticipation causale.

## Prédiction hors expérience, horizon 5 s
Même modèle HistGradientBoosting (70 itérations, 15 feuilles, graine 42) avec physique présente et historique à 1, 2,5, 5 s, déplacements relatifs, modes ; puis avec b seul (Re, Im, module) ou variables d'agencité complètes. Agencité décalée d'un pas vers le passé : les dérivées centrées n'accèdent pas aux positions après l'instant de décision. Échantillonnage 1 s ; test 001 sur géométrie, échelle et départ distincts ; 002 sur chaque graine réservée dans les deux sens. Cibles : vitesse à t+5, puissance moyenne brute prélevée et distance parcourue/5 s. Réduction MAE en % (positif = amélioration) :
| Test | Cible | +b | +agencité |
|---|---|---:|---:|
| 001 | déplacement/temps | 2,01 | 0,96 |
| 001 | puissance | 0,42 | -1,22 |
| 001 | vitesse | 1,16 | 2,27 |
| 002 graine 1901 | déplacement/temps | -0,27 | 0,41 |
| 002 graine 1901 | puissance | 0,00 | 0,34 |
| 002 graine 1901 | vitesse | -0,22 | -0,12 |
| 002 graine 901 | déplacement/temps | 0,35 | 0,67 |
| 002 graine 901 | puissance | 1,03 | 1,46 |
| 002 graine 901 | vitesse | -0,09 | -0,57 |

Gain médian +0,41 % pour la chaîne complète sur 9 tests (-1,22 % à +2,27 %), +0,35 % pour b seul. Sur sous-ensemble stable au test (post-sélection des mêmes prédictions), +0,99 % et +0,45 %. Pas d'estimation d'incertitude de généralisation ni de recherche d'hyperparamètres ; aucun gain substantiel ou universel n'est établi. Les variables d'agencité sont déterministes de l'historique de position, pas une nouvelle source d'information indépendante d'un historique intégral.
Conclusion : deux pistes robustes à approfondir (M/accélération, O/puissance conditionnelle), mais aucune nouvelle loi ni supériorité prédictive démontrée. Priorité à la séparation du phénomène numérique et physique, à la comparaison contre des descripteurs historiques classiques équivalents et à une réplication indépendante. Ne pas utiliser les amplitudes de b en rotation comme preuve.
## Reproduction et fichiers
python analyse.py --c001 campagne001_complete.zip --c002 campagne002_complete.zip --agency agencite_vectorielle_stabilisee.zip --out analyse_resultats
python complements.py analyse_resultats
Le notebook autonome contient les deux scripts et les cellules d'affichage. Les deux scripts ont été exécutés jusqu'au bout ; le notebook est vérifié syntaxiquement, pas exécuté par un noyau séparé. Les figures et tables détaillées (dont 9 520 lignes de synthèse corrélation, 54 120 mesures de décalage, 6 180 corrélations partielles) sont dans l'archive complète, avec le Parquet. Le registre d'origine est maintenu. 
