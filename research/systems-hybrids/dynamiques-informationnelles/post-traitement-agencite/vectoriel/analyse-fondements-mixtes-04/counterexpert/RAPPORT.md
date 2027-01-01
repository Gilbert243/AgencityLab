# Contre-expertise : dualité temporelle exacte, et limite de sa reconstruction numérique

**Direction scientifique** : Gilbert BEMWIZ, AgencityLab. Recherche complémentaire à l'étude mixte 03, commit de référence `4fbee70bad6b33984e88da99c36128a1edc77a4e`. Ne constitue pas une revendication d'une nouvelle loi de la nature.

## Problème, méthode, critères

Le volume avancé de la théorie §5.4 souligne que l'agencité causale n'est pas invariante sous le renversement du temps ; il n'y a pas en général de transformation de la seule valeur du flux à l'instant correspondant. Nous demandons plus précisément si une **composition avec des observables classiques de bord** peut néanmoins caractériser exactement la transformation, et à quel coût. La méthode combine les mécanismes « Temps, ordre et irréversibilité », « Composition et invariance », « Systèmes indistinguables » et « Frontière serrée » du référentiel local `research/protocols/02-mecanismes-investigation.md`. On développe la symétrie avant de calculer ; on cherche son obstruction, plutôt que d'optimiser une corrélation. Le résultat minimal est une identité exacte sur des fenêtres arbitraires compatibles et une reconstruction inverse qui explicite les états où elle est instable. On abandonnera la prétention à une loi thermodynamique autonome si elle ne dépasse pas l'algèbre classique des corrélations.

Les méthodes classiques donnent déjà l'intégration par parties, la réciprocité de certains corrélateurs en régime d'équilibre, et la distinction entre changement d'orientation temporelle du signal et irréversibilité physique. Comparateurs fondateurs consultés :
- Lars Onsager, *Reciprocal Relations in Irreversible Processes I*, Phys. Rev. 37, 405 (1931), DOI [10.1103/PhysRev.37.405](https://doi.org/10.1103/PhysRev.37.405), résumé primaire APS. Le champ est celui des relations de transport sous réversibilité microscopique ; notre fenêtre finie n'est ni la moyenne d'ensemble d'Onsager ni une loi de transport.
- Bo Strand, *Summation by Parts for Finite Difference Approximations for d/dx*, JCP 110 (1994), pp. 47–67, DOI [10.1006/jcph.1994.1005](https://doi.org/10.1006/jcph.1994.1005), résumé de l'article original. La sommation par parties sous-tend l'algèbre discrète utilisée ici ; aucune originalité du mécanisme mathématique revendiquée.
- Udo Seifert, *Entropy Production along a Stochastic Trajectory and an Integral Fluctuation Theorem*, PRL 95, 040602 (2005), DOI [10.1103/PhysRevLett.95.040602](https://doi.org/10.1103/PhysRevLett.95.040602), [prépublication de l'auteur](https://arxiv.org/abs/cond-mat/0503686). La production entropique comporte des contributions thermodynamiques propres au modèle, non seulement l'ordre de lecture d'une trajectoire. Une égalité de position ne fixe pas ces contributions.

## Énoncé exact

Deux blocs adjacents d'une même trajectoire mécanique : (y) antérieur, puis (x) récent ; chaque vecteur position est centré par la moyenne de son bloc. Les deux fenêtres ont largeur (w), leurs vélocités (dot x,dot y) étant également centrées lorsqu'apparaissent leurs normes. Les quatre dispersions (X=\|x\|,Y=\|y\|,V_x=\|\dot x\|,V_y=\|\dot y\|) sont non nulles. Les normes utilisent une convention identique (intégrale continue ou somme brute discrète). (f) désigne l'analyse causale à l'extrémité récente ; (r) l'analyse causale de la trajectoire lue en sens inverse, à l'extrémité ancienne du même segment (et **non** au même instant physique).

Pour exprimer les identités uniquement avec les grandeurs finales et le cinétique, introduisons l'abréviation de calcul

$$
G(\beta,\Theta,K_c,P_\Delta)= (e+d)\exp[-\operatorname{Re}(\beta e^{-i\Theta})]-e,
\quad
d=\sqrt{\frac{2\tau^2K_c}{m A_{\rm ref}^2}+\left(\frac{\tau^3P_\Delta}{m A_{\rm ref}^2}\right)^2}.
$$

(K_c) est l'énergie cinétique de la vitesse centrée de l'algorithme et (P_\Delta) la différence d'énergie cinétique des intervalles de part et d'autre divisée par le pas ; on ne substitue pas directement la puissance de l'actionneur ni la puissance électrique. En continu, (K_c=\tfrac12m\|v\|^2), (P_\Delta=m a\cdot v). Cette composition G n'est pas une nouvelle grandeur : elle explicite l'inversion du contraste existant lorsque l'orientation est définie. (b/P_c=\beta). On note (G_f,G_r) les valeurs aux extrémités.

**Proposition.** En temps continu, à régularité suffisante pour intégrer par parties,

$$
G_f\cos\Theta_f=G_r\cos\Theta_r,
$$

$$
X V_y G_f\sin\Theta_f -Y V_x G_r\sin\Theta_r
=x(w)\cdot y(w)-x(0)\cdot y(0).
$$

Preuve : le premier terme est la corrélation centrée position-position et ne change pas lorsqu'on échange les fenêtres et qu'on les retourne simultanément. Le premier terme du second membre de gauche est l'intégrale de (x\cdot\dot y), la moyenne de la dérivée disparaissant car (x) est centré. Après renversement, la vitesse change de signe et les blocs s'échangent ; le second terme soustrait devient l'intégrale de (y\cdot\dot x). Leur somme est l'intégrale de la dérivée de (x\cdot y), donc le terme de bord. La preuve reste valable pour tout nombre de composantes de position, dans un produit scalaire fixe. Elle suppose le CRM vectoriel standard de la campagne, non un autre estimateur de corrélation ni une autre convention de dérivation.

Pour le code stabilisé, les blocs contiennent n points x_1,…,x_n et y_1,…,y_n, et les collars x_0,x_{n+1},y_0,y_{n+1} sont centrés par **les mêmes moyennes de blocs**. Les quatre dispersions sont calculées à partir des sommes, les dérivées par la différence centrée avec pas δ. On obtient l'égalité exacte

$$
\delta(XV_yG_f\sin\Theta_f-YV_xG_r\sin\Theta_r)=
\frac12(x_n\cdot y_{n+1}+y_n\cdot x_{n+1}-x_1\cdot y_0-y_1\cdot x_0).
$$

La sommation est télescopique : les paires d'arêtes intérieures se compensent exactement, seules demeurent les arêtes frontières. Les unités des deux côtés sont m². Les fenêtres avec collars non disponibles ou avec orientation indéfinie doivent être rejetées ; appliquer cette formule au premier/dernier point avec le schéma unilatéral sans correction serait erroné.

### Ce que l'on peut connaître (et ce que l'on ne connaît pas)

Notons (q_1=G_f\cos\Theta_f) et (q_2=[\delta X V_yG_f\sin\Theta_f-\mathcal{B}]/(\delta YV_x)), où (\mathcal{B}) est le terme de bord précédent. Ce sont deux quantités calculables à partir du flux **direct**, de son orientation structurelle (pas arg(b)), de la cinétique des extrémités, de quatre dispersions historiques classiques et de quatre produits de positions centrées aux bords. Alors

$$
\beta_r=\log\frac{e+d_r}{e+\sqrt{q_1^2+q_2^2}}\,\frac{q_1+iq_2}{\sqrt{q_1^2+q_2^2}}
$$

si le dénominateur est non nul. Cette relation reconstruit **l'autre orientation temporelle du même segment**, pas la trajectoire future. Elle ne démontre pas que les dispersions/positions de bord soient disponibles sans que l'on ait visité le segment entier. Dans les applications avec un état de frontière maintenu (moyennes, dispersions et collars), elle pourrait éviter un second calcul complet des produits intérieurs ; en l'absence de ce cache, pas de gain démontré sur la corrélation classique. Le coût d'un calcul direct en streaming peut déjà être amorti.

Corollaire : si (\mathcal{B}=0), si les produits de dispersions (XV_y=YV_x) et si (d_f=d_r), alors (\beta_f=\beta_r) et (b_f=b_r) quand (P_c) est identique. Sans ces conditions il n'existe pas de symétrie universelle simple **de la seule paire finale**. La comparaison des corrélations non normalisées est entièrement gouvernée par le bord : elle ne constitue pas une signature de dissipation. Les valeurs agencitiques ne sont d'ailleurs pas indépendantes de l'histoire de position ; la nouveauté éventuelle porte sur une représentation et non une variable physique indépendante.

## Vérifications réalisées et limites de la reconstruction

Sources : parquet fusionné 194472×112, SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`, script stabilisé SHA256 `193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688`. Paramètres inchangés. Aucun modèle mécanique ajusté, aucun nouveau simulateur robotique. `rebuttal.py` relit les 72 trajectoires, les inverse, calcule les deux états via la chaîne stabilisée et calcule indépendamment l'identité des bords. 191280 paires avec deux collars ; 146107 paires admissibles. Parmi elles, 146088 ont une différence de flux observée entre sens direct et inverse > 10⁻⁶ W·nat. Il ne s'agit pas de 146107 trajectoires indépendantes. Résidu absolu max de l'égalité de bord = 2,1684×10⁻¹⁸ m² ; résidu égalité des cosinus pondérés = 1,02999×10⁻¹⁸. Résidu relatif maximal = 1 près de zéros conjoints, ce qui ne doit pas être masqué. Le test exact sur entiers `exact_discrete_check.py` confirme 560 configurations algébriques indépendantes, **0 échec exact**.

La reconstruction inverse via les grandeurs finales n'est en revanche pas numériquement uniforme : erreur maximale 0,0113975 W·nat, 8195/146107 paires (5,61 %) dépassant 10⁻⁶ W·nat malgré identité exacte. Deux mécanismes distincts sont observés :
1. Le quotient par la dispersion inverse presque nulle. Exemple JERPAT-9, graine 1901, index direct 4035 : produit δYV_x = 4,7353×10⁻¹⁷ m² ; rapport forward/reverse ≈2,05×10¹⁶ ; erreur de coordonnées 0,00601 et de flux 0,0114 W·nat.
2. L'orientation structurelle lorsque la norme du couple cartésien inverse est proche de zéro. Exemple B01 index 521 : produit δYV_x=0,3074 m² (non négligeable), norme inverse ≈1,09×10⁻¹⁶ ; erreur cartésienne seulement 3,94×10⁻¹⁹ mais erreur de flux 0,00871 W·nat. Cette seconde limite est différente de la première et est compatible avec la définition historique avec orientation indéfinie au zéro.

On peut l'expliciter sans inventer une tolérance de certification : si (\varepsilon) borne l'écart sur les deux coordonnées cartésiennes inverses et si (Q=\sqrt{q_1^2+q_2^2}>0) désigne la norme exacte, l'inégalité triangulaire et la Lipschitzianité de log sur [e,∞) donnent

$$
|\Delta \beta_r|\le \varepsilon/e +2|\operatorname{Re}(\beta_r e^{-i\Theta_r})|\varepsilon/Q
$$

pour les deux normes non nulles. En effet les vecteurs unitaires diffèrent d'une norme au plus (2\varepsilon/Q). La vérification sur les écarts cartésiens effectivement constatés ne trouve aucune violation >1e-12 W·nat. Ce n'est pas une garantie métrologique indépendante : pour l'utiliser il faut une véritable enveloppe d'incertitude sur les données d'entrée. En particulier, la différence de termes de bord peut devenir un quotient extrêmement mal conditionné sans qu'une erreur absolue de l'identité soit importante. Le domaine admissible mathématique et le domaine utile expérimental ne doivent donc pas être confondus.

Un contrôle supplémentaire sur 16 oscillateurs harmoniques idéaux (quatre fréquences × quatre pas, même énergie analytique constante, aucune dissipation dans le modèle) donne des différences de flux avant/inverse jusqu'à 4,126 W·nat, tandis que la reconstruction prévue atteint 1,79×10⁻¹⁷ W·nat. C'est un contrôle auxiliaire du mécanisme de bord, pas une nouvelle preuve indépendante d'irréversibilité ni une nouvelle simulation matérielle.

## Qualification et décision

- **Démontré** sous contrats explicites : identité et reconstruction inverse. La formule exploite des lois mathématiques internationales classiques, en compose une conséquence spécifique des grandeurs finales de l'agencité ; **aucune nouveauté fondamentale** affirmée. La contradiction apparente avec §5.4 du volume se résout en ajoutant les données de bord et les dispersions qui manquent à la seule valeur de b et en comparant les bonnes extrémités.
- **Vérifié computationnellement** : 146107 paires, 560 tests exacts et 16 trajectoires idéales auxiliaires. Le flot réel n'est pas observé expérimentalement ; on ne certifie ni dissipation, ni entropie, ni thermodynamique d'une trajectoire physique à partir de cette identité.
- **Résultat négatif** : une reconstruction exacte ne permet pas une substitution uniforme en précision finie ; domaines quasi singuliers importants. La propriété de dépendre seulement d'un bord se rapporte aux corrélations non normalisées dans l'identité, pas à toute l'agencité en général. Ne pas proclamer la preuve d'une loi de conservation ou d'une flèche du temps physique.
- **Poursuite éventuelle** : une application où les dispersions et les bords sont déjà fournis par une télémétrie indépendante avec incertitudes contrôlées. Comparer à un calcul direct des corrélations centrées (y compris leur mise à jour en ligne) à précision et bande passante égales. Faute de bénéfice démontré, archiver comme résultat de cohérence et limite inverse.

Le monde connaissait déjà l'intégration par parties et la réversibilité microscopique. Ce résultat ne change pas ces lois. Il formule une possibilité et une limite d'utilisation de l'agencité : réduire la différence de deux corrélateurs temporels opposés à une donnée frontière dans un modèle fixé. Sans lui on ne disposerait pas de cette règle de vérification et de son risque d'inversion mal conditionnée ; mais on ne perdrait pas une loi physique nouvelle. N'en pas faire une revendication de découverte fondamentale.

## Reproduction

`python rebuttal.py --source CHEMIN/observations_fusionnees.parquet --stable CHEMIN/calcul_stable.py` et `python exact_discrete_check.py`. Les CSV de synthèse couvrent toutes les paires, les CSV sélectionnés contiennent des observations de vérification dont les pires par trajectoire ainsi qu'un échantillonnage déterministe ; les 16 CSV de l'oscillateur contiennent les observations brutes. Les données robot originales ne sont pas dupliquées. Les avertissements de multiplication inf×0 apparaissent exclusivement dans le chemin de diagnostic de paires non admissibles avant filtrage ; ils sont conservés dans le journal. Les résultats sont reproductibles au SHA exact du code et de la source indiqués. Versions dépendances : NumPy 2.3.5, pandas 2.2.3, pyarrow 25.0.1.

## Additif — contre-expertise croisée des deux autres pistes

### Force circulaire (dynamics)

Pour une trajectoire circulaire uniforme non stationnaire, le centre de chacun des blocs tourne de la même manière que les positions. La relation géométrique exacte vaut M=cos(|ω|w) et O=sin(|ω|w), quel que soit le sens de rotation ; en effet le changement de sens est une réflexion orthogonale et conserve le CRM vectoriel. Si ω désigne une fréquence positive, la formule avec ω est correcte ; une fréquence signée serait une erreur. Pour 0<|ω|δ<π, le schéma centré impose v_c=R sin(|ω|δ)/δ et |F_δ|=2m v_c tan(|ω|δ/2)/δ. Au Nyquist ou au repos exact, les variances ou les vitesses peuvent dégénérer, donc ne pas prolonger abusivement. La force continue vaut |ω|√(2mK), K calculée avec la vitesse véritable ; à pas fini K≠Kc en général. La force n'est déterminée à partir de Θ et K que sous l'hypothèse circulaire, sur une branche fréquentielle connue. L'ambiguïté modulo la largeur de fenêtre peut apparaître largement en dessous du Nyquist : **ne pas la confondre avec l'aliasing d'échantillonnage**.

Le contre-exemple rectiligne et cercle à un entier de périodes dans w est valide : M=1 et O=0 ; dans le cas rectiligne O=0 par convention de variance nulle de la vitesse. Pour v=Aref/τ, β est nul mais Θ=0 est défini ; arg(b) ne l'est pas. La force transversale peut être non nulle ou nulle : une réduction énergétique et agencitique ne suffit pas à caractériser la force. Pas de nouvelle loi centripète, mais une preuve utile de non-identifiabilité de la description réduite.

### Covariance galiléenne (unification)

Le témoin polynomial discret k(k²−1) a pour position, dérivée centrée et dérivée seconde nulles à k=0 ; cependant son interpolation polynomiale continue n'a pas sa vitesse nulle au même point. Pour éviter cette confusion de contrat, j'ai construit et exécuté un témoin continu supplémentaire avec u(t)=(λt³,0,0), λ=1,2,5 m/s³, et un changement de repère transverse de vitesse c=(0,3,0) m/s. En t=0, position, vitesse et accélération sont nulles pour les trois λ avant le boost, et la vitesse vaut −c après le boost, alors que l'accélération reste nulle. Le choix de λ est une homothétie avant boost, donc le CRM et les grandeurs finales sont identiques. Le calcul analytique intègre exactement les polynômes centrés sur les deux fenêtres successives, conformément au CRM continu vectoriel. Pour λ=1 et λ=2, avant boost, β=−0,289472500572+0,282636094333 i et Θ=−0,773449241572 dans les deux cas. Après boost, β=0,267602510245−0,253144799995 i (λ=1) contre 0,249472578350−0,241635591977 i (λ=2) ; Θ=−0,757641904291 contre −0,769441757625. K après boost est 54 J dans les deux cas, force 0. Le résultat exact (corrélateurs algébriques rationnels/radicaux) est archivé dans `resultats/continuous_boost_review.json` ; programme `continuous_boost_review.py` (SymPy, intégration symbolique). Il confirme l'impossibilité d'une transformation galiléenne fermée sur les seuls β,Θ et l'état cinématique **local** dans un contrat continu, sans prétendre à l'impossibilité d'une covariance sur l'historique enrichi. Ce résultat n'introduit pas d'objet physique indépendant ni une force nouvelle.
