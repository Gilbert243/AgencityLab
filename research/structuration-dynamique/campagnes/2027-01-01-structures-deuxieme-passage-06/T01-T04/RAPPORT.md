# Campagne de construction — territoires 1 et 4 : mécanique et mécanique–thermodynamique

## Périmètre et méthode

Direction scientifique : Gilbert BEMWIZ. Investigation indépendante, deuxième passage. Socle `9791de605b17c44c3c21f2aa06473b8f326c7ce1`, plan `498be5ccfdd4da5e7b48625150eff49fd6037798`, premier passage `0ee919bc67f6dfc6e6ae7b38ad1b818e439ffdcf`, mandat de séquences `8132c2411eaf968c3d264d29dea4e2881f4a9d59`. Référentiels 00–09 récupérés ; lecture du socle, du plan, du rapport 05, du mandat et des registres S/ST, sélection des cartes D et F pertinentes. La vérification exhaustive ligne par ligne des 38 fiches sources et des deux volumes historiques n'a pas été achevée dans cette séance : les constructions ci-dessous ne prétendent donc pas définir ni recalculer l'agencité historique.

**Acquis conservés.** Lois admissibles, distinction dynamique et représentation, condition de projectabilité sur fibres d'une réduction, compatibilité des structures de Poisson, composition réversible/irréversible GENERIC, non-commutation d'opérations déjà documentées au premier passage. Nous ne cherchons pas à reproduire ces résultats. Trois autres structures dans chaque territoire sont effectivement construites ici, chacune avec un test analytique particulier et un statut.

**Doctrine commune.** Is supporte et contraint l'articulation Iint, Ipot, Icaus dont résulte conceptuellement l'agencité ; Ieff manifeste la dynamique. Une mesure ou reconstruction à partir d'Ieff ne renverse pas cet ordre. L'absence de mesure indépendante à partir de la trajectoire complète est une limite réelle. Les b_mec, b_th, b_em restent séparés ; ni force additionnelle, ni énergie fictive, ni agrégat proposé. Ces modèles ne postulent ni conscience ni autonomie.

## A. Territoire 1 — substrat mécanique

### M1 — Structure fibrée, connexion et holonomie physique

**Découverte.** D07 (reconstruire) + D11 (symétries) → D04/D10 (changer de niveau et de représentation) → D20 (variables conjuguées), ST01/ST09/ST12 puis ST11/ST18. S05, S24, S26. F19/F20 orientent la distinction entre organisation interne, environnement et maintien ; aucune équivalence avec ces phénomènes n'est prétendue.

La question n'est pas seulement « quelle trajectoire ? », mais « quels effets une boucle dans l'espace de configurations internes peut-elle produire ? ». Objets : espace de configurations Q, groupe SO(2) de rotations, espace quotient des formes, connexion mécanique ; opérations : chemin horizontal, concaténation, inversion, intégrale de connexion et holonomie. Condition : symétrie axiale, conservation du moment conjugué, espace des formes lisse.

Construction explicite : plateforme sans frottement autour d'un axe vertical, inertie I0>0, masse m>0 sur glissière radiale orientable par rapport à la plateforme. Coordonnées θ (orientation absolue plateforme), r>0, φ (angle interne). L'énergie cinétique est
```
K = I0 θdot²/2 + m[rdot²+r²(θdot+φdot)²]/2.
pθ=(I0+mr²)θdot+mr²φdot.
```
Absence de couple externe axial, pθ initial nul, donc θdot=−α(r)φdot, α(r)=mr²/(I0+mr²). Connexion A=α dφ ; courbure dA=2m I0 r/(I0+mr²)² dr∧dφ non nulle. Choisissons une boucle contractile de forme : r1→r2, φ augmente Δφ, r2→r1, φ diminue Δφ. Alors
```
Δθ=(α(r1)−α(r2)) Δφ.
```
I0=1 kg m², m=1 kg, r1=1 m, r2=2 m, Δφ=π/2 donnent −3π/20 rad (−0,471238898). L'inversion du parcours inverse le résultat. Les coins du rectangle peuvent être régularisés ou les mouvements démarrés/arrêtés à chaque segment ; le résultat n'exige pas de vitesse discontinue. À rayon constant une boucle contractile n'a pas cette phase ; une boucle avec enroulement mérite un traitement séparé. Sous changement de section locale, l'ajout d'une différentielle exacte ne modifie pas la phase d'une boucle contractile. Ce n'est pas un artefact de coordonnées.

**Qualification.** Déduction analytique conditionnelle. La configuration relative et les vitesses peuvent revenir à leur état initial tandis que θ change. L'énergie cinétique totale initiale/finale peut être nulle, mais les actionneurs et ressources de préparation existent ; ni coût total nul ni énergie gratuitement produite. L'axe extérieur peut exercer des réactions sans exercer de couple axial, l'absence complète d'interactions externes n'est pas postulée. Le calcul porte sur une plateforme à axe, non une chute libre générale. La structure est connue : [Montgomery, *Gauge theory of the falling cat*, Fields Institute Communications 1, 1993](https://people.ucsc.edu/~rmont/papers/cat.PDF), DOI 10.1090/fic/001/09 ; [Kelly & Murray, *Geometric phases and robotic locomotion*, 1995](https://authors.library.caltech.edu/records/ssytx-z6q73). L'antériorité est un contrôle substantiel : aucune revendication d'invention de l'holonomie ou de loi agencitique. Différence avec premier passage : SO(2) est abélien, le phénomène ici n'a pas besoin de la non-commutation de rotations. L'orientation θ est mécanique et n'est pas Θ.

**Fécondité.** La structure permet de dissocier retour de la configuration interne et retour de manifestation externe. À approfondir seulement si une composition de manifestations agencitiques apporte une description ou un contrôle distinct du calcul de connexion ; comparaison géométrique obligatoire.

### M2 — Quotient de trajectoires à énergie fixée et stabilité sous changement de régime

**Découverte.** D07+D04+D20, D25 (changer le sens de la question) ; S03/S11/S17/S18 ; ST12/ST13/ST15/ST08. F01/F35 servent à interroger ce qu'une représentation laisse invisible.

Objets : variété Q, métrique de masse G positive, potentiel V, lagrangien naturel K−V, énergie E. Dans la région E>V, le principe de Maupertuis–Jacobi associe la trajectoire non paramétrée à la géodésique de g_J=2(E−V)G. Opérations : changement de représentation, quotient par reparamétrisations croissantes, comparaison des métriques induites, variation d'énergie. Attention : cette association ne conserve pas le temps physique.

Construisons deux systèmes mathématiques admissibles à Q⊂R², α(x)>0 lisse. A : G_A=m0 Id,V_A=0. B : G_B=m0 α(x) Id,V_B=E0(1−1/α). À énergie E0>0 leurs métriques Jacobi sont identiques, 2E0 m0 Id. Toutes les trajectoires géométriques admissibles locales sont rectilignes. Mais les vitesses physiques de B sont celles de A divisées par α(x). Sur le segment x∈[0,L], avec α=1+x/L, le rapport exact des temps de parcours vaut (1/L)∫α dx=3/2. Pas de vitesse ou temps identiques.

À E'=E0+δ, les métriques deviennent respectivement 2m0(E0+δ)Id et 2m0(E0+δα)Id (supposer les facteurs positifs). Pour δ≠0 et α'≠0, la seconde n'admet même pas la droite verticale comme géodésique : Γ^x_yy=−(1/2) ∂x ln(E0+δα)≠0. La première demeure plate à coefficient constant. Ainsi une équivalence géométrique complète sur une couche énergétique n'est pas stable à l'intervention énergétique.

**Qualification.** Construction analytique exacte dans les systèmes lagrangiens naturels, pas de preuve qu'une masse isotrope effective variable arbitraire ait une réalisation matérielle donnée. Éviter les frontières de retournement E=V où la métrique dégénère. Antériorité : [Montgomery, *Who's Afraid of the Hill Boundary?*, SIGMA 10 (2014), 101](https://www.maths.tcd.ie/EMIS/journals/SIGMA/2014/101/), DOI 10.3842/SIGMA.2014.101 ; Maupertuis–Jacobi est un acquis ancien. Le couple explicite de modèles n'établit pas une priorité internationale : il constitue un discriminant reproductible. Distinct de la projectabilité du premier passage : l'équivalence est ici celle des géodésiques non paramétrées à énergie fixée, pas la dérivée égale sur les fibres d'un état.

**Fécondité.** Étudier l'équivalence stable sous une famille d'interventions au lieu d'une seule observation. Possibles tests futurs pour une manifestation agencitique : comparer à trajectoires non paramétrées puis à trajectoires horodatées, sans prétendre une information nouvelle absente de l'histoire complète ; abandon si le temps classique suffit.

### M3 — Géométrie conique, projection et compatibilité simultanée des contraintes

**Découverte.** D03/D20/D21 (limites, structure duale, géométrie des admissibles) avec D02 (composition) ; S09/S24/S26 ; ST04/ST08/ST10/ST18. F01, F19, F26 motivent l'importance de contraintes collectives et de leur articulation.

Objets : cône convexe fermé C de vitesses admissibles au contact, métrique positive M de masse, cône polaire. Loi d'impact choisie : friction nulle, choc parfaitement inélastique, v+=P_C^M(v−). Opérations : intersection des cônes, projection métrique, composition des projections, dualité cône/polaire. De l'optimalité de projection et w=0,2v+ découle ⟨v−−v+,v+⟩_M=0 et le résidu appartient au polaire. Donc, pour cette loi, perte d'énergie cinétique = (1/2)||v−−v+||²_M ≥0. La projection est idempotente.

Contre-exemple : unité de masse, normales n1=(1,0), n2=(−3/5,4/5), C={x≥0,y≥3x/4}; v−=(−1,−1). Pour tout w∈C, v−·w≤0 ; la projection simultanée est nulle. Projection successive sur le premier demi-plan → (0,−1), puis sur le second → (−12/25,−9/25), qui **viole** x≥0. Énergie finale 0,18 J aux unités choisies, et état inadmissible. Dans l'ordre inverse, P2 v−=(−28/25,−21/25), P1 P2 v−=(0,−21/25), violant la seconde contrainte. Chacune des projections est dissipative et pourtant leur composition unique ne résout pas le contact simultané. La difficulté structurante est l'intersection des admissibles, pas seulement une non-commutation.

**Qualification.** Démonstration dans une loi de projection particulière. Contacts réels multiples, compliance, coefficient de restitution, frottement et ordre d'apparition peuvent donner des lois différentes ; ne pas universaliser P_C. Antériorité : [Moreau, *Unilateral Contact and Dry Friction in Finite Freedom Dynamics*, 1988](https://link.springer.com/chapter/10.1007/978-3-7091-2624-0_1), source éditeur (résumé : inclusions différentielles et outils convexes ; texte intégral non inspecté). La projection convexe et son identité énergétique relèvent des connaissances classiques. Pas d'originalité démontrée.

**Fécondité.** Une structuration par mécanismes locaux peut échouer à respecter les possibilités conjointes, même si chaque mécanisme est physiquement dissipatif. Étudier la compatibilité des opérateurs avant de chercher une grandeur globale. Possibilité de rapprochement avec les assemblages de ressources, sans renommer la théorie des cônes.

## B. Territoire 4 — mécanique et thermodynamique

### MT1 — Formes différentielles, clôture des bilans et obstruction locale à un potentiel de travail

**Découverte.** D01+D02 rapprochement des descriptions ; D05+D08 différence chaleur, travail et irréversibilité ; D20+D26 composition ; S01/S05/S28 ; ST04/ST12/ST18. F04/F22/F23 éclairent les échanges et couplages sans fournir une identité commune.

Objets : surface d'équilibre (S,V) d'un gaz parfait à quantité n constante, énergie U(S,V), température et pression, forme de travail ω=P dV. Opérations : différentielle extérieure, restriction à une sous-variété, intégrale de cycle, dualité travail/chaleur. Première loi réversible dU=T dS−P dV, exacte ; cette exactitude ne se transmet pas automatiquement à chaque terme.

Avec capacité thermique totale C>0 constante, S=C ln(U/U0)+nR ln(V/V0)+S0, U=C T et P=nRT/V. Donc ∂_S P=P/C et dω=(P/C)dS∧dV≠0. Pas de potentiel de travail mécanique global dont la différentielle soit ω, même localement sur une région ouverte régulière ; une isentrope unidimensionnelle peut néanmoins posséder une primitive. Ici l'obstruction est locale, non une subtile topologie de forme fermée non exacte.

Cycle rectangulaire : basse entropie S1, haute S2=S1+C ln2, V2=2V1, expansion haute, compression basse, isochores pour relier. Pour n=1 mol, C=3R/2, T(S1,V1)=300 K :
```
W_net = C·300·(1−2^(−2/3)) = 1384,505722... J.
Q_abs = C·300 ; Q_rejet = −C·300·2^(−2/3).
ΔU=0, W_net=Q_abs+Q_rejet.
```
Il s'agit d'un cycle réversible idéalisé avec échanges quasi statiques et températures ambiantes adaptées aux isochores, pas d'une efficacité Carnot à deux réservoirs. Le signe est celui du travail produit par le système. Aucune source d'énergie supplémentaire.

**Qualification.** Calcul analytique exact dans le modèle idéal. Antériorité : [J. Willard Gibbs, *Graphical Methods in the Thermodynamics of Fluids*, 1873](https://www3.nd.edu/~powers/ame.20231/gibbs1873a.pdf) ; géométrie des potentiels et cycles = physique établie. La courbure de la forme de travail n'est pas une nouvelle force. Différence avec M1 : A a une intégrale angulaire, ω une intégrale énergétique, les égaler est dimensionnellement absurde ; on peut comparer leur composition comme formes sans identifier leurs phénomènes. Aucune formule b_th imposée.

**Fécondité.** Les bilans conjoints peuvent se fermer malgré des échanges partiels non exacts. Un outil descriptif de structuration éventuellement intéressant devrait distinguer clôture globale, transformations internes et circulation partielle, mieux que leurs intégrales classiques ; pas établi.

### MT2 — Géométrie du transport stochastique et frontière physique d'une réalisation

**Découverte.** D08+D20+D26 (hors équilibre, variables conjuguées, couplage) → D05+D03 (limite d'une description continue et optimale) ; S01/S13/S22/S28 ; ST04/ST08/ST14/ST18. F04 (Brownien, travail sous rétroaction), F30 (mémoire) orientent le choix ; ici pas de rétroaction, cas contrôlé différent.

Objets : densités de probabilité, processus mécanique Brownien suramorti, bain à température T, mobilité 1/ζ, potentiel harmonique U(x,t)=k(t)(x−λ(t))²/2 avec k≥0 et centre fini, D=k_B T/ζ. Opérations : évolution Fokker–Planck, transport probabiliste, métrique W2, restriction à la classe de dispositifs réalisables. Pour une loi gaussienne initiale N(μ,σ²) avec σ>0, l'évolution reste gaussienne :
```
μdot=−k(μ−λ)/ζ,
σdot=D/σ−kσ/ζ.
u=j/p=μdot+(σdot/σ)(x−μ).
```
La production totale d'entropie moyenne pour le modèle isotherme est Σ=(ζ/T)∫ E[u²]dt=(ζ/T)∫(μdot²+σdot²)dt (J/K, et non énergie). Cauchy–Schwarz en temps donne la borne
```
Σ ≥ ζ/(T τ) [(μ1−μ0)^2+(σ1−σ0)^2].
```
Le segment droit dans (μ,σ) est la géodésique W2 entre deux gaussiennes 1D ; sa réalisabilité impose toutefois k=k_B T/σ²−ζσdot/σ≥0 et, si k>0, λ=μ+ζμdot/k. La borne seule ne donne pas le droit de réaliser la géodésique.

**Discriminant plus fort qu'un surcoût.** Par intégration de (σ²)dot=2D−2kσ²/ζ, σ1²≤σ0²+2Dτ. L'égalité nécessite k=0 presque partout (σ²>0). Alors μdot=0 presque partout (centre fini), d'où μ1=μ0. Une cible qui atteint exactement cette frontière de variance **et** change sa moyenne est irréalisable, alors que sa distance W2 et la borne entropique restent finies. Exemple dimensionné par unités : σ0=1 unité de longueur, D=1 unité longueur²/temps, τ=1 unité de temps, σ1=√3 unité de longueur, Δμ=1 unité de longueur. La cible est impossible dans cette classe. Avec k>0 strict la frontière elle-même est inaccessible ; près de k=0, λ requis peut diverger si μdot reste non nul. Les limites de commande ne sont pas des termes d'entropie inventés. Une force linéaire indépendante du centre du piège élargirait la classe et invaliderait cette impossibilité, ce qui constitue un test discriminant.

**Qualification.** Preuve analytique conditionnelle (suramorti, bain isotherme Markovien, gaussiennes, piège stable, temps fini, pas d'impulsions singulières). Antériorité : [Aurell, Mejía-Monasterio & Muratore-Ginanneschi, *Optimal Protocols and Optimal Transport in Stochastic Thermodynamics*, PRL 106, 250601 (2011)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.106.250601), DOI 10.1103/PhysRevLett.106.250601 ; les liens entre transport optimal et thermodynamique sont établis. Le contre-exemple de classe de commande est explicite, mais son originalité internationale n'est pas établie, et la littérature spécialisée des pièges contraints reste à chercher. Pas d'affirmation universelle hors de ce modèle, ni de découverte agencitique.

**Fécondité forte.** Une géométrie de coût, même exacte pour une description donnée, n'est pas une géométrie de réalisabilité pour une architecture particulière. La question potentielle est de composer une géométrie de manifestation et une structure des moyens réellement admissibles, sans confondre bornes mathématiques et mécanismes. Le simple contrôle optimal donne déjà beaucoup ; qualification ultérieure seulement si une nouvelle représentation permet de distinguer des possibilités non distinguées par les méthodes classiques à coût égal.

### MT3 — Ordre partiel des ressources et impossibilité d'un seul potentiel comme description complète

**Découverte.** D06+D05 abstraction de la représentation, D20+D03 puis ST09/ST08/ST13/ST14 ; S01/S13/S17/S19. F03/F05/F06/F30 suggèrent des transformations informationnelles à contraintes matérielles.

Objets : trois états mécaniques grossiers dégénérés à même énergie E*, mêmes dégénérescences, distribution de Gibbs uniforme, distributions de probabilité thermiques. Transformations restreintes à matrices stochastiques préservant Gibbs, donc doublement stochastiques D. Pas d'apport externe caché, pas de catalyseur, pas de travail de commande non comptabilisé ; il s'agit d'une classe algébrique, pas de l'affirmation que toute matrice soit réalisable par un dispositif concret. Opérations : multiplication, mélange convexe, composition ; relation d'ordre : majorisation. Si q=Dp, pour tout k, la somme des k plus grandes composantes de q est ≤ celle de p : choisir ces k lignes, les coefficients cumulés de p appartiennent à [0,1] et somment à k, donnant la borne. Cet ordre donne des conditions nécessaires ; l'équivalence avec la majorisation dans la classe abstraite est classique, mais n'est pas une suffisance de réalisation physique réelle.

Contre-exemple d'égalité des potentiels sans possibilité de transformation dans les deux sens : p=(0,6;0,2;0,2), q=(0,5;t;0,5−t), t∈(0,39,0,40). H=-Σp_i ln p_i. H(p)=0,9502705392 ; H(q(0,39))=0,9566011613 et H(q(0,40))=0,9433483923. Continuité et dérivée H'(t)=ln[(0,5−t)/t]<0 donnent un seul t≈0,3948904877 avec H(q)=H(p). Les énergies moyennes valent E*, les entropies k_B H sont égales et les énergies libres F=E*−k_BT H égales. Pourtant max(p)=0,6>0,5=max(q), mais top2(p)=0,8<0,5+t=top2(q). Les deux distributions sont incomparables ; aucune transformation doublement stochastique ne conduit de l'une à l'autre, ni inversement. L'identité des énergies libres ne suffit pas à déterminer la possibilité de transformation.

**Qualification.** Preuve dans la classe algébrique, d'où impossibilité dans toute sous-classe physique correspondante. Ni preuve d'une impossibilité sous contrôle externe arbitraire, ni application automatique à des niveaux non dégénérés. Pour les systèmes non dégénérés, la thermo-majorisation et les restrictions d'opérations ont des antériorités substantielles : [Horodecki & Oppenheim, *Fundamental limitations for quantum and nanoscale thermodynamics*, Nature Communications 4, 2059 (2013)](https://www.nature.com/articles/ncomms3059), DOI 10.1038/ncomms3059. Ici le raisonnement est classique. Originalité non établie, contrôle négatif contre une description par un seul potentiel.

**Fécondité.** Préserver un ordre partiel des manifestations/transformations, plutôt que supposer un classement scalaire total. La théorie des ressources l'établit déjà dans des cadres précis ; ne pas substituer la lettre b à une fonction monotone. Question ouverte pour le programme : si une classe de transformations conserve une manifestation agencitique mais change sa réalisabilité ou son coût, quelle structure relationnelle, déjà connue ou nouvelle, décrit le couple ?

## C. Synthèse indépendante et décisions

Les constructions sont réellement distinctes : M1 connexion/holonomie, M2 quotient géodésique et équivalence dépendante d'une couche énergétique, M3 cônes/polaire/projection, MT1 formes différentielles non exactes et bilans, MT2 géométrie probabiliste et contrainte de réalisation, MT3 semi-groupe stochastique et ordre partiel. Pas une simple liste de domaines. Les opérations et leurs limites diffèrent. Les preuves sont analytiques ; les calculs élémentaires (angle, travail, entropies et racine par 50 itérations de dichotomie) ont été exécutés en JavaScript hébergé ; aucune simulation de robot, expérience matérielle ou estimation de b n'a été exécutée.

Rapprochements à préserver sans unification prématurée :
- M1 et MT1 : opérations fermées dans un espace de configuration et effets intégrés non nuls, mais unité, objet, loi de conservation et mécanisme différents. M1 peut avoir ΔK=0 aux extrémités sans annuler sa phase ; MT1 peut avoir ΔU=0 tout en réalisant un travail net compensé par la chaleur. Le rapprochement ne prouve aucune loi d'agencité et réfute une identification automatique entre structuration et dissipation.
- M2 et MT2 : une géométrie utile pour une représentation ou une borne peut perdre la stabilité sous variation de ressources et de réalisation. Les deux constructions fournissent des discriminants exacts, pas des ajustements numériques.
- M3 et MT3 : la possibilité conjointe ne découle ni de l'admissibilité locale successive ni de l'égalité d'un scalaire. Le premier utilise des cônes de vitesses physiques, le second un ordre sur probabilités ; ne pas les confondre.

Priorité scientifique proposée (maturation ultérieure, non revendication) : 1) compatibilité de la géométrie d'effets et de la réalisabilité physique (MT2, M3) ; 2) stabilité des équivalences sous familles d'interventions (M2, MT3) ; 3) éventuellement holonomie d'une manifestation issue de couplages (M1, MT1), si non redondante. La qualification doit partir de mécanismes ou dispositifs distincts, mesurer le gain par rapport aux connexions mécaniques, géodésiques, problèmes de contrôle contraint, thermodynamique stochastique et théories de ressources. Abandonner si les descriptions classiques donnent l'intégralité des résultats au même coût et à la même portée. Ne pas modifier les équations agencitiques. Le monde scientifique connaît déjà la plupart des structures employées ; les exemples explicites clarifient les conditions d'une éventuelle composition du programme, mais aucun principe fondamental nouveau n'est établi. Aucune nécessité actuelle d'une nouvelle formule ou d'une grandeur globale.

**Limites explicites.** Pas de prétention à une recherche exhaustive d'antériorités pour chacun des exemples précis ; primaires consultées comme contrôle des formalismes, Moreau limité au résumé. La source historique avancée et la compatibilité des paramètres b n'ont pas été recalculées et restent conditions avant toute identification agencitique. Aucun modèle de ce rapport ne remplace le substrat thermodynamique ou le substrat mécanique entier. Aucun fichier historique modifié.
