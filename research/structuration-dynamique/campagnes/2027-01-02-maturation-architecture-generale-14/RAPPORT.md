# Maturation de l'architecture générale — synthèse 14, passage de qualification

Direction scientifique : Ir Gilbert BEMWIZ. 2 janvier 2027.
Base : campagne 13, commit 005cf96f57e34a57bf9b056bdc6e68370fb81b98. Continuité : plan de particularisation et référentiel FA01–FA32 de 09 (8189371b76c78bbb6fb4c4649e4d83672e283b61). Cette note est une maturation effective, non une nouvelle loi et non une modification des formules historiques.

## 1. Construction : architecture de réalisation à sections contextuelles

Le span de la campagne 13 est nécessaire, mais ne conserve pas nécessairement les réponses que **la même organisation** peut produire dans plusieurs situations. Il faut distinguer trois structures, sans supposer une géométrie métrique universelle.

- S : conteneur matériel et ses configurations Is, ressources, interfaces, histoire de préparation et frontière. Les constituants peuvent changer.
- A : structure des réalisations de Iint, Ipot, Icaus. Un rôle n'est pas un substrat indépendant ; deux rôles peuvent se superposer. Une organisation de transformation peut être naturelle, artificielle ou hybride, sans intelligence ni intention. b désigne la capacité à participer à la structuration de sa propre dynamique et non Icaus ; b_mec, b_th, b_em restent distinctes.
- E : structure des histoires effectives réalisables, avec géométries propres à mécanique, thermodynamique, EM. L'information effective arrive en aval des mécanismes, puis peut rétroagir dans le cycle suivant. Le calcul historique de b depuis E reste une inférence, non une cause.

Fixons un contrat s (constitution, interface, conditions initiales, horizon, lois et moyens) et un ensemble D de situations externes. Chaque d n'est pas nécessairement accessible : la carte de disponibilité h_t(d) et les configurations internes réalisables jusqu'à t définissent ce qu'un mécanisme peut utiliser lors de son exercice.

Soit Π_s une famille de mécanismes ou règles **physiquement réalisables**, éventuellement passive ou singleton ; ce n'est pas une hypothèse de calcul symbolique ni de liberté arbitraire. Un élément π contient la règle entière et son domaine de réponse, pas un acte omniscient choisi après coup ; ses actions doivent être compatibles avec l'information accessible. Soit E_s l'espace des histoires physiques complètes ou des projections déclarées. Pour chaque π, associons sa feuille de réalisation

    R_s(π) = { (d,e) : e est une histoire possible sous s,d,π } ⊂ D × E_s.

Pour les garanties ci-dessous, exiger R_s(π) non vide dans chaque fibre d ; une extinction, un blocage ou un échec doivent être explicitement représentés, non supprimés. Si une règle a une réalisation non déterministe, toutes ses réalisations admissibles comptent. L'objet naturel à ce stade est la famille de feuilles étiquetées, avec restriction, prolongement temporel et compatibilité des interfaces, et non seulement leur union.

    X_s = (Π_s, D, E_s, π ↦ R_s(π), raccords et prolongements admissibles).

Le conteneur héberge les mécanismes et leurs témoins, il ne les cause pas universellement. Les mécanismes articulent l'interne, l'accès au potentiel et la configuration agissante. Les lois et le témoin réalisé donnent l'histoire effective. En particulier X_s ne définit pas b par Π_s, par sa cardinalité ni par une mesure de volume.

Restriction sur un sous-ensemble de contextes : d'abord décider si le contrat change (information/moyens), sinon intersecter chaque feuille avec D'×E_s ; pour une projection effective p, appliquer id_D×p à chaque feuille. Le passage vers un autre conteneur exige un transport des mécanismes, des témoins et des interfaces, pas seulement des coordonnées. Les prolongements temporels raccordent des segments **si** le même état de continuation (incluant mémoire, ressources restantes et interfaces nécessaires) les autorise ; concaténer librement leurs projections est en général incorrect. Cette architecture conditionnelle prolonge la catégorie de processus de 13, sans la remplacer par un formalisme métrique.

## 2. Deux réductions différentes, une forme canonique et un théorème de composition

Sur Z = D×E_s, définissons deux objets dérivés :

    P_s = ∪_{π∈Π_s} R_s(π)
    G_s = { G⊂Z : ∃π∈Π_s, R_s(π) ⊂ G }.

P décrit ce qui **peut se produire**. G décrit tous les objectifs (ensembles d'histoires) qu'au moins une règle admissible garantit pour tous les contextes et réalisations. Aucun objectif, intention ou conscience n'est présupposé : les objectifs sont des questions de l'observateur. Ils peuvent être de maintien, de transformation ou de trajectoire. La comparaison dépend du contrat. Ici les deux quantifications ne sont pas interchangeables. La famille de feuilles distingue un exercice particulier aussi bien qu'un ensemble de possibilités d'exercice ; les deux réductions ne prétendent pas conserver l'intégralité de X.

**Théorème 14.1 (forme canonique finie).** Si la famille des feuilles distinctes est finie, l'antichaîne M_s = min_{⊂}{R_s(π)} des feuilles minimales détermine exactement G_s. Deux familles ont les mêmes garanties pour tous les objectifs G⊂Z si et seulement si elles ont la même antichaîne. Pour conserver en outre les possibilités, garder (P_s,M_s) ; M_s ne suffit pas (ex. feuilles {x} et {x,y}, contre la seule feuille {x}). Ce couple est complet pour les deux classes de questions déclarées, pas pour les causes, les coûts, les probabilités ou la composition physique arbitraire.

Preuve : toute feuille contient une feuille minimale dans la famille finie. Ainsi G∈G_s ssi il contient un élément de M_s. Les éléments minimaux de G_s coïncident avec M_s ; d'où unicité et équivalence. L'union P_s est déterminée par les objectifs de possibilité singleton. Hors du fini, utiliser directement l'ensemble supérieur G_s ; une antichaîne minimale peut ne pas exister.

**Théorème 14.2 (composition indépendante).** Pour deux conteneurs sans contrainte de raccord supplémentaire, états/contextes indépendants, mécanismes réalisables quelconques par paire et produits de toutes les réalisations, les feuilles globales sont R_1×R_2 (identification canonique des contextes et sorties). Alors

    P_12 = P_1 × P_2
    M_12 = { F×H : F∈M_1, H∈M_2 }.

Preuve : la première identité distribue les unions. Les feuilles sont non vides ; F×H⊂F'×H' ssi F⊂F' et H⊂H'. Les minima se factorisent. L'opération est associative à l'isomorphie de réindexation près sur les produits indépendants. Un budget commun peut empêcher cette indépendance. Si des coûts scalaires de même unité sont additifs, non négatifs, et séparément fixés par les règles, les familles budgétaires se composent par l'union sur toutes allocations admissibles c_1+c_2≤C des produits de familles à coûts c_1,c_2 ; aucune addition de grandeurs incompatibles.

**Limite :** même (P,M) ne permet pas de supprimer des interfaces cachées avant un raccord. Exemple : deux modules offrent chacun le même résultat visible x, mais le premier ne fonctionne qu'avec un port caché 0, le second qu'avec un port caché 1 ; avec la contrainte d'égalité du port ils ne sont pas raccordables. Une autre réalisation du second avec port 0 est raccordable. Avant le raccord les réductions visibles sont identiques. Le test de compatibilité doit porter sur les feuilles non projetées et témoins, puis seulement être réduit. Une intersection vide ne peut pas être comptée comme garantie. De même un appariement de réalisations scénario par scénario ne suffit pas à construire une règle commune admissible. Le quotient commun de 13 est retrouvé **au niveau de la relation d'incidence linéaire** lorsque ses hypothèses valent ; il ne déduit pas la famille de feuilles, car l'union perd les étiquettes de mécanisme.

Cette construction fournit une géométrie d'ordre des réalisations (inclusion de feuilles et de garanties), avec opérations caractérisées. Elle est distincte d'une métrique, d'un espace des phases et d'une géométrie de b. Elle s'articule avec ces derniers plutôt que de les abolir. Un changement bijectif des coordonnées effectives transportant les histoires, contrats et feuilles conserve l'ordre et commute avec min et union. Pas de conservation de cette structure sous une projection non injective en général.

## 3. Épreuve physique triple : actionneur électromécanique et thermique

Modèle macroscopique concentré, sans métabolisme, sur vingt secondes. Un actionneur linéaire avec coefficient k=1 N/A (réciproquement V/(m/s)), masse m=1 kg, inductance L=1 H, résistance R=1 Ω, frottement visqueux d_v=1 N·s/m, capacité thermique C_th=1 J/K et conductance h=1 W/K. Charge constante f∈{0,1} N. Température ambiante 300 K. Le frottement visqueux et la résistance dissipent dans le même volume thermique. Constitution inchangée ; V,n constants ; U désigne ici l'énergie interne **relative** à 300 K. Champs EM réduits par le modèle de circuit (courant i, tension u, flux lié Li et champ de bobine proportionnel au courant pour géométrie linéaire fixée) ; ceci ne constitue pas une résolution spatiale complète de Maxwell.

    q̇ = v
    m v̇ = k i − d_v v − f
    L i̇ = u − R i − k v
    U̇ = R i² + d_v v² − h U/C_th
    u = R r + k v, r∈{1,2} A

Tous les coefficients ont leurs unités physiques explicites ; les calculs numériques prennent les valeurs 1 dans ces unités. Conditions initiales identiques : q=v=i=U=0. Le régulateur de tension compense la force contre-électromotrice en mesurant v ; les deux organisations disposent de ce même retour. Seule diffère la possibilité de connaître f au moment de sélectionner la consigne constante r, à t=0 ; aucun changement ultérieur de r n'est autorisé par ce contrat. L'autre organisation n'est pas dépourvue de computation. Pour une consigne et une charge données, les lois et l'évolution sont strictement identiques dans les deux organisations.

Bilan exact, déduit des équations :
    H = m v²/2 + L i²/2 + U,
    Ḣ = u i − f v − h U/C_th.
La chaleur produite n'est pas ajoutée une seconde fois comme perte d'énergie globale. La cible d'observation à t=20 s est v≥0,95 m/s, U≤5,1 J, i≤2,1 A.

En régime limite : i=r, v=(kr−f)/d_v, U=C_th(Rr²+d_v v²)/h. Les quatre régimes vérifient le tableau suivant ; l'exécution RK4 avec pas 0,1, 0,05, 0,025 s part du même état initial et vérifie les mêmes verdicts à t=20.

| Charge f (N) | Consigne r (A) | v (m/s) approx. | T (K) approx. | i (A) approx. | Objectif |
|---:|---:|---:|---:|---:|---|
|0|1|1|302|1|Oui|
|0|2|2|308|2|Non|
|1|1|0|301|1|Non|
|1|2|1|305|2|Oui|

Les feuilles pour les règles constantes sont les deux fonctions (1,1),(2,2) de la charge vers la consigne. Avec accès préalable à la charge, les quatre fonctions (1,1),(1,2),(2,1),(2,2) sont réalisables par hypothèse. Dans les deux cas P est exactement le même ensemble de quatre histoires étiquetées (déterminisme des ODE). Mais une seule règle dans la deuxième famille garantit la cible, (1,2), contre aucune dans la première. Le résultat est un contraste structurel et non un changement de lois. Le modèle numérique ne comptabilise pas le coût d'un capteur et de la décision, de sorte qu'il ne prouve aucun avantage à coûts totaux égaux. Si on autorise une observation ultérieure et une adaptation de r, il faut redéfinir les feuilles ; le contre-exemple ne prétend pas couvrir ce cas.

La structure effective commune se restreint aux sept territoires par les projections sur (q,v), (U,V,n), les observables EM réduites, leurs trois paires et le triple. Pour tout objectif G portant seulement sur une projection p, la garantie dans le modèle complet équivaut à la garantie de G dans la famille des feuilles projetées (préimage universelle) ; même fait pour la possibilité. Cela valide une réduction pour ces questions, mais ne permet pas de recombiner les projections pour reconstruire une garantie simultanée. La mécanique seule ne révèle pas les dissipations et l'électromagnétisme seul n'exprime pas la cible cinématique.

## 4. Contrôles effectivement exécutés

Le script controles.js, exécuté dans V8, a contrôlé toutes les 128 familles de sous-ensembles non vides d'un univers à trois éléments, y compris la famille vide ; 16 384 paires pour l'équivalence des garanties et des antichaînes ; 64 compositions de familles d'univers à deux éléments. Tous les tests ont passé. Douze intégrations RK4 (quatre cas × trois pas), plus énumération exacte des règles : zéro règle constante gagnante, une règle conditionnelle gagnante. Résidu de bilan maximal au pas fin 5,42×10⁻⁸ J. Les données numériques brutes sont dans resultats.json. Ces exécutions sont synthétiques, pas des mesures matérielles.

Le bilan est démontré analytiquement. L'existence de la cible dans les régimes limites est une déduction algébrique. Le verdict à t=20 est une simulation à trois résolutions, pas une preuve à erreur certifiée de l'intégrateur. La séparation des deux familles est déjà exacte pour les régimes stationnaires, sous les règles spécifiées.

## 5. Qualification et continuité

Composition intellectuelle appliquée : Einstein/Poincaré (changer de représentation et étudier les histoires plutôt que valeurs instantanées), Maxwell (coupler les descriptions sans les confondre), Shannon (abstraire la disponibilité d'une configuration de son support particulier), Noether (invariance sous transport bijectif, sans prétendre appliquer son théorème variationnel), Feynman (reconstruire sur un dispositif simple), épreuve par contre-exemple. Traçabilité directe FA01–FA04, FA08–FA19, FA20–FA28, FA29–FA32 du référentiel 09 ; les choix mathématiques sont locaux, non des axiomes empiriques supplémentaires. Les résultats de 13 (quotient, recollement, non-anticipation, ressources filtrées) restent complémentaires.

Antériorités recherchées avant cette construction :
- J.C. Willems, Modelling dynamical systems using manifest and latent variables (2000), DOI 10.1016/S0378-4754(00)00209-3, https://research.rug.nl/en/publications/modelling-dynamical-systems-using-manifest-and-latent-variables/ : approche comportementale et élimination de variables latentes, résumé consulté.
- Marc Pauly, A Modal Logic for Coalitional Power in Games (2002), DOI 10.1093/logcom/12.1.149, https://academic.oup.com/logcom/article-abstract/12/1/149/1064211 : ensembles d'issues garantissables par une action face à d'autres possibilités ; antériorité directe de la notion de famille supérieure de garanties (résumé consulté).
- R. Alur, T.A. Henzinger, O. Kupferman, M.Y. Vardi, Alternating Refinement Relations (1998), https://www.cs.huji.ac.il/~ornak/publications/concur98.pdf : modèles de transitions alternées et relations de raffinement (extrait de l'article consulté).
- J. Baez, B. Pollard, A Compositional Framework for Reaction Networks, https://arxiv.org/abs/1704.02051 : composition de systèmes ouverts et abstraction relationnelle, résumé consulté.
L'antichaîne d'un ensemble supérieur fini est mathématique élémentaire d'ordre ; le produit indépendant est un résultat classique d'ordre. Ne pas revendiquer de priorité mondiale. Cette maturation n'est pas une supériorité démontrée face au contrôle robuste, aux jeux ou à la théorie comportementale. Elle établit une traduction et une articulation explicites des fondements du programme, puis une épreuve physique couplée de la distinction.

Avant : quotient commun et famille de réalisations, avec possibilité/garantie déjà distinguées au cas par cas. Après : forme canonique pour deux familles précises de questions, opération de composition exacte dans le cas indépendant, limite de raccord, et exemple triple à état physique initial identique. Sans ce passage, le programme risque de confondre les histoires possibles avec l'organisation qui les rend garanties ; le monde scientifique possède déjà les outils qui permettent de faire cette distinction. Valeur interne : forte structuration ; originalité internationale : non établie, antériorités directes ; portée : contrats définis, garantie finie ; coût : faible calcul, coût matériel de l'information non évalué ; aucune expérience matérielle.

## 6. Décisions

Conserver X comme **architecture candidate de réalisation**, enrichissant (et non remplaçant) la structure située de 13. Conserver P et M comme réductions exactes à questions spécifiées ; ne pas réduire l'architecture générale à ces deux objets. Conserver les géométries physiques et le quotient commun conditionnel. Aucun agrégat de b_mec,b_th,b_em, aucune équation les égalant à la taille d'une famille. Aucune nouvelle force.

Le cas b=0 au sens conceptuel (absence de participation à la structuration considérée) n'implique pas une dynamique nulle ; une famille singleton peut contenir un mécanisme actif. Une règle passive peut produire plusieurs manifestations selon les situations. L'identification de b historique à ce type d'architecture ne découle donc pas de 14.1 ou 14.2. La capacité, son exercice et l'observation doivent rester séparés.

Étape non acquise : une structure intrinsèque de capacité qui ne serait pas seulement un autre nom pour les possibilités de commande, et une conséquence générale mesurable que les descriptions classiques ne donnent pas aussi directement. Approfondir les transformations du conteneur et du contenu, la dépendance temporelle des moyens et la composition des mécanismes avec rétroaction ; rechercher un objet minimal qui conserve les interventions permises et ne soit pas seulement une présentation du système. Suspendre toute revendication de géométrie universelle de l'agencité jusqu'à un critère discriminant démontré. Les constructions sont un passage de maturation, non l'achèvement du projet.
