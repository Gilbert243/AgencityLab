# Axe mathématique — organisation linéaire dissipative, écriture de rang limité et rappel optimal

Direction scientifique : Ir Gilbert BEMWIZ. Base : troisième campagne [1c1e61c](https://github.com/Gilbert243/AgencityLab/commit/1c1e61c41a0a84355a7e0ba1eb0054139105bf86). P1 demeure classique ; aucune réouverture de sa priorité.

**Verdict provisoire :** théorème mathématique établi sous contrat étroit, bornes et constructions testées numériquement ; la combinaison exacte des contraintes horizon/dimension/rang/contraction/stockage et la preuve de globalité constituent une candidature spécialisée à examiner. Ni les identités de covariance, ni les chaînes, registres à décalage, anneaux, interlacements ou formulations matricielles ne sont nouveaux. Pas de validation matérielle, ni priorité mondiale établie. Le résultat pour deux modes réciproques est un contrôle négatif/classique.

## 1 · Question et contrat

Une mémoire linéaire traite à chaque instant un vecteur d'entrées blanc indépendant de dimension $m$. On veut déterminer **avant de choisir la topologie** le rappel réalisable si le nombre de modes internes, le taux de rétention, les canaux d'écriture et le stockage quadratique sont bornés. L'optimisation porte sur toute la matrice de transition, pas seulement une chaîne fixée.

On prend $n,m\ge1$ entiers ; remplacer $m$ par $\min(m,n)$ pour l'optimisation. $H\in\{1,2,\ldots\}\cup\{\infty\}$, le retard zéro est inclus. Les entrées $u_t\in\mathbb R^m$ ont moyenne nulle, covariance $I_m$ et sont indépendantes dans le temps. On lit **seulement** l'état instantané complet, par estimateur linéaire optimal en MSE. L'état normalisé suit

$$
x_t=A x_{t-1}+G u_t+\eta_t,\qquad \|A\|_2\le\alpha<1,
\qquad \operatorname{Cov}(\eta_t)=I_n-AA^\top.
$$

Bruit centré, blanc dans le temps, indépendant des entrées ; sa covariance est imposée par le contrat de normalisation, non supposée universelle. Elle correspond à un bruit stationnaire $I_n$ en l'absence de signal. Les coefficients sont constants ; pas de lecture de l'historique par un dispositif auxiliaire, pas de contrôle dépendant de l'entrée, pas d'accès aux fluctuations. Le rang de $GG^\top$ est au plus $m$, nombre de canaux indépendants par pas. Posons $s=\alpha^2$.

Le Gramien signal $S=\sum_{j\ge0} A^jGG^\top(A^\top)^j$ satisfait $S=A S A^\top+GG^\top$. Le Gramien des $H$ dernières entrées est $S_H=\sum_{j=0}^{H-1}A^j GG^\top(A^\top)^j$, et $S_\infty=S$. Par télescopage la covariance stationnaire du bruit est $I_n$. La covariance de l'état est donc $I_n+S$.

Définir $Q=\operatorname{tr}S$ (signal quadratique stocké, sans unité) et $q=\operatorname{tr}(GG^\top)$ (injection quadratique par pas). Dans un modèle physique **spécifié** avec énergie $U(x)=k_BT\|x\|^2/2$ et impulsion indépendante additive, $k_BTQ/2$ est l'excès d'énergie moyenne stockée et $k_BTq/2$ la variation signée moyenne de $U$ au saut. Le coût complet du couplage, du contrôle, de la rotation, de la préparation, de la lecture, du réinitialiseur, de l'effacement, de la circulation et des sources n'est pas couvert. Ces quantités ne représentent donc pas la totalité du travail fourni, ni une énergie de Landauer, ni des bits. Les conclusions restent valides sans interprétation thermique pour toute classe de canaux linéaires répondant au contrat.

Par régression linéaire (White–Lee–Sompolinsky 2004, éqs. 2–4 ; somme sur les canaux), la part de variance de chaque entrée récupérée est la forme quadratique de sa covariance avec l'état relativement à $(I+S)^{-1}$. Sommation sur les retards $0,\ldots,H-1$ et les canaux :

$$C_H=\operatorname{tr}[(I_n+S)^{-1}S_H],\qquad C_\infty=\sum_i f(\lambda_i(S)),\quad f(x)=\frac{x}{1+x}.$$

Ce score est une somme de réductions relatives de MSE (pas une entropie). Le cas $m=n$, $Q$ fixé donne la borne Jensen $n f(Q/n)$ ; elle ne dit rien de l'atteignabilité quand $m<n$ et $s<1$.

## 2 · Caractérisation exacte des spectres stationnaires

**Théorème 1.** Pour $0\le s<1$, un vecteur décroissant $\lambda_1\ge\cdots\ge\lambda_n\ge0$ est le spectre d'un Gramien signal de la classe si et seulement si

$$\lambda_{i+m}\le s\lambda_i\qquad (i=1,\ldots,n-m).\tag{1}$$

Pour $m\ge n$, la liste d'inégalités est vide. On n'impose pas ici de topologie réciproque.

Nécessité : $S=A S A^\top+GG^\top$ avec mise à jour PSD de rang $\le m$. Par le principe min-max ou Weyl, $\lambda_{i+m}(S)\le\lambda_i(A S A^\top)$. Les valeurs propres de $A S A^\top$ sont les carrés des valeurs singulières de $A S^{1/2}$. $\sigma_i(A S^{1/2})\le\|A\|_2\sigma_i(S^{1/2})\le\alpha\sqrt{\lambda_i(S)}$. Ceci donne (1).

Suffisance constructive : dans une base ordonnée, relier par un décalage chaque indice $i$ à $i+m$ si ce dernier existe. Poser $A_{i+m,i}=\sqrt{\lambda_{i+m}/\lambda_i}$ lorsque $\lambda_i>0$, zéro sinon ; toutes autres composantes nulles. Avec (1) $\|A\|_2\le\sqrt s$ et le cas $\lambda_i=0$ force $\lambda_{i+m}=0$. Injecter indépendamment $G_{ii}=\sqrt{\lambda_i}$ pour $1\le i\le \min(m,n)$ ; autres éléments nuls. On vérifie directement $D=A D A^\top+GG^\top$ pour $D=\operatorname{diag}(\lambda_i)$. La nilpotence et la contraction assurent l'unicité du Gramien. Cette construction est une famille de chaînes pondérées (matériel et coûts du décalage non justifiés par l'algèbre).

**Complément sur la quantité injectée.** Tout spectre admissible satisfait la borne $q=Q-\operatorname{tr}(A S A^\top)\ge (1-s)Q$. Cette borne est en fait atteignable dans la classe pour tout spectre admissible. Démonstration par construction spectrale classique : chaque chaîne $\lambda_j,\lambda_{j+m},\ldots$ fournit des valeurs $d_i=s\lambda_i$ intercalées avec les $\lambda_i$ de cette chaîne, au sens $\lambda_i\ge d_i\ge\lambda_{i+1}$. Pour une chaîne de longueur $L$ avec $0<s<1$ et inégalités strictes, une mise à jour de rang un de $\operatorname{diag}(d_i)$ par $v v^\top$ a pour spectre les $\lambda_i$ si

$$v_i^2=-\frac{\prod_{k=1}^{L}(d_i-\lambda_k)}{\prod_{k\ne i}(d_i-d_k)}\ge0.$$

Ceci suit du déterminant matriciel et de l'interlacement des deux suites (les $L$ polynômes moniques caractéristiques coïncident : leur différence a degré $\le L-1$ et s'annule aux $L$ points distincts $d_i$). Cas avec égalités par perturbation $\lambda_i\mapsto\lambda_i+\varepsilon(s/2)^{i-1}$ dans la chaîne, puis compacité des rotations et des vecteurs $v$ (norme au carré $=(1-s)\sum_i\lambda_i$) ; cas $s=0$ : $A=0$, rang $\le m$. Après diagonalisation orthogonale de la mise à jour, on obtient $S=s O S O^\top+G G^\top$ sur chaque chaîne avec un seul vecteur d'injection. Assembler les chaînes et poser $A=\alpha O$. Un changement de signe de colonne de $O$ commutant avec la matrice diagonale $S$ permet de choisir $O\in SO(n)$ sans changer le Gramien. Cette synthèse utilise l'interlacement inverse connu pour les perturbations Hermitiennes de rang faible ; elle ne constitue pas une découverte en algèbre linéaire. En particulier un spectre admissible de trace $Q$ est réalisable avec un budget plafond $q_{max}$ si et seulement si $(1-s)Q\le q_{max}$. Le programme numérique ci-joint vérifie la réalisation explicite de l'optimum par cycles (§4), pas les formules générales d'inversion spectrale ci-dessus.

## 3 · Calcul exact de la capacité stationnaire maximale

Soit $F(d,m,s,Q)$ l'optimum spectral de $\sum_i f(\lambda_i)$ sur les suites de longueur $d$ vérifiant (1) et $\sum_i\lambda_i=Q$ ; limiter $m$ à $d$. Les indices congrus modulo $m$ forment des chaînes de longueurs $L_j=1+\lfloor(d-j)/m\rfloor$ pour $j=1,\ldots,m$ (longueurs égales ou différant d'un). Écrivons $Z_L=\sum_{k=0}^{L-1}s^k$.

Pour un total $Q_j$ fixé dans une chaîne, le vecteur optimal est $a_j(1,s,\ldots,s^{L_j-1})$ avec $a_j=Q_j/Z_{L_j}$. Preuve quand $0<s<1$ : pour tout vecteur compatible $y_k$, $z_k=y_k/s^k$ décroît avec $k$. La moyenne de $z_k$ pondérée par $s^k$ sur un préfixe est supérieure ou égale à sa moyenne sur toute la chaîne. Donc chaque somme préfixe $\sum_{k<\ell}y_k\ge Q_j\sum_{k<\ell}s^k/Z_{L_j}$, égalité pour le préfixe complet. Le vecteur géométrique est majorisé par tout vecteur compatible de cette masse. Karamata avec $f$ strictement concave donne l'optimum unique de la chaîne (hors cas nul).

L'optimisation résiduelle est

$$F(d,m,s,Q)=\max_{a_j\ge0,\,\sum_j a_j Z_{L_j}=Q}\sum_{j=1}^m\sum_{k=0}^{L_j-1}\frac{a_js^k}{1+a_js^k}.\tag{2}$$

Elle est strictement concave en masses $Q_j$ ; pour $Q>0$ toutes masses sont positives car la dérivée à zéro de chaque fonction de masse vaut 1 alors qu'elle est $<1$ à masse positive. À l'optimum, le multiplicateur commun $\mu\in(0,1)$ vérifie

$$h_L(a)=\frac{1}{Z_L}\sum_{k=0}^{L-1}\frac{s^k}{(1+a s^k)^2}=\mu.$$

Chaque $h_L$ est strictement décroissant. Les chaînes de même longueur prennent donc la même amplitude. Si $L$ est court et $L+1$ long, $h_{L+1}(a)>h_L(a)$ pour $a>0$ car ajouter le terme de retard $L$ (plus grande dérivée) augmente la moyenne. De plus $h_{L+1}(a/s)<h_L(a)$ : ses $L$ derniers termes sont exactement les $L$ termes de $h_L(a)$ avec poids multipliés par $s$ ; son premier terme $f'(a/s)$ est strictement inférieur à cette moyenne. Ainsi $a_{court}<a_{long}<a_{court}/s$. La solution de (2), obtenue en oubliant l'ordre entre chaînes, respecte automatiquement l'ordre global décroissant par niveaux : le plus grand élément du niveau suivant est inférieur au plus petit du niveau précédent. Elle est donc réalisable par le théorème 1. Aucun autre choix de masses ni topologie ne peut améliorer la somme sous le même contrat.

Le cas $m\mid d$ donne $a_j=Q/(mZ_{d/m})$ pour tous $j$ ; $m=1$ est inclus. Quand $s=0$, au plus $m$ valeurs propres non nulles ; l'optimum est $m f(Q/m)$. $Q=0$ : capacité nulle. $m=d$ : Jensen atteignable. À $Q>0$, $0<s<1$, $m<d$, l'égalité Jensen est impossible (spectre isotrope viole (1)) ; ne pas confondre perte de qualité avec perte de rang. Sous Q fixé, $F$ augmente avec Q, et à rang limité la perte due à la contraction subsiste même après optimisation.

Algorithme de dimensionnement : au plus deux longueurs distinctes ; résoudre les $h_L(a)=\mu$ par bissection, puis la contrainte de masse par bissection sur $\mu\in(0,1)$. Monotonie prouvée, sommes géométriques calculables ; les évaluations de fonctions ont coût $O(d)$ ou moindre si regroupées, puis deux bissections imbriquées. Aucun solveur non convexe sur matrices requis. La solution numérique n'est pas considérée comme un calcul exact de joules.

## 4 · Horizon infini, deux plafonds ; horizon fini, stockage seul

**Théorème 2.** Pour des plafonds $\bar Q$ et $\bar q$ (non négatifs), en horizon infini l'optimum exact est

$$C^*_{\infty}=F\left(n,m,s,\min\left(\bar Q,\frac{\bar q}{1-s}\right)\right).$$

En effet $q\ge(1-s)Q$ par trace de Stein, et la borne s'atteint simultanément à l'optimum de (2) par une **construction plus simple que l'interlacement inverse** : chaque chaîne géométrique de longueur $L_j$ devient cycle avec gain $\alpha$ sur chaque arête y compris dernière vers première (signe arbitraire sur la fermeture). L'entrée indépendante en tête a variance injectée $a_j(1-s^{L_j})$ ; les valeurs propres sont $a_j s^k$, $k=0,\ldots,L_j-1$, car la première case satisfait $a_j=s^{L_j}a_j+a_j(1-s^{L_j})$. Les cycles sont orthogonaux après division par $\alpha$, donc $q=(1-s)Q$ et le bruit d'innovation est $(1-s)I$. Le caractère cyclique et le retour de très vieilles entrées ne sont pas une innovation d'architecture ; leur **optimalité globale** dans ce contrat est l'énoncé à comparer.

**Théorème 3.** À horizon fini $H$ sous le seul plafond $\bar Q$ (pas de plafond $q$), le maximum exact est

$$C_H^*=F(\min(n,mH),m,s,\bar Q).$$

Preuve : $S_H\preceq S$, donc $(I+S)^{-1}\preceq(I+S_H)^{-1}$, ce qui implique $C_H\le \operatorname{tr}[(I+S_H)^{-1}S_H]$ puisque $S_H$ est PSD. Le rang de $S_H$ est au plus $mH$ et sa trace au plus $\bar Q$. $S_H\preceq A S_H A^\top+GG^\top$ par suppression du dernier terme $A^H GG^\top (A^\top)^H$. Même argument min-max que (1), malgré le reste négatif. En ne gardant que $d=\min(n,mH)$ valeurs propres (zéros inclus), on trouve la borne (2) puis elle est atteinte : employer les chaînes **non cycliques** en décalage nilpotent, sur $d$ modes et ignorer les autres modes ; longueur maximale $\lceil d/m\rceil\le H$ ; $S=S_H$, toutes les entrées de signal mémorisées par les chaînes ont un retard $<H$. Contrairement aux cycles, le coût d'injection de cette construction vaut $q=\sum a_j$ et non nécessairement $(1-s)Q$. **Ne pas substituer le plafond d'écriture du théorème 2 dans le cas fini** : si les deux plafonds sont actifs à horizon fini, la formule du théorème 2 n'est qu'une borne et l'atteinte demande une autre analyse (sauf régime du corollaire ci-dessous). **Corollaire où les deux plafonds finis sont exacts.** Lorsque $n\ge mH$, poser $Z_H=\sum_{k=0}^{H-1}s^k$. Puisque chaque terme vérifie $\operatorname{tr}(A^kGG^\top(A^\top)^k)\le q s^k$, $\operatorname{tr} S_H\le\min(\bar Q,\bar q Z_H)$. Donc
$C_H^*=F(mH,m,s,\min(\bar Q,\bar q Z_H))\quad (n\ge mH).$
En effet les $m$ chaînes ouvertes de longueur $H$ et de même amplitude $a=\min(\bar Q,\bar q Z_H)/(mZ_H)$ réalisent l'égalité, avec $Q=m a Z_H$ et $q=m a$. La formule à deux plafonds reste non qualifiée pour $n<mH$.

Le théorème 3 ne s'étend pas non plus à des cibles pesées différemment selon retard, à un horizon avec retard zéro exclu, à des lectures partielles, à des entrées corrélées ou à des cibles non linéaires.

Cette séparation des régimes est le résultat de conception : à ressources contraintes, un cycle conserve une part de très anciennes entrées qui ne contribue pas forcément à l'objectif fini ; une chaîne ouverte élimine cette interférence mais perd davantage de signal par pas. On ne prétend pas que le cycle est meilleur matériellement (coût de circulation/réinitialisation absent).

## 5 · Contre-exemple de réalisabilité passive réciproque

Une relaxation harmonique overdamped, avec matrice de dissipation et raideur symétriques définies positives, donne après normalisation énergétique une propagatrice $A=A^\top\succ0$ à valeurs propres positives. L'optimum abstrait n'est alors pas nécessairement atteignable. Contre-expertise et calcul direct : $n=2,m=1$ ; autorisons des facteurs $a,c\in[\ell,\alpha]$, $0<\ell\le\alpha<1$. Dans leur base propre,
$S_{11}=g_1^2/(1-a^2)$, $S_{22}=g_2^2/(1-c^2)$, $S_{12}=g_1g_2/(1-ac)$. Par conséquent

$$\det S=S_{11}S_{22}\left(\frac{a-c}{1-ac}\right)^2
\le \frac{Q^2}{4}\left(\frac{\alpha-\ell}{1-\alpha\ell}\right)^2.$$

Le maximum est atteint en prenant $a=\ell,c=\alpha$ et $S_{11}=S_{22}=Q/2$. Le score $C_\infty=(Q+2\det S)/(1+Q+\det S)$ croît en déterminant à trace fixée. Pour $\ell=0$ la formule décrit seulement le supremum si un propagateur SPD à durée finie est exigé. Le déterminant de l'optimum abstrait ($s=\alpha^2$) est $Q^2s/(1+s)^2$, strictement plus grand que $Q^2s/4$ pour $0<s<1,Q>0$. L'organisation matérielle supplémentaire est donc déterminante. La borne relative d'une valeur propre à l'autre, pour $\ell=0$, vaut $(1-\sqrt{1-\alpha^2})/(1+\sqrt{1-\alpha^2})$, équivalente au premier facteur de la borne de Penzl transposée par Cayley (voir contre-expertise) : ce contrôle ne constitue pas une découverte physique.

Pour le cycle général, un signe sur l'arête de fermeture permet une rotation propre ; $A=\alpha O$ peut alors s'écrire exp d'une somme amortissement isotrope et générateur antisymétrique sur un pas. Cela ne prouve ni une réalisation passive réciproque, ni un coût nul pour le générateur non réciproque, ni un temps de transition matériel arbitraire. Un décalage nilpotent n'est pas le propagateur d'un ODE linéaire autonome de durée finie. Il demande une réalisation échantillonnée avec routage/effacement, dont la dissipation n'est pas comptée. L'équilibre marginal du bruit $I$ n'implique pas une dynamique réversible ou le bilan complet de chaleur. Les architectures sont réalisées **dans le modèle**.

## 6 · Vérification effectivement exécutée

Le programme [verification.js](verification.js) tourne sans dépendances, avec arithmétique flottante 64 bits et tolérance $10^{-8}$. V8 a exécuté le programme ; [resultats.json](resultats.json) est la sortie brute. Pour chacune des matrices testées, le Gramien est reconstruit par somme directe des impulsions, tronquée à 150 pas (cas aléatoires/cycliques $s\le0.81$), et la lecture est calculée par inversion matricielle, distincte de la formule spectrale. Les exemples réciproques utilisent la covariance analytique puis une inversion directe ; ce ne sont pas des mesures. La grille énumère 52 340 partitions spectrales ordonnées, dont 34 156 admissibles, et compare la somme des scores au maximum calculé. 8 640 comparaisons aléatoires horizon fini/infinis (norme contrôlée via norme de Frobenius ; pas une exploration uniforme de tout l'espace), 2 160 constructions de cycles/décalages, 52 728 contrôles réciproques : aucune violation. Le maximum d'écart positif sur la grille est $4.44\times10^{-16}$, compatible avec l'arrondi. La vérification numérique ne remplace pas les preuves. Un second programme [verification-complements.js](verification-complements.js), [sortie brute](resultats-complements.json), a exécuté 24 000 comparaisons du polynôme caractéristique dans la synthèse par rang un (4 000 chaînes positives strictes aléatoires, six évaluations chacune, plus contrôles de signe/trace), ainsi que 1 728 vérifications de construction et plafonds du corollaire fini lorsque $n\ge mH$. Tolérance relative/absolue $10^{-8}$, aucun échec.

Exemple de décision (mêmes $n=8$, $s=0.5$, $Q=8$, horizon infini ; le budget d'injection idéal nécessaire à l'optimum est toujours $q=4$) :

| Canaux indépendants par pas | Score maximal | Borne Jensen non contrainte |
|---:|---:|---:|
| 1 | 2.7049275300 | 4 |
| 2 | 3.5106649977 | 4 |
| 4 | 3.8857142857 | 4 |
| 8 | 4 | 4 |

Ce tableau ne prétend pas qu'ajouter des canaux d'écriture est gratuit : il isole précisément la conséquence de leur nombre, hypothèses constantes.

## 7 · Antériorités et originalité

Recherche ciblée des textes primaires et passages discriminants, non lecture exhaustive de tout le domaine. L'absence d'une antériorité exacte après cette passe ne démontre pas l'originalité. Les termes de mémoire, bruit, norme opérateur, Gramien de contrôlabilité, interlacement inverse, spectral constraints et delay line ont été croisés.

- [White, Lee, Sompolinsky, 2004, PRL 92 148102](https://doi.org/10.1103/PhysRevLett.92.148102), [texte](https://arxiv.org/pdf/cond-mat/0402452), éqs. (1)–(8) effectivement examinées : la capacité linéaire bruitée et le registre à décalage sont connus ; réseau orthogonal contractant connu également. Leur comparaison utilise notamment bruit additif de variance isotrope d'innovation et entrée unitaire ; ne déduit pas directement notre frontière tous réseaux, budget de covariance de bruit stationnaire fixe, rang d'écriture (m canaux), trace fixée et horizon fini. Notre gain n'est pas une nouvelle formule de lecture.
- [Rodan & Tino, Simple Deterministically Constructed Cycle Reservoirs with Regular Jumps](https://petertino.github.io/web/PAPERS/esn_jumps.pdf), résumé/introduction et présentation de la méthode : anneaux et sauts sont antérieurs ; ne pas attribuer leur invention au programme. [Ma et al., 2014](https://doi.org/10.1016/j.asoc.2014.04.038), résumé, introduction et extraits §§2–4 effectivement visibles chez l'éditeur : synthèse de réservoir linéaire depuis une mémoire prescrite, DSR/DLR cas particuliers, contrat fortement lié au rappel sans bruit ; le texte intégral n'a pas été accessible, donc ne pas écarter ce proche précédent sans réserve.
- [Ganguli, Huh & Sompolinsky, 2008, Memory traces in dynamical systems](https://doi.org/10.1073/pnas.0804451105), [passage sur l'amplification transitoire](https://pmc.ncbi.nlm.nih.gov/articles/PMC2596211/) indexé par moteur : une borne par chaîne pour profil d'amplification donné existe déjà pour l'information de Fisher (eq. 11), bruit de réseau accumulé et régime distinct. Le lien est proche, mais leur objectif n'est pas la somme de réduction MSE stationnaire à trace fixée et rang m ; le texte PMC complet était bloqué par un contrôle d'accès sur ouverture directe. [Lim & Goldman, 2012](https://doi.org/10.1162/NECO_a_00234), résumé et passages indexés sur dynamique finie : comparaison attracteurs/chaînes pour la trace d'une stimulation transitoire et bruit ; ne pas extrapoler aux tâches de séquence.
- [Frady, Kleyko, Sommer, 2018](https://doi.org/10.1162/neco_a_01084), [arXiv](https://arxiv.org/abs/1803.00412), résumé et extraits §3.2.2 du PDF indexé : optimisations de mémoires à superposition, recency/orthogonalité et discussion de registres distribués ; PDF Berkeley inaccessible sur ouverture directe. Leur existence impose une lecture intégrale avant revendication de priorité.
- [Penzl, 2000](https://doi.org/10.1016/S0167-6911(00)00010-4) (extraits publication sur décroissance spectrale du Gramien, transformation de Cayley) et [Beckermann & Townsend, 2017](https://doi.org/10.1137/16M1096426) ([prépublication](https://arxiv.org/abs/1609.09494)) : une famille classique de bornes de décroissance sous faible rang de déplacement existe. L'inégalité (1) est un corollaire élémentaire de min-max, et la borne réciproque correspond à un cas connu. Le résidu d'intérêt éventuel est la caractérisation exacte constructive pour toute contraction de norme bornée, puis surtout le maximum explicite pour objectif de rappel avec budgets, et non une borne nouvelle de Gramien. La littérature de synthèse spectrale sous perturbation de rang faible doit être examinée avant toute revendication. L'investigation indépendante a confirmé la borne réciproque via Antoulas–Sorensen–Zhou 2002, [§5, eq. (19)](https://www.ece.rice.edu/~aca/decay.pdf) ; elle a également vérifié la majorisation et l'ordre inter-chaînes au §3, et n'a retrouvé aucune équivalence exacte du maximum (2) sous les trois contraintes, sans certifier la priorité.
- [Guan et al., 2025](https://doi.org/10.1103/PhysRevResearch.7.023049), [texte](https://arxiv.org/pdf/2409.03187), éqs. (1)–(4) examinées : effets du bruit à spectre temporel donné, bruit et signal en particulier partagent la direction d'injection dans l'analyse principale ; ici bruit de référence normalisé stationnaire et indépendant de rang plein. Cette différence de contrat exclut la substitution simple de notre résultat à leurs formules.

**Avant** : existence de chaînes et cycles, capacité bruitée via covariance, phénomènes d'interférence/atténuation, interlacement, optimisation concave, bornes de Gramien. **Après, dans ce dossier** : un calcul exact du score maximal et une construction optimale pour le contrat combiné ci-dessus, sans recherche de topologie aléatoire, et une distinction démontrée entre optimalité mathématique et réalisabilité réciproque. **Sans** : les architectures, méthodes et sous-lemmas restent disponibles ; il ne manquerait que la synthèse de ces résultats pour ce contrat, si elle s'avère réellement absente de la littérature. Ne pas surestimer cette différence (preuve rapide à partir de résultats classiques). L'intérêt opérationnel dépend d'une application où la lecture MSE complète, la contraction en métrique énergétique et le rang d'écriture sont les bonnes contraintes, et où le coût du routage est acceptable.

## 8 · Conditions d'abandon et prochaines vérifications

Ne pas poursuivre vers des génériques si une synthèse ou un théorème équivalent est identifié. Un cas réel serait à qualifier par rapport à un registre à décalage, un réservoir classique, et une stratégie de lecture/stockage directe à **même** coût complet, horizon, précision et nombre de canaux. Aucune comparaison matérielle n'a été exécutée, aucun coût énergétique en joules mesuré. Aucune extension à la thermodynamique hors équilibre, systèmes non linéaires, organisation autonome, stockage à attracteurs ou coût de transformation n'est déduite de cette preuve. Aucun lien imposé avec l'agencité. Aucune soumission externe ; si la contre-expertise trouve une antériorité décisive ou une déduction immédiate de résultat standard, déclasser. Si le résidu spécialisé résiste, préparer une prépublication anglaise clairement théorique après vérification internationale complémentaire. Le verdict de campagne appartient au coordinateur.
