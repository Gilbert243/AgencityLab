# A4 — Information, mémoire et accumulation : oracle fini de politiques causales

**Direction scientifique : Ir Gilbert BEMWIZ. Qualification instrumentale, non recherche originale.** 
Base : commit 34cc10da99059ce4549661e7a1f9cb4215514816, programme et arbitrage §A. 
M-SLAB exclu. Aucun modèle mécanique, électrique ou biologique expérimenté physiquement dans A4.

## 1. Contrat scientifique (périmètre modélisé)
1. **Phénomène :** des acquisitions conjointement réalisables peuvent être empêchées par un chemin inadmissible ou par l'impossibilité informationnelle d'en choisir un.
2. **Question :** après connaissance des ressources et du modèle, quel supplément d'information permet une politique causale conservatrice, par opposition à la simple existence d'un chemin ?
3. **Système :** monde discret composé d'un identifiant historique h, d'un mode matériel p et d'un état de configuration q. Les capacités acquises sont représentées par des prédicats binaires, pas des scores énergétiques. Le mode p et l'identifiant h sont fixes durant l'expérience. q change avec les transformations ; il peut encoder une trace historique observable.
4. **État initial :** un état q₀(h,p) dans un ensemble fini Q ; chaque monde commence avec les anciennes capacités satisfaites. Tout modèle est connu de l'oracle, sauf l'identité du monde courant sous information partielle. Les générateurs couvrent toutes les combinaisons h,p prescrites.
5. **Capacité :** prédicat de satisfaction fonctionnelle. old[h][q] agrège la satisfaction de toutes les anciennes exigences ; goal[p][q] décrit la satisfaction de la demande nouvelle dans le support p.
6. **Tâches :** contraintes anciennes et une demande nouvelle. L'objectif est leur satisfaction conjointe à la fin ; pas d'objectif continu de performance intermédiaire.
7. **Transformations :** q' = fₚ(q,a), donnée par une table ; −1 signifie tentative matériellement interdite, jamais un capteur gratuit. Les actions admissibles sont les mouvements et, sous contrat, les sondages.
8. **Lois :** graphe de transitions déterministe construit ; aucun bilan énergétique ou loi constitutive physique imposée. Les graphes sont cohérents par définition et ne sont pas une simulation de Kirchhoff, de fatigue ou d'élasticité.
9. **Commande :** choix d'actions causal, déterministe pour la garantie uniforme (le choix probabiliste n'élargit pas les politiques à garantie certaine pour cette classe finie). La commande peut être différente après observations distinctes, jamais avant.
10. **Information :** code historique initial h modulo 2^k, k bits autorisés ; q initial éventuellement observable, retour de q après mouvement éventuellement observable ; lecture historique donne h ; capteur matériel donne p modulo 2^s. La précision est catégorielle, pas un bruit analogique. L'identité h désigne le jeu d'anciennes tâches ; sa révélation est donc équivalente à l'accès à ce jeu avec la table publique. Ne pas assimiler nombre de paramètres physiques et bits d'information. Pas d'oracle caché.
11. **Ressources :** horizon d'actions, budget de coût abstrait dans une unité homogène choisie, plafond de lectures historiques, plafond de lectures matérielles ; comptés séparément. Coûts positifs déclarés, indépendants du monde : coût de mouvement, accès au dossier historique et sondage. Pas d'addition secondes/énergie/bits.
12. **Contraintes :** transitions invalides ; satisfaction ancienne pendant toutes les transformations (contrat continu), ou seulement initialement et terminalement (contrat terminal). La table peut inclure verrouillage et chemin sans retour ; ici aucun matériau réel calibré.
13. **Horizon :** finite, chaque action consomme un pas. STOP ne coûte rien et doit satisfaire toutes les tâches dans tous les mondes pour une certification uniforme.
14. **Tolérances :** prédicats stricts booléens, arithmétique entière exacte dans les plages utilisées ; aucun seuil de bruit. Une partition de lecture grossière n'est pas une erreur métrologique.
15. **Variables :** indépendantes : h,p, code k, observations permises, s, budgets et conservation ; dépendantes : verdicts O0,O1,O2,O3, trajectoires, coûts et restaurations ; contrôlées : modèle, jeu initial de mondes, horizon, coût matériel abstrait, même convention de résultat.
16. **Conservation :** continue = chaque sommet de la trajectoire respecte old ; terminale = old exigé initialement et à STOP. Les courbes continues entre sommets ne sont pas modélisées. 
17. **Restauration :** une perte transitoire est comptée séparément dans le contrat terminal ; STOP vérifie sa restauration et l'acquisition nouvelle.
18. **Hypothèses :** H2 obstruction de chemin ; H4 insuffisance informationnelle ; H0 techniques classiques suffisantes pour ces graphes. H1/H5 peuvent être testées sur modèles nouveaux dans une campagne future ; aucune preuve d'originalité ou généralisation à la physique.
19. **Critères :** double oracle exact concordant, relecture des politiques sur chaque monde, contrôles analytiques, monotonie d'information, pas de faux verdict sous plafond de calcul.
20. **Limites :** taille finie, transitions déterministes, modes matériels fixes, acquisition d'une demande, pas de probabilités réelles, précision catégorielle, représentation de mémoire historique fixée par l'utilisateur et non optimisée. La mémoire requise par l'oracle et celle du système apprenant sont distinctes ; les politiques peuvent conserver les observations reçues pendant l'acquisition sans plafond de bits supplémentaire. Un contrat de compression en ligne du contrôleur exigerait un autre modèle ; aucun résultat présenté ne l'impose.

## 2. Oracles et preuve de référence
O0 vérifie par énumération que pour chaque (h,p) il existe une configuration q satisfaisant old et goal, ignorant chemins et coûts d'accès. 
O1 vérifie par oracle exact sur singleton de monde l'existence d'un chemin à budget donné. Les variantes **O1Terminal/O1Continuous** sont exécutées toutes deux pour chaque essai. O2 full info est l'égalité O2=O1 dans ce modèle déterministe une fois tous les identifiants pertinents connus et règles de commande libérées. Ne pas en déduire une équivalence avec un mécanisme d'apprentissage particulier.
O2History est un niveau diagnostique supplémentaire (ancienne tâche connue, mode matériel encore caché) : il n'est **pas** l'O2 de la mission. O3 utilise les partitions autorisées, les observations ultérieures causales et les coûts explicites.
 
La récurrence de l'oracle mémorise un ensemble de mondes compatibles où chaque monde porte son état physique courant. Avec horizon ℓ, budget C, quotas de lectures U,V :
- V(S,ℓ,C,U,V)=vrai si tous les mondes de S satisfont old et goal ;
- sinon faux si ℓ=0 ;
- sinon vrai s'il existe une action valide dans tous les mondes, respectant coûts et quotas, et si toutes ses branches d'observations distinctes donnent V(S',ℓ−1,C−c,U',V')=vrai.
La relation de transition est exacte ; preuve par induction sur ℓ : une politique doit commencer par la même action pour les états observationnellement indiscernables, puis peut brancher seulement après une observation. Réciproquement, assembler les sous-politiques de toutes les branches réussies produit une politique valide. Faux est une non-atteignabilité certifiée dans ce modèle, pas un échec heuristique.
 
Contre-oracle indépendant : pour chaque monde concret, énumérer ses traces réussies jusqu'à STOP ; chercher une trace par monde telle que toutes les paires partagent leurs actions avant divergence des observations. La compatibilité par paires suffit : pour chaque préfixe d'observation commun, l'action est unique. Les traces assemblées construisent une politique et une politique induit des traces compatibles. Cette vérification n'utilise pas la transition des ensembles de mondes. En revanche, les deux oracles partagent les tables et conventions ; une erreur de modélisation commune demeure possible.
 
La recherche exacte est potentiellement exponentielle : pour W mondes et |Q| états, au plus (|Q|+1)^W−1 ensembles non vides de mondes portant un état, multipliés par les valeurs possibles des budgets et de l'horizon. Le moteur vise de petites instances de référence, pas une économie de calcul pour grands systèmes.
 
**Garantie probabiliste distincte :** diagnostic chanceOracle. Sous prior uniforme artificiel sur les mondes explicitement énumérés, maximiser le nombre de mondes réussis ; une action interdite/unsafe est un échec sur cette branche, jamais retirée du dénominateur. Le STOP peut échouer sur certains mondes. Le maximum est calculé exactement par récurrence somme des succès des branches puis maximum sur les actions. Ce diagnostic autorise des échecs et n'est pas une garantie de sécurité. Un maximum égal à tous les mondes équivaut à O3 robuste dans cette classe déterministe. Pas de prior empirique, pas d'incertitude sur les transitions. Aucun résultat probabiliste généralisé.
 
**Budget de calcul :** boundedOracle réalise une recherche tri-valuée avec plafond de nouveaux états visités. YES/NO exigent preuve complète ; UNKNOWN lorsque le plafond empêche le verdict. Le réduire ne modifie ni les contraintes physiques ni les budgets de l'agent. Les compteurs d'opérations ne sont ni secondes ni joules.

## 3. Qualification exécutée
Script JavaScript sans dépendance, compatible Node ES module. Exécuté effectivement dans moteur V8 Code Mode ; exécution Node native non revendiquée par cet agent. 
Commande de reproduction : `node a4-causal-oracle.mjs > a4-results.json`. Sortie complète, mêmes résultats avec seed fixés. Pour reproduire les fichiers séparés : lire le JSON et écrire les clés analytic, factorial, generated, heldout, computeCutoffs ; synthèse = totals, summary, contract, policyRepresentation et facteur factorialModel. 
Les essais générés utilisent xorshift32 : 64 modèles seeds 1001+997z, et 32 modèles de confirmation distincts 90001+997z, quatre contrats informationnels par modèle. H∈{2,4}, P∈{2,3}, |Q|∈{4,5,6}, actions∈{2,3}, horizon 2..4. Aucun filtrage sur le succès ni calibration ; le jeu de confirmation diffère par graines, pas par substrat. Les tables sont abstraites et ne représentent pas une distribution naturelle.
 
Les 14 contrôles analytiques comprennent :
- chemin avec perte transitoire : O0 vrai, O1 continu faux, O1 terminal vrai (seul le contrat terminal est physiquement accessible) ;
- ancienne tâche cachée : politique possible si l'identifiant est conservé ou réinterrogé avec budget suffisant ; sans information, chance uniforme 1/2, garantie uniforme impossible ;
- matériel caché : même ancienne tâche connue, observation du matériau nécessaire, capteur de précision nulle insuffisant ;
- observation d'un mouvement : retour de q transforme une politique impossible en garantie sans relecture ;
- trace physique initiale : h est inscrit dans q₀ et connu uniquement si observation initiale autorisée. Deux modèles d'information sur le même monde physique, aucun changement des transformations.
 
192 variantes factorielles : deux anciens types, deux modes matériels, quatre destinations, chacune identifiée par (h,p). Le mouvement coûte 1, relecture 1, capteur 2. Le contrat garantit le succès si et seulement si :
- h est connu au départ ou relecture autorisée ; 
- le capteur autorisé distingue p ;
- nombre de pas ≥ 1 + nombre de lectures nécessaires ;
- budget abstrait ≥ 1 + coût de ces lectures.
Les 192 verdicts correspondent à cette condition ; 9 garanties O3. Cela valide la construction, ce n'est pas une frontière scientifique nouvelle.
 
**Résultats:** 590 essais, 8626 comparaisons d'oracles indépendants, 35705 traces concrètes de réussite, 9670 comparaisons de compatibilité, 43030 visites mémo et 73032 essais d'action de l'oracle principal, 4256 relectures de politique sur un monde ; 946 contrôles du critère de chance, 11177 visites correspondantes. Zéro divergence constatée. 1216 recherches plafonnées, YES=29, NO=521, UNKNOWN=666, aucun faux statut définitif.
 
Motifs de synthèse (O0, O1 dans le contrat sélectionné, O2History, O3 ; O2 full info=O1) :
```json
{
  "analytic": {
    "1000": 1,
    "1100": 4,
    "1110": 3,
    "1111": 6
  },
  "factorial": {
    "1100": 176,
    "1110": 7,
    "1111": 9
  },
  "generated": {
    "1000": 64,
    "1100": 4,
    "1110": 2,
    "1111": 10,
    "0000": 176
  },
  "heldout": {
    "1000": 40,
    "1100": 4,
    "1111": 28,
    "0000": 56
  }
}
```
**Représentation du contrôleur :** 107 groupes O3 réussis, 355 nœuds et 248 arêtes après expansion de leurs arbres, 355 nœuds objets distincts dans la représentation DAG, 10 653 octets JSON ASCII au total (maximal 371 octets pour une politique). Ce sont les tailles mesurées de nos politiques construites, ni une capacité physique, ni une borne inférieure, ni la mémoire du contrôleur en cours d'exécution. Le code initial h modulo 2^k est un comparateur prescrit, pas une compression optimale des anciennes tâches. L'arbre de politique utilise la totalité des observations historiques obtenues pendant l'acquisition (perfect recall) : k ne plafonne donc pas la mémoire totale du contrôleur. Le compter, ou imposer une mémoire de commande bornée, exige un autre contrat. Les groupes réussis incluent toutes les répétitions des configurations expérimentales.

Les compteurs et états par monde se trouvent dans les sorties brutes, avec les coûts du chemin effectivement construit (pas un optimum de coût, car décision de faisabilité à budgets fixés). Le générateur et les oracles sont des instruments de vérité sur instances finies ; ne pas interpréter les fréquences comme un résultat scientifique sur systèmes physiques.
 
## 4. Contre-expertise et limites d'usage
L'exclusion de mondes après observation ne doit pas être confondue avec la suppression des mondes où une transformation échoue : l'oracle fort rejette l'action si l'un des mondes est invalide. Le diagnostic de chance porte l'échec dans le dénominateur. Une information en plus ne modifie pas la faisabilité physique ; elle peut seulement permettre de sélectionner une politique. La politique avec historique complet mais matériau inconnu est explicitement séparée de l'oracle complet. L'absence de résultat du solveur plafonné est UNKNOWN, jamais preuve d'impossibilité.
 
La mémoire de l'apprenant est un code k bits plus accès et observations ; on ne prétend pas mesurer les bits d'une réalisation physique. L'oracle peut stocker tout l'ensemble de mondes et les actions : ces coûts ne sont pas attribués à un mécanisme local de même information. Aucune mesure de temps matériel ou coût de préparation mesurée. Les coûts abstraits et plafonds de pas peuvent être changés indépendamment.
 
Pour une validation scientifique ultérieure : dériver les tables de transformations et prédicats fonctionnels d'un benchmark A1/A2 physique calibré, définir les observations effectivement réalisables, mesurer coût/temps/perturbation et leur incertitude ; vérifier les trajectoires entre sommets, élargir à familles structurées d'histoires et tâches, comparer aux politiques réellement implémentées à ressources égales ; prioriser des cas où O0 et O1 sont certifiés vrais et O3 peut être faux. Ne pas extrapoler une analogie.
 
**Antériorités :** [Bertoli, Cimatti, Roveri, Traverso, Strong planning under partial observability, Artificial Intelligence 170, 2006](https://doi.org/10.1016/j.artint.2006.01.004), résumé primaire consulté : recherche AND/OR dans l'espace des croyances et correction/complétude classiques ; [Rintanen, Complexity of Planning with Partial Observability, ICAPS 2004](https://gki.informatik.uni-freiburg.de/papers/rintanen-icaps04.pdf), passages primaires sur croyances et complexité consultés. Ces résultats sont des références de modèle, pas nos découvertes. Références d'apprentissage continu et des réseaux physiques du registre au commit 34cc10d : réutiliser sans rouvrir leur qualification. L'oracle A4 n'est pas une reproduction d'un apprentissage physique et ne revendique aucune borne informationnelle nouvelle.
 
**Verdict :** A4 implémenté, exécuté et qualifié informatiquement pour la famille finie annoncée ; utilisable comme instrument de contrôle contradictoire. Validation croisée avec les autres laboratoires, validation matérielle et enquête scientifique originale restent à conduire sous contrat distinct.
