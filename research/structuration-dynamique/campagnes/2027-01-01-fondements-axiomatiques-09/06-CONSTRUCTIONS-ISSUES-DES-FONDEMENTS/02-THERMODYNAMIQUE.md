# Construction thermodynamique — compatibilité temporelle des transferts, maintien et fibre de dissipation

Direction scientifique : Ir Gilbert BEMWIZ. Campagne 09, territoire 2, étude indépendante. Voir l'audit 04/02 pour les fondements et la matrice de traçabilité. Objet construit à partir de l'interrogation des possibilités et frontières, sans postulat de géométrie d'agencité.

## 1. Motivation et changement de représentation

Le champ des directions réalisables T1 (06/08) établit la compatibilité **à un état**. T2 montre que la constitution et la dynamique future ne sont pas déterminées par le premier jet. T3 montre en deux classes différentes que des transformations observées peuvent effacer les canaux. Mais aucune de ces propriétés n'autorise à assimiler les possibilités locales successives à une possibilité durable, ni une température maintenue à une dissipation nulle. La nouvelle construction combine D04 (changer l'hypothèse de suffisance de l'état), D08 (irréversibilité ouverte), D20/D21 (dualité et faisabilité), D25 (fibre des mécanismes compatibles) ; S01,S03,S05,S15,S17,S21,S22,S25,S28 et ST04, ST08, ST11, ST13, ST14, ST16, ST18. L'objectif est une relation exacte entre les **contraintes de réalisation**, et non entre une grandeur historique et l'entropie.

### Hypothèses primitives et unités

Un corps à température uniforme T(t)>0, capacité thermique constante C>0 (J/K), volume et quantité de matière fixes, sans changement de phase, travail, matière ni source interne. Des réservoirs idéaux à températures constantes R_i>0, séparément étiquetés. Le corps est thermiquement ouvert ; le total corps+réservoirs satisfait les bilans énergétiques et entropiques. Les conductances contrôlables passives k_i(t)≥0 définissent les échanges de chaleur f_i(t)=k_i(t)(R_i−T(t)) en W, signe positif de la chaleur reçue par le corps. Une conductance est une donnée physique/interface, pas une grandeur informationnelle. À T et R_i égales, le flux est zéro sous conductance finie.

Pour un chemin T(t) absolument continu effectivement réalisé :
$$
q(t)=C\dot T(t)=\sum_i f_i(t),\quad
\dot S_{\mathrm{corps}}=q/T,\quad
\sigma=\sum_i f_i(1/T-1/R_i)=q/T-\sum_i f_i/R_i\ge0.
$$
Chaque terme est non négatif : le signe de f_i est celui de R_i−T. T et la constitution déterminent l'état et sa variation entropique ; les f_i et leur attribution aux frontières apportent les informations supplémentaires du bilan global. Une perte d'information par projection ne viole aucune loi. Lorsque les corps et tous les réservoirs **finis** et leurs constitutions sont entièrement observés, leur entropie totale est une fonction d'état, comme dans T3 déterministe fermé ; ce n'est pas le contrat partiel ci-dessous.

## 2. Construction A — fibre signée instantanée et maintien

À temps fixé et conductances plafonnées 0≤k_i≤K_i, noter
$$
\ell_i=\min(0,K_i(R_i-T)),\quad u_i=\max(0,K_i(R_i-T)).
$$
Les échanges compatibles sont la fibre
$$
\mathcal F(q)=\{f:\ell_i\le f_i\le u_i,\ \sum_i f_i=q\}.
$$
Elle est vide exactement si q<Σℓ_i ou q>Σu_i. Sinon c'est un polytope compact convexe ; tout vecteur admissible se réalise par k_i=f_i/(R_i−T) lorsque R_i≠T, et par f_i=0 lorsque R_i=T. Cette preuve garantit une réalisation dans ce modèle, pas seulement une compatibilité algébrique.

**Proposition A1 — extrema conditionnels exacts d'entropie.** Fixer a_i=1/R_i. Pour maximiser Σ a_i f_i sur la fibre, partir des bornes basses f=ℓ et distribuer le reste q−Σℓ entre les capacités u_i−ℓ_i, en ordre décroissant de a_i ; pour le minimiser, ordre croissant. Preuve : si a_i>a_j, f_i<u_i et f_j>ℓ_j, transférer un ε>0 de j vers i préserve la somme et accroît le produit de ε(a_i−a_j). Répéter/fixer les composantes selon leur ordre, avec égalités indifférentes. Puis σ=q/T−Σ a_i f_i, donc min et max s'échangent. Toute valeur intermédiaire est atteignable (segment entre deux solutions). Les coefficients a_i sont en K⁻¹, σ en W/K. Les extrêmes sont des optima, non des bornes formelles non atteintes sous les plafonds fermés. Si l'on exige des conductances strictement positives, certaines extrémités peuvent devenir seulement limites.

**Maintien A2 — exemple de coût de réalisation sans variation de l'observable.** T=300 K, bain chaud R_h=400 K et froid R_c=250 K. Aucune source de travail. Alors q=0 impose f_h=J≥0, f_c=−J. Sur un horizon H, caps de chaleur h_h=2 W et h_c=1 W, plafonds cumulés de prélèvement et de réception B_h=6 J, B_c=10 J :
$$
0\le Q=\int_0^H J\,dt\le\min(H\min(h_h,h_c),B_h,B_c).
$$
La borne est nécessaire par les plafonds ; toutes les valeurs de l'intervalle sont réalisées par J=Q/H, conductances finies constantes. Pour H=8 s, Q∈[0,6] J. La production totale vaut Q(1/250−1/400), donc exactement **[0,9/1000] J/K**. Tout le chemin mécanique/thermique du corps (dans la réduction ici : volume, matière et U=C T+const) est identique. À Q=0, aucun transfert ; à Q>0, courant de chaleur stationnaire, production positive. Maintien dans l'observation ne signifie pas équilibre global. Le coût total des réservoirs et le coût de configuration des interfaces ne sont pas nuls par définition ; ils ne sont pas inclus dans cette borne de production des interfaces.

Ce cas n'est pas E3 de 08, où un corps recevant un travail dissipatif P>0 exportait le flux vers plusieurs bains ; ici net thermique nul et transfert bidirectionnel signé entre bains, aucun travail injecté. Une formule de type σ/P ne s'applique pas à q=0. L'effet est classique dans les systèmes ouverts ; sa valeur dans le programme est de réintroduire une frontière et un budget de maintien dans la fibre d'observation.

## 3. Construction B — relèvement temporel sous budgets de chaleur

Le modèle de cette section est délibérément plus étroit, choisi pour donner un critère nécessaire et suffisant, non une intégrale de bornes locales approchées.

Tous les réservoirs sont plus chauds que le corps sur l'horizon (R_i>max T), et leur température est idéalement maintenue. On veut réaliser un chemin prescrit de chauffage monotone, affine sur chaque créneau j de durée h_j>0. Le débit demandé q_j≥0 est constant sur ce créneau ; l'énergie E_j=q_j h_j≥0 en J. Les flux provenant de chaque bain sont non négatifs et plafonnés à F_ij en W, constants sur le créneau ; F_ij=0 si contact inaccessible. Le plafond contractuel impose F_ij≤inf_t K_ij(t)(R_i−T(t)) sur le créneau pour une réalisation avec conductances admissibles. C'est une **hypothèse de classe** ; nous ne remplaçons pas par ce minimum les possibilités de tout processus à plafonds variables. Un budget B_i≥0 de chaleur est disponible depuis le bain i sur l'ensemble de la durée. Il s'agit d'une allocation limite d'une source isotherme, pas de la modélisation d'un réservoir fini dont R_i varierait.

Posons c_ij=F_ij h_j et e_ij chaleur allouée au bain i pendant le créneau j, toutes en J. Un relèvement admissible du chemin correspond exactement à
$$
0\le e_{ij}\le c_{ij},\qquad \sum_i e_{ij}=E_j,\qquad \sum_j e_{ij}\le B_i. \tag{1}
$$
Nécessité : intégrer les flux. Suffisance **physique dans la classe** : dans chaque créneau choisir f_i=e_ij/h_j constant, k_i(t)=f_i/(R_i−T(t)); le dénominateur reste strictement positif et les plafonds imposés garantissent une conductance finie autorisée. On obtient la dérivée de T prescrite par le bilan, et chaque interface satisfait le signe entropique. La construction change de classe si le passage d'un créneau à l'autre a une dynamique ou un coût de commutation non négligeable.

### Théorème B1 — toutes les coupures temporelles, et non la seule énergie cumulée

L'équation (1) est réalisable **si et seulement si** pour toute partie I de l'ensemble des créneaux,
$$
\sum_{j\in I} E_j\ \le\ \sum_i\min\!\left(B_i,\sum_{j\in I}c_{ij}\right). \tag{2}
$$

Preuve de nécessité : le flux d'un même bain vers I ne peut dépasser son budget global ni ses capacités cumulées sur I ; sommer. Pour la suffisance, construire un réseau biparti de flots : source→bain i (capacité B_i), bain i→créneau j (c_ij), créneau j→puits (E_j). Un flot de valeur ΣE_j sature toutes les demandes et est exactement (1). Dans toute coupure source/puits, noter I les créneaux du côté puits. Les autres créneaux contribuent Σ_{j∉I}E_j à la capacité de coupure. Pour chaque bain, le placer du côté puits fait payer B_i ; le placer du côté source fait payer Σ_{j∈I}c_ij. Minimiser la coupure pour I donne Σ_{j∉I}E_j+Σ_i min(B_i,Σ_{j∈I}c_ij). L'inégalité (2) affirme que chaque telle coupure a capacité au moins ΣE_j. Maxflow/mincut fournit le flot demandé. Les capacités sont réelles non négatives ; aucune discrétisation d'un phénomène continu n'est nécessaire après la spécification de la classe par créneaux.

**Contre-exemple et réalisation différente.** C=1 J/K, T(0)=300 K, trois créneaux successifs d'une seconde chacun, E=(1,1,1) J, bains R=(350,400,450) K, B=(1,1,1) J. Les deux familles de contacts :
$$
c=\begin{pmatrix}1&1&0\\0&0&1\\0&0&1\end{pmatrix},\quad
\widetilde c=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}\ \mathrm{J}.
$$
Chaque créneau est localement compatible, et ΣB=ΣE=3 J, dans les deux cas. Dans la première famille I={1,2} demande 2 J mais seul A peut fournir au total 1 J : (2) échoue exactement de 1 J. Dans la seconde, affecter A au créneau 1, B au 2, C au 3 réalise T(t)=300+t K. Conductances bornées réalisant les débits : au plus 1/(350−303) W/K <0,022 W/K, donc un plafond matériel d'au moins 0,022 W/K pour les contacts ouverts suffit. Le premier créneau a mêmes possibilités locales et toutes les ressources initiales sont identiques ; seule la disponibilité temporelle des contacts diffère. Cette distinction entre structuration de possibilités futures et manifestation n'impose pas de définition supplémentaire de capacité.

**Obstruction à la sélection purement locale.** Deux créneaux E=(1,1), deux bains A (350 K) et B (450 K) avec budgets 1 J chacun, A accessible aux deux créneaux et B au premier seulement. Minimiser la production instantanée au premier créneau choisirait A (plus proche de T, inverse température supérieure), épuiserait son budget et rendrait le second impossible. La seule affectation réalisable est B d'abord et A ensuite. Le choix d'une réalisation présente change l'ensemble de possibilités futures en consommant une réserve ; aucun changement de loi naturelle. La possibilité future ne se déduit pas d'une stratégie qui optimise chaque point, même avec une capacité suffisante en énergie au départ.

## 4. Construction C — coût global sur fibre temporelle et identifiabilité

Pour le chemin T prescrit, ΔS_corps=C ln(T_fin/T_initial) est fixé. L'entropie de toutes interfaces et bains est
$$
\Sigma=\Delta S_{\rm corps}-\sum_i a_i\sum_j e_{ij},\qquad a_i=1/R_i.
$$
Si (1) est non vide, le coût total est une fonction affine de son polytope de réalisation : son image est un intervalle compact et ses deux extrémités sont atteintes. Ceci est un résultat de faisabilité puis d'optimisation, pas l'affirmation qu'une quantité d'énergie est une mesure de structuration.

La maximisation du terme pondéré (donc la plus faible production d'entropie possible pour le chemin et contrat) possède une dualité exacte :
$$
\max_{(1)}\sum_{ij}a_i e_{ij}=
\min_{\lambda_i\ge0,\ \mu_j\in\mathbb R}
\left[\sum_i\lambda_i B_i+\sum_j\mu_j E_j+
\sum_{ij}c_{ij}\max(0,a_i-\lambda_i-\mu_j)\right]. \tag{3}
$$
Preuve : pour λ,μ fixés, utiliser budgets et égalités de colonne, puis maximiser séparément le coefficient a_i−λ_i−μ_j sur [0,c_ij]. Le membre droit est donc une majoration. La dualité forte du programme linéaire (polytope primal faisable et borné) donne égalité en introduisant puis éliminant les multiplicateurs des plafonds de chaque arête. Pour l'extrémité opposée, appliquer (3) à −a_i et changer le signe. Les multiplicateurs sont en K⁻¹ ; le coût global en J/K. Pas de valeur thermodynamique indépendante attribuée aux multiplicateurs.

**Certificat exact.** Deux créneaux d'1 J, T de 300 à 302 K (C=1 J/K), deux bains A=350 K et B=450 K chacun accessible à chaque créneau avec cap 1 J, budgets B_A=1 J, B_B=2 J. La chaleur reçue de A peut être toute valeur Q_A∈[0,1] J. Donc
$$
\Sigma_{min}=\ln(302/300)-1/350-1/450\approx0,00156517764\ \mathrm{J/K};
\quad
\Sigma_{max}=\ln(302/300)-2/450\approx0,00220009827\ \mathrm{J/K}.
$$
Le minimum est atteint en utilisant exactement 1 J de chaque bain ; le maximum en utilisant 2 J de B. Le certificat dual du premier optimum est λ_A=a_A−a_B, λ_B=0, μ_j=a_B, de valeur a_A+a_B=8/1575 J/K, tous coûts réduits nuls. Le corps a la même trajectoire complète dans les deux réalisations, mais production différente. Le résultat n'est pas la différence de partition de production à entropie totale connue dans le réseau fermé déterministe T3 de 08 : ici les bains sont des frontières non observées du bilan.

**Observation et quotient :** noter P le polytope (1). Le coût Σ est déterminé par le chemin et les contraintes si et seulement si le vecteur de coefficients `(a_i)_{ij}` annihile tous e−e' avec e,e'∈P (équivalent : min=max). Si un point réalisable satisfait 0<e_ij<c_ij pour chaque c_ij>0, et Σ_j e_ij<B_i pour chaque budget pertinent, et si un créneau est alimentable par deux bains d'inverses températures distinctes, une petite permutation de chaleur entre ces deux bains à ce créneau conserve les demandes et le contrat mais change Σ. Dans cette classe intérieure le coût n'est identifiable que si tous les bains admis à chaque créneau ont la même température, ou si un seul bain est admis ; réciproque immédiate car Σ par créneau est alors fixée par E_j. Hors de l'intérieur, des contraintes saturées peuvent fixer les allocations ; ne pas appliquer ce critère simplifié universellement. Mesurer les totaux Q_i de chaque réservoir (ou toute observation déterminant Σ_i Q_i/R_i) suffit à lever l'indétermination globale, même si l'allocation des créneaux reste inconnue. Connaître seulement Σ_i Q_i ne suffit généralement pas. Ce phénomène est un quotient de la représentation par projection des ports conditionnels, non une équivalence générale de systèmes ni un nouvel invariant d'entropie.

## 5. Maturation physique, antériorités et portée

- [Ford & Fulkerson, 1956, Maximal Flow Through a Network](https://doi.org/10.4153/CJM-1956-045-5), [article primaire PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5D6E55D3B06C4F7B1043BC1D82D40764/S0008414X00036890a.pdf/maximal_flow_through_a_network.pdf), et [Gale 1957, A theorem on flows in networks](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-s.pdf) : le théorème de flot/coupe et les conditions de demandes sont anciens. (2) est une réduction temporelle physique et une spécialisation exacte de ces résultats, **pas un nouveau théorème de flots**.
- [B. Andresen et J.M. Gordon, 1992](https://doi.org/10.1016/0142-727X(92)90043-9), [texte auteur consulté](https://www.fys.ku.dk/~andresen/BAhome/ownpapers/HXoptpath.pdf), traite déjà l'optimisation de la production d'entropie d'un corps uniformément chaud ou froid sous loi de transfert et temps fini, avec température du réservoir comme contrôle. Il compare stratégies de chauffage et capacités requises ; confirme que le même bilan d'énergie n'impose pas le même coût entropique. Notre problème fixe le chemin et utilise plusieurs températures fixes, disponibilités par créneaux et budgets globaux. Une réduction ou application connue du contrôle thermodynamique peut couvrir le résultat ; aucune recherche d'antériorité exhaustive dans l'optimisation industrielle multi-réservoir n'a été réalisée.
- [A note on heat reservoirs and the like, 2013](https://doi.org/10.1088/0143-0807/34/3/659), résumé primaire consulté : justifie l'idéalisation du bain isotherme et la variation d'entropie Q/R dans le modèle limite. Ne pas la transposer à un réservoir physique fini dont la température évolue.
- Les antériorités de T1–T3 de 06/08 (Gale, Lieb–Yngvason, thermodynamique irréversible, Markov marqué et estimation de réseaux) demeurent. Le signe des échanges et le bilan ne sont pas postulés nouveaux ; la frontière temporelle a l'intérêt interne de montrer exactement la différence entre possibilité locale, ressources cumulées et trajectoire réalisable, avec une preuve constructive des conductances dans une classe physique explicite.

**Limites principales :** T uniforme et constitutions fixes, C constante, pas d'échange de matière, température et budget des réservoirs idéalement prescrits, contacts indépendants sans coûts de commutation, délais ni bruit, classe de flux plafonnés par créneaux. Des réservoirs réels qui s'épuisent thermiquement exigent leurs propres équations, et le critère (2) peut ne plus suffire. Le modèle ne traite pas les pompes à chaleur, rayonnement non linéaire, convection ou réorganisation spontanée d'un matériau. Pour un chemin de refroidissement intercalé et ports signés couplés par budget, le simple réseau biparti B1 n'est pas applicable sans reformuler le graphe et ses ressources. A1 et maintien A2 restent valides pour leurs classes. Les témoins ne démontrent pas le coût d'entretien des réservoirs ni un gain de disponibilité universel. Aucune expérience physique n'a été menée.

**Décision scientifique :** conserver comme construction conditionnelle utile dans le programme (preuve d'impossibilité et certificat de réalisation temporelle, fibre de dissipation avec dualité). Déclasser comme découverte internationale non établie les opérations d'ordre, flot et programmation linéaire classiques. Avant prétention de publication autonome, comparer à la littérature spécialisée de planification thermique avec plusieurs réservoirs à capacités finies, et valider modèle et budget d'une réalisation matérielle. En cas de simple application connue, conserver comme benchmark de structuration et élucider ce qui reste distinct de T1–T3 ; ne pas changer de nom pour contourner antériorité.

## 6. Exécution et reproductibilité

Script standard Python [verify_02_thermodynamique.py](verify_02_thermodynamique.py), sortie brute [verification_02_thermodynamique.json](verification_02_thermodynamique.json). Exécution effective : toutes les 64 matrices binaires de capacité 2×3, budgets 0…3 J, demandes 0…2 J, soit **27 648** cas (5 288 faisables, 22 360 infaisables), critère des sous-ensembles contre énumération entière ; l'intégralité du flot à capacités/demandes entières est classique, et la preuve précédemment donnée est continue. **768** cas signés (352 faisables, 416 infaisables) : stratégie extrémale par ordre de l'inverse de température, comparaison par énumération. **61** valeurs rationnelles de transfert de maintien, de 0 à 6 J, vérifiées avec conductances et budget. Les contre-exemples, intervalle entropique et certificat dual sont contrôlés analytiquement et par le script. Le calcul de log numérique sert uniquement à l'illustration de la valeur de ΔS, pas à la preuve. Aucune simulation matérielle, aucune donnée inventée comme mesure, aucun ajustement à l'agencité. 
