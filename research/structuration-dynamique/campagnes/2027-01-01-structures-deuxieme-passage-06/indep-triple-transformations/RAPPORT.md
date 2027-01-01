# Deuxième passage — Trois structures candidates de composition et de transformation
**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab — 1er janvier 2027.**
Carnet indépendant avant confrontation. État : découverte structurée, avec démonstrations mathématiques élémentaires sous hypothèses et vérifications exactes. Aucune expérience matérielle, priorité internationale, loi nouvelle ou mesure agencitique revendiquée.

## 0. Continuité, objet litigieux
Documents effectivement consultés : le [socle 9791de6](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/17-MATURATION/SOCLE-PRINCIPES-ET-STRUCTURES-20261231.md), le [plan 498be5c](https://github.com/Gilbert243/AgencityLab/blob/498be5ccfdd4da5e7b48625150eff49fd6037798/research/structuration-dynamique/17-MATURATION/PLAN-STRUCTURES-PARTICULARISATION-20270101.md), le [mandat 8132c2](https://github.com/Gilbert243/AgencityLab/blob/8132c2411eaf968c3d264d29dea4e2881f4a9d59/research/structuration-dynamique/17-MATURATION/MANDAT-DEUXIEME-PASSAGE-SEQUENCES-20270101.md), le [premier passage 0ee919b](https://github.com/Gilbert243/AgencityLab/blob/0ee919bc67f6dfc6e6ae7b38ad1b818e439ffdcf/research/structuration-dynamique/campagnes/2027-01-01-structures-premier-passage-05/RAPPORT.md) et son carnet de compositions, ainsi que les registres D/S/ST/F et méthodologiques à [4ad22b7](https://github.com/Gilbert243/AgencityLab/tree/4ad22b7/research/structuration-dynamique). Aucun carnet contemporain d'un autre agent n'a servi au raisonnement.

Le premier passage a montré la nécessité de distinguer géométries propres, générateurs, couplages et projectabilité. Il a reconstruit des modèles physiques réduits à deux ou trois domaines et a vérifié l'échec de certaines fermetures projetées. Il a aussi constaté qu'une somme antisymétrique ne garantit pas la compatibilité Poisson. Je ne recommence pas ces calculs.

Question distincte : **les opérations permettant de construire ou de modifier les descriptions de chaque substrat sont-elles compatibles avec la composition des structures elles-mêmes ?** Ce n'est pas la question de savoir quelle valeur d'une grandeur classique accompagne une valeur de l'agencité. Trois réponses différentes apparaissent : complétude du recollement, symétrie effective d'une interconnexion, singularité de la composition en famille.

Cadre du laboratoire : Is, Iint, Ipot, Icaus, Ieff sont des rôles de configurations selon la frontière. La constitution de la capacité de structuration n'est pas une inférence depuis une manifestation. Les trois manifestations candidates b_mec, b_th et b_em restent distinctes. Les constructions ci-dessous ne définissent, ne calculent et ne remplacent pas b. Une propriété de représentation ne suffit pas à distinguer système passif et système participant à sa dynamique.

## 1. Séance A — Une structure à trois territoires n'est pas forcément reconstructible par ses couples

### Construction relationnelle, sans partition entrées/sorties
Sur un horizon et un contrat fixés, posons H_i un ensemble de descriptions admissibles d'histoires ou de modes pour le territoire i, i∈{m,t,e}. Il ne s'agit pas nécessairement d'un espace euclidien ni d'états instantanés. Une structure composée est une relation R⊆H_m×H_t×H_e. Ses restrictions π_ij(R) sont les modèles accessibles par couple; elles ne sont pas présupposées être les seules contraintes qui produisent R.

Opérations : restriction π_ij, rencontre des relations dans l'espace produit, recollement

    J(R) = {x : pour tout couple i,j, π_ij(x) ∈ π_ij(R)}.

Définition de travail : une description est **exactement décomposable en couples sur ces observables** si J(R)=R. Cette notion est relative aux interfaces, à l'horizon et aux informations conservées, pas au nombre de composants matériels.

Proposition A1 — démontrée : J est une clôture d'ordre, extensive, monotone et idempotente, et conserve exactement toutes les projections de couple.
Preuve : chaque élément de R satisfait ses restrictions, donc R⊆J(R). L'inclusion R⊆S entraîne π_ij(R)⊆π_ij(S), donc J(R)⊆J(S). Comme tout élément de J(R) satisfait les contraintes initiales, π_ij J(R)⊆π_ij R; l'inclusion inverse vient de l'extensivité. Appliquer J une seconde fois donne le même ensemble. Ainsi J(R) est le plus petit ensemble contenant R qui soit exactement décomposable en couples ; tout ensemble défini uniquement par la conjonction de restrictions par couple qui contient R contient aussi J(R).

Conséquence : une transformation de structure R→R' est invisible à la description par couples exactement lorsque π_ij R=π_ij R' pour tous les couples. Cette indiscernabilité concerne les ensembles d'histoires ou modes spécifiés, pas toute observation expérimentale imaginable.

### Premier témoin, pas une affirmation physique sur un matériau
Prenons trois modes discrets x_m,x_t,x_e∈{0,1}. Les relations de parité

    R0 = {x : x_m+x_t+x_e ≡ 0 mod 2},
    R1 = {x : x_m+x_t+x_e ≡ 1 mod 2}

contiennent chacune quatre triplets, sont disjointes et ont toutes leurs projections sur deux coordonnées égales à {0,1}². Par conséquent J(R0)=J(R1)={0,1}³ contient huit triplets. Il n'existe aucune conjonction portant seulement sur les couples de ces coordonnées et reconstruisant R0 ou R1. Une modification de l'interconnexion qui passe de R0 à R1 est invisible aux trois tables de modes par couples et modifie toutes les admissibilités conjointes.

Une réalisation concevable (expérience de pensée, non démontrée) serait un verrou inter-domaines où position d'un mécanisme bistable, état d'un sélecteur thermo-mécanique et état d'un relais électrique alimentent une condition logique de validité. F13 (fonctions logiques reprogrammables dans des structures mécaniques), F22 (thermostat thermo-élastique) et F07 (bascule) fournissent des mécanismes motivant le rapprochement, pas la preuve de cette réalisation triple ni d'un coût comparable. Les états 0/1 sont des classes de modes, non des valeurs physiques soumises à une somme énergétique. Aucun appareil ni protocole matériel n'est construit ici.

Deuxième témoin, différent : imposer x_m=x_t, x_t=x_e, x_m≠x_e. Les trois relations sont chacune non vides et les projections sur les recouvrements à une coordonnée sont toutes {0,1}. Pourtant aucun triplet global n'existe. La cohérence des supports locaux sur les recouvrements n'est donc pas une condition suffisante de recollement global. Cela n'implique pas qu'un système physique concret puisse être conçu avec ces contraintes incompatibles ; cela signale l'incohérence du cahier des charges de composition.

### Limite conditionnelle du coût de description
Si l'on cherche une autre représentation de R0 par une variable commune cachée u et des territoires conditionnellement indépendants au sens strict des supports,
    
    R0 = ⋃ᵤ (A_m(u)×A_t(u)×A_e(u)),

alors au moins quatre valeurs de u sont nécessaires et quatre suffisent. Preuve : tout rectangle non vide contenu dans R0 doit être singleton. Si l'un de ses facteurs contient les deux valeurs, les deux triplets qui ne diffèrent que sur cette coordonnée appartiendraient au rectangle et auraient des parités opposées, contradiction. Comme quatre triplets doivent être couverts, quatre rectangles singletons sont nécessaires. La couverture par les quatre singletons est suffisante. Cette borne **n'est pas un coût thermodynamique**, une mesure de mémoire matérielle ou de b. Elle dépend crucialement de la factorisation imposée. Une relation ternaire calculée par une porte XOR ne requiert pas cette décomposition en rectangles ; d'autres graphes latents peuvent donc être plus parcimonieux. La borne générale sur les architectures physiques est abandonnée.

### Place dans les modèles existants
La théorie comportementale de Willems possède précisément l'objet des trajectoires soumises aux contraintes et aux interconnexions ; l'algèbre relationnelle et les dépendances de jointure rendent compte de la perte au recollement. En contexte quantique, Abramsky–Brandenburger formalisent des obstructions de sections globales dans un langage faisceautique ; nos bits ne sont pas des résultats quantiques et ne démontrent aucune contextualité quantique. On peut utiliser l'idée du recouvrement indépendamment de cette interprétation. La couverture rectangulaire est une notion combinatoire connue ; priorité non recherchée exhaustivement et aucune nouveauté revendiquée.

**Ouverture féconde mais conditionnelle :** caractériser quand une reconfiguration d'un système réellement hybride conserve toutes les descriptions de couples et change pourtant sa compatibilité triple. Un témoin matériel doit inclure des couplages, des historiques ou une interconnexion explicite, et établir que les descriptions de couple ont réellement été complètes pour le contrat choisi. Il faut comparer aux modèles comportementaux/contraintes conjointes et aux variables cachées classiques, non se contenter d'une parité discrète artificielle. Si ces cadres donnent déjà le contrat, pas de projet supplémentaire autonome.

### Séquence intellectuelle réellement effectuée
D01 Newton : comparer logique mécanique F13 et commutation F22 en distinguant les supports ; D06 Shannon + ST09 : suspendre temporairement les métriques, garder les modes et les relations. D02 Maxwell + D04 Einstein, S09/S21/S29, ST04 : interroger l'idée « chaque couple est connu, donc le triple est connu », construire J. D03 Planck + ST10/ST11 : chercher le contre-cas minimal et prouver la clôture. D12 Turing + D15 Simon, S12/S17, ST15/ST17 : inverser le point de vue, passer d'un mode global à sa transformation R0→R1. ST14 : contrôler la tentation d'assimiler quatre labels à un coût matériel ; abandon explicite.

## 2. Séance B — Groupe de transformations locales et compatibilité de leur composition

### Structure portuaire et action sur les interconnexions
Prenons pour chaque territoire i un espace de flux F_i de dimension finie et son dual F_i^*. L'appariement dual effort-flux représente la puissance à un port, après avoir choisi les types et les conventions physiques nécessaires. Pour les ports mécaniques et électriques cela peut être force-vitesse, tension-courant ; pour le thermique un port entropique réversible peut utiliser température-flux d'entropie. Les unités ne sont pas interchangeables : les coefficients de transformation relient des coordonnées correctement normalisées ; un couplage physique exige des convertisseurs réalisables et des bilans. La dissipation et les migrations d'état ne sont pas fournies par cette structure.

Posons F=⊕_i F_i et D⊆F⊕F^* une interconnexion linéaire maximalement isotrope pour l'appariement symétrique ⟨(f,e),(g,η)⟩=e(g)+η(f). Si U_i est une transformation linéaire inversible de F_i, l'action duale locale

    G_i(f_i,e_i) = (U_i f_i, U_i^(-*) e_i)

préserve l'appariement, donc la puissance. L'action produit G=⊕G_i envoie D vers une nouvelle interconnexion G(D), toujours maximalement isotrope. L'ensemble des G qui satisfont G(D)=D est un sous-groupe (stabilisateur), car identité, composition et inverse préservent D.

L'opération sur structures n'est pas ici une évolution temporelle sur les états : l'objet transformé est l'interconnexion D. Le groupe des transformations compatibles avec chaque port est plus large que le groupe des transformations compatibles avec la jonction. Cela délimite deux niveaux de symétrie, pas une nouvelle symétrie fondamentale de la nature.

### Proposition B1, témoin exact à trois ports
Pour trois ports unidimensionnels normalisés, la jonction idéale est

    D = {(f,e) : f1+f2+f3=0,  e1=e2=e3}.

Elle est isotrope (∑e_i f_i=0) et dimension trois, donc maximale. Les transformations G_(a1,a2,a3): f'_i=a_i f_i, e'_i=e_i/a_i, a_i≠0, préservent la puissance de chacun des ports.

**D est préservée si et seulement si a1=a2=a3.** Nécessité : choisir tous les flux nuls et efforts égaux à une valeur non nulle. Leur image doit vérifier 1/a1=1/a2=1/a3. Suffisance : si tous les facteurs sont égaux, les deux contraintes de D sont préservées et l'inverse aussi. Les facteurs locaux peuvent donc changer arbitrairement sans changer aucun appariement local, mais l'interconnexion impose une compatibilité conjointe non automatique.

L'image de D par G est explicitement

    Σ f'_i / a_i = 0,  a1 e'_1 = a2 e'_2 = a3 e'_3.

Deux triplets non nuls a et c définissent la même image exactement quand ils diffèrent par une dilatation commune : appliquer G_c^(-1) et utiliser B1. L'espace d'orbite est (ℝ^×)^3/diag(ℝ^×), de dimension deux, paramétrable par deux rapports. C'est la classification dans ce sous-groupe précis des transformations, pas une classification de toutes les jonctions physiques ni un nombre de degrés de liberté de b.

Exemple : facteurs (2,1,1). Le flux initial (1,−1,0) satisfait D. Son image (2,−1,0) ne respecte pas la somme nulle de D, tout en conservant les appariements de port. Elle respecte G(D). Avec f=(1,2,−3) et e=(2,2,2), les puissances individuelles non nulles (2,4,−6) demeurent identiques après transformation. La conservation de ces produits n'entraîne pas l'invariance de la connexion. Les facteurs étant diagonaux, leur composition commute ici ; aucune généralisation de la non-commutativité d'évolution du premier passage n'est recherchée.

### Objections et interprétation
- Une transformation de représentation simultanément appliquée aux coordonnées et aux contraintes ne change aucun système physique. Dans ce cas G(D) est simplement la représentation transformée de la même structure.
- Maintenir les ports physiquement fixes et changer l'interconnexion peut correspondre à régler de vrais rapports de conversion, mais il faut un mécanisme, ses états, sa dynamique et les ressources de réglage. Le modèle idéal ne prouve pas que tout G soit réalisable par une transformation hybride mécanique-thermique-EM.
- Construire un transformateur thermique arbitraire violerait éventuellement les conditions de température, d'entropie, de matière ou de causalité. Le résultat n'outrepasse pas l'algèbre de ports réversibles idéaux.

Courant donne déjà la géométrie linéaire des structures de Dirac et leurs automorphismes ; Cervera–van der Schaft–Baños traitent les compositions d'interconnexions port-hamiltoniennes. Baez–Fong donnent un cadre catégorique de composition et de comportement externe pour réseaux linéaires passifs. Notre stabilisateur diagonal est un exemple classique de groupe de symétrie d'une relation. **Pas de découverte originale affirmée.**

Ouverture : lorsque des mécanismes modifient des convertisseurs de port concrets, la question pertinente n'est pas nécessairement une nouvelle loi, mais quelles transformations conservent la fonction connexion et lesquelles reconfigurent la relation d'ensemble. L'hypothèse devra être qualifiée sur un réseau réellement modifiable, en distinguant transformations physiques et conventions; la portée de la classe actuelle est trop étroite pour revendiquer un principe nouveau.

### Séquence effectuée
D20 Legendre/Hamilton + D26 Onsager, S10/S14 : conserver la dualité effort-flux sans identifier leurs unités ; ST05 transposer des structures de ports et expliciter le dictionnaire. D11 Noether + D04 Einstein : suspendre l'hypothèse « les invariances locales s'assemblent », ST01/ST18. D02 + ST04 : agir sur le sous-espace composé, pas sur ses variables seules. ST10/ST11 : déterminer le stabilisateur par le témoin d'effort commun. S15/S21 : confronter invariance d'interface et changement de représentation ; ST12/ST16. Abandon : déduire une équivalence mécanique/thermique/EM de l'appariement seul.

## 3. Séance C — Changement de régime structurel par singularité de composition

Cette séance poursuit une intuition révélée par B : les transformations inversibles conservent dimension et rang. Que se passe-t-il lorsque la connexion gagne ou perd une contrainte plutôt que changer ses coefficients ? Plutôt que d'extrapoler une symétrie, confronter une autre structure, un espace stratifié de contraintes et ses opérations.

### Construction : relation de contrainte idéale
Sur F de dimension n, à un sous-espace de flux admissibles C⊆F associons D(C)=C⊕C^∘⊆F⊕F^*, où C^∘ est l'annulateur de C. Ces efforts sont les réactions idéales qui ne travaillent pas sur C. D(C) est isotrope car toute réaction annule tous les flux admissibles ; dim C+dim C^∘=n, donc maximalement isotrope. Ce sont des Dirac linéaires à forme antisymétrique nulle sur C, pas toutes les structures de Dirac.

Deux contraintes idéales portant sur un flux commun s'imposent conjointement :

    C12=C1∩C2,   D(C12)=(C1∩C2) ⊕ (C1^∘+C2^∘).

En dimension finie, (C1∩C2)^∘=C1^∘+C2^∘ (inclusion directe et décompte de dimensions). L'opération est associative et commutative au niveau des flux et réactions résultantes. Elle correspond à des contraintes parallèles imposées au même flux, non à n'importe quel raccordement de ports ; les réactions individuelles peuvent rester indéterminées lorsque la décomposition de l'effort total n'est pas unique.

### Proposition C1 : continuité et rang, classe spéciale
Pour A(σ) une matrice de contraintes continue avec un nombre fixe de lignes/colonnes, dans un espace F réel de dimension finie, C(σ)=ker A(σ), le sous-espace D(C(σ)) est continu au voisinage d'un point de paramètre **si et seulement si** le rang de A est localement constant (continuité au point ⇔ rang constant dans un voisinage du point).

Preuve : choisir un produit scalaire auxiliaire sur F pour identifier le dual et représenter les sous-espaces par leurs projecteurs orthogonaux — le test de continuité ne dépend pas du choix de norme en dimension finie. Le projecteur de D(C) sur F⊕F^* est diag(P_C,P_C^∘). Si D(C) est continu au point, P_C est continu ; trace P_C=dim C est entière et doit être constante dans un voisinage, donc rang A constant. Réciproquement, si le rang est constant près du point, sélectionner un ensemble fixe de lignes indépendantes au point, encore indépendantes près de celui-ci, qui engendrent toutes les lignes. Leur matrice L a LL^T inversible; P_C=I−L^T(LL^T)^(-1)L est continu. Le projecteur dual P_C^∘=I−P_C aussi. La démonstration est un résultat élémentaire de rang constant, pas une loi physique. En particulier, la nécessité n'est pas valable pour une famille générale de Dirac comportant des formes antisymétriques non nulles ; Courant §1.1 donne des exemples où le Dirac est régulier malgré la singularité du bivecteur représentatif. La restriction de C1 est impérative.

### Proposition C2 : singularité née de la composition de deux familles régulières
Prenons F=ℝ³, trois directions d'interface normalisées, deux contraintes :

    C1=ker [1,0,0],   C2(s,t)=ker [1,s,t].

Les deux lignes sont de rang un pour tous (s,t). Leurs relations D(C1), D(C2) sont donc continues, même lisses, par C1. Or leur composition est la nullité simultanée de f1 et s f2+t f3. Hors origine, le rang de la matrice empilée est deux et C12 est la droite engendrée par (0,−t,s). À l'origine, la deuxième contrainte devient redondante ; le rang est un et C12 est le plan f1=0.

Le projecteur de la droite pour (s,t)≠(0,0) est vv^T/(v^Tv), v=(0,−t,s). En approchant par (ε,0), C12 est la droite parallèle à la troisième coordonnée. En approchant par (0,ε), C12 est la droite parallèle à la deuxième. Les deux limites de D(C12) diffèrent entre elles et du sous-espace recomposé à l'origine ; ce dernier possède le plan de flux et la seule réaction portée par la première coordonnée. L'approche d'un régime de composition singulier a donc des limites directionnelles différentes même si les composants restent chacun réguliers et les bilans de puissance idéaux satisfaits. Les réactions individuelles se décomposent de manière non unique lorsque les contraintes deviennent redondantes.

Contre-exemple exact à la croyance que la régularité des structures locales assure celle de leur composition. La dimension totale de chaque Dirac reste n ; c'est la projection sur les flux admissibles qui saute. Les comparaisons se font dans le même espace F avec unités normalisées et le même contrat. Une description géométrique qui suit les strates de rang est ici plus naturelle que la recherche d'une géométrie unique régulière. Les paramètres s,t ne sont ni une mesure d'agencité ni de nouvelles grandeurs scientifiques.

### Interprétation physique et qualification nécessaire
On peut penser à deux contraintes réalisées par des verrous ou liaisons dont les directions deviennent linéairement dépendantes (par exemple géométrie d'un mécanisme modifiable, F01/F13), à une commutation qui change les équations d'interface (F22), ou à des interconnexions modulées électromécaniquement. Le concret requiert un système cinématique, ses efforts, compliance non idéale, rigidités, échelles, conditions de commutation et bilan des impulsions/dissipation. Un point de rang faible peut être mathématiquement accessible et physiquement inatteignable, ou l'approximation de contrainte idéale peut échouer bien avant. Aucun modèle matériel triple précis ni aucune trajectoire physique à travers le point singulier n'est démontré.

Valentin–Magos–Maschke et le patrimoine pH hybrid/switching traitent déjà les interconnexions variables, contraintes et transitions; les systèmes DAE traitent les contraintes dépendantes. Notre témoin montre en langage simple une obstruction de famille, mais l'originalité d'une proposition physique est non établie. La suite ne doit pas être une répétition du calcul de rang. Elle pourrait porter sur des observables d'une reconfiguration réelle, lorsque le passage dans la strate singulière est accessible à une combinaison de mécanismes et non aux mécanismes isolés, et sur ce que les modèles non idéaux permettent effectivement de prédire. Il faudra confronter les modèles DAE/pH et mécanique des contraintes avant d'attribuer le résultat à une propriété nouvelle.

### Séquence effectuée
D10 Poincaré + D03 Planck, S12/S24/S26 : examiner la limite des transformations de B (rang inchangé sous isomorphismes). D20 Hamilton + D21 Gibbs/Thom, ST06/ST12 : passer de contraintes directes de flux aux réactions duales. D02 + D15, ST04 : composer deux contraintes régulières. D11 + D08 Prigogine, S09/S28, ST18 : préserver le bilan idéal sans supposer préservation des espaces admissibles. D22 Landau/Wilson, ST07/ST08 : approcher l'origine par deux chemins et comparer la limite et la composition au point. ST10/ST11 : témoin analytique, contre-exemple à régularité globale. ST14 : reconnaître l'absence de coût de franchissement et de modèle de dissipations. Abandon : extrapolation au Dirac général ou validation d'une transition matérielle.

## 4. Confrontation interne des trois structures (indépendantes des autres agents)
| Construction | Objet mathématique | Opérations | Obstruction exacte | Ce qu'elle ne dit pas |
|---|---|---|---|---|
| A, relation/comportement | Relation d'histoires/modes, espace ordonné de relations | Projection, jointure/clôture, transformation de relation | Tous les couples ne déterminent pas le triple ; cohérence des recouvrements non suffisante | Pas de causalité ou de loi physique par logique seule |
| B, algèbre de transformations | Action de groupe sur espace de connexions portuaires, avec dualité | Composition, inverse, stabilisateur, orbite | Préserver tous les appariements locaux ne préserve pas la connexion ; stabilisateur plus petit | Pas de changement matériel depuis une transformation de coordonnées |
| C, géométrie stratifiée | Famille de sous-espaces de contraintes et réactions duales | Intersection, somme d'annulateurs, limite/projection | Régularité séparée n'implique pas régularité composée, singularité et limite directionnelle | Pas de dynamique de commutation ni de coût ou admissibilité physique |

Il est possible de placer ces constructions dans une catégorie générale de relations, mais ce serait perdre le contenu dual et la régularité de B/C. Leur intérêt n'exige pas cette réduction. La structure A pourrait décrire la compatibilité des modes de C ; elle ne contient pas par elle-même la différentiabilité ni la puissance. B préserve dimension et rang d'une contrainte sous action inversible ; C peut changer ces dimensions et ne se réduit pas à l'orbite B. A peut être statique, B peut être un changement purement descriptif, C peut être un régime idéal non réalisable. Aucune équivalence entre les trois n'est postulée.

Les trois isolent une couche où l'objet est la structure ou l'interconnexion et non une trajectoire. Le cadre informationnel du laboratoire permet de formuler une question ultérieure : comment une configuration matérielle modifie-t-elle la relation globale, le groupe des transformations compatibles ou la strate de rang ? Mais aucun de ces objets n'est identifié à l'agencité, à une forme informationnelle unique ni à un indicateur scalaire. Une structure de contrainte peut provenir d'un environnement externe, d'une constitution matérielle passive ou d'un mécanisme couplé. Démontrer sa seule existence ne démontre pas une propriété nouvelle irréductible.

## 5. Qualification, antériorités et décisions
Les références internationales suivantes sont des publications primaires ou des notices éditeur de publications primaires effectivement consultées ; lecture exhaustive de la littérature non réalisée :

- J. C. Willems, *The Behavioral Approach to Open and Interconnected Systems* (2007), DOI [10.1109/MCS.2007.906923](https://doi.org/10.1109/MCS.2007.906923), [texte auteur](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf), ouverture et introduction lues : trajectoires, relations et variables partagées. Antériorité structurante directe de A.
- R. Fagin, *Multivalued Dependencies and a New Normal Form for Relational Databases* (1977), [DOI 10.1145/320557.320571](https://doi.org/10.1145/320557.320571), [notice institutionnelle](https://research.ibm.com/publications/multivalued-dependencies-and-a-new-normal-form-for-relational-databases) : décomposition et jointures sans perte dans un cadre relationnel. Ne constitue pas une théorie physique.
- S. Abramsky et A. Brandenburger, *The sheaf-theoretic structure of non-locality and contextuality* (2011), [DOI 10.1088/1367-2630/13/11/113036](https://doi.org/10.1088/1367-2630/13/11/113036), résumé et extraits de l'article primaire : distinction compatibilité sur recouvrements et section globale dans le cadre de mesure quantique. Comparateur mathématique, pas identification physique.
- T. J. Courant, *Dirac Manifolds* (1990), [DOI 10.1090/S0002-9947-1990-0998124-1](https://doi.org/10.1090/S0002-9947-1990-0998124-1), [article](https://empg.maths.ed.ac.uk/Activities/GCY/Courant.pdf), §1.1–1.4 consultés : dualité, sous-espaces isotropes, formes induites et automorphismes. Contre-objection essentielle de C1 : exemple d'un Dirac régulier alors qu'une représentation Poisson devient singulière.
- J. Cervera, A. J. van der Schaft, A. Baños, *Interconnection of port-Hamiltonian systems and composition of Dirac structures* (2007), [DOI 10.1016/j.automatica.2006.08.014](https://doi.org/10.1016/j.automatica.2006.08.014), résumé et extraits primaires : composition dans la géométrie d'interconnexion. Antériorité B et C.
- J. C. Baez et B. Fong, *A compositional framework for passive linear networks* (2018), [revue Theory and Applications of Categories](https://tac.mta.ca/tac/volumes/33/38/33-38abs.html), résumé consulté : catégorie de circuits et foncteur de comportement externe préservant composition. Limitation à la famille étudiée.
- C. Valentin, M. Magos, B. Maschke, *A port-Hamiltonian formulation of physical switching systems with varying constraints* (2007), [notice éditeur, résumé indexé](https://www.sciencedirect.com/science/article/abs/pii/S0005109807000994) ; ouverture intégrale éditeur échouée, contenu intégral non vérifié. Modélisation de commutations et contraintes d'interconnexion variables, comparateur prioritaire C.
- A. J. van der Schaft et B. Maschke, *Dirac and Lagrange Algebraic Constraints in Nonlinear Port-Hamiltonian Systems* (2020), [DOI 10.1007/s10013-020-00419-x](https://doi.org/10.1007/s10013-020-00419-x), résumé et extraits primaires indexés : algèbre de contraintes interconnexion/stockage et DAEs. Comparaison à approfondir si C devient contribution.
- Ancrages physiques du référentiel antérieur : F13 [métamatériau mécanique à logique reprogrammable, 2021](https://doi.org/10.1038/s41467-021-27608-7), F22 [analyse thermo-mécanique du thermostat à bilame, 1925](https://doi.org/10.1364/JOSA.11.000233). Ces mécanismes sont des motivations du registre consulté, non une nouvelle revue expérimentale.

**Vérifications effectives.** Le programme verify.py, Python standard et fractions exactes, a vérifié : 256 relations binaires triples et propriétés de J ; famille parity et 4 rectangles autorisés ; 27 triplets de facteurs rationnels, 3 stabilisateurs diagonaux, conservation des produits de port non nuls ; 49 couples entiers (s,t) et projecteurs exacts, 100 approches rationnelles dans chacune des deux directions de C. Ces vérifications complètent mais ne remplacent pas démonstrations ; aucune statistique, simulation dynamique ou mesure physique. Sortie conservée dans verification.txt.

**Décisions de maturation** :
- A : conserver comme outil structurel de décomposition et impossibilité conditionnelle ; particulièrement utile si une configuration triple réelle résiste à la reconstruction par couples. Si le mécanisme et sa relation jointe sont déjà accessibles par méthode classique, pas de revendication.
- B : conserver comme test algébrique de compatibilité et garde contre confusion de jauge et transformation matérielle ; limiter au groupe choisi. Ne pas prolonger la classification de rapports uniquement pour produire plus d'identités.
- C : perspective théorique la plus féconde de ce carnet, car la composition de familles simples crée une singularité de structure et pose une question de passage de régime réelle. Le résultat mathématique est connu par algèbre des contraintes ; qualifier les conséquences physiques nouvelles éventuelles sur un dispositif hybride dont les mécanismes peuvent changer les dépendances de contraintes, avec modèle non idéal. Si les cadres pH hybrides/DAE existants suffisent, conserver cette abstraction sans nouvelle théorie.
- Réfutations : (i) la connaissance de tous les couples suffit toujours au triple ; (ii) l'invariance de chaque port assure l'invariance de la jonction ; (iii) la régularité des contraintes locales assure celle de leur composition dans la classe étudiée.
- QD0 antériorités explorées, pas audit global ; QD1 définitions et limites explicites ; vérification mathématique interne exacte. QD2+ validation matérielle, coût complet, contre-expertise indépendante et éventuelle priorité restent ouverts. Pas d'annonce de loi fondamentale.

**Monde avant/après/sans.** Avant : théorie comportementale, jointures, automorphismes de Dirac, contraintes à rang variable et méthodes pH/DAE déjà connues. Après ce carnet : trois témoins simples et distincts permettent d'éprouver le niveau de composition et de transformation des structures du programme et d'écarter de fausses unifications. Sans eux, risque de déduire un triple à partir de couples, de confondre puissance locale conservée avec symétrie conjointe ou de masquer une singularité par une représentation unique. Il n'y a à ce stade aucune perte identifiable d'une loi nouvelle pour la communauté scientifique internationale.

## 6. Reproduction
Exécuter `python verify.py` dans ce dossier. La sortie exacte est conservée. Aucun changement de théorie historique, aucune fusion main.
