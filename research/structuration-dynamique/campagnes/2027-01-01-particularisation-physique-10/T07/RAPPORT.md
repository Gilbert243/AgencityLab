# Territoire 7 — Particularisation des structures dans un système électrothermomécanique

**Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab. Campagne 10.** Contribution indépendante. Modèle physique concentré dérivé des bilans, résultats analytiques exacts dans ce contrat, contrôles computationnels explicites. Pas de modèle universel des trois substrats, pas de nouvelle force, pas d'agrégation des trois manifestations agencitiques.

## 1. Continuité, fondements et déplacement de l'objet

Références : [campagne 09, 8189371](https://github.com/Gilbert243/AgencityLab/commit/8189371b76c78bbb6fb4c4649e4d83672e283b61), référentiel FA01–FA32, constructions 07 (graphe à bilans), 08 (coopération sous contexte), 09 (invariants et rôles) et confrontation 06 ; [campagne 08, 5167216](https://github.com/Gilbert243/AgencityLab/tree/516721662ebb08ec48f09797188e14e5cb0956fc/research/structuration-dynamique/campagnes/2027-01-01-maturation-territoires-08), territoires ME, thermo, triple et contre-expertise bilatérale. Le modèle triple GENERIC de 05 a déjà montré la coexistence de la conservation et de la dissipation d'un système fermé. Nous ne le répétons pas : nous examinons **pourquoi une réduction qui préserve parfaitement une partie mécanique et un bilan énergétique peut échouer après couplage à la thermodynamique**, et quand on peut la restaurer exactement sans conserver tous les états électriques.

FA01/FA29 imposent le contrat de conservation/échanges, FA02/FA03/FA25 distinguent frontière et état complet, FA20/FA21 et FA30 la compatibilité d'interface et la substitution sous conditions, FA31 l'invariance de représentation, FA32 la multiplicité des réalisations à même manifestation. La distinction constitution/articulation/manifestation (FA26/FA27) et les trois manifestations distinctes (FA28) sont préservées, pas transformées en équations supplémentaires.

Séquences : D01/D02 (retrouver les bilans d'un couplage électromécanique), D08 (inclure la chaleur réellement produite), D15 (décomposer les modes), D06 (abstraire les coordonnées cachées), D04/D03 (challenger la suffisance d'une projection), D11/D20 (symétrie et énergie quadratique), D10/D22 (explorer les réductions et changement de régime). S01/S03/S05/S09/S11/S12/S14/S18/S21/S28 ; ST04/ST07/ST08/ST09/ST10/ST11/ST13/ST14/ST16/ST18. Les phénomènes F20, F22, F23 et F30 orientent respectivement le bilan, le couplage, la conversion et la mémoire ; aucun de ces phénomènes historiques n'est prétendu reproduit. D23 et ST15 interviennent à la fin pour la modification de frontière. Le contrat continu et sa preuve de fermeture sont des hypothèses locales (A6), pas des conséquences universelles des fondements.

## 2. Construction physique : dispositif électromécanique dissipatif dont les pertes sont thermiquement comptées

Un modèle local à paramètres concentrés associe une masse m>0, ressort k>0, position q, vitesse v, frottement visqueux d≥0 ; circuits inductifs dont x∈R^n est la coordonnée énergétique, thermique concentrée T>0, capacité C>0. Les indigences du modèle sont explicites : inductances constantes, petit déplacement, transducteur réciproque idéal, pas de rayonnement ni de flux de matière, température homogène. Pour des inductances constantes L SPD, x=L^{1/2}i, l'énergie électromagnétique des circuits est ||x||²/2 en J. Les variables de circuit ne sont pas les champs Maxwell complets ; le modèle exige une approximation quasi-statique adéquate.

Le couplage réciproque d'un transducteur linéarisé est décrit par un vecteur g (les équations ci-dessous fixent ses unités). R(T) est la matrice de relaxation résistive dans les coordonnées énergétiques, symétrique positive semi-définie, lisse. Par exemple R(T)=L^{-1/2}R_phys(T)L^{-1/2}, en s⁻¹. Un effort mécanique F externe, des tensions u (B est la matrice de ports normalisée) et un réservoir à température T_r>0 avec conductance thermique H≥0 en W/K décrivent l'ouverture. On pose

    q̇ = v
    m v̇ = −k q − d v − gᵀ x + F
    ẋ = g v − R(T)x + B u
    C Ṫ = d v² + xᵀR(T)x − H(T−T_r).

Le signe réciproque des termes g annule leur échange net d'énergie ; le frottement mécanique et la résistance déposent leurs pertes dans **le même corps thermique**. Ce modèle est physiquement motivé par un générateur linéaire idéal avec des circuits inductifs résistifs et un support thermique commun. Ce n'est pas un appareil construit ni une certification de profondeur de peau, rayonnement, ou paramètres d'un matériau.

### Bilan exact et statut de la frontière

L'énergie totale interne E=kq²/2+mv²/2+||x||²/2+CT (constante de référence omise) satisfait

    Ė = Fv + xᵀBu − H(T−T_r).

Le travail des deux ports et la chaleur extérieure sont explicites. S_corps=C ln(T/T_ref)+constante. Dans la frontière élargie corps + réservoir idéal (pas de transport entropique des deux ports de travail idéaux), le taux de production est

    σ_tot = (d v² + xᵀR(T)x)/T + H(T−T_r)²/(T T_r) ≥ 0.

Preuve : dS_corps/dt=C Ṫ/T et le réservoir reçoit H(T−T_r)/T_r ; addition. Le réservoir idéal n'est pas une réserve finie d'énergie : si l'on demande une disponibilité globale de chaleur, son état et budget doivent être modélisés séparément. Le système étudié est **fermé et isolé** si F=u=H=0 : E constante et production d'entropie non négative. Si H>0 ou un port de travail est actif, le corps est ouvert aux échanges énergétiques (sans échange de matière) ; son entropie peut décroître lorsque l'export est suffisant. Les deux frontières ne donnent pas les mêmes conservations.

La température reste positive pour T(0)>0 : C Ṫ≥−H(T−T_r), d'où T≥min(T(0),T_r)>0 ; en cas isolé T non décroissante. Dans le cas isolé, les stockages positifs bornent q,v,x,T, et une R lisse sur le compact thermique atteint assure une existence globale de ce modèle. Les affirmations d'existence avec forçage arbitraire ne sont pas déduites. L'invariance de E et l'inégalité de S ne garantissent pas à elles seules une quelconque atteignabilité de cible : les graphes 09 et coupures de T02 restent des contrats supplémentaires.

## 3. Contre-exemple : une réduction électromécanique exacte cesse de l'être lorsqu'on ajoute le corps thermique

Prenons une décomposition orthogonale fixe x=(y,h), sous-espace conservé y et modes électriques cachés h. Supposons g=(g_y,0), B=(B_y,0), et R(T)=diag(R_y(T),R_h(T)) pour toutes températures admissibles (blocs symétriques). Les ports mécaniques et électriques externes ne voient pas h directement. À température imposée fixe, le système q,v,y se ferme exactement pour les mêmes entrées : le secteur h n'intervient pas. Mais lorsque T est dynamique, la puissance dissipée hᵀR_h(T)h entre dans sa dérivée. Si R_h>0, une réduction oubliant h ne ferme en général plus le système q,v,y,T. Ce n'est pas une contradiction du modèle électromécanique isotherme : son contrat a changé.

Ajoutons l'énergie totale des modes cachés e_h=||h||²/2. Elle donne

    ė_h = −hᵀR_h(T)h ;
    C Ṫ = d v² + yᵀR_y(T)y − ė_h − H(T−T_r).

La réduction (q,v,y,T,e_h) est **exacte pour toutes préparations h** dans la sphère d'énergie si et seulement si R_h(T)=r(T)I pour toutes températures du contrat. Suffisance immédiate : ė_h=−2r(T)e_h. Nécessité : si une matrice symétrique n'est pas scalaire, deux vecteurs unités propres associés à valeurs distinctes ont même norme mais puissances dissipées différentes. Les dérivées thermiques et d'énergie cachée diffèrent à même état réduit. Avec un h de dimension 1, le critère est automatiquement satisfait si h reste découplé des ports.

Témoin explicite à T₀=300 K, q=v=y=0, h=(1,0) ou (0,1) dans coordonnées √J, R_h(T₀)=diag(1,2) s⁻¹, C=10 J/K, H=0. Même E totale et e_h=1/2 J, mêmes états mécaniques et température. Pourtant Ṫ=0,1 ou 0,2 K/s et ė_h=−1 ou −2 W. Ce résultat ne repose pas sur une énergie manquante : l'énergie initiale est identique et entièrement comptée. Si R_y dépend de T, ces températures différentes modifient ensuite la dynamique électromécanique lorsque le secteur visible est excité et g_y≠0. L'effet triple est donc une perte de fermeture du modèle réduit lors de l'interconnexion et, sous ces conditions, un retour thermique sur les réponses. Il n'est pas une preuve d'un terme trois-corps irréductible dans les lois fondamentales.

Limite importante : l'égalité de sorties nominales ne signifie pas que les états cachés sont identiques. Si les modes h n'ont jamais été excités ou si leurs préparations sont contraintes à un seul sous-espace propre, le critère nécessaire sur toutes les préparations peut être plus fort que le besoin réel. Il faut spécifier la classe d'atteignabilité. De même l'énergie cachée n'est pas nécessairement observable instantanément avec les seuls capteurs mécaniques ; un bilan fermé et la connaissance de l'énergie initiale peuvent la fournir dans un contrat particulier.

## 4. Théorème de réduction exacte par familles dissipatives

### A. Courbure structurelle : la partition pertinente dépend des constitutives, non du nombre de modes

Dans le secteur caché, supposons R_h(T) diagonal dans une **même base orthogonale fixe** pour tout T, avec taux r_i(T)≥0. Cela vaut pour des circuits résistifs indépendants sans mélange de modes ; plus généralement une famille commutante de matrices symétriques possède une base simultanée en dimension finie. Les énergies e_i=x_i²/2 satisfait ė_i=−2r_i(T)e_i. Définissons l'équivalence i~j si r_i(T)=r_j(T) pour *toutes* les températures admissibles. Chaque bloc C_α possède un profil de taux r_α(T). Les sommes e_α=Σ_{i∈C_α}e_i donnent le modèle exact

    ė_α = −2r_α(T)e_α,
    C Ṫ = d v² + yᵀR_y(T)y + 2 Σ_α r_α(T)e_α − H(T−T_r).

Les autres équations visibles sont inchangées. La somme des e_α reste exactement l'énergie électrique cachée, et le bilan E,S se préserve. La projection n'est pas injective (signes et distributions internes d'énergies dans chaque bloc oubliés), mais l'exactitude des dérivées et l'unicité ODE donnent les mêmes trajectoires réduites pour chaque état relevable et les mêmes entrées. Inversement une trajectoire réduite partant d'énergies de blocs non négatives peut être relevée en distribuant initialement chaque énergie dans ses modes selon une répartition compatible, puis en suivant leur relaxation commune ; cela ne garantit pas que n'importe quelle préparation initiale soit matériellement accessible depuis un état de départ imposé.

### B. Critère de minimalité dans la classe des mesures linéaires d'énergies modales

Soit z=M e une famille de mesures linéaires en énergies cachées e∈R_+^n. On exige que le modèle réduit conserve l'énergie totale **pour toutes préparations**, et que l'évolution de z soit calculable à partir de z,T pour toutes T admissibles. Condition nécessaire et suffisante :

    1ᵀ ∈ row(M),     row(M) D(T) ⊆ row(M) pour tout T,
    D(T)=diag(r_i(T)).

Preuve : la conservation du total par la projection demande que 1ᵀ annule ker M, car tout vecteur du noyau s'écrit différence de deux vecteurs non négatifs. La même observation sur deux tels e implique que M D(T) annule ker M, d'où la seconde condition. Réciproquement, M D(T)=A(T)M pour une matrice appropriée A(T) ; ż=−2A(T)z et la puissance cachée peut être calculée par la dérivée de l'énergie totale sur ce modèle. La condition vaut même si l'on permet un décodeur non linéaire de z : si deux e admissibles ont même z et différentes dérivées, aucun décodeur de z ne les distingue. Une fonction de coût supplémentaire (par exemple coût d'actionnement externe non inclus) n'est pas certifiée par ce critère.

**Minimalité exacte : dim(row(M)) ≥ nombre de profils distincts r_α, et l'égalité est atteinte par les indicatrices de blocs.** Preuve : l'espace de lignes contient 1ᵀ, donc par invariance contient tous les vecteurs 1ᵀ polynômes en familles D(T). Pour chaque paire de profils distincts, choisir une T qui les sépare ; un nombre fini de températures suffit car le nombre de paires est fini. Il existe une combinaison linéaire des vecteurs de taux qui distingue simultanément tous les profils (éviter le nombre fini d'hyperplans où deux valeurs coïncident). La matrice diagonale D_* correspondante préserve row(M), comme ses polynômes. L'interpolation de Lagrange sur ses valeurs distinctes produit les projecteurs de chaque bloc ; multiplier par 1ᵀ donne leurs indicatrices indépendantes. Leur span est justement le modèle précédent et est invariant pour toute famille. La conclusion ne porte pas sur le minimum de dimension parmi des codages non linéaires arbitraires.

Exemple à quatre modes, r_1=r_2=1+a(T−300), r_3=2, r_4=1, avec a>0 sur un domaine où les taux restent positifs. À T=300, trois modes semblent identiques (taux 1), mais seule la paire 1–2 reste identique pour tout T ; le quotient exact sur le domaine thermique comporte trois sommes, non deux. Le changement de rang de la description instantanée ne justifie pas sa commutation avec l'évolution. Si l'on réchauffe le corps de sorte que T quitte le point initial, l'information de répartition entre (1,2) et 4 devient nécessaire.

Ce résultat articule les sous-espaces invariants de 08-T2/ME3 et le bilan de 09 sans les fusionner : la mesure de total est une contrainte physique explicite, le sous-espace invariant résulte de la dynamique formalisée, et la fermeture du quotient dépend du domaine de constitutive.

## 5. Lorsque les modes ne commutent pas : structure d'opérateurs quadratiques

Si R_h(T) est symétrique mais les matrices pour températures différentes ne commutent pas, ne pas importer la partition diagonale. Pour toute matrice symétrique Q, définir m_Q(h)=hᵀQh/2. Le système ḣ=−R_h(T)h donne

    ṁ_Q = −m_{R_h(T)Q+Q R_h(T)}.

D'où une construction différente : chercher le plus petit sous-espace de Sym(n) contenant I et stable par les opérations Q↦R_h(T)Q+Q R_h(T). Une base de cet espace donne une dynamique fermée **linéaire en les moments, paramétrée par T**, qui conserve l'énergie et détermine la puissance dissipée : ṁ_I=−2m_R. Ce n'est pas l'affirmation que toutes dynamiques physiques sont linéaires ; le modèle complet reste non linéaire (R dépend de T, Ṫ est quadratique). La minimalité est seulement celle du sous-espace des formes quadratiques fermé sous ces opérateurs et contenant le total ; d'autres codages non linéaires peuvent être plus économiques. De plus les moments vrais proviennent d'une matrice hhᵀ positive de rang un ; une solution algébrique à moments arbitraires n'est pas forcément un état cohérent relevable. Une initialisation relevable par h donne des trajectoires relevables par unicité.

Témoin à deux modes cachés : R_1=diag(1,2), R_2=[[2,1],[1,2]], toutes SPD. Une interpolation convexe avec T peut réaliser une famille mathématique SPD contenant ces deux matrices (aucun matériau particulier certifié). L'espace contient I, R_1, R_2 puisque l'opération sur I donne 2R ; ces trois matrices indépendantes engendrent Sym(2). Le modèle de deux énergies diagonales n'est donc pas fermé : à même h_1²,h_2², les états h=(1,1) et h'=(1,−1) ont dissipations 6 W et 2 W sous R_2. Le terme h_1 h_2, de cohérence électrique dans cette base, joue un rôle thermique. Les deux états ont même énergie électrique totale 1 J, mais même budget énergétique initial n'implique pas même production d'entropie instantanée. Ne pas interpréter les termes de couplage comme partition en atomes d'énergie indépendants ; 09-B exigeait précisément l'additivité avant de sommer les rôles.

## 6. Conditions de frontière, interconnexion et reconfiguration : ce que les preuves n'autorisent pas

- Pour un projecteur orthogonal P fixe, la fermeture des équations visibles (q,v,Px) à T fixé pour tous x nécessite et suffit, dans le modèle linéaire en x, que g appartienne à im P et P R(T)(I−P)=0. En effet, la dérivée doit être la même pour toutes différences de x dans ker P. Avec R symétrique cela donne une décomposition bloc-diagonale. B n'affecte pas directement cette condition si u est connu ; **mais** la fermeture des moments d'énergie cachée démontrée ci-dessus exige aussi (I−P)B=0, sinon le terme hᵀB_h u est un moment linéaire non fourni par les seuls moments quadratiques. Deux h opposés ont mêmes moments quadratiques et contributions de source opposées. Le contrat de ports doit être préservé.
- Si g(T) change de direction ou P dépend de l'état, une projection instantanée dans l'espace de g(T) n'est pas une réduction dynamique. Exemple g(T)=(1,T−T₀) après normalisation appropriée, R=I : à toute T, la force mécanique ne voit qu'une direction, mais la famille des g couvre R² sur un intervalle contenant deux températures distinctes. Aucun P fixe de rang un ne préserve cette famille. Pour P mobile, la dérivée de Px contient le terme Ṗx, qui peut rendre visibles des directions cachées. Ne pas déduire une fermeture à rang variable de l'égalité au point singulier.
- Un changement de frontière réel qui permet de connecter des modes h au port externe ou à un second transducteur détruit potentiellement la réduction énergétique. Une rotation interne orthogonale au sein d'un bloc à même taux, sans modifier ports ni constitutive, est au contraire une symétrie du modèle réduit. Le même changement de coordonnées appliqué à tous les tenseurs est une description équivalente, pas une intervention matérielle.
- La chaleur d'un corps thermique commun couple des circuits qui ne sont pas connectés électriquement. Une composante h peut ne jamais exercer de force directement et pourtant participer à la réponse mécanique via R_y(T). Cette articulation est compatible avec les graphes de bilans, mais les agrégations qui effacent sa puissance dissipée peuvent perdre le contrat de réalisation. Les invariants (E) et asymétries d'entropie (S) sont complémentaires, pas interchangeables. La suffisance des tests de coupures ou de coopération exigera toujours un modèle particulier des possibilités, des ressources et de l'observation.

## 7. Qualification, antériorités, verdict

Les preuves analytiques établissent la compatibilité de ce modèle concentré et les conditions de fermeture. Le script [verify.py](verify.py) vérifie symboliquement le bilan réduit, les témoins de puissance et le sous-espace de formes ; des intégrations ODE de cas explicitement donnés examinent la préservation des trajectoires réduites pour une partition exacte et l'écart pour agrégation inadéquate. Ces calculs sont des vérifications computationnelles du modèle, pas une expérience sur un transducteur. Le choix des paramètres ne représente pas des mesures de matière.

Antériorités primaires vérifiées au niveau des notices/extraits :
- Ramírez et al., *Modelling and control of multi-energy systems: An irreversible port-Hamiltonian approach* (2013), [DOI](https://doi.org/10.1016/j.ejcon.2013.09.009) : articulation du premier et second principes et systèmes multidomaines ; antériorité directe du bilan.
- *Irreversible port-Hamiltonian systems: A general formulation of irreversible processes with application to the CSTR*, [publication primaire](https://www.sciencedirect.com/science/article/pii/S0009250912006938) : architecture des systèmes irréversibles et extension de l'électromécanique isotherme. La présente étude ne prétend pas que le modèle est la forme générale de cette théorie.
- Li & Rabitz, *A general analysis of exact lumping in chemical kinetics* (1989), [publication](https://www.sciencedirect.com/science/article/pii/0009250989850146), et Li, Rabitz, Tóth, *A general analysis of exact nonlinear lumping in chemical kinetics* (1994), [DOI](https://doi.org/10.1016/0009-2509(94)87006-3). Antériorités fortes des critères d'invariance et de fermeture pour réductions exactes, bien au-delà des cas ici étudiés. La minimalité par profils et la condition quadratique sont des conséquences élémentaires de ce type de structure et de l'algèbre linéaire ; n'en revendiquer aucune priorité.
- Les travaux de 08-T2 et ME3 sur sous-espaces de Krylov et suffisance sous opérations, Stanhope et al. [2014](https://doi.org/10.1137/130937913), restent des comparateurs directs du mécanisme de réduction. Il faut distinguer identification de paramètres à partir de mesures et fermeture d'un état réduit sous dynamique connue.

**Décisions.** Conserver (i) la condition exacte de fermeture scalaire de l'énergie cachée, (ii) la partition minimale par profils constitutifs pour mesures linéaires d'énergie, et (iii) l'espace invariant de moments comme extension distincte en présence de couplages résistifs non commutants. Ces propriétés établissent une raison précise de l'échec d'une composition de modèles réduits et une manière de le réparer dans une classe physique particulière. Elles ne dérivent ni une géométrie universelle, ni une capacité de prédiction nouvelle de nature fondamentale. Le monde connaît déjà les bilans, les systèmes port-Hamiltoniens et la théorie du lumping. Ce que la présente séance ajoute au patrimoine est une articulation explicite entre la conservation demandée à une réduction, le domaine des constitutives et la nouvelle observabilité de dissipations après interconnexion thermique. Une contribution internationale future exigerait de démontrer une économie ou un diagnostic inédit face aux méthodes exactes/approchées de lumping et de modélisation multi-énergie, sur un système physiquement qualifié. Ne pas prolonger si les meilleures descriptions classiques résolvent exactement la même question au même coût.

La distinction entre mécanique, thermodynamique et électromagnétisme demeure : ici seulement leurs modèles concentrés compatibles sont raccordés. Les trois manifestations historiques restent distinctes; aucune formule supplémentaire, aucune somme ou conversion universelle n'a été introduite.
