# Territoire 5 — maturation des structures mécaniques–électromagnétiques

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Campagne indépendante de prolongement de 06/07. Statut : preuves mathématiques conditionnelles, constructions et contre-témoins ; pas d'expérience matérielle, pas de loi nouvelle affirmée. Le travail porte sur les structures pour elles-mêmes.

## 0. Continuité et démarche

Sources relues : [campagne 06](https://github.com/Gilbert243/AgencityLab/commit/6e4c3deed81cfb2558954beae31db52e01d16838), notamment T03–T05, T02–T06 et confrontation T7-géométrie ; [campagne 07](https://github.com/Gilbert243/AgencityLab/commit/35553a7977c10cb94b429b7f37137ef21aea9064), composition C des Hessiennes et A des quotients, B des contraintes régularisées ; [méthodologie Lobi](https://github.com/Gilbert243/lobi/commit/9d31182635e413ecb404e4548997ef33a743e8ae), en lien avec registres D/S/ST/F 4ad22b7 et mandat 8132c2. Ne pas refaire le calcul de Lorentz à champ statique, le simple seuil d/3 d'un condensateur, ni l'intervalle de Rayleigh–Ritz : acquis de ME1–ME3. La composition C de 07 donne déjà la condition de positivité ternaire normalisée. Le témoin sphère des forces modales pures existe déjà dans la confrontation de 06. Le prolongement suivant examine des classes de transformations, non une nouvelle nomenclature.

Voie A intrinsèque : classification sous translations de fibres, ordre des rigidités selon contraintes, image conjointe et suffisance de mesures. Voie B composée : connexion mécanique × champ magnétique × topologie évolutive ; dualité statique × terminaison dissipative dynamique ; cohérence modale × opérations unitaires × quotient stable. Ne pas confondre chacune de ces compositions avec une unification ni imposer une même géométrie. Les raisonnements nouveaux ont été confrontés aux contre-exemples et aux hypothèses de réalisation.

## 1. ME1 approfondie — géométrie magnétique, transformations et conservation topologique

### A. Classifier les changements permis de forme magnétique

Soit Q variété de configuration, π:T*Q→Q, θ la 1-forme tautologique, ω₀=−dθ ; fixons une charge e≠0. Pour une forme fermée σ sur Q, ω_σ=ω₀−eπ*σ est la forme symplectique tordue rencontrée en ME1. Pour toute 1-forme a lisse sur Q, la translation τ_a(q,p)=(q,p+e a_q) vérifie, par définition de la tautologique, τ_a*θ=θ+eπ*a et donc τ_a*ω_{σ₂}=ω₀−eπ*(σ₂+da). **Elle identifie les deux structures si et seulement si σ₁−σ₂=da.** L'implication nécessaire est obtenue en restreignant à la section nulle ou en utilisant la surjectivité de π ; aucune classification de tous les symplectomorphismes non fibrés n'est annoncée. Les classes de de Rham de σ classent exactement ces formes modulo les translations de fibres couvrant l'identité.

Il faut distinguer trois invariances :
1. changer de potentiel a par ajout d'une différentielle exacte en gardant le même champ : changement de représentation ;
2. modifier physiquement σ par une forme exacte non nulle : même classe de cohomologie mais champ différent, donc généralement dynamique différente à p cinétique fixé ;
3. modifier la classe de σ : aucune translation de fibres globale du type ci-dessus ne peut relier les deux descriptions.

Une identication symplectique ne constitue une conjugaison de dynamiques que si l'on transporte également l'Hamiltonien. En particulier le même H(q,p) peut donner deux champs hamiltoniens différents lorsque les formes σ diffèrent. L'isomorphisme de formes ne donne donc pas d'équivalence expérimentale sans transport des observables, des interventions et des préparations. C'est une condition structurelle, non une loi additionnelle.

### B. Composition avec Maxwell : obstruction au changement de classe par induction régulière

Posons maintenant σ=σ(t) et, sur Q, le champ électrique représenté par une 1-forme ε(t), dans une géométrie fixe et une décomposition temporelle compatible. Le contrat magnétique de Maxwell sans singularités ni sources magnétiques donne d_Qσ=0 et ∂tσ=−d_Qε. Si ces formes sont globalement définies et lisses sur le même Q, intégrons :
 
    σ(t₂)−σ(t₁)=−d_Q∫_{t₁}^{t₂} ε(t)dt.

**La classe de cohomologie de σ ne peut changer sous une évolution régulière de ce type.** Pour toute 2-chaîne fermée orientée compacte Z dans Q, l'intégrale de σ sur Z est invariante. On applique Stokes à ∫_Z dε=0 ; aucune conservation du flux à travers une surface ouverte n'est déduite. La géométrie est ici imposée fixe, les champs et leurs frontières demeurent lisses ; un changement de topologie, une singularité, ou une formulation locale où ε n'est pas une 1-forme globale nécessite un autre modèle.

Contre-témoin conceptuel décisif contre l'idée « une famille de formes symplectiques tordues est toujours physiquement transformable » : sur T² de périodes Lx,Ly, σ(t)=B(t)dx∧dy donne ∫σ=B(t)LxLy. Toute B(t) non constante entraîne une classe variable ; il n'existe alors pas de champ électromoteur ε globalement périodique lisse satisfaisant Faraday sur ce tore. Ce résultat montre une obstruction de réalisation de la famille, bien que ω_σ(t) soit symplectique séparément à chaque instant. Ce n'est ni une découverte de la loi de Faraday, ni une interdiction des variations du champ magnétique dans un appareil réel à frontières ouvertes.

### C. Composition avec M1 : produire géométriquement un terme magnétique sans champ Maxwell

Sur un fibré principal de cercle P→Q muni d'une connexion, notons A la 1-forme locale de connexion et θ l'angle local de fibre. Supposons métrique de base g positive, inertie de fibre I(q)>0 et potentiel V(q), indépendants de θ. Considérons le lagrangien mécanique

    L=½ g_q(v,v)+½ I(q)(θ̇+A_q(v))²−V(q).

La symétrie de fibre donne le moment conservé μ=I(θ̇+A(v)). Dans une trivialisation, substituons θ̇=μ/I−A(v) au routhien L−μθ̇ :

    L_μ=½ g(v,v)+μA(v)−V−μ²/(2I).

Les équations d'Euler–Lagrange sur Q utilisent la courbure dA : la dérivée du terme linéaire en vitesse est antisymétrique. En moment cinétique p=g(v,·), la forme réduite est ω₀−μπ*dA, et le Hamiltonien cinétique réduit est ½ g^{-1}(p,p)+V+μ²/(2I). On obtient donc une structure mathématiquement du même type que ME1, si eσ=μ dA. La fonction de potentiel supplémentaire importée par I variable ne doit pas être oubliée. À μ=0 le terme magnétique du mouvement réduit disparaît, mais la connexion horizontale θ̇=−A(v) peut encore produire de l'holonomie dans la fibre après boucle (M1). C'est un **contre-exemple à une identification** entre effet magnétique réduit et phase géométrique totale : elles proviennent de constructions apparentées, mais une peut subsister lorsque l'autre s'annule.

L'évolution de θ par reconstruction dépend du chemin, de μ et d'I ; elle ne se réduit pas au champ magnétique réduit à moins de préciser ces données. Un rotor caché peut alors avoir la même dynamique de base qu'un modèle de charge dans un champ prescrit, sans constituer un champ électromagnétique. La réalisation matérielle, le bilan énergétique complet et les moments conservés restent différents.

Sur un fibré de cercle non trivial, dA représente localement une courbure globale dont la classe normalisée est intégrale (classe de Chern). Si l'on exige une réalisation de σ par une **seule** telle connexion et un μ constant, alors [eσ/(2πμ)] doit être intégrale, dans les conventions angulaires. Une forme de classe quelconque n'est pas nécessairement réalisable par un tel mécanisme de cercle. Sur Q=T⁴, prenons deux flux sur des 2-tores indépendants dont le rapport est irrationnel ; si les périodes de σ sont scalaires non nulles de deux entiers, ce rapport serait rationnel, contradiction. Cette obstruction est relative à la géométrie de réalisation proposée, non à l'électromagnétisme lui-même. Des fibrés à plusieurs facteurs de cercle et plusieurs moments, ou une autre architecture, peuvent contourner ce cas, ce qui demande une construction distincte. Sur un espace contractile, l'exactitude dispense de cette obstruction globale mais ne fournit pas de matériau ou de machine réelle.

**Verdict ME1.** Le rapprochement Routh–Maxwell est un mécanisme classique de réduction et de courbure; le théorème de classe sous Faraday global est une conséquence classique. Leur composition précise une limite importante : une famille formellement symplectique n'est pas nécessairement accessible par les interventions physiques admises, et un même terme de forme symplectique peut avoir des réalisations différentes. Antériorité forte : Marsden, [Cotangent Bundle Reduction](https://doi.org/10.1017/CBO9780511624001.004), chapitre décrivant le terme magnétique dû à la courbure ; Langerock, Mestdag, Vankerschaver, [Routh reduction by stages](https://sigma-journal.com/2011/109/) ; Groman–Merry, [Symplectic cohomology of magnetic cotangent bundles](https://doi.org/10.4171/CMH/555). L'argument Faraday est du calcul extérieur et Stokes. Aucune priorité revendiquée. Si l'on souhaite exploiter cette piste ultérieurement, il faut un contrat expérimental où les différences de réalisation (par exemple moment de fibre et observables de source) deviennent discriminantes, en confrontant les modèles de réduction mécanique, la topologie et Maxwell.

Séquence de découverte effectivement mobilisée : D02/D20 reconstruire le terme de courbure → D11 distinguer changement de représentation → D04/D03 demander quelles transformations sont réalisables → D10 confronter la topologie → D15 reconstruire l'état caché ; S10/S12/S18/S24 ; ST03/ST04/ST07/ST08/ST11/ST18 ; F19/F20/F32 (analogies limitées). Le champ global n'a pas été assimilé au rotor ; le cas μ=0 et le rapport de périodes irrationnel sont des contre-cas qui empêchent cette fusion.

## 2. ME2 approfondie — géométrie des rigidités réalisables et nature du contrôle de frontière

### A. Famille continue entre tension et charge

Dans la classe ME2 de potentiels C², notons localement le développement du potentiel électromécanique en coordonnées de perturbation q∈R^n et Q∈R^m par Hessienne symétrique

    H = [[K,C],[Cᵀ,M]], M>0.

Les unités des blocs diffèrent : K est une rigidité, M une courbure électrique, C une dérivée mixte. Les calculs numériques qui suivront sont normalisés ; les comparaisons de matrices portent sur le même espace physique et les mêmes unités. Un dispositif passif de borne apporte un potentiel quadratique local ½ δQᵀ A δQ avec A≥0 (p. ex. inverse de capacité de stockage dans un montage déterminé), et ses biais linéaires peuvent être ajustés pour garder le même état nominal. Cela ne représente pas n'importe quel contrôleur et ce biais doit physiquement être préparé.

Pour la charge autorisée à s'équilibrer, stationnarité donne Q=−(M+A)^{-1}Cᵀq et rigidité réduite

    K_A=K−C(M+A)^{-1}Cᵀ.

A=0 redonne le cas tension prescrite du 06 et A→∞ dans toutes directions redonne la charge figée. Pour A₁≤A₂ au sens de Loewner, inverse renverse l'ordre pour les matrices SPD, donc K_A₁≤K_A₂≤K. Preuve de l'inversion : écrire N₂=N₁^{1/2}(I+P)N₁^{1/2}, P≥0 ; (I+P)^{-1}≤I. En particulier l'effet de la frontière n'est pas caractérisé par le montant d'un seul paramètre électrique lorsque A et C sont anisotropes. L'égalité des deux rigidités sur une direction w dépend de la composante de (M+A₁)^{-1}Cᵀw dans les directions modifiées par A₂−A₁. L'identité de résolvante donne précisément, en posant D=A₂−A₁,

    wᵀ(K_A₂−K_A₁)w
    = ||(I+D^{1/2}(M+A₁)^{-1}D^{1/2})^{-1/2} D^{1/2}(M+A₁)^{-1}Cᵀw||².

Elle suit du lemme Woodbury, valable même si D singulière (I+... est SPD). Ainsi la nouvelle contrainte est inopérante pour w si et seulement si D^{1/2}(M+A₁)^{-1}Cᵀw=0. Ce critère fixe une direction de couplage, pas seulement un seuil scalaire.

Cas normalisé : K=diag(1,1), M=I₂, C=diag(2,1/2). Tension imposée : rigidités −3 et 3/4. Deux contraintes électriques de même trace 4, A_x=diag(4,0), A_y=diag(0,4), donnent respectivement K_Ax=diag(1/5,3/4) et K_Ay=diag(−3,19/20). La première stabilise localement la mécanique, l'autre non. Le même montant scalaire de « ressource de contrainte » ne fixe donc pas la stabilité ; le raccordement aux directions couplées importe. Les valeurs exactes sont vérifiées dans le script accompagnant. Ce cas n'établit pas que le coût physique d'A_x et d'A_y est identique : trace égale n'est pas une dépense égale. Il sert à réfuter une réduction à la trace dans la classe mathématique.

### B. Composition à la dualité E1 et à la stabilité ternaire C de 07

Pour une Hessienne de potentiel approprié K sur un secteur observé et un secteur éliminé de Hessienne M inversible, l'élimination stationnaire donne toujours K−CM^{-1}Cᵀ. Si M>0, le terme soustrait est PSD ; si M<0 (p. ex. une coordonnée intensive à potentiel concave), le signe s'inverse. Il ne faut donc pas superposer les monotonicités de ME2 et E1 dans un même ensemble sans préciser les potentiels naturels et la stabilité du secteur réduit. Haynsworth donne l'addition d'inertie pour les formes hermitiennes partitionnées.

Plus généralement, si l'on élimine deux secteurs (charge et température, ou deux familles électriques) dont la Hessienne jointe est SPD, des minimisations successives en n'importe quel ordre donnent le même minimum et la même Hessienne reduced — ce résultat est une propriété classique du complément de Schur itéré. Preuve : le potentiel quadratique est strictement convexe en toutes les variables éliminées, donc minimum joint unique ; min_x min_y f=min_{(x,y)} f=min_y min_x f, les biais et couplages étant transportés. Mais la positivité des secteurs par paires ne suffit pas à la SPD jointe, précisément comme le témoin C de 07. Un calcul qui élimine séparément et réunit les deux résultats sans éliminer le couplage croisé ne donne pas ce minimum. Une condition mixte concave/convexe doit être traitée par stationnarité/ordre min–max, non par cette preuve de minimisation.

Conséquence : le résultat de la statique ternaire est utilisable pour une classe réelle de terminaisons seulement après qualification du potentiel naturel et des signes de convexité, pas par substitution mécanique d'une température à une charge.

### C. Composition audacieuse : relier le spectre de la dynamique à la rigidité d'ensemble

Modèle local passif, mécanique de masse P>0, amortissement D>0 et électrique à relaxation résistive R>0 :

    P q̈ + D q̇ + K q + C Q = 0,
    R Q̇ + N Q + Cᵀq =0,   N=M+A>0.

En unités cohérentes, R est la matrice résistive et N la courbure électrique avec terminaison ; on suppose le modèle linéarisé dissipatif, sans retour actif, dérive, retard pur ou couplage gyroscopique supplémentaire. Le stockage quadratique E=½ q̇ᵀPq̇+½(q,Q)ᵀ[[K,C],[Cᵀ,N]](q,Q) satisfait exactement

    Ė=−q̇ᵀDq̇−Q̇ᵀRQ̇≤0.

Si K_A=K−CN^{-1}Cᵀ>0, la matrice de stockage est SPD par complément de Schur. E est donc une fonction de Lyapunov coercive ; pour Ė=0, q̇=Q̇=0, et l'ensemble invariant réduit aux équilibres H(q,Q)=0, donc à l'origine. Asymptotique locale/globale dans ce modèle linéaire homogène (LaSalle). La conclusion dépend de D,R strictement positifs ; avec D seulement PSD, des modes non amortis peuvent subsister.

**Réciproque forte.** Si K_A a une valeur propre strictement négative, il y a un mode réel croissant s>0, quelles que soient P,D,R SPD dans cette classe. À l'ansatz e^{st}, éliminer Q donne S(s)q=0,

    S(s)=s²P+sD+K−C(N+sR)^{-1}Cᵀ.

Pour s≥0, S(s) est symétrique et strictement croissante en ordre de Loewner pour s₂>s₁ (D>0 ; l'inverse décroît). À s=0 sa plus petite valeur propre est négative, tandis qu'elle tend vers +∞ avec s. Continuité spectrale donne un s>0 où S(s) est singulière ; choisir q≠0 dans son noyau puis Q=−(N+sR)^{-1}Cᵀq produit effectivement un mode croissant. Si K_A est PSD singulière, on a au moins un mode d'équilibre non unique et l'origine ne peut être strictement asymptotiquement stable dans le modèle homogène. La dérivée de K_A dans un modèle paramétré indique le seuil, mais ne détermine pas à elle seule les temps de réponse.

Cas scalaire normalisé P=D=N=1, K=1, C=2 (Schur −3). Pour R=1,10,100, les valeurs de s sont calculées à l'aide de la plus petite valeur propre scalaire (dichotomie déterministe). Une résistance plus forte peut rendre le mode très lent, sans supprimer son signe dans le modèle. Cela distingue délai de l'instabilité et suppression de l'instabilité. Dans les mêmes unités avec K=5 et C=2, Schur +1 et le critère établit stabilité pour tout R>0. Ces résultats ne prouvent pas la stabilité des systèmes à champ complet, contrôleurs actifs, inertie électrique, circuits retardés, mémoire, gyroscopie ou dissipations non monotones. Ajouter une gyroscopie peut notamment modifier le critère, donc ne pas universaliser.

**Verdict ME2.** Le principe est classique (Schur, passivité, énergie-Lyapunov, problème spectral d'un système mécanique avec relaxation). La composition produit néanmoins un discriminant exact de classe : la frontière pertinente est une matrice et sa structure de direction, et dans la classe passive considérée les résistances ne suffisent pas à supprimer l'instabilité causée par la rigidité effective négative. Les éléments classiques n'établissent pas une contribution mondiale nouvelle par simple assemblage. Pour avancer, rechercher la classe minimale d'architecture physique où cette garantie subsiste ou échoue (inertie électrique, mémoire passive, contraintes de borne finies). Le risque de redécouvrir les critères de stabilité des systèmes passifs est élevé ; renoncer à une nouvelle théorie si elle n'économise aucune information ou ne prédit aucune frontière nouvelle. Comparaison primaire : [Haynsworth 1968](https://doi.org/10.1016/0024-3795(68)90050-5), [Seeger & Boser](https://doi.org/10.1109/JMEMS.2003.818455), [Port-Hamiltonian Systems on Graphs](https://doi.org/10.1137/110840091).

Séquence : D20 changement d'ensemble → D26 dérivées croisées → D03 varier l'orientation des contraintes → D15 élimination ordonnée → D08 stockage/dissipation → D10 spectre ; S01/S06/S12/S21/S25/S28 ; ST04/ST06/ST08/ST11/ST14/ST18 ; F01/F21/F22/F23. Les deux voies ont produit un lien statique-dynamique avec hypothèses précises, sans confondre leur identité.

## 3. ME3 approfondie — image conjointe, phase et quotient invariant sous transformations

### A. Classer l'image de forces dans un modèle cohérent à deux modes

À q fixé, ME3 a déjà établi F_i/ℰ=−v* K_i v, avec v=Ω^{1/2}z/√ℰ, ||v||=1. K_i=Ω^{-1/2}(∂_i Ω)Ω^{-1/2} est hermitienne en base physique fixe. Pour deux modes complexes, toute K_i s'écrit a_i I+Σ_j L_ij σ_j avec a_i,L_ij réels, matrices de Pauli σ_j. Soit a dans R^n et L matrice n×3. Le vecteur de Bloch r=(v*σ₁v,v*σ₂v,v*σ₃v) décrit la sphère unité S², par paramétrisation directe des deux amplitudes et de leur phase relative. L'objet géométrique est donc

    F_pur = −ℰ (a+L S²).

Le noyau de L explique une classification exacte. Si rang L=3, la restriction à la sphère est injective et l'image est une surface ellipsoïdale dans un sous-espace affine de dimension 3 (pas son volume). Si rang L≤2, tout o=Lr avec ||r||≤1 peut être réalisé par un vecteur de norme exactement 1 : prendre la préimage minimale r_min perpendiculaire à ker L, puis ajouter dans ce noyau une composante de norme √(1−||r_min||²), qui ne change pas o. Dans ce cas L S²=L B³ : ellipsoïde plein, segment ou point selon rang. Mélanger statistiquement des préparations revient à prendre convex hull dans les observations moyennes, qui donne toujours −ℰ(a+L B³) lorsque l'énergie est identique sur les préparations. La condition de pureté de l'état cohérent n'est pas interchangeable avec une moyenne.

Cette classification généralise le témoin à matrices de Pauli de 06, en indiquant exactement les cas où la convexification ajoute ou non des forces apparentes dans le modèle algébrique. La portée est limitée au modèle à deux modes et à ses états cohérents ; des restrictions de préparation réduisent l'image, et une base q dépendante demande une connexion dans la dynamique. La théorie du domaine numérique conjoint donne déjà les phénomènes de convexité : Gutkin, Jonckheere, Karow [2004](https://doi.org/10.1016/j.laa.2003.06.011) démontre notamment la convexité d'un triplet hermitien de dimension supérieure à deux, fournissant un contrepoint à toute généralisation de notre surface.

### B. Critère de suffisance après transformation, différent du critère à énergie fixe

À un point de référence où Ω=ωI, les transformations unitaires U sur les modes préservent l'énergie et l'action totale. Elles induisent des transformations orthogonales propres R_U sur le vecteur r (conjugaison de matrices de Pauli). Donnons à un observateur une mesure de forces normalisées y=Lr+a (signes et ℰ communs absorbés dans le contrat). On demande non seulement ce que y décrit maintenant, mais si elle suffit à calculer la réponse y′ après une opération U déclarée physiquement réalisable. La condition nécessaire et suffisante est

    ker L ⊆ ker(L R_U)    équivalemment row(L R_U)⊆row(L).

Suffisance : L R_U factorise par L, donc y′ est calculable sur le quotient. Nécessité : s'il existe v∈ker L avec L R_U v≠0, choisir r_±=±v/||v|| sur la sphère unité. Ils donnent la même mesure actuelle, mais réponses futures opposées dans la direction distinguée. Ce témoin est admissible algébriquement, indépendamment de la réalisabilité matérielle des deux préparations. Il ne demande pas de reconstructeur non linéaire : aucune fonction quelconque de y seul ne peut départager ces deux états. Si rang L=3 la condition est automatique ; si L=0 elle est vraie pour la mesure toujours nulle mais pas pour une autre réponse non nulle.

Pour une famille de transformations réalisables représentée par un monoïde G⊆SO(3), la plus petite **espace de mesures linéaires** invariant qui contient row(L) est W=span{row(L R):R∈G}. Il est invariant sous multiplication à droite par tout R∈G, contient row(L) grâce à l'identité et est contenu dans toute sous-espace possédant ces deux propriétés. Une matrice dont les lignes forment une base de W suffit à prédire toutes ces réponses. Le nombre minimal de mesures linéaires indépendantes de cette classe est donc dim W ; si on exige des mesures seulement correspondant à des configurations physiques autorisées, il faut encore justifier quelles combinaisons sont effectivement mesurables. Cela est un **critère de fermeture sous interventions**, et non une nouvelle preuve de l'information perdue par projection arbitraire déjà traitée dans 07 A. L'ambition est de relier précisément l'espace algébrique disponible et la composition des opérations modales. Si G contient toutes rotations et row(L) non nul, W=R³ : aucune restriction à un axe ou plan n'est suffisante. Si G ne conserve qu'un axe, la mesure le long de cet axe peut suffire.

### C. Témoin noncommutatif à énergie nominale revenue

Utilisons deux Hamiltoniens modaux contrôlés de durée finie, Ω_X=ωI+gσ_x et Ω_Z=ωI+gσ_z, avec ω>|g|>0. L'évolution sans pertes est i ż=Ω z sur chaque plateau. Choisissons τ=π/(4g) pour g>0. À phase globale près, U_X=exp(−iπσ_x/4), U_Z=exp(−iπσ_z/4), qui induisent des rotations de π/2 sur la sphère. Préparation r=e_z. Après X puis Z, on obtient r=e_x ; après Z puis X, r=−e_y. Calcul : X envoie e_z sur −e_y, Z envoie −e_y sur e_x ; Z laisse e_z, X l'envoie sur −e_y. Dans le protocole idéalisé, on revient ensuite au même Ω₀=ωI et au même état mécanique observable contrôlé q=q₀ (ces commutations ont une réalisation à spécifier). Les deux états ont la même énergie ℰ=ω||z||², même action, même mesure suivant σ_z (=0), mais une mesure suivant σ_x les distingue. Le travail total sur les modes peut se fermer à énergie finale égale, tandis que les ressources du dispositif de commutation et sa dynamique restent à comptabiliser. Avec des rampes finies compatibles, la réponse change continûment dans le modèle linéaire borné ; les résultats exacts concernent les plateaux idéaux, pas un appareil particulier.

Il ne s'agit pas d'une holonomie géométrique au sens M1 ou d'une phase adiabatique de Berry : les opérations de commande finies engendrent des rotations non commutatives ; aucune limite adiabatique ni connexion de transport parallèle n'a été supposée. Pour une base mobile, les transformations des amplitudes introduisent un terme de connexion dans l'équation de mouvement et les dérivées de Ω doivent être traitées covariamment. Cette réserve exclut toute interprétation de l'ordre des impulsions comme force inédite.

**Verdict ME3.** Les trois résultats (classification par rang, quotient invariant par conjugaisons, séquence de rotations) sont mathématiquement exacts dans leur contrat. Ils conjuguent des propriétés connues de formes quadratiques, systèmes linéaires et transformations unitaires. Le contre-témoin précise que le retour à la même énergie ne restaure pas automatiquement la même réponse. Une investigation ultérieure peut viser une réduction de mesures pour une famille de variations effectivement disponibles dans un dispositif optomécanique, avec preuve d'un gain par rapport à l'observabilité et la reconstruction des modes. C'est la seule voie d'utilité substantielle identifiée ici ; si la reconstruction classique par trois composantes ou une mesure adaptée donne la même réponse, suspendre toute prétention de nouveauté. Comparateurs primaires : [Gutkin–Jonckheere–Karow](https://doi.org/10.1016/j.laa.2003.06.011), [Jayich et al.](https://doi.org/10.1088/1367-2630/10/9/095008), [Sankey et al.](https://doi.org/10.1038/nphys1707). Les phases géométriques classiques/adiabatiques [Berry 1985](https://doi.org/10.1088/0305-4470/18/1/012) sont une antériorité à comparer mais ne sont pas employées dans la preuve de deux rotations finies.

Séquence : D20 formes conjuguées → D09 modifier les directions de mesure → D04 interroger suffisance nominale → D11 invariants et transformations → D10 orbites → D25 test inverse → D26 composition ; S03/S11/S14/S17/S21/S24 ; ST04/ST09/ST12/ST13/ST15/ST18 ; F11/F13/F20/F35. La voie structurelle donne le rang et l'invariant, la voie des opérations montre un témoin où le quotient à un instant échoue.

## 4. Confrontation des voies : ce qui mérite d'être conservé

| Famille | Objet mûri | Résultat exact et distinction | Limite centrale |
|---|---|---|---|
| ME1 | classes de formes tordues, connexion et reconstruction | classes conservées sous Faraday global ; terme réduit mécanique du même type, mais μ=0 sépare holonomie et champ réduit | un fibré mathématique ni une forme symplectique n'attestent une réalisation matérielle |
| ME2 | espace ordonné des rigidités et terminaison passive | direction où une contrainte stabilise ; Schur négatif entraîne croissance réelle malgré relaxation passive dans le modèle | ensemble thermodynamique naturel, dissipations strictes, pas de contrôleur actif ni mémoire |
| ME3 | image ellipsoïdale et espace invariant de mesures | rang pur/mélange ; critère de fermeture sous opérations et contre-exemple noncommutatif | états algébriques ne garantissent pas préparation ; opérations idéales ne certifient pas une cavité |

Ces résultats ont en commun la nécessité de distinguer l'objet mathématique et ses transformations autorisées, mais les invariants ne sont pas de même nature : classe de cohomologie, ordre de Hessiennes et espace invariant de mesures. Ne pas les fusionner. Les calculs de 06 et 07 ne sont pas annoncés comme nouveaux. Les deux contributions à conserver prioritairement pour un futur examen discriminant sont le lien entre **rigidité d'ensemble et spectre d'une terminaison physique** (ME2) et la **suffisance des mesures sous transformations modales effectivement accessibles** (ME3). Le pont topologique ME1 sert surtout à imposer une contrainte de réalisation et à éviter l'abus d'analogie.

Monde avant : réduction cotangente, Faraday, Schur, passivité, géométrie du domaine numérique conjoint, théories des systèmes et transformations unitaires. Monde après la présente séance : conditions et contre-cas articulés explicitement, et hypothèses qui empêchent de supposer des équivalences universelles. Sans ces travaux, aucune connaissance internationale établie ne serait perdue ; le programme perdrait des discriminants précis. Une originalité éventuelle doit provenir d'un résultat futur qualifié au-delà des méthodes classiques, non de l'adjonction d'un nom ou d'un objet à un catalogue.

## 5. Reproductibilité et limites

Le script `verify.py` accompagne les preuves et vérifie les témoins exacts, le spectre scalaire par une dichotomie contrôlée et les matrices de Pauli par arithmétique symbolique. Aucun simulateur physique, dispositif matériel, jeu de mesures réel ni campagne empirique n'a été exécuté. Les références primaires ont été consultées via notices, résumés et textes indexés ; revue exhaustive non achevée. Aucune hypothèse physiquement irréalisable n'est présentée comme dispositif testé. Préserver les structures antérieures et les preuves négatives.
