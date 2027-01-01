# Campagne 13 — D/S : conteneurs relationnels, transports filtrés et obstruction de factorisation globale

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Contribution indépendante.**  
**Statut :** constructions mathématiques démontrées sous contrats explicités, vérifications algébriques reproductibles ; aucune mesure matérielle ni priorité internationale revendiquée.

## 1. Partir du conteneur sans confondre contenance et causalité

Les niveaux structurels sont ici les **conteneurs** ; les configurations agencitiques sont des contenus du système ainsi constitué, et les manifestations effectives appartiennent aux substrats physiques retenus. Cette orientation n'introduit ni substance informationnelle autonome ni quatrième force. Le conteneur n'est pas un espace vide où une grandeur serait suspendue : sa matière, ses conditions de frontière, ses architectures, ses lois et ses contraintes donnent une famille de réalisations possibles. La notion de contenu n'autorise pas à assimiler une variable de commande à l'agencité. Un système peut être structuré par une configuration causalement agissante externe, interne ou couplée ; ni intention, ni intelligence, ni conscience n'est présupposée.

Acquis relus : les constructions D (répertoires de réponses et action résiduelle), C (possibilités), E (signatures de ressources), A/E (jointure exacte mais résumé temporel insuffisant) de la campagne 11 ; les architectures des sept territoires de 10 et 09 ; le rapport consolidé 12, notamment l'égalité de Gram du support et du coût minimal dans le cas linéaire-quadratique, et l'obstruction de recollement du lot 3. Je ne revendique ni une nouvelle exécution des 194 472 lignes historiques ni une relecture indépendante complète des deux volumes de la théorie dans cette tranche. Dans le cadre historique, la manifestation effective est postérieure à la structuration dans l'ordre conceptuel et antérieure à son estimation à partir des observables ; ces deux ordres sont distincts.

Démarches utilisées : partir de la différence entre contenant et contenu (réexamen des fondements), ne pas imposer de partition entrée-sortie universelle (Willems et réexamen des représentations), rechercher le défaut d'une équivalence classique lorsqu'une contrainte de temporalité est ajoutée (variations, limites, contre-exemples), puis chercher une obstruction de changement de représentation au niveau des familles de conteneurs (géométrie, recollement, invariances). Les formalisations qui suivent sont des outils conditionnels, non le choix d'une géométrie universelle de l'agencité.

### 1.1 Objet général, avant toute coordonnée numérique

On spécifie un contrat ℓ : frontières, temps, conditions initiales, échelle, règles matérielles, résolution des observables et provenance des interventions admises. Pour étudier une famille de réalisations, soit (S) l'espace des configurations structurelles délimitées dans ℓ. Pour chaque $s\in S$, on note :

- (H_s) l'ensemble des histoires physiquement admissibles des configurations supportées par cette structure, en conservant la constitution et ses règles ;
- (C_s) l'ensemble des descriptions de contenus, qui encode les configurations internes, potentielles et causales dans leur articulation, sans les identifier à la seule cause ;
- (Y_s) l'espace typé des manifestations effectives sous observation déclarée ;
- $R_s\subseteq H_s\times C_s\times Y_s$ la relation de réalisation, et $\pi_s:R_s\to C_s$ sa projection.

Le conteneur est le faisceau de relations $\{R_s\}_{s\in S}$, ou plus sobrement un espace total $\mathcal R\to S$ lorsque les fibres sont correctement définies. Ce mot « faisceau » n'implique pas qu'il soit un faisceau au sens axiomatique de la théorie des faisceaux : il faudra démontrer localisation, restriction et recollement. Il n'est pas non plus nécessairement un fibré vectoriel. Les fibres peuvent avoir des dimensions, composantes, topologies différentes lorsqu'une transformation change les possibilités.

La **contenance** est l'existence d'un témoin (h,y) tel que $(h,c,y)\in R_s$. La **réalisation effective** est la sélection/déroulement d'un témoin réel. La **causalité** est une structure supplémentaire sur les histoires et les transformations de leurs mécanismes, non une flèche créée par la projection. La **mesure** est une application ou une relation observationnelle distincte. Ce découpage conserve les cinq rôles théoriques : Is définit la structure et ses conditions, Iint/Ipot/Icaus entrent dans l'articulation effectivement portée, Ieff désigne le réalisé ; les rôles peuvent se recouvrir matériellement mais ne se remplacent pas logiquement. L'agencité caractérise la structuration, donc ne saurait se déduire du seul fait $c\in\pi_s(R_s)$ ni être identifiée au paramètre de structure (s).

Deux conteneurs peuvent contenir les mêmes descriptions (c) tout en étant différents au niveau des témoins, des ressources, des mécanismes et des manifestations. À l'inverse, un même conteneur peut contenir plusieurs contenus. Même une fibre singleton ne prouve pas que la structure seule ait provoqué sa manifestation : la réduction contractuelle peut avoir fixé une préparation externe.

### 1.2 Transformation, composition et équivalence

Une transformation structurelle $s\to s'$ exige une relation de passage $T\subset R_s\times R_{s'}$ précisant les opérations et les ressources nécessaires. L'inclusion des supports ne prouve ni qu'un contenu puisse être transporté continûment ni qu'une réalisation de (s') soit physiquement atteignable à partir de (s).

Pour deux modules dont l'interface est (P), les réalisations compatibles se recollent par le produit fibré relationnel (même témoin d'interface (p), mêmes étiquettes de temps et ressource), puis projection éventuelle. La projection des deux modules séparément n'est pas en général une opération compatible avec le recollement : si les deux modules manifestent chacun une valeur 1, le premier pouvant le faire uniquement avec (p=+1), le second uniquement avec (p=-1), leur produit de manifestations marginales est non vide mais leur produit fibré est vide. Ce principe était déjà acquis aux campagnes 06, 11, 12 ; il est conservé, non une nouveauté de 13.

On distingue quatre niveaux d'équivalence, du plus faible au plus fort :
1. équivalence de supports de contenus/manifestations, sous un dictionnaire typé ;
2. équivalence des coûts minimaux déclarés ;
3. équivalence **filtrée** : les réalisations partielles et leur prolongements selon le temps et les ports sont préservés avec les contraintes communes ;
4. équivalence physique complète : les transformations d'histoires, mécanismes et leurs couplages pertinents sont effectivement transportables. Cette dernière ne découle pas des trois autres.

L'indépendance des substrats effectifs n'est pas postulée. Une comparaison d'espaces de descriptions est possible sans considérer leurs quantités comme additionnables. Une transformation qui préserve la contenance n'est donc ni une transformation matérielle automatiquement admissible, ni un changement d'unité, ni la preuve d'une agencité commune. Il faut maintenant construire une obstruction quantitative au niveau 3.

## 2. Réalisation linéaire filtrée : un support égal ne suffit pas

### 2.1 Hypothèses et objet

Un cas expérimental mathématique précis : horizon discret fini $t=1,\ldots,N$, port de préparation/intervention $u_t\in E_t=\mathbb R^{d_t}$ ; toutes ces composantes sont physiquement nommées et leur information temporelle explicite. Aucune variable n'est présumée causer simplement parce qu'elle figure dans une relation. Dans ce cas seulement, on suppose une intervention réalisable qui produit les réponses mesurées $y=Ku\in Y=\mathbb R^m$, avec $K=[K_1\;\cdots\;K_N]$ et réponse non anticipative dans les coordonnées temporelles. Une histoire initiale déjà fixée est soustraite. Les unités sont rendues cohérentes au moyen d'un budget quadratique mesuré ou déclaré $J(u)=\sum_t\|u_t\|^2$. Pour une métrique positive par bloc (R_t), remplacer (K_t) par (K_t R_t^{-1/2}). Il ne faut pas appeler (J) « énergie physique » sans établir que la calibration le justifie. Le coût des impulsions au carré, un coût d'effort d'actionnement et un travail mécanique réel ne sont pas interchangeables.

Le support du conteneur pour $J\le1$ est l'ellipsoïde (éventuellement dégénéré) $\mathcal E_K=\{Ku:\|u\|\le1\}$. L'acquis de campagne 12 $\mathcal E_K=\mathcal E_L\iff KK^T=LL^T$ suit du support $h_{\mathcal E_K}(\ell)=\|K^T\ell\|=\sqrt{\ell^T KK^T\ell}$. Le coût minimal pour un contenu observable $y\in\operatorname{im}K$ est (y^T(KK^T)^+y) (inaccessible sinon). C'est la géométrie classique de la contrôlabilité et du coût quadratique.

Nous ajoutons à cette géométrie le **drapeau d'interventions** : $U_{\le t}=\bigoplus_{i\le t} E_i$, la filtration du support sous disponibilité des ports temporels, et les fibres conditionnelles après fixation d'une préparation ou histoire de commande. Le Gram total (G) n'est plus l'objet complet. Les Grams structurés sont
$$
G_t=K_tK_t^T,\qquad G_{\le t}=\sum_{i\le t}G_i.
$$
Chaque (G_t) désigne le contenu atteignable à partir du seul emplacement d'intervention t. Dans la composition des substrats, une partition temporelle peut être raffinée par port matériel ou type de ressource ; les unités ne peuvent être confondues.

### 2.2 Théorème 13-D1 — condition nécessaire et suffisante de transport isométrique filtré

Soient deux conteneurs linéaires K,L définis sur des blocs de mêmes dimensions (d_t), avec même espace de manifestation Y, même ordre des blocs et métrique d'intervention commune. Les assertions suivantes sont équivalentes :

- il existe une isométrie linéaire inversible $V:U\to U$ compatible avec le drapeau temporel dans les deux sens, telle que (K=LV) ;
- (K_tK_t^T=L_tL_t^T) pour chaque t ;
- tous les supports de manifestation pour un budget unitaire et l'utilisation exclusive des interventions de préfixe $1,\ldots,t$ sont égaux.

**Preuve.** Une isométrie inversible préservant chaque sous-espace $U_{\le t}$ préserve aussi leurs compléments orthogonaux ; elle préserve donc $E_t=U_{\le t}\cap U_{\le t-1}^\perp$, d'où $V=\operatorname{diag}(V_t)$ à blocs orthogonaux. (De façon équivalente, une isométrie linéaire carrée causale triangulaire est bloc-diagonale.) Alors (K_t=L_tV_t) entraîne l'égalité de Gram locale. Réciproquement, si les Grams locaux sont égaux, l'application $K_t^Tz\mapsto L_t^Tz$ est bien définie et conserve les produits scalaires par cette égalité. Elle est une isométrie entre les deux images et s'étend à une orthogonalité sur les espaces d'entrée de mêmes dimensions en choisissant des bases orthonormales dans leurs compléments. Par transposition (et éventuellement inversion), cela donne (K_t=L_t V_t). Assembler les (V_t) prouve la première assertion. L'équivalence des deux dernières suit de l'identité du support ellipsoïdal pour $G_{\le t}$ et de $G_t=G_{\le t}-G_{\le t-1}$. Les rangs déficients ne changent pas cette preuve.

Si la comparaison inclut une transformation linéaire $P:Y_K\to Y_L$, c'est la condition (P K_tK_t^T P^T=L_tL_t^T) qui porte sur les contenus projetés. Un (P) non injectif peut oublier une obstruction; son existence n'est donc une équivalence de tous les contenus que si les espaces et sémantiques perdus ont été explicitement exclus. Un changement de port, une redistribution temporelle ou une transformation physique peuvent précisément violer le drapeau ou la métrique ; ce n'est pas un défaut à masquer par une rotation libre du vecteur u.

Conditions : il s'agit d'une transformation **linéaire isométrique bijective** respectant des blocs égaux et un budget quadratique diagonal par blocs. Une transformation causale non inversible, une filtration de ressources non orthogonale, une commande saturée, une transformation d'état, une récupération dissymétrique nécessitent un autre contrat. Pour une transformation avec une ressource préservée seulement par inégalité, le théorème d'équivalence ne s'applique pas tel quel. Une isométrie disponible algébriquement n'est pas nécessairement réalisable par les composants du système physique.

### 2.3 Fibres de continuation : support et temps de préparation

Si le préfixe d'interventions $u_{\le t}=v$ est fixé et $J(v)\le1$, le conteneur de manifestations restantes est
$$
K_{\le t}v+\sqrt{1-J(v)}\,\mathcal E_{K_{>t}}.
$$
On obtient l'expression en écrivant (u=(v,w)), avec $\|w\|^2\le1-J(v)$, puis en projetant. Si seules les manifestations futures sont regardées, prendre les lignes futures de cette expression. Le déplacement du centre encode ce que la préparation a déjà imposé ; le Gram résiduel encode ce qui demeure accessible. Les Grams des préfixes et suffixes déterminent la forme des supports sous calendrier, mais les centres pour une préparation **nommément fixée** exigent aussi le mécanisme K. Une observation du préfixe $y_{\le t}$ n'est pas la fixation du préfixe $u_{\le t}$. Elle conduit à une union de fibres sur les préparations compatibles ; ce n'est pas la fibre d'une préparation arbitrairement reconstruite.

**Contre-exemple causal explicite, à trois canaux temporels et deux réponses :**
$$
K_A=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix},
\quad
K_C=\begin{pmatrix}1&0&0\\0&0&1\end{pmatrix}
$$
Les deux premières colonnes sont accessibles au premier instant, la troisième au second ; la première ligne n'utilise jamais le futur. Les deux conteneurs de réponses complètes sont le disque unité, (G=I_2), et le coût minimal y est exactement $J_{\min}=\|y\|^2$. Mêmes marges, même support global, mêmes coûts globalement minimaux. Pourtant l'un possède (G_{A,2}=0) (la seconde réponse est préparée au premier étage et insensible au port tardif), l'autre $G_{C,2}=\operatorname{diag}(0,1)$. Une permutation des canaux 2 et 3 établit l'équivalence globale, mais traverse la frontière temporelle et n'est pas une isométrie causale autorisée.

Fixons la même préparation (v=(1/2,0)). La manifestation à l'instant 1 est (1/2) dans les deux cas et il reste (3/4) du budget. Chez A, la suite vérifie (y_2=0). Chez C, $y_2\in[-\sqrt3/2,\sqrt3/2]$. Si l'on ne connaît que (y_1=1/2) et le budget, le disque global a la même section dans les deux cas : c'est le témoin de préparation, non la manifestation seule, qui distingue la possibilité future. Ce système est une réponse échantillonnée causale avec stockage de commande; le budget quadratique est ici déclaré, pas une expérience de travail réel.

Ce rapprochement prolonge le résultat de campagne 12 : même support et même coût minimal ne suffisent pas même pour préserver les **possibilités conditionnelles**, sans demander des réponses causales complètes étendues à tous les mots comme dans 11-D. Il fournit une structure intermédiaire exacte dans cette classe plutôt qu'une nouvelle équation de b.

## 3. Passage du local au global : fibre continue et nombre de canaux

### 3.1 Changement de rang, pas automatiquement un fibré vectoriel

Le paramètre structurel $s\in[-1,1]$ et la réponse $K(s)=\operatorname{diag}(1,s)$ donnent des supports ellipsoïdaux continus au sens de Hausdorff, mais de rang 2 si $s\neq0$ et 1 si (s=0). Pour le contenu (e_2=(0,1)), le coût minimal requis est (1/s^2) si $s\ne0$, inaccessible si (s=0). Avec un budget fixé à 1, ce contenu particulier n'est évidemment pas accessible lorsque $|s|<1$. On distingue donc variation du conteneur, variation de ses possibilités et singularité de réalisation : une variation modeste du support ou de sa normalisation ne garantit pas un coût modeste.

### 3.2 Théorème 13-D2 — dimension locale de support 1, dimension de réalisation globale minimale 2

Considérons $S=S^1$ et $n(\theta)=(\cos(\theta/2),\sin(\theta/2))^T$, défini sur $0\le\theta\le2\pi$. Le support structurel d'une manifestation réelle bidimensionnelle est la ligne orientable localement mais définie sans choix de signe global par
$$
G(\theta)=n(\theta)n(\theta)^T=
\tfrac12\begin{pmatrix}1+\cos\theta&\sin\theta\\\sin\theta&1-\cos\theta\end{pmatrix}.
$$
Ce projecteur orthogonal de rang un est périodique et continu. Le conteneur local $\mathcal E_{G(\theta)}$ est le segment unitaire dans la ligne image. Chaque fibre, prise isolément, possède une réalisation par un seul canal scalaire normalisé, facteur $n(\theta)$; le rang et le coût minimal sur la ligne sont partout identiques.

Mais aucun facteur réel global à une colonne $F:S^1\to\mathbb R^{2\times1}$ continu ne vérifie (F F^T=G). En effet, sur l'intervalle de représentation, $F(\theta)=\sigma(\theta)n(\theta)$, avec $\sigma\in\{+1,-1\}$, car G a rang 1 et trace 1. La continuité implique que $\sigma$ est constante. Donc $F(2\pi)=-F(0)\neq F(0)$, en contradiction avec la périodicité. L'obstruction ne disparaît pas en choisissant un autre signe local sans discontinuité. En revanche $F(\theta)=G(\theta)\in\mathbb R^{2\times2}$ est continu, périodique et (F F^T=G^2=G) : deux canaux suffisent. Sous ce contrat de factorisation réelle globale, 2 est minimal.

Voilà un conteneur de contenus qui est partout localement de dimension 1 et pourtant ne peut être paramétré par un unique canal scalaire globalement orienté. C'est le cas classique du fibré réel de Möbius, exprimé en termes opérationnels de facteurs de support. Il ne s'agit pas d'une impossibilité de tout contenu global : la section nulle existe, ou des sections qui s'annulent. Deux canaux globaux représentent un seul mode local avec redondance; il ne s'agit ni de création d'énergie, ni de deux substances informationnelles, ni d'une augmentation de l'agencité. Cela n'est pas non plus une preuve qu'un système matériel précis possède ce conteneur. Il faut réellement établir une projection physique périodique et un canal réel orienté avant d'en tirer une conséquence.

Cette construction fait suite aux holonomies de 06/12, mais traite autre chose : **la dimension minimale d'un paramétrage continu global d'un support** sous une métrique, et non seulement la possibilité de recoller des représentants d'une observation quotient.

## 4. Particularisation aux sept territoires

La table est une traduction testable de la structure; les trois premiers exemples analytiques définissent réellement des kernels classiques; les quatre hybrides indiquent comment les blocs doivent être associés aux états et ports déjà étudiés aux campagnes 09–12. On ne prétend pas avoir validé un facteur global matériel particulier dans chacun, ni calculé (b_{mec},b_{th},b_{em}).

| Territoire | Structure effective de départ, contrat | Ce que compareront (K_t) et le drapeau | Limite/phénomène discriminant |
|---|---|---|---|
| Mécanique | Oscillateur (m\ddot q+m\omega^2 q=\sum_i J_i\delta(t-\tau_i)) à état initial fixé. À (t_j>\tau_i), coefficient (\sin(\omega(t_j-\tau_i))/(m\omega)) vers (q(t_j)), nul avant impact. | Disponibilité d'impulsions étiquetées, fenêtre et échelles, réponse multipoint; budget normalisé (\sum(J_i/J_0)^2) déclaré. | Moments d'impulsion différents peuvent donner même ensemble terminal mais continuation après port verrouillé différente. Impulsion et énergie ne sont pas synonymes. Un mode mécanique réel non orienté le long d'une boucle structurelle pourrait porter D2 ; cela dépend du mode effectivement mesuré. |
| Thermodynamique | Petit réservoir thermique (C\dot T+\kappa T=\sum_i Q_i\delta(t-\tau_i)), écarts à l'ambiance, réponse (K_{ji}=e^{-\kappa(t_j-\tau_i)/C}/C). Contrat linéarisé et échange signé réalisable. | Fenêtres d'échanges, réservoirs et préparations distincts. | Un stockage anticipé et un port thermique plus tardif peuvent être équivalents globalement mais pas après préparation verrouillée. Le coût quadratique de chaleurs normalisées n'est ni l'entropie produite ni la chaleur nette; seuils de viabilité introduisent des contraintes non ellipsoïdales. |
| Électromagnétisme | Charge d'un élément RC linéaire, (C_e\dot V+V/R=\sum_i q_i\delta(t-\tau_i)), réponse (e^{-(t_j-\tau_i)/(RC_e)}/C_e). Pour les champs, projection de modes et frontières Maxwell, pas assimilation circuit/champ. | Ports de charge ou excitation, fenêtres et modes de propagation; tension et champ gardent leurs unités. | Même forme de réponse thermique et électrique après normalisations explicites ne signifie ni même mécanisme ni même énergie stockée. Berry 1984 donne déjà une obstruction de signe physique dans un mode de fibre optique, antériorité notable du type D2. |
| Mécanique–thermodynamique | Linéarisation autour d'un état thermoélastique, état mécanique + modes de température/relaxation (campagnes 10/12). | Colonnes distinctes d'action mécanique et flux thermique, si le système se trouve effectivement dans le régime linéaire avec métrique établie. | Égalité du Gram par observation mécanique seule peut éliminer une différence de préparation thermique. Il faut comparer la réponse conjointe et ne pas identifier effort avec chaleur. |
| Mécanique–électromagnétisme | Transduction réciproque linéarisée au point de fonctionnement, état déplacement + modes électriques, ports contrôlés distincts. | Intervention mécanique et électrique temporellement étiquetées, mêmes frontières et calibration. | Un même vecteur de réponses mécaniques peut être atteint en mobilisant un port électrique précoce ou mécanique tardif ; un transport qui mélange ces canaux contredit le contrat de port. Ce n'est pas une garantie de substitution de travail et d'électricité réelle. |
| Thermodynamique–électromagnétisme | Réseau thermoélectrique linéaire proche équilibre de 10-T06, modes thermiques et électriques, contrainte de courant externe et cycles internes possibles. | Kernel conjoint température/courant sous les contraintes de bord ; comparer Grams par bloc source et horaire. | Les ports thermiques et électriques peuvent être normalisés séparément, mais le coût total inclut des couplages réels ; pas de preuve par simple superposition si rétroaction ou effet Joule non linéaire est significatif. |
| Triple M–T–EM | État croisé mécanique, thermique, EM, port couplé et paramètres de structure explicites, architecture 10-T07. | Empilement typé des trois manifestations; même commande partagée donne (G=\begin{pmatrix}K_M\\K_T\\K_{EM}\end{pmatrix}\begin{pmatrix}K_M\\K_T\\K_{EM}\end{pmatrix}^T) à blocs croisés. | Les trois Grams marginaux n'établissent pas le Gram conjoint. Comparer après fixation des préparations et restrictions de ports, conjonction des contraintes; ne pas produire somme de b. Les systèmes non linéaires, irréversibles, à saturation et changements de structure nécessitent une autre relation. |

Dans les trois exemples purs, les coefficients sont des solutions des ODE linéaires impulsionnelles sous hypothèses ; aucune simulation de propulsion, de trajectoire d'engin ou d'exploitation externe n'a été réalisée. Les analogies formelles entre les kernels ne confondent pas les substrats matériels. Les supports de manifestations se ressemblent seulement après une transformation explicitement déclarée; la relation sur les contenus agencitiques demeure une question scientifique distincte. D1 permet de tester une correspondance de réalisation candidate; il ne démontre pas que ces trois agencités soient des coordonnées d'un même objet.

## 5. Qualification numérique réalisée

Script joint `verify.py`, résultats `results.json` (Python, NumPy, calculs exacts entiers et rationnels pour les Grams, SVD seulement pour contrôle numérique de facteurs). Aucun accès à des secrets ou données réelles. 

- 243 matrices entières causales 2×3 de coefficients -1,0,1 selon les deux blocs (5 degrés discrets). 25 Grams globaux distincts. Parmi **1 393 paires non ordonnées de matrices différentes de Gram global égal**, 1 161 sont équivalentes par blocs, et **232 ont une obstruction temporelle**. Cela représente environ 16,65 % de cet échantillon combinatoire spécifique, **pas** une fréquence physique ou une estimation statistique universelle. Les facteurs orthogonaux globaux/blocs construits par SVD ont résidus maximum $1.11\times10^{-15}$ en reconstruction, $1.55\times10^{-15}$ en orthogonalité.
- Contre-exemple des deux systèmes causaux : Grams et ressource restante exacts, (G=I_2), rayon futur de A 0, rayon au carré de C (3/4).
- 1 001 valeurs d'angle du projecteur de la ligne de Möbius : résidu d'idempotence $2.22\times10^{-16}$, différence de projecteur aux extrémités $1.22\times10^{-16}$, antipodalité du générateur $1.22\times10^{-16}$. Le minimum global 2 découle de la preuve analytique et non de ce maillage.
- 10 valeurs rationnelles (s=1/n), coût du contenu (e_2) exactement (n^2), de 1 à 100. Singularité (s=0) obtenue par la preuve.

Le script n'est pas un test de l'agencité ni un banc matériel. Il ne remplace pas la démonstration, ne calibre pas de coûts physiques réels et ne reproduit pas les campagnes historiques.

## 6. Antériorités internationales et statut

Sources primaires ou textes d'auteur consultés : 

- [Willems, *The Behavioral Approach to Open and Interconnected Systems*, IEEE Control Systems Magazine (2007), DOI 10.1109/MCS.2007.906923](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf) : la distinction entre relations physiques sur variables partagées et leur orientation causale est explicitement antérieure. Le conteneur relationnel ne constitue donc pas une découverte d'une nouvelle catégorie de système.
- [Kalman, *Mathematical Description of Linear Dynamical Systems* (1963), DOI 10.1137/0301010](https://epubs.siam.org/doi/10.1137/0301010) et [article original, PDF](https://people.duke.edu/~hpgavin/SystemID/References/Kalman-JSIAM-1963.pdf) : les relations entrée-sortie ne déterminent pas tous les états internes; réalisations irréductibles, contrôlabilité et observabilité. L'ellipsoïde de coût minimal relève du patrimoine classique. 
- [Kurzhanskiy & Varaiya, *Ellipsoidal Techniques for Reachability Analysis of Discrete-Time Linear Systems* (2007)](https://ptolemy.berkeley.edu/projects/chess/pubs/271.html) : atteignabilité temporelle avec contrôles bornés, approximations ellipsoïdales, y compris systèmes singuliers. Notre budget global quadratique différent conduit à un ellipsoïde exact.
- [Baez et Fong, *A compositional framework for passive linear networks*, TAC (2018)](https://tac.mta.ca/tac/volumes/33/38/33-38abs.html) : composition des circuits et relations de frontière, oubli de structure interne. Cela éclaire le recollement sans assimiler l'interconnexion à une flèche causale.
- [Backhoff, Beiglböck, Lin, Zalashko, *Causal Transport in Discrete Time and Applications* (2017), DOI 10.1137/16M1080197](https://epubs.siam.org/doi/10.1137/16M1080197) et [Backhoff et al., *Fundamental Properties of Process Distances*](https://arxiv.org/abs/1701.03955) : la conservation de la filtration dans le transport d'informations est déjà au cœur d'une théorie développée. Notre D1 est une spécialisation élémentaire, déterministe, linéaire et isométrique dont l'équivalence se réduit aux Grams par bloc. Rien ne justifie de revendiquer l'originalité mondiale de ce théorème comme tel.
- [Berry, *Quantal phase factors accompanying adiabatic changes* (1984), DOI 10.1098/rspa.1984.0023, PDF original](https://stuff.mit.edu/afs/athena/course/8/8.06/spring06/handouts/Berry_1984.pdf) : changement de signe de modes réels autour d'une dégénérescence et exemple électromagnétique à géométrie de fibre variable. Le fibré de Möbius et son obstruction ne constituent pas un résultat topologique nouveau. [Hatcher, *Vector Bundles & K-Theory*, texte d'auteur](https://pi.math.cornell.edu/~hatcher/VBKT/VBpage.html) est une référence mathématique complémentaire sur l'orientation et la trivialité des fibrés, non une revendication de priorité.

Les rapprochements avec les investigations 05–12 portent sur le conteneur stratifié et la transformation de supports plutôt que sur une nouvelle grandeur. Les preuves de D1, D2 et les contre-exemples sont valides sous leurs hypothèses; l'interprétation physique plus générale et leur utilité propre pour l'agencité restent à qualifier. Pas de loi universelle, pas de nouveau `b`, pas de géométrie agencitique présupposée.

## 7. Décisions scientifiques et conséquences

**Conserver** : la contenance comme relation typée ; la stratification support/cost/filtration/causalité/mesure ; D1 comme test intermédiaire qui complète les Grams de campagne 12 ; D2 comme obstruction opérationnelle d'un paramétrage global minimal. Deux propriétés mathématiques réellement établies mais d'origine classique.

**Tester ensuite seulement si pertinent** : pour une paire réelle de systèmes de support approximativement égal, comparer leurs réponses sous demande répétée de port précoce/tardif, verrouillage de préparation et mesure minimale. Prédiction discriminante D1 : les Grams de réponse par fenêtre diffèrent malgré le Gram complet identique ; D2 : si la structure varie sur une boucle réelle, un facteur de support local signé ne pourra être continu globalement lorsqu'un mode a l'inversion de signe qualifiée, alors qu'une description redondante conviendra. Les métriques de coût, conditions d'échelle et identifiabilité des canaux doivent être fixées avant l'étude. Ne pas fabriquer un système pour confirmer l'existence d'une grandeur d'agencité commune.

**Écarter** : assimiler le support global à la causalité ; imposer un fibré lisse de rang constant à des systèmes dont les transformations changent les possibilités ; inférer la quantité de ressources matérielles ou l'énergie réelle à partir du seul nombre de coordonnées ; agréger les trois manifestations effectives ou leurs agencités sans justification.

**Avant / après / perte si absent :** la science connaissait déjà les réalisations non équivalentes, la topologie des modes et l'importance des filtrations causales. La consolidation présente un critère calculable et un témoin de non-équivalence qui orientent notre programme indépendamment d'une nouvelle équation. Elle évite de prendre une égalité de possibilités globales pour une preuve d'équivalence des structures ou de leur contenu. Le monde scientifique ne perdrait pas à ce stade une loi fondamentale inconnue sans ce rapport; AgencityLab perdrait surtout un filtre rigoureux contre les unifications artificielles et une question expérimentalement discriminante pour l'étape suivante.
