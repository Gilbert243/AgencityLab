# Campagne 21 — Transport de la formule historique dans la géométrie des mécanismes

Direction scientifique Ir Gilbert BEMWIZ — 2 janvier 2027. Branche research/structuration-dynamique. Continuité directe C18–20, base C20 dc08c6fb45ac6868981ac97c19d4ece63834119d. Objectif : ne pas créer une autre mesure de l’agencité, mais déterminer sous quelles conditions les trois b historiques découlent d'une structure de mécanismes en amont de leur manifestation. Le contenu A conserve Iint, Ipot, Icaus, mécanismes gardés et chemins; S est conteneur; E histoire effective; W est relation de réalisation. Pas de nouvelle force, pas de somme des trois b.

## 1. Relecture et choix de périmètre

Volume 1, pp. 81–92, chap.20 : Pc est une capacité structurelle maximale d'échange d'énergie sur une échelle propre, ou puissance nominale soutenable quand elle est connue; distincte de la puissance instantanée. Il ne dépend pas du signal mesuré. Volume avancé, §0.1, 1, 3, 12 : b=Pc β; β est la corrélation mémoire/organisation orientée, multipliée par un contraste logarithmique d'intensité. La version multivariée du §12.1.4 et celle sur variété du §12.2 ne sont pas une règle d'agrégation des trois substrats. Pour le présent test on reprend le calcul par produit scalaire de configurations vectorielles normalisées dans les fenêtres, pratiqué dans les simulations historiques (script local hybride_coupled/recalcul.py, pipe/prep/crm). Cette extension vectorielle avec une Pc par secteur est un contrat de test explicite ; ni une résolution de toutes les ambiguïtés multivariées ni un changement de la formule scalaire. Les résultats analytiques couvrent aussi chaque coordonnée scalaire. Les états à unités différentes sont adimensionnés par références physiques fixées.

C20 a construit les corps des opérations admissibles et leurs supports relatifs au conteneur. On garde ces objets; on ne renomme aucun indice r en b. Le passage recherché est : contenu de structuration et loi de réalisation théorique -> trois évaluations agencitiques prospectives, sans attendre une observation. Cela ne donne pas une grandeur intrinsèque indépendante du conteneur et des lois, et ne confond pas capacité et exercice. Cf. C19 : deux contenus différents peuvent réaliser une même histoire et même b.

## 2. Puissance caractéristique issue du conteneur

Pour un contrat de référence indépendant de l'expérience, fixé sur la durée propre τ_j, soit C le corps des échanges énergétiques physiquement autorisés, où chaque coordonnée est l'échange comptabilisé au port de frontière du secteur j. Dans le cas où il représente exactement la définition historique de l'échange (sens positif fixé) et où le supremum est fini,

    Pc_j = h_C(e_j)/τ_j.

Pour une capacité dans les deux sens, prendre max(h_C(e_j),h_C(-e_j))/τ_j si c'est la convention de l'échange. Si τ diffère, les corps doivent porter leurs horizons respectifs ou un contrat temporel commun, et les trois valeurs ne sont pas une somme de ressources. Pour les actifs à régime soutenable, respecter la prescription nominale; un plafond transitoire ne suffit pas. Cette écriture n'est qu'une forme de support de la définition 20.1, pas une nouvelle loi. Les échanges internes ne sont pas trois apports externes indépendants; éviter double compte. Un modèle idéal à commande non bornée ne permet pas forcément de déterminer Pc finie. Notre test numérique hérite d'un tel modèle C19 : on ne lui invente pas de puissance nominale. On teste donc β=b/Pc de chaque secteur pour Pc>0; le transport exact vaut pour toute Pc de référence admissible, non ajustée sur u.

## 3. Théorème de transport vers les mécanismes

Soit a un vecteur de coefficients des mécanismes (paramétrisation des chemins autorisés de A). Supposons, dans un contrat déterministe, que les lois et le conteneur permettent de construire une carte de réalisation théorique de la forme

    u_j(t) = F_j(t) c_j(a) + constante,

où u_j est l'état normalisé par référentiels fixés et c_j(a) le vecteur des coefficients, éventuellement relevés polynomialement. Le temps est normalisé par le τ_j fixé. Les matrices F_j ne sont pas ajustées aux mesures d'une trajectoire : elles sont résolues à partir des lois constitutives. Une référence non constante peut s'intégrer avec une coordonnée constante supplémentaire dans c, sans homogénéité en a.

Sur deux fenêtres adjacentes D0=[t-w,t], D-=[t-2w,t-w], utiliser matrices centrées F0,F- et dérivée centrée F'-. Les formes

    C_M=∫ F0^T F- ; R_M=∫ F0^T F0 ; T_M=∫ F-^T F-
    C_O=∫ F0^T F'- ; R_O=R_M ; T_O=∫ F'-^T F'-

sont intégrées à temps relatif identique sur les deux fenêtres. Seule la partie symétrique de C agit dans une forme quadratique. Alors, par linéarité du centrage, les corrélations historiques deviennent exactement

    M_j(c)=(c^T C_M c)/sqrt[(c^T R_M c)(c^T T_M c)]
    O_j(c)=(c^T C_O c)/sqrt[(c^T R_O c)(c^T T_O c)].

Convention historique de variance nulle : corrélation 0. Il faut distinguer nullité mathématique et arrondi proche de zéro; une factorisation des formes semi-définies ou précision suffisante est préférable aux soustractions instables. Les dérivées terminales proviennent de F'_j(t)c et F''_j(t)c. D_j, S_j et β_j se calculent alors exactement par la formule historique. Dans le cas du produit scalaire vectoriel, D²=||F'c||²+[(F''c)^T(F'c)]². Aucun nouveau coefficient de b. Formellement

    a ∈ A -> c_j(a) -> tenseurs de réalisation et de mémoire -> b_j(a,t)=Pc_j β_j(a,t).

Les trois cartes sont construites sur le même espace des mécanismes avec leurs trois contrats. La famille prospective conjointe { (b_m(a,t), b_th(a,t), b_em(a,t)) : a autorisé } est une image de A par ces cartes ; elle peut être définie AVANT l'exercice, sous un modèle connu. Elle ne détermine pas quel a sera mobilisé. Pour une relation W multivoque, garder toutes les réalisations, et ne pas imposer une valeur unique sans garantie d'identifiabilité. Ce n'est pas un b causal fondamental nouveau; c'est une représentation équivalente du descripteur historique et une articulation explicite. La formule dépend encore de F, τ,w et des références. Elle ne dérive pas de A abstrait seul.

Une fois les formes construites pour un horizon et un modèle, les évaluations se font par matrices de dimension p (O(p²) par forme) sans calculer chaque histoire complète. Préparation dépend de l'échantillonnage et du modèle; pas de benchmark de gain global; une évaluation directe optimisée peut être préférable, surtout avec grand p ou relèvement polynomial. Anticipation seulement au sens de calcul d'un mécanisme connu, pas prédiction d'une commande future inconnue.

## 4. Déduction conjointe d'un régime homogène — linéaire et quadratique

Reprise des lois de C19, état initial nul :

    q'=v ; v'=i-v ; i'=r-i ; U'=i²+v²-U ;
    tension u_el=r+v.

Les coefficients physiques normalisés valent 1 en SI, capacité C=1 J/K, volume et quantité constants. Bilan (v²/2+i²/2+U)'=u_el i-U. Le champ EM est représenté par les lectures concentrées tension/courant, pas E,B spatiaux complets. On change seulement la famille de mécanismes pour disposer de dérivées lisses: r(t)=Σ_{k=0}³ a_k(t/4)^k, t∈[0,4] s. Le contrat de banc prend τ=1 s (temps de relaxation du modèle), w=1 s (fixé A PRIORI pour ce test et tous les mécanismes, sans optimisation sur les résultats), références 1 m, 1 m/s, 1 J, 1 V, 1 A. Il ne remplace pas les τ,w et calibrations historiques d'un autre robot. Les constantes V,n peuvent être ajoutées sans influencer le produit scalaire centré ni les dérivées. Lecture mécanique (q,v), thermique (U,V,n), EM concentrée (u_el,i).

Les réponses q,v,i sont linéaires en a. La thermalité est quadratique :

    U(t)=a^T Q(t)a ; Q'=i_row^T i_row + v_row^T v_row - Q ; Q(0)=0.

Le relèvement c_th=a⊗a (16 coefficients, redondance symétrique, possible réduction à 10) donne la forme du §3. Il ne faut pas traiter le thermique comme linéaire en a. Pour λ>0 sur une direction de mécanisme a fixée, les états centrés méc/EM se multiplient par λ, et thermo par λ². M,O,S sont invariants car les facteurs de covariance s'annulent. Notons p=λ² et, pour l'exercice a de référence, x_j=||X_j||², z_j=(A_j·X_j)². La structure engendre directement

    D_m(λ)² = p x_m + p² z_m,
    D_em(λ)² = p x_em + p² z_em,
    D_th(λ)² = p² x_th + p⁴ z_th.

Ces relations sont des conséquences exactes des lois et de la structure historique, non un ajustement entre grandeurs. Elles lient les trois b normalisés via leurs intensités et phases connues. Si x_m>0 et S_m>0, et la direction de base a (à échelle près) est connue, on peut retrouver p depuis le b mécanique complexe en utilisant la phase de référence ζ_m=(M+iO)/S :

    J_m=Re[(b_m/Pc_m) conj(ζ_m)]
    D_m=(e+S_m) exp(J_m)-e
    p=2D_m²/(x_m+sqrt(x_m²+4 z_m D_m²)).

Il faut b sur la bonne droite complexe et D_m≥0, et λ>0. Cette inversion stable vaut même z_m=0 si x_m>0. Elle donne les deux autres β par les expressions ci-dessus et leurs phases calculées au modèle, pas depuis la mesure mécanique seule en général. L'amplitude |b| seule perd le signe de J; λ=0 emploie la convention historique particulière avec variances nulles et ne peut être traité par continuité systématique. Au voisinage des dénominateurs faibles ou avec bruit, ne pas revendiquer robustesse sans validation. Le contraste J est croissant sur la branche λ>0, le module |b| ne l'est pas nécessairement. Ne pas établir une loi universelle entre les trois b.

### Obstruction orientée

Pour les mécanismes a et -a, les trajectoires méc et EM sont opposées (lectures centrées), U(t) identique. Le CRM et D sont invariants sous changement de signe simultané des signaux et de leurs dérivées. Donc le triplet complet b(t) est identique à TOUT instant admissible pour les deux chemins, avec mêmes τ,w,références et Pc. Pourtant q,v et courant sont généralement opposés. Ce résultat n'est pas un contre-exemple à une mesure de capacité ou d'exercice sans direction physique; il exclut la reconstruction de toutes les directions depuis les trois nombres historiques, même avec leur orientation complexe. Il est cohérent avec C17 et l'invariance de signe classique du descripteur.

## 5. Vérification computationnelle exécutée

verification.py, Python 3 + numpy, RK4. Une intégration du modèle coefficient (28 états : 12 linéaires et 16 coefficients Q) par résolution, puis formes de covariance discrètes sur fenêtres adjacentes, comparée aux intégrations indépendantes du modèle 4 états pour 35 mécanismes (zéro, paire de signes, 32 tirages uniformes reproductibles, seed=21). 5 instants (2,2.5,3,3.5,4 s) et 3 secteurs. Résolutions 0.02, 0.01, 0.005 s. Dérivées via équations, pas différenciation bruitée ou échantillonnage futur. Moyennes discrètes centrées; équivalence exacte algébrique, approximations des coefficients par RK4 et quadrature des fenêtres.

Résultats : 1575 comparaisons complexes; écart maximal 5.48e-12 en β entre voie coefficients et voie intégration directe au même pas. 3060 vérifications des prédictions croisées sur λ=0.25,0.5,2 et la direction connue; erreur max 8.70e-13 en β, inversion amplitude max 7.33e-15. Changement de signe : écart nul pour tous les tests des deux chemins. Contrôle de la loi de D : erreur nulle à la précision employée. Exemple λ=1, a=(.7,-.4,.3,.2), t=4 s au pas fin : β_m ≈ -.145296-.115950i; β_th≈-.245344+.244385i; β_em≈-.212751-.160211i. Ces nombres ne sont pas des watts, ni des mesures réelles ni des b caractérisés par Pc. Les valeurs discrètes varient avec le pas (EM imaginaire ≈-.16428, -.16159, -.16021 aux trois pas): l'accord des voies ne constitue PAS une certification de convergence de la CRM continue. Aucun intervalle d'erreur physique. Fichier resultats.json complet. Commande OPENBLAS_NUM_THREADS=1 python verification.py > resultats.json.

## 6. Qualification et décision

Démarches : Einstein (changement de représentation, sans postuler de loi), Maxwell (couplage des trois structures), Hamilton/Poincaré (structures de mécanismes avant état), Feynman (contre-épreuve), Gibbs (dissipation thermique quadratique). Antériorités préliminaires ciblées : formes quadratiques et covariance, classiques; modèles linéaires avec sorties quadratiques, J. Przybilla et al., Gramians, energy functionals and balanced truncation for linear dynamical systems with quadratic outputs, https://pure.mpg.de/rest/items/item_3166037/component/file_3166038/content (extrait) ; H2 optimal model reduction of linear systems with multiple quadratic outputs, https://pure.mpg.de/rest/items/item_3591407/component/file_3591408/content (extrait). Les méthodes de relèvement et gramiens, la linéarité et covariance sont classiques. Déjà C17 géométries transportées et C20 corps de mécanismes; le passage actuel est une représentation explicite de la formule historique sur ces mécanismes, et non un changement de définition. Originalité internationale non démontrée. Aucun avantage prédictif sur le modèle physique complet (même information, réexpression exacte); aucun benchmark coût calcul, aucune expérimentation réelle.

Avant : b pouvait être calculé par trajectoires, et C20 donnait des géométries de possibilités. Après : dans une classe déterminée, les cartes et formes de mémoire composent une représentation prospective exacte des trois b historiques, avec relation entre eux conditionnelle à une famille de mécanismes. Le niveau A est préservé (possibilités et chemins communs), la réalisation E ne sert pas de donnée d'entrée observée. La dépendance aux lois et à l'exercice est démontrée, non supprimée. Ce que le programme perdrait : un pont explicite vérifiable de la géométrie à la formule, et l'obstruction de signe. Le monde ne perdrait pas encore une capacité prédictive inaccessible aux méthodes classiques.

Conserver le transport et le profil conjoint; ne pas multiplier les nouvelles mesures. La prochaine question discriminante est de savoir quelles propriétés de la structure A peuvent être décidées ou estimées plus économiquement par les trois b que par les lois et les méthodes classiques, sous coût égal; et quelles propriétés sont intrinsèques indépendamment de W. Ne pas conclure à une structure universelle ni à un b fondamental unique. Référentiel historique intact. Main protégée.
