# Territoire 1 — Mécanique pure : maturation et nouvelles compositions (passage suivant 07)

Direction scientifique : Ir Gilbert BEMWIZ. Équipe indépendante. Références : campagne 06 `6e4c3deed81cfb2558954beae31db52e01d16838`, carnet M1–M3 blob `1c1a5f10ac710a21b04eff0ae04b5ee6433bc8aa`, campagne 07 `35553a7977c10cb94b429b7f37137ef21aea9064` (A quotient et B rang), référentiel transversal [méthodologique Lobi, 9d311826](https://github.com/Gilbert243/lobi/blob/9d311826/docs/recherche/METHODOLOGIE-RECHERCHE-SCIENTIFIQUE.md) relu intégralement. Le mandat est mathématique et mécanique : pas de géométrie d'agencité, pas d'équation nouvelle associée au concept, pas de fusion forcée des structures. Les identifiants D/S/ST/F renvoient aux registres consultés dans le passage 06. Les phénomènes servent à générer des interrogations, pas de preuves par analogie.

## 1. Trois problèmes directeurs, espace de découverte

**M1.** Connaître la phase d'un chemin cyclique ne dit pas quels effets sont possibles avec des amplitudes et des efforts de reconfiguration bornés. Soupçon : il existe une frontière calculable par l'ordre des ressources de forme, distincte de la seule courbure. D07/D11 → D04/D10 → D20/D21 ; S05/S24/S26, ST06/ST08/ST11/ST14, F19/F20. Anticipation : la borne devrait être saturable par un chemin constructible, non par une estimation statistique. Abandon si la borne résulte seulement d'une norme arbitraire sans interprétation mécanique, ou si le contrôle des gaits donne déjà un résultat identique.

**M2.** Connaître toute la géométrie non horodatée d'une couche énergétique est insuffisant (06). Combien d'interventions distinctes en énergie faut-il dans une famille de mécanismes pour lever cette indétermination ? D07/D04/D20/D25 → D09 (intervention discriminante), S03/S11/S17/S18, ST12/ST13/ST15/ST08, F01/F35. Anticipation : deux niveaux pourraient laisser une transformation non triviale, trois l'éliminer dans une classe bien spécifiée. Abandon du seuil universel si une hypothèse indispensable n'est pas satisfaite ; ne pas confondre nombre de couches intégralement observées avec nombre de trajectoires échantillonnées.

**M3.** La composition séquentielle de projections élémentaires n'est pas toujours une projection conjointe (06) ; le saut de rang de contraintes linéaires dures peut être régularisé de plusieurs façons (07). Soupçon : il existe un critère exact, beaucoup plus informatif qu'un contre-exemple, et une singularité d'orientation propre aux contraintes unilatérales absente de la géométrie des noyaux. D03/D20/D21/D02 → D11, S09/S24/S26, ST04/ST08/ST10/ST18, F01/F19/F26. Anticipation : distinguer non-admissibilité, admissibilité mais violation de la loi de projection, et égalité de l'opération composée. Ne pas substituer un algorithme de contact à une loi de choc réelle.

## 2. Voie A et B — M1 : connexion, holonomie et ressources cinématiques

### Maturation

Objet intrinsèque : fibré principal d'orientations, base de formes, connexion de transport horizontal ; groupe SO(2) abélien, action de rotation libre dans le modèle. Un changement de section ajoute une différentielle exacte localement ; courbure et holonomie restent intrinsèques. Concaténation des chemins : composition des holonomies, inversion : holonomie inverse. Pour une boucle contractile, Stokes donne la phase par intégrale de courbure ; pour boucle non contractile, la classe topologique peut intervenir même si la courbure est nulle localement. L'angle réalisé est modulo 2π, la phase relevée sur R décrit l'histoire. Symétrie de rotation et conservation du moment axial sont hypothèses cardinales ; un couple externe, friction axiale, contraintes nonholonomes différentes, topologie du mécanisme ou impulsion modifient le bilan. La somme des phases est justifiée dans cette classe abélienne seulement, non une règle universelle de composition de mécanismes.

Acquis plateforme mécanique : I0>0, m>0, rayon r>0 de la masse mobile et angle relatif φ. À moment axial nul, θdot=−α(r)φdot, α=mr²/(I0+mr²), A=α dφ, dA=α' dr∧dφ. L'exemple de la boucle du passage 06 est conservé, non réexécuté. À moment axial constant P non nul, la relation devient θdot=P/(I0+mr²)−α(r)φdot : phase géométrique et dérive dynamique sont distinctes. Reparamétrer un chemin fermé conserve le terme géométrique mais modifie le terme de dérive en général. Le moment axial n'est donc pas un détail que l'on peut éliminer indépendamment du contrat.

### Construction M1-R : budget de variation et frontière exacte

Fixons un corridor radial [r_−,r_+] avec r_->0, deux bornes physiques imposées, point de départ r_- et mouvement fermé en forme à φ relevé (aucun enroulement net). Considérons seulement les courbes absolument continues avec variation angulaire totale Vφ=∫|φdot|dt≤Lφ. Les bornes sont des ressources cinématiques du mécanisme, pas une norme de dissipation. Alors
```
sup |Δθ_geom| = (α(r_+)−α(r_-)) Lφ/2.
```
**Preuve.** Décomposer dφ en variation positive et négative. Comme φ(T)=φ(0) dans le revêtement, chacune a masse Vφ/2. L'intégrale ∫α dφ est donc différence de deux intégrales chacune dans [α_- Vφ/2, α_+ Vφ/2]. L'écart est ≤(α_+−α_-)Vφ/2. α est croissante en r. Égalité par une boucle à quatre segments, montée radiale sans tourner, rotation de Lφ/2 à r+, retour radial sans tourner, rotation inverse à r_-. On peut choisir des vitesses régulières nulles aux extrémités de chaque segment, avec un temps suffisamment long : aucune impulsion ni angle discontinu requis. Inversion réalise signe opposé. Toute phase intermédiaire relevée est accessible par réduction de l'amplitude angulaire. Ainsi l'ensemble de phases est exactement un intervalle et sa projection dans SO(2) peut couvrir le cercle si son demi-amplitude atteint π.

Si le budget de variation radiale V_r≤L_r est aussi imposé, avec r(0)=r_-, tout maximum atteint r_* vérifie r_*−r_-≤L_r/2, car le rayon doit revenir. Remplacer r_+ par min(r_+,r_-+L_r/2) donne la **frontière exacte conjointe**, avec la même boucle saturante. Inversion de cette formule donne l'amplitude angulaire minimale nécessaire à une phase donnée lorsque le corridor et L_r sont fixés, sauf si αdifference=0 (phase non nulle impossible). À r(0) arbitraire, les excursions des deux côtés peuvent être comparées : une trajectoire atteignant minimum r_a et maximum r_c et revenant exige au moins 2(r_c−r_a), et les extrêmes de α fournissent la borne ; si le trajet passe par les extrêmes dans une seule excursion, la même construction atteint la borne avec rayon initial intermédiaire. Il reste un problème scalaire de maximisation du chord α(r_c)−α(r_a) sous corridor, excursion et r_initial∈[r_a,r_c]. Ce problème ne requiert pas réintégrer la dynamique de l'orientation.

**Contre-épreuve topologique.** Si le relèvement angulaire a un enroulement n∈Z, ∫dφ=2πn. En écrivant α=α_c + (α−α_c), α_c=(α_++α_-)/2 :
```
|Δθ_geom + 2πα_c n| ≤ (α_+−α_-)Vφ/2.
```
Le budget doit satisfaire Vφ≥2π|n| ; la borne de la boucle contractile ne peut être appliquée sans le terme d'enroulement. À rayon constant, n=1 donne Δθ_geom=−2πα, en général non nul malgré la courbure non visitée sur le chemin. Ce résultat ne contredit pas Stokes : la boucle n'est pas contractile dans le cylindre des formes. Si les domaines physiques autorisent un passage par r=0, la coordonnée polaire et le fibré lisse du modèle exigent réexamen.

**Contrôle numérique ciblé** I0=m=1 en unités appropriées, r_-=1 m,r_+=2 m, Lφ=4 rad, L_r=2 m : α-=0,5, α+=0,8 ; frontière 0,6 rad et boucle explicite 2 rad à chaque extrême. Si L_r=0, phase contractile nulle. Si la phase recherchée impose Δθ=0,3 rad, variation angulaire minimale 2 rad dans ce corridor. Le résultat ne démontre aucun rendement énergétique ni minimum de travail. Les actionneurs peuvent avoir leurs propres masses, pertes, vitesses maximales ; à temps imposé ou énergie bornée, la boucle saturante peut être irréalisable. Une limite de temps, couple, effort de serrage, espace de collision ou précision exige dynamique augmentée. Le choix de variations totales est motivé par les courses d'actionneurs, pas par une jauge arbitraire : il est attaché aux coordonnées physiques du mécanisme.

**Antériorités vérifiées.** Kelly & Murray, [Geometric phases and robotic locomotion](https://doi.org/10.1002/rob.4620120607), 1995, [rapport auteur](https://www.cds.caltech.edu/~murray/preprints/cds94-014.pdf), aborde déjà contrôlabilité, choix de cycles et règle d'aire pour groupe abélien. Bloch et al., [Nonholonomic Mechanical Systems with Symmetry](https://authors.library.caltech.edu/records/rawy5-knx49), primaire, pose des conditions de conservation/non-conservation du moment et connexions nonholonomes. Les techniques géométriques et d'optimisation de gaits ne sont pas nouvelles. Notre frontière est un petit résultat exact dans un contrat de variations totales ; priorité internationale non établie, pas d'avantage face aux meilleurs optimiseurs démontré. **Décision : conserver comme benchmark transparent de composition géométrie/ressources ; approfondir seulement si contraintes supplémentaires donnent un résultat non couvert**, avec comparaison aux méthodes de contrôle optimal.

## 3. M2 : quotient géodésique et intervention minimale

### Maturation

Objet : systèmes naturels à L=G(q)(qdot,qdot)/2−V(q), G métrique positive, énergie E, zone de Hill régulière E>V. La métrique Jacobi g_E=2(E−V)G encode des trajectoires géométriques, non le temps physique. Opérations : changement de coordonnées commun aux deux systèmes, quotient par reparamétrage monotone, comparaison projective, variation de couche. Invariants : collection de géodésiques non paramétrées sur même domaine étiqueté, non leur vitesse, horloge ou énergie absolue si la calibration change. Une homothétie positive constante de métrique préserve la connexion géodésique. Une transformation conforme variable préserve en général les angles, pas la structure projective. Les systèmes de 06 ont montré qu'une couche ne suffit pas. Campagne 07 A a montré l'importance du contexte des tests pour une réduction. Ici le contexte est une famille physique d'énergies et le quotient est continu, pas une partition finie.

### Construction M2-E : seuil exact à trois couches dans la classe conforme

Soit domaine connexe Q de dimension n≥2, deux potentiels lisses V,W avec V non constant, métriques cinétiques G et Gtilde=αG, α(q)>0. On suppose un même repère de configuration et une même calibration des valeurs d'énergie E, sur un domaine où tous E considérés dépassent V,W. Pour une énergie E, les métriques de Jacobi sont conformes de rapport f_E=α(E−W)/(E−V). Si elles ont les mêmes géodésiques non paramétrées locales pour toutes directions, alors f_E est constant sur Q. **Rappel/preuve :** une variation conforme e^{2u}g change les symboles de Christoffel par δ^i_j u_k+δ^i_k u_j−g_jk u^i ; l'équivalence projective exige que la contraction sur (v,v) soit colinéaire à v pour tout v. Prendre v⊥grad u non nul (n≥2) donne −||v||² grad u colinéaire à v, donc grad u=0. Connexité donne l'homothétie globale sur Q.

Si équivalence aux deux niveaux distincts E1,E2, alors
```
α(E1−W)=c1(E1−V)
α(E2−W)=c2(E2−V), c1,c2>0.
```
Soustraction donne α = [c2 E2−c1 E1+(c1−c2)V]/(E2−E1). La deuxième inconnue αW est aussi affine en V, donc W est une transformation fractionnaire de V sur le domaine positif. Deux couches laissent ainsi une famille à deux constantes, éventuellement non triviale.

Pour une troisième énergie E3 distincte, mettre t=(E3−E1)/(E2−E1) ; α(E3−W)=(1−t)c1(E1−V)+t c2(E2−V). Si équivalence, cela doit être c3(E3−V). V non constant impose égalité des coefficients constant et variable :
```
c3=(1−t)c1+t c2,
(1−t)c1 E1+t c2 E2=c3[(1−t)E1+tE2].
```
La différence est t(1−t)(c2−c1)(E2−E1), donc c1=c2=c3. Il en résulte α constant positif et W=V. Réciproquement ces conditions donnent équivalence de toutes couches communes. **Théorème limité : trois couches intégralement observées sont nécessaires au pire cas et suffisantes pour identifier la famille conforme à une homothétie de masse près**, si V non constant, n≥2 et niveaux communs calibrés. Cela ne prétend pas identifier des systèmes non conformes ou l'énergie absolue.

**Témoin montrant que deux couches ne suffisent pas.** En unités normalisées, Q=(0,1)×R, G=Id, V=x. E1=2,E2=3, c1=1,c2=2 ; α=4−x, W=(6−x)/(4−x). Toutes les énergies énumérées sont au-dessus des deux potentiels (W∈(1,5;5/3)). Aux deux couches choisies les métriques sont exactement homothétiques. À E3=5/2, rapport (4−1,5x)/(2,5−x), dérivée positive 0,25/(2,5−x)² non nulle. Le lemme garantit que certaines géodésiques diffèrent, sans prétendre chaque chemin différent. Les masses métriques sont positives ; une réalisation matérielle de toute métrique conforme variable n'est pas prouvée. Ce modèle est une construction lagrangienne naturelle.

**Limites et généralisation.** V constant : les deux équations imposent α,W constants, mais W n'est pas nécessairement V ; toutes les trajectoires non horodatées d'un système sans gradient de potentiel restent les mêmes pour tous niveaux. Les offsets énergétiques indépendants ou calibrations différentes changent l'interprétation W=V ; pour une calibration affine commune, la relation doit être transportée. Une dimension : l'information des courbes non paramétrées locales est beaucoup plus pauvre, le lemme de conformité ne s'applique pas. Les systèmes projectivement équivalents non conformes sont un territoire distinct, avec classification déjà bien développée. Des trajectoires horodatées peuvent distinguer bien davantage ; notre résultat n'est pas un seuil statistique de trois mesures ponctuelles.

**Antériorités vérifiées.** Montgomery, [Who's Afraid of the Hill Boundary?](https://www.maths.tcd.ie/EMIS/journals/SIGMA/2014/101/) (2014), pour limites de Jacobi ; Matveev & Trautman, [A Criterion for Compatibility of Conformal and Projective Structures](https://link.springer.com/article/10.1007/s00220-013-1850-7) (2014), traite l'unicité conforme/projective à facteur constant près ; [article auteur](https://users.fmi.uni-jena.de/~matveev/Datei/mt1.pdf), relation projective des connexions. Le seuil trois couches est une déduction exacte et relativement élémentaire de ce patrimoine plus dépendance affine en E ; son antériorité spécifique n'a pas été établie exhaustivement. **Décision : candidat à maturation prioritaire**, car fournit un seuil identifiable et une expérience discriminante abstraite. Rechercher les antériorités d'identification inverse des systèmes naturels par trajectoires à multiples niveaux ; déclasser si déjà directement établi, ou si mesure d'horloge donne une solution triviale au besoin réel.

## 4. M3 : composition d'impacts, complémentarité et dégénérescence orientée

### Maturation

Objet : espace tangent des vitesses avec métrique de masse M>0, cône admissible fermé convexe C, projection pour loi parfaitement inélastique frictionless. Contrainte unilatérale n·v≥0, transformée par racine de M vers géométrie euclidienne (normales transformées et normalisées). L'opérateur P_C est homogène positif, idempotent, nonexpansif et dissipation cinétique par décomposition orthogonale de Moreau. Sous changement de coordonnées linéaire inversible **avec transport de la métrique** cette propriété est intrinsèque. Sous changement matériel de masse, même géométrie de position peut modifier la complémentarité des impulsions. Intersections des cônes vs compositions de projections, ordre et multiplicateurs, singularités de rang. Les forces/impulsions de contact sont distinctes des vitesses : une vitesse unique n'identifie pas toujours la répartition des impulsions si normales redondantes. Frotter, restituer, compter la compliance ou modifier la séquence physique de contacts change la loi ; pas de déduction universelle de P_C.

### Construction M3-C : condition exacte pour composer deux lois élémentaires une seule fois

Deux demi-espaces par l'origine H_i={v:n_i·v≥0}, normales unitaires, c=n1·n2∈[-1,1]. Posons P_i(v)=v+max(0,−n_i·v)n_i. Alors
```
P2 P1 = P_(H1∩H2) sur tout l'espace
iff c∈{−1,0,1}.
```
Même critère dans ordre inverse.

**Preuve, suffisance.** c=1 : demi-espaces identiques, idempotence. c=−1 : intersection hyperplan, projection successive supprime exactement composante normale quel que soit son signe. c=0 : les corrections sont indépendantes orthogonales, chaque composante inadmissible est annulée et les autres préservées ; c'est exactement la projection métrique sur l'intersection.

**Nécessité.** −1<c<1, c≠0. u=n2−c n1≠0, vecteur test v=−n1−u en unités de vitesse. P1v=−u, n2·P1v=−(1−c²). Puis w=P2 P1v=−u+(1−c²)n2. On a n2·w=0, n1·w=c(1−c²).
- c<0 : w viole première contrainte, donc impossible que ce soit la projection conjointe.
- c>0 : w satisfait les deux, mais v−w=−n1−(1−c²)n2. (v−w)·w=−c(1−c²)<0 ; la projection sur un cône exige orthogonalité du résidu et de w (variations admissibles 0 et 2w). Il s'agit d'une **sortie admissible et dissipative mais non conforme à la loi mécanique conjointe**. L'admissibilité seule ne peut certifier la solution.
Échanger les indices prouve l'autre ordre.

**Test de robustesse.** 181 angles entiers de 0 à 180 degrés ; pour chaque angle, témoin v ci-dessus évalué en JS. 89 cas aigus admissibles mais non orthogonaux, 89 obtus inadmissibles, 3 cas colinéaires/orthogonal satisfaisant, aucun désaccord tolérance 1e-10. Il s'agit d'un contrôle de formule et non d'une preuve par recherche numérique.

Généralisation : appliquer M^{1/2} aux vitesses et M^{-1/2} aux normales. La condition orthogonale est n1^T M^{-1}n2=0, ou colinéarité. Si le matériau ou la distribution de masse change, la composition peut donc devenir non exacte sans changer les directions géométriques des contraintes dans le repère d'origine. Pour un système à plusieurs normales mutuellement orthogonales (après identification des colinéaires), les projections indépendantes donnent la projection conjointe ; la caractérisation de toutes familles finies arbitraires pour une séquence particulière n'est pas déduite de ce théorème. Ne pas confondre avec la convergence de Dykstra et corrections mémorisées, qui traite justement le problème de projection conjointe quand un seul passage ne suffit pas.

### Construction M3-S : singularité orientée absente du modèle de rang 07

Prenons n1=(1,0), n2=(-cos ε,sin ε), C_ε={x≥0,-cos ε x+sin ε y≥0}, ε∈(-π/2,π/2). À ε=0 deux normales antiparallèles et C_0={x=0}, un axe entier. Pour ε>0 les contraintes imposent y≥cot ε x≥0, le cône se contracte vers **demi-axe vertical positif** ; pour ε<0 demi-axe négatif. L'ensemble limite d'une famille unilatérale dépend donc du **signe** de la dégénérescence, non seulement de son rang. Prouvons une discontinuité d'opération sans échantillonnage : v=(0,-1), ε>0, v·w≤0 pour tout w∈C_ε, donc P_Cε v=0 ; ε<0 et ε=0, v∈C_ε, donc projection v. De même pour v=(0,1), côté opposé. Les limites unilatérales ne coïncident pas. Ce mécanisme est distinct de 07 B où deux égalités dures donnaient C_ε={0} pour ε≠0 et un axe complet au rang réduit. L'orientation et le caractère inégalitaire changent la géométrie des possibles.

Pour démontrer les limites d'ensembles au sens séquentiel local : une suite w_ε bornée dans C_ε pour ε→0+ vérifie x_ε≤tan ε y_ε, y_ε≥0, donc limite x=0,y≥0 ; réciproquement tout point de ce demi-axe est admissible à chaque ε>0. Le raisonnement négatif est symétrique. Les résultats concernent des cônes de vitesse instantanés dans un modèle d'impact, pas la réalisation matérielle d'une famille d'obstacles de géométrie variable ni l'évolution complète d'une trajectoire. Toute affirmation de continuité via compliance doit introduire le modèle de compliance et ses paramètres, comme la campagne 07 B le faisait pour des pénalités mathématiques.

**Antériorités vérifiées.** Moreau [Unilateral Contact and Dry Friction in Finite Freedom Dynamics](https://link.springer.com/chapter/10.1007/978-3-7091-2624-0_1) 1988 (notice/abstract), Bauschke & Borwein [projection algorithms for convex feasibility problems](https://doi.org/10.1137/S0036144593251710), SIAM Review 1996, et Bauschke et al., [Dykstra's alternating projection algorithm for two sets](https://cmps-people.ok.ubc.ca/bauschke/Research/02.pdf) 1994, distinguent projections itérées / problème de projection, sources primaires auteur et éditeur. Bregman et al. [projection onto intersections via halfspaces](https://doi.org/10.1016/j.jat.2003.08.004), 2003, traite la projection sur intersection de deux demi-espaces et algorithmes. La géométrie des cônes, des conditions KKT et des dégénérescences est classique ; le critère c∈{-1,0,1} et sa décomposition exacte ont une originalité internationale non établie. **Décision : conserver comme diagnostic de conformité des opérateurs et du choix de régularisation, pas de nouvelle loi de choc.** Une suite justifiée doit comparer coûts et erreurs des meilleurs schémas de contact sous une classe matérielle vérifiée, sans supposer que projection mécanique idéale est toujours vraie.

## 5. Confrontation des trois structures au sein de la mécanique

Voie B n'impose pas une géométrie universelle. M1-R est une frontière de phases relevées sous variation de forme et topologie ; M2-E est une identifiabilité d'une structure projective sous interventions énergétiques de profils complets ; M3-C/S est une exactitude d'opérateurs et une limite orientée de contraintes. Les trois résultats ont des objets, des opérations et des notion d'accessibilité différentes. La géométrie donne parfois une construction saturante (M1), une limite d'information (M2) ou une impossibilité d'utiliser des opérateurs apparemment compatibles (M3). La convergence thématique est la nécessité de garder les hypothèses de transformation avec les objets, non une assimilation des opérateurs.

Campagne 07 A : le quotient dépendait de la famille de tests. M2-E est un témoin continu, de famil­le conforme, où agrandir les contextes de deux à trois niveaux restaure une identification précise. Pas d'identification à la partition booléenne A. Campagne 07 B : M3-S complète les égalités linéaires par unilatéralité et limites orientées ; la distinction entre rang et structure d'inégalités devient importante, mais aucun lien matériel entre pénalité Tikhonov et raideur de choc n'est affirmé. M1-R complète la géométrie d'effet de 06 par une frontière sous deux ressources cinématiques conjointes, sans appeler une borne de variation « énergie ».

Monde avant : géométrie mécanique, projetivité, Jacobi, contrôle optimal, projection convexe et contacts sont établis. Monde après cette séance : quatre déductions analytiques bornées (une frontière exacte, un seuil d'identification, un critère de composition, une singularité d'orientation) donnent des contrats de qualification précis et falsifiables. Aucune priorité mondiale établie ; aucune mesure matérielle exécutée. Sans ce travail, ces quatre témoins et leurs articulations ne figureraient pas dans le portefeuille, mais on ne peut revendiquer une perte de connaissance internationale tant que l'antériorité et l'utilité face aux méthodes classiques ne sont pas établies.

**Priorisation.** M2-E : candidat le plus net pour vérifier les antériorités spécifiques et le gain d'information sous intervention. M3-C/S : excellent contrôle analytique de compatibilité et limites d'idéalisation. M1-R : benchmark exact mais dépendant d'une norme de ressource cinématique, pas loi de coût physique. Suspendre l'extension si elle ne fait que renommer l'identifiabilité, le contrôle optimal ou la complémentarité. Les quatre preuves sont internes au modèle ; aucune géométrie du concept d'agencité et aucune fusion des trois objets.

## 6. Reproductibilité (code effectivement exécuté en JavaScript hébergé)

```js
let checks=0, failures=0, acuteFeasibleWrong=0, obtuseInfeasible=0, specialWrong=0;
const dot=(a,c)=>a.reduce((s,x,i)=>s+x*c[i],0);
const add=(a,c,k)=>a.map((x,i)=>x+k*c[i]);
const proj=(v,n)=>add(v,n,Math.max(0,-dot(v,n))), n1=[1,0];
for(let j=0;j<=180;j++){
  let t=Math.PI*j/180, n2=[Math.cos(t),Math.sin(t)],c=n2[0],
  u=add(n2,n1,-c),v=add(n1.map(x=>-x),u,-1),w=proj(proj(v,n1),n2);
  let feas=dot(w,n1)>=-1e-10&&dot(w,n2)>=-1e-10,
  orth=Math.abs(dot(add(v,w,-1),w))<1e-10;
  checks++;
  if(j===0||j===90||j===180){if(!feas||!orth)specialWrong++}
  else if(c>0){if(feas&&!orth)acuteFeasibleWrong++;else failures++}
  else{if(!feas)obtuseInfeasible++;else failures++}
}
console.log({checks,failures,acuteFeasibleWrong,obtuseInfeasible,specialWrong,phaseBound:(.8-.5)*4/2});
```
Sortie observée : checks=181, failures=0, acuteFeasibleWrong=89, obtuseInfeasible=89, specialWrong=0, phaseBound=0.6000000000000001. Les autres résultats sont des démonstrations algébriques directes (pas d'exécution matérielle). Aucune ref déplacée, aucun calcul coûteux.
