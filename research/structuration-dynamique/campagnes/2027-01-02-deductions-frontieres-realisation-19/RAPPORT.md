# Campagne 19 — Première déduction depuis l'articulation S–A–E : frontière thermique et liberté de réalisation

Direction scientifique : Ir Gilbert BEMWIZ, 2 janvier 2027. Base campagne 18 (b40566479f60b40b92a9f462a358b57328505634), synthèse mathématique vérifiée. Première phase de déduction autorisée après la restitution. Conserver les architectures 05–18, la boucle informationnelle, les trois b distincts, et la formule historique sans modification.

## 1. Question et construction à partir des trois niveaux

Une modification de l'organisation des opérations peut-elle transformer exactement la géométrie des manifestations conjointes, sans modifier le conteneur, les lois ni les états initiaux, et même en conservant les possibilités terminales dans deux domaines pris sans la troisième contrainte ?

La campagne 18 a construit une relation de réalisation commune W, avec incorporation, mécanismes, contraintes conjointes et histoires physiques admissibles. Ne pas la remplacer par trois projections indépendantes. On particularise W dans une classe où le mécanisme est une séquence de commandes réalisable a, les manifestations mécaniques et EM réduites à l'horizon sont y=Aa, et la manifestation thermique U=a^TQa. A,Q dépendent du conteneur et des lois, a du contenu mobilisable. Ce sont des cartes de réalisation en avant, non des régressions sur des b ou des trajectoires mesurées. On garde les témoins a dans W.

Le cas Q symétrique définie positive représente ici l'énergie interne excédentaire à l'horizon (J), pas le coût électrique total, ni toute la dissipation cumulée ni un critère de température maximale. Les contraintes initiales et d'environnement sont déclarées.

## 2. Déduction générale — pénalité de structuration à rang limité

Preuve dans un modèle linéaire-quadratique fini : a∈R^n, A de rang m, Q>0. Une organisation libre réalise toutes les commandes de l'espace choisi. Pour cible y∈R^m :

    a_*(y)=Q^(-1) A^T K y,
    K=(A Q^(-1) A^T)^(-1),
    U_min(y)=y^T K y.

Preuve : Aa_*=y et a_* est Q-orthogonal à ker A. Toute réalisation vaut a_*+Nz, N base de ker A, avec

    U(a_*+Nz)=y^T K y + z^T (N^T Q N) z.

La relation W non projetée conserve ces réalisations. Si ker A≠0 et aucune autre contrainte, les températures terminales U≥y^TKy sont réalisables en changeant z. Ce n'est pas une garantie en présence de contraintes d'action, amplitude, température maximale, contexte inconnu, nonanticipation ou ressources supplémentaires.

**Restriction organisationnelle.** Supposons que les mêmes moyens physiques soient utilisés mais que l'organisation n'autorise que La=0, L à r lignes, avec LN de rang r. Cette hypothèse garantit que chaque cible y reste atteignable sans la contrainte thermique. Notons D=L Q^(-1) A^T K et B=L N (N^T Q N)^(-1) N^T L^T. B est définie positive. L'obligation L(a_*+Nz)=0 équivaut à LN z=−D y. En minimisant la quadratique positive sur cette seconde fibre, on obtient exactement

    K_restreint = K + D^T B^(-1) D,
    U_min,restreint(y)−U_min,libre(y)= (D y)^T B^(-1)(D y).

La différence est PSD, de rang rank(D)≤r. Elle est nulle précisément pour les cibles de ker D. Pour une seule restriction, si D≠0, une unique direction duale supplémentaire caractérise toute la perte. La pénalité peut être très différente selon la direction de la cible ; aucun changement de loi ou de constitutive n'est impliqué. Si LN n'est pas surjectif, il faut d'abord vérifier Dy∈im(LN) ; certaines cibles deviennent inaccessibles même sans plafond thermique. Si la restriction est affine ou dépend de l'état, le théorème ne s'applique pas tel quel.

Les formes se transportent par congruence sous changement bijectif des coordonnées physiques y (et les conditions sur A,Q,L doivent être transportées). Cette construction n'est pas une dimension ajoutée à la mécanique, mais une conséquence de la compatibilité des trois substrats et de leur articulation avec les opérations disponibles. La matrice de pénalité est déterminée par ces données, pas par un ajustement de chiffres.

Pour un plafond terminal E_c>0, les domaines de compatibilité sont des ellipsoïdes dans l'espace des cibles :

    Y_libre(E_c)={y:y^TKy≤E_c},
    Y_restreint(E_c)={y:y^TK_restreint y≤E_c}.

Leur rapport de volumes vaut sqrt(det(K_restreint)/det(K)). Les volumes individuels dépendent des unités ; leur rapport est invariant sous changement linéaire commun des coordonnées et indépendant de E_c, dans ce régime idéal sans autres limites. Par le lemme du déterminant, pour r=1, K_restreint=K+c ell^T ell, le rapport est sqrt(1+c ell K^(-1) ell^T). C'est un indicateur **relatif** de la capacité conjointe à seuil fixé, non une définition de b.

## 3. Particularisation physique — reprise des acquis 14–17

Même actionneur électromécanique avec chauffage, même masse m=1 kg, inductance L_c=1 H, résistance R=1 ohm, coefficient k=1 N/A, frottement visqueux d=1 N.s/m, capacité thermique C=1 J/K, conductance h=1 W/K, bain 300 K, charge externe nulle. Le frottement et l'effet Joule dissipent dans le corps étudié. Conditions initiales q=v=i=U=0, où U est l'énergie interne relative au bain, V,n fixes. Tension imposée u=R r+k v ; le même retour vitesse est disponible dans les deux organisations. Le modèle EM est concentré, le courant représente le flux magnétique associé, et la tension une lecture électrique. Il ne représente pas les champs spatiaux complets. Les commandes r sont signées, libres en amplitude dans le modèle idéal, sans limite supplémentaire de puissance, courant ou température instantanée.

Dans les unités SI normalisées déclarées :

    q'=v ; v'=i−v ; i'=r−i ; U'=i²+v²−U.
    (v²/2+i²/2+U)'=ui−U.

Horizon 4 s, quatre créneaux d'une seconde. A contient les trois lignes de lecture q,v,i ; Q contient l'intégrale exponentiellement pondérée de i²+v². La tension terminale est évaluée **après** un retour commun à r=0 ; elle vaut alors k v, de sorte que les cibles q,v,i fixent aussi la tension terminale dans ce modèle.

Soit s(t)=(t−2+(t+2)e^(−t),1−(1+t)e^(−t),1−e^(−t)) pour t≥0, et zéro sinon. Les quatre colonnes de A sont exactement s(4−j)−s(3−j), j=0..3. Si c_i(t),c_v(t) sont les vecteurs de réponse aux créneaux pour courant et vitesse,

    Q=∫_0^4 e^(−(4−t)) [c_i(t)c_i(t)^T+c_v(t)c_v(t)^T] dt.

Q>0 : U=0 implique i=v=0 sur l'intervalle par continuité et intégrale de carrés, donc r=0 presque partout. Rang A=3 par le résultat des trois créneaux de la campagne 17 (déterminant non nul z(1−z)^4 en valeur absolue, z=e^−1). Une direction de noyau exacte héritée des quatre créneaux de 17 est

    n=(1,−(1+2z),2z+z²,−z²).

Organisations comparées :
- **Libre** : les quatre consignes peuvent être choisies indépendamment.
- **Restreinte** : même matériel, mêmes quatre créneaux disponibles en temps, mais la règle interne impose r4=0.

L'action est sélectionnée avant le déroulement ; contexte fixé. La différence est une contrainte d'organisation, non une preuve que leur matériel ou leurs ressources réelles totales ont même coût. Comme n4≠0, tout y atteignable par la première est aussi atteignable par la seconde sans plafond U, en choisissant le représentant avec r4=0. Les deux géométries mécaniques-EM terminales non contraintes sont identiques. La restriction a une seule ligne et

    U_min,restreint−U_min,libre= (n^TQn/n4²) (a_*(y)_4)^2.

C'est une formule exacte de la perte de flexibilité de la réalisation dans cette classe. Elle découle de W et non de la juxtaposition séparée des états.

## 4. Exécution numérique et résultats

Trois pas RK4 0,02 ; 0,01 ; 0,005 s. A calculée analytiquement ; Q calculée à partir des réponses élémentaires et des paires par polarisation de U. Les prédictions par optimisation quadratique ont ensuite été rejouées par intégration des équations pour chaque séquence. Q forme intégrale exacte, mais coefficients ci-dessous numériques (pas d'encadrement d'erreur certifié). Toutes les vérifications du rang un, du noyau, de l'orthogonalité Q et des valeurs cibles ont réussi.

| cible (q,v,i) en m,m/s,A | U_min libre (J) | U_min restreint (J) | rapport restreint/libre |
|---|---:|---:|---:|
| (1,0,0) |0,089055939|0,127219294|1,4285324|
| (0,1,0) |3,335819707|15,929834694|4,7753884|
| (0,0,1) |0,553359067|23,649446571|42,7379761|
| (1;0,3;0,2) |0,193699817|0,202141898|1,0435833|

Pour déplacer l'objet de 1 m et revenir au repos mécanique et électrique :
- libre : r=(1,806276796;−0,632610691;−0,267910010;0,094243906) A ;
- restreinte : r=(2,502650301;−1,841347188;0,338696887;0) A.

Un plafond **terminal** de 0,11 J rend cette cible possible pour l'organisation libre et impossible pour la restreinte dans le modèle (les marges sont grandes par rapport aux variations de résolution). Il ne s'agit pas d'un plafond tout au long du trajet : les maxima échantillonnés de U sont ≈0,64274 et 1,13712 J. La consommation nette de la source n'est pas identique à U terminal car la chaleur évacuée est distincte. Ces limites ne doivent pas être omises.

Pour le cas complet, a_* quatrième composante est ell y avec ell≈(0,0942439056;−1,7120328903;2,3184578728). Le coefficient c=n^TQn/n4²≈4,2967491353. L'écart entre K_restreint−K et c ell^T ell est ≤4,3×10^−14 au pas fin. Le rapport de volumes libres/restreints vaut ≈7,362282297 (convergence 7,362282281, 7,362282296, 7,362282297 aux trois pas). Il s'agit d'un rapport pour un domaine idéal de cibles sous seul plafond thermique terminal ; ce n'est pas un gain de performance industriel ou un rapport de b. Des limites de courant, tension ou chaleur instantanée peuvent considérablement rétrécir les ellipsoïdes. Les cibles extrêmes nécessitent de fortes commandes, ce qui limite leur pertinence matérielle.

Au pas fin, erreur de réalisation q,v,i <2,4×10^−11 en coordonnées numériques SI, erreurs sur la décomposition quadratique <1,4×10^−13 J. Résidu maximal bilan 4,4×10^−8 J pour les cas les plus énergivores. Ces contrôles valident la cohérence numérique, pas l'erreur physique ou la précision réelle d'un capteur. Les résultats bruts, maxima échantillonnés, commandes et matrices figurent dans resultats.json.

## 5. Conséquence directe pour l'agencité et la mesure historique

Les deux organisations ont le même conteneur, les mêmes lois et états physiques initiaux. Elles partagent toutes les séquences avec r4=0. Si elles réalisent la même séquence commune, leur histoire effective entière est identique, y compris les trois lectures physiques réduites. Une fonctionnelle calculée exclusivement sur ces observations avec **mêmes références, Pc, fenêtre et conditions**, donnera nécessairement les mêmes valeurs b_mec,b_th,b_em. Pourtant leurs possibilités conjointes sous plafond thermique sont distinctes, y compris pour une cible mécanique donnée.

Ce résultat ne calcule pas b, et ne réfute pas une fonctionnelle destinée à décrire un exercice manifesté. Il réfute uniquement la suffisance universelle d'une telle fonctionnelle, appliquée à une histoire commune, pour reconstruire la capacité conjointe complète de structuration. Pour une capacité plutôt qu'un exercice, la famille des opérations disponibles et ses fibres sont indispensables. Le résultat est compatible avec FA17,22,23,26,27,28 et les distinctions 13–18. La différence provient de l'articulation de Iint, Ipot et Icaus dans le mécanisme et son domaine ; b n'est pas Icaus, ni U_min, ni le rang, ni un terme de force. Pas d'addition des trois b.

L'architecture propose ainsi un premier **objet quantitatif de capacité conditionnelle** (frontière et pénalité), susceptible de servir de comparateur à une grandeur agencitique future. Elle ne détermine pas sa définition universelle ni la correspondance avec la formule historique. Le quotient conjoint et les trois projections gardent leur place.

## 6. Antériorités et qualification

Recherche préalable ciblée : optimisation quadratique à contraintes affines (MOSEK Modeling Cookbook, chap. 10, https://docs.mosek.com/modeling-cookbook/qcqo.html, extrait consulté) ; contrôle de minimum d'énergie et gramiens de contrôlabilité à horizon fini (Minimum energy control for complex networks, Scientific Reports 2018, https://doi.org/10.1038/s41598-018-21398-7, résumé et extrait consultés) ; contrôle optimal de systèmes, notes Caltech, https://www.cds.caltech.edu/~murray/books/AM08/pdf/obc-optimal_04Jan10.pdf, extrait consulté. L'emploi de formes quadratiques sur fibres est classique. La campagne 12 du programme avait déjà obtenu une géométrie de Gram et des frontières de coût. Ici, on ne revendique pas une nouvelle formule d'optimisation : on particularise précisément la géométrie conjointe de W des trois niveaux, montre la perte directionnelle de rang limité, construit et éprouve un témoin physique compatible, et qualifie la limite d'une mesure sur une histoire commune.

Ce que le monde savait avant : optimisation quadratique, géométrie d'atteignabilité, contrôle thermique et bilans physiques. Ce que change le passage pour le programme : articulation explicite S/A/E donnant une frontière thermique pour une cible conjointe et une pénalité de rang contrôlé par la restriction des mécanismes ; impossibilité d'identifier toutes les capacités depuis une histoire commune. Un spécialiste utilisant un modèle complet et une optimisation compétitive peut obtenir les mêmes prédictions. Aucune supériorité par rapport à la science classique ni priorité internationale établie. L'économie de calcul est potentiellement intéressante lorsqu'on peut mettre à jour une restriction de rang faible, mais aucun benchmark comparatif n'a été réalisé. Coûts de préparation, acquisition, traitement, capteurs et maintien non évalués. Aucune mesure matérielle.

Méthodologie : Maxwell (articulation des secteurs), Gibbs/Prigogine (dissipation et thermique), Riemann/Einstein (géométrie intrinsèque sous représentation), Poincaré (fibres et directions), Feynman (contre-exemple simple), Noether (invariance de représentation, sans postuler conservation). Ne pas imposer une nouvelle loi.

Décisions : consolider la déduction conditionnelle et conserver le modèle comme banc comparatif. Ne pas appeler la frontière un nouveau b. Poursuivre ultérieurement la qualification de mesures intrinsèques de capacité et d'exercice et leurs relations aux lois et à b historique, avec contraintes physiquement complètes et comparateurs classiques ; suspendre toute revendication d'innovation universelle tant qu'aucun différentiel réel n'est établi.
