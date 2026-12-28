# A4 consolidé — Influence de l'information, de la mémoire et des mécanismes de décision

Direction scientifique : Ir Gilbert BEMWIZ, 28 décembre 2026.

**Verdict : qualifié analytiquement et numériquement dans le contrat de planification causale finie, déterministe, avec observation partielle spécifiée, coûts abstraits et rappel parfait après l'acquisition.** Le moteur historique demeure inchangé et référencé. Une qualification de mémoire totale bornée et une validation physique réelle restent non acquises. Aucun résultat original ni recherche B, M-SLAB hors périmètre.

## 1. Périmètre, provenance et décisions

Références : `34cc10da99059ce4549661e7a1f9cb4215514816` (contrat O0/O1/O2/O3), `dc831e3cb8f0f6ccb5a6d95065614f4ea1dcf707` (moteur Dot), `fb0ffc7194d95f960a0396afe7700712aebf4669` (confrontation Dot/Meta/Gemini/DeepSeek), `7d250f2392c94efcfa52708ef9803d49f5ff4ab7` (témoins accessibles). Les sources effectivement consultées incluent le contrat historique A4, `a4-causal-oracle.mjs` (blob 9c88a56ffb7db116310111d7b336a34f33fe9e77), les cinq sorties brutes historiques, le rapport de confrontation et `temoins-accessibles/experiences_A.py`.

- Dot : conserver le moteur exact, ses résultats et les limites. Réexécution propre avec Node 24.24.0 sous cloud ; contrôle indépendant Python 3.12.16. Les cinq sections brutes de référence sont aussi comparées à une nouvelle exécution V8, égalité JSON après lecture intégrale.
- Meta : conserver les témoins simples corrigés présentant une capacité initialement acquise ; ne pas déduire un O3 d'un seul comportement observé. Le modèle de boîte est construit explicitement pour A4.
- Gemini : son prototype de gradient/optimisation stochastique et l'absence d'un O3 qualifié ne justifient pas une duplication du moteur A4. Le module A4 n'utilise aucune comparaison à ce prototype ; correction physique éventuelle ailleurs.
- DeepSeek : retenir sa checklist, rejeter les confusions entre échec heuristique et impossibilité, entre nombre de paramètres/invariants et mémoire, entre borne supérieure causale et borne inférieure sur une politique.

## 2. Contrat définitif (20 points)

| Point | Définition et portée |
|---|---|
| 1. Phénomène | Des tâches compatibles et même accessibles dans chaque monde connu peuvent manquer d'une politique sélectionnant causalement les actions conservatrices. |
| 2. Problématique | Quand l'information autorisée suffit-elle à garantir une acquisition conjointe, et quand un supplément d'information ou une autre décision est-il nécessaire ? |
| 3. Hypothèses | H0 : les modèles classiques suffisent. H2 : entrave matérielle possible malgré information complète. H3 : échec d'une politique alors qu'une autre suffit. H4 : défaut d'information dans un contrat déterminé ; H1/H5 ouvertes à une recherche ultérieure. Les témoins illustrent des constructions, ils ne prouvent ni ces hypothèses générales ni leurs fréquences. |
| 4. Système/environnement | Ensemble fini de mondes déterministes, identité historique h, mode matériel p, état q. h et p fixes, q modifiable ; le modèle et les tables sont connus de l'oracle. |
| 5. État initial | q₀ peut dépendre de h,p ; toutes les anciennes capacités y sont satisfaites. Le système historique est distinct du contrôleur. |
| 6. Capacités | old[h,q] et goal[p,q] booléens : anciennes exigences et nouvelle demande. Un état terminal satisfait les deux. |
| 7. Tâches | Anciennes exigences éventuellement cachées ; nouvelle tâche donnée ; aucune performance moyenne ou réalisation d'un objectif seulement ne vaut succès conjoint. |
| 8. Actions | Mouvement par transition T[p,q,a] ; −1 interdit. Relecture de h ou sondage de p si autorisés ; ils laissent q inchangé. STOP libre et terminal. |
| 9. Lois établies | Logique finie, arithmétique entière, quantificateurs de décision sous information partielle, induction à horizon fini. Aucun modèle de physique constitutive imposé. |
| 10. Hypothèses de modèle | Déterminisme, transitions et observations exactes, h/p constants, ensemble fini et horizon fini ; observations passées mémorisables sans plafond dans le moteur avancé. |
| 11. Contraintes | Actions communes avant discrimination ; invalidité matérielle, sûreté ancienne continue ou seulement terminale ; partitions des observations ; aucun retour gratuit sur une action invalide. |
| 12. Ressources | Limite d'actions/horizon, coûts abstraits homogènes positifs, quotas distincts de relecture et sondage, code initial k bits prescrit. Les coûts réels de stockage, préparation, exécution et énergie ne sont pas mesurés. |
| 13. Information | O2 toutes les identités ; O3 code h modulo 2^k, q₀ ou q post-action visibles seulement selon drapeaux, relecture h complète avec dictionnaire public, capteur p modulo 2^s. Aucune identité de monde gratuite. |
| 14. Horizon | ℓ actions restantes ; chaque mouvement/lecture décompte une action, STOP gratuit. L'absence d'un succès à cet horizon n'exclut pas un horizon plus long. |
| 15. Tolérance/incertitude | Prédicats booléens et données entières exactes, partitions catégorielles. Pas de bruit ou tolérance analogique implicite ; priori uniforme synthétique seulement pour diagnostic chance. |
| 16. Mesures | Verdict O0/O1/O2/O3, acquisition conjointe, perte/restauration, mouvements, actions, lectures, coût abstrait, compteur de calcul, taille JSON de la politique. Encodage initial et mémoire d'exécution ne sont pas confondus. |
| 17. Oracles | O0 existence statique par monde, O1 chemin par monde dans les mêmes budgets/contraintes, O2=O1 dans ce modèle déterministe à information complète (pas toujours vrai hors contrat), O2History information historique seulement, O3 toutes les politiques causales admissibles. Chance optimum de succès moyen sous prior déterminé ; UNKNOWN computationnel distinct. |
| 18. Protocoles | Référence historique, contre-oracle indépendant Python, témoins à la main, mutations, contrôles de validité d'entrée et séparation des familles de génération. |
| 19. Contrôles | Succès et échecs dans tous les niveaux, budget insuffisant, historique caché, capteur non discriminant, trace physique observable, perte temporaire, erreur de quantificateur, erreur de chance ou de plafonnement. |
| 20. Qualification/invalidation | Zéro divergence dans les oracles et contrôles exacts exécutés ; toute erreur de verdict, politique violant un budget, ancien état initial non satisfait ou transition hors contrat invalide l'usage. Entrée invalide ≠ NO/UNKNOWN. Modèle réel, grands systèmes, autres politiques aléatoires ou mémoire contrôleur strictement bornée restent non qualifiés. |

Réserver la lettre b à l'agencité, aucun rôle ni métrique ad hoc introduite.

## 3. Quantificateurs, causes et mémoire

Pour un contrat fixé et un groupe initial de mondes B indiscernables, O3 est vrai s'il existe une politique π déterministe causale telle que **pour chaque monde de B**, la trajectoire induite respecte les contraintes, les budgets et le STOP conjoint. Si le groupe se divise en observations après une action, une même action doit être autorisée avant la division et **toutes** les branches doivent permettre le succès ; on ne peut ni choisir l'action après avoir appris gratuitement le monde, ni exclure un monde interdit du quantificateur.

O1 calcule le quantificateur inversé : pour chaque monde connu, il existe une trajectoire. Cela ne suffit pas à O3. O0 ignore l'initialisation et les transformations. Dans ce modèle déterministe, politique à identité complète O2=O1 (avec les mêmes contraintes). Un O0 négatif empêche le succès statique ; un O1/O2 négatif avec O0 positif identifie une obstruction de trajectoire dans ce contrat de budget/horizon/sûreté ; un O2 positif mais O3 négatif révèle une insuffisance de l'information autorisée ou du budget d'accès à cette information. Un mécanisme particulier qui échoue alors que O3 est vrai est un échec de ce mécanisme sous le contrat, non un verdict d'impossibilité pour toutes les politiques. Si plusieurs niveaux sont négatifs, ne pas attribuer l'échec à une cause unique sans contrôles.

**Correction de portée essentielle :** k désigne le code historique prescrit h modulo 2^k au départ ; son insuffisance ne constitue pas un théorème sur tous les encodages de k bits. Le contrôleur A4 historique utilise un arbre de décision à rappel parfait, conservant gratuitement les observations au sens du modèle (coûts d'exploitation et mémoire d'exécution non bornés par k). La relecture de h accède à un identifiant et un dictionnaire public connu, non à un compte général gratuit de toute l'information des tâches. Un état physique visible peut révéler h : le même objet sans visibilité n'est pas équivalent à un objet observé. Le nombre de q, des paramètres ou des cablages n'est pas une quantité physique de bits.

Contre-exemple indépendant exact : quatre historiques h=0,1,2,3, action requise floor(h/2). Le code modulo 2 a un meilleur score 2/4 ; le code floor(h/2), également sur un bit, permet 4/4. Les 16 encodages binaires ont été énumérés, exactement deux (échange des noms de symbole) garantissent le succès. **Échec avec un code imposé ≠ impossibilité avec tout code de même taille.** L'optimisation de tous les codes est effectuée seulement dans ce jouet ; le moteur avancé reste un oracle pour encodage fixé, non un solveur général de mémoire bornée.

Le diagnostic chance maximise les mondes réussis avec prior uniforme dans le groupe initial, même si des actions invalides font échouer certains mondes (ils restent au dénominateur). Maximiser l'espérance moyenne, maximiser la probabilité du pire monde et garantir le succès certain sont trois contrats. Le premier maximum déterministe suffit pour une espérance finie sous un prior fixé, car une randomisation mélange des politiques déterministes. En revanche, une randomisation peut améliorer le pire-monde sans garantir la réussite certaine. Avec deux historiques et une décision finale sans information, moyenne uniforme optimale 1/2, minimax randomisé 1/2 (pile ou face), mais aucune politique robuste ; sous prior (3/4,1/4), moyenne optimale 3/4. Cela ne qualifie pas un oracle général minimax probabiliste.

Le plafond logique de calcul de `boundedOracle` est un plafond de visites non résolues/mémo-manquantes ; il ne mesure pas forcément des états distincts lorsque UNKNOWN est revisité. Il demeure sound : YES/NO exigent une preuve complète ; UNKNOWN signifie calcul interrompu. Aucun NO n'est tiré d'un solveur empirique ni d'une ressource de calcul épuisée.

## 4. Niveau 1 : expérience de pensée

Une boîte comporte deux couvercles. Une consigne privée désigne celui qui doit rester fermé ; les deux sont fermés initialement, donc A est acquise quelle que soit la consigne. La nouvelle demande B exige d'ouvrir exactement un couvercle en une action irréversible. L'opérateur ne voit aucun indice de la consigne. Il peut toujours ouvrir l'un des deux, mais ne peut garantir A+B dans les deux mondes.

Avec consigne accessible, les deux mondes sont faisables ; avec un symbole distinguant gauche/droite ou une marque physiquement visible, une décision conservatrice existe. Si le couvercle qu'il faudrait ouvrir est bloqué, l'information complète ne résout pas l'entrave matérielle. Si l'opérateur ignore volontairement sa consigne connue et prend toujours la même action, c'est un échec de règle malgré O3 vrai. Ces issues sont obtenues **par construction** : elles calibrent et réfutent les mauvaises classifications, pas une hypothèse universelle.

## 5. Niveau 2 : protocole élémentaire accessible (proposé, pas réalisé physiquement)

Matériel : deux enveloppes à rabat ou deux boîtes en carton, quatre cartes de consigne dont deux par côté, papier, crayon, deux jetons si besoin, une pince pour bloquer le rabat, grille de résultats. Un arbitre présente une carte prise dans un ordre fixé avant la série, la dissimule ensuite ; il note l'action et la consigne. Pour ne pas induire une fuite, le côté de carte, les inscriptions et les marques visibles sont identiques sauf indication autorisée. Un essai n'est pas suivi d'un retour avant la décision suivante du même contrat. Réinitialiser les boîtes entre essais.

1. Contrôle opaque : aucune note, aucune relecture, aucune observation de la carte après dissimulation, une décision. Énumérer les deux histoires et les deux décisions ; aucun choix commun ne garantit A+B.
2. Contrôle information : autoriser une note d'un bit écrit avant dissimulation ou un jeton sur l'un des deux emplacements ; même support, même exigence. Énumérer les deux codes et les deux actions, vérifier réussite.
3. Trace physique : autoriser une marque sur l'état initial visible ; vérifier que la marque est bien lisible. Masquer la marque sans changer la mécanique ; ce sont deux contrats d'information différents.
4. Relecture : permettre de demander la carte contre un jeton et une action, puis décider. Comparer horizon de 1 vs 2, budget abstrait 1 vs 2, avec mouvement coûtant 1. Une observation indépendante d'un mode matériel ne renseigne pas nécessairement la consigne.
5. Mémoire inter-étape : montrer la carte après relecture, la dissimuler, action finale après extinction des autres indices. Avec seulement K états de stockage autorisés, tests K=1,2. Le sujet humain ne peut pas être certifié « sans mémoire » par simple demande d'oublier ; utiliser un protocole papier formel où l'arbitre n'autorise à lire que le symbole stocké, ou exécuter le programme exhaustif. Cette nuance est indispensable pour ne pas confondre expérience humaine et modèle.
6. Obstruction : pince bloque le côté requis dans un monde, avec consigne accessible. Vérifier qu'aucune action admissible ne permet A+B dans ce monde, et que l'enlèvement de la pince change le contrat.
7. Mécanisme : forcer la règle « toujours laisser le côté gauche fermé » malgré consigne accessible ; comparer à la règle adaptée. Un échec ne réfute pas O3.
8. Contrôle neutre : une exigence ancienne ne distinguant aucun des deux couvercles autorise les deux actions ; la mémoire ne change alors pas la faisabilité conjointe.

Reporter séparément histoire, mode de blocage, action, A satisfaite initialement/terminalement, B acquise, résultat conjoint, observations, nombre d'actions et jetons. À budget identique, comparer les mêmes mondes ; si des essais sont manqués, les déclarer. Pour une fréquence empirique, tirer au hasard parmi les cartes et déclarer le nombre d'essais ; ce n'est pas un certificat universel. Distinguer les coûts abstraits de la mécanique réelle. Aucun résultat de laboratoire matériel n'a été produit ici.

## 6. Niveau 3 : reproduction et indépendance computationnelle

### 6.1 Méthode

La source historique utilise une récurrence exacte AND/OR sur un ensemble de mondes, et un contrôleur indépendant par compatibilité de traces. Notre vérification Python `audit_a4.py` ne réutilise pas la récursion d'ensembles de croyances ; elle reconstruit les générateurs à partir des graines, énumère les traces concrètes de succès dans chaque monde, représente chaque trace comme une fonction partielle associante « histoire observable complète → action », et assemble les fonctions partielles compatibles. L'ordre des mondes est choisi par nombre de traces pour réduire le calcul (ne change pas le quantificateur).

Toute combinaison compatible définit une politique déterministe : l'union des affectations impose une action unique à chaque histoire observable. Réciproquement, une politique fournit de telles traces pour les mondes où elle réussit. Pour la chance, l'algorithme cherche le plus grand sous-ensemble de mondes dont on peut combiner les traces ; le dénominateur reste la taille du groupe initial. Les budgets, observations et STOP sont reconstruits indépendamment. Cette vérification partage nécessairement les tables du contrat, pas le code JS des transitions ni des croyances. Elle ne prouve pas la pertinence des tables pour un système réel. Les témoins simples vérifient ces conventions sans dépendre des données générées.

L'interface de vérification valide les dimensions, prédicats, indices, état initial, coûts entiers strictement positifs, flags et budgets entiers non négatifs, largeur de code dans la plage déclarée du moteur. Sept mutations d'entrées invalides sont rejetées explicitement. L'erreur de format n'est pas NO, et la correction ne modifie pas le moteur historique : les données de référence sont valides, mais l'extension du banc doit faire passer les nouvelles tables par ce garde. Les très grands modèles peuvent dépasser la faisabilité de calcul, même avec format valide ; utiliser limites et UNKNOWN et ne promettre pas une exécution efficace.

### 6.2 Résultats réellement exécutés

- Réexécution native propre via stdin du fichier historique exact : Node 24.24.0 ; Python 3.12.16, sans installation ni fichiers temporaires. Synthèse 590 essais, 8 626 comparaisons de groupes, 946 chances, 4 256 mondes sur politiques vérifiées, 35 705 traces. 1 216 verdicts de calcul plafonné : YES 29, NO 521, UNKNOWN 666.
- Vérification JSON V8 : les cinq sections brutes historiques (analytic, factorial, generated, heldout, computeCutoffs) exactement égales après lecture JSON ; voir `replay-equality.json`. Pas de copie redondante des sorties historiques.
- Contre-oracle Python : 590 contrats, 8 626 groupes, 946 optimisations de chance, 1 216 verdicts plafonnés vérifiés ; 167 828 préfixes concrets, 35 705 traces réussies, 23 913 essais d'affectation et 21 636 appels de recherche de combinaison. Zéro divergence. Les compteurs de cet audit sont distincts des compteurs du moteur, et incluent séparément les petits témoins après la synthèse de la campagne.
- Énumération sur deux couvercles : K=1 symbole, 0 politiques garantissantes sur 2 ; K=2 symboles, 2 politiques garantissantes sur 16 (relabelage symétrique). Le bit est la capacité de distinction inter-étape dans ce jouet, pas la mémoire d'exécution d'A4 avancé.
- Relecture : avec budget et horizon suffisants, 2/2 mondes réussissent ; sans information, avec budget/horizon insuffisant, ou avec sondage matériel non discriminant, au plus 1/2. Contrôle material bloqué négatif sous information complète, règle fixe négative malgré existence d'une politique.
- Quatre historiques : encodage arbitraire d'un bit optimisé exhaustivement, 2 codes garantissants sur 16, modulo imposé au plus 2/4.
- L'ancien programme `temoins-accessibles/experiences_A.py` exécuté à part avec Python 3.12.16 : assertions des expériences A1–A4 et circuit idéal toutes réussies. Celui-ci n'est pas une expérience matérielle.

La synthèse et les résultats bruts nouveaux sont `audit-results.json` et `mutation-results.json`. Les graines historiques et groupes de confirmation sont conservés ; aucun reparamétrage ni sélection par résultats. Les 32 modèles de confirmation diffèrent par graines mais pas par substrat du générateur ; ils ne justifient aucune généralisation à d'autres familles physiques. La distribution de succès est celle de modèles synthétiques, pas une estimation de fréquence naturelle.

### 6.3 Mutations du véritable moteur historique (in-memory)

Les 9 erreurs introduites séparément sont toutes détectées par les contrôles sémantiques : AND→OR ; budget ignoré ; fuite d'identité historique ; dénominateur chance réduit ; UNKNOWN changé en NO ; sûreté continue ignorée ; précision du capteur matériel ignorée ; observation du mouvement caché divulguée ; STOP ne vérifie que la nouvelle fonction. Baseline réussie, aucune erreur de syntaxe comptée comme détection. Voir `mutations-a4.mjs` et la sortie. Ces mutations n'ont jamais modifié les fichiers originaux.

### 6.4 Reproduction

Depuis le dossier de ce rapport, sans dépendance :

```sh
node ../../dot/A4-information-memoire/a4-causal-oracle.mjs | python3 audit_a4.py
node mutations-a4.mjs < ../../dot/A4-information-memoire/a4-causal-oracle.mjs
python3 ../../temoins-accessibles/experiences_A.py
```

Les deux premières commandes reproduisent les sorties de qualification correspondantes. Node ≥18, Python ≥3.9 recommandés. Exécution actuelle par stdin dans environnement cloud, aucune mesure de coût de fonctionnement matériel. Les durées observées restent spécifiques à cet environnement et non des benchmarks. La commande de comparaison des sorties historiques peut être composée avec la lecture de chaque clé JSON ; aucune nouvelle version GitHub du moteur n'est nécessaire.

## 7. Niveau 4 et transférabilité

Non applicable pour le modèle A4 abstrait en l'absence de mesures et de modèle constitutif. Le substrat papier/carton du protocole minimal est matériel accessible, mais pas encore testé physiquement. Mathématiques, logiciel et procédures organisationnelles peuvent réaliser exactement des automates et cartes de consigne ; un réseau résistif ou mécanique réel ne saurait être réduit à ces tables sans mesure de l'état, dynamique, tolérances, transitions, observations et coûts. La mémoire disponible dans un objet physique exige une définition de l'encodage et du canal de lecture. Pas d'assimilation de nombres de paramètres/secteurs à des bits.

## 8. Registre des corrections et qualification

| Sujet | Décision |
|---|---|
| O3 causale et budgets | Validés sur la famille finie ; indépendance Python et mutations. |
| O2=O1 | Maintenir uniquement dans le contrat déterministe à état connu. |
| Chance | Validée moyenne uniforme exacte ; ne qualifie ni sûreté probabiliste générale ni minimax aléatoire. |
| Initialisation/mémoire | Validées partitions fixées ; restriction explicite : initial tag ≠ mémoire totale, modulo ≠ encodage optimum ; contre-exemple exact ajouté. |
| Modèles invalides | Garde ajouté dans l'audit indépendant, à utiliser avant toute nouvelle table ; invalide ≠ impossible. |
| UNKNOWN | Vérifié sur plafonds, précision corrigée sur le compteur de visites, aucune conversion automatique en NO. |
| Ancienne capacité | Déjà acquise initialement ; contrôle d'entrée et témoin corrigé. |
| Matériel réel | Non qualifié / non réalisé, aucune consommation énergétique extrapolée. |

**Aptitude pour engager ultérieurement la Recherche A : oui comme oracle et banc contradictoire dans ce périmètre précis.** Il permet de distinguer obstruction de trajet, information inaccessible, coût/temps d'accès et défaillance de règle, ainsi que de construire des contre-exemples lorsque l'information ne change rien. Il ne dispense pas d'un nouveau contrat et d'un oracle approprié pour les investigations générales sur la mémoire du contrôleur strictement bornée ou les substrats physiques. 
