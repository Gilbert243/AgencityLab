# R12-R — Équivalence des possibilités, réciprocité et coût d'une distinction

## Origine et construction

Campagne 10 (réduction aux ports, Schur, flux passifs), campagne 11 (A processus, C possibilités, D réponse appariée, E ressources, F mesure). Démarches Maxwell–Shannon (rapprocher sans confondre les supports), Einstein–Noether (transporter les conventions et rechercher le groupe d'équivalence), Gibbs–Onsager (imposer la réciprocité uniquement dans son domaine), Planck (chercher où l'équivalence échoue). Le résultat n'est pas une redéfinition de l'agencité.

Considérons deux constitutions comparées à même préparation et frontière, zéro de sortie commun, mêmes interventions étiquetées, même dimension des espaces d’entrée et de sortie. Sur un horizon donné ou dans un régime linéarisé qualifié, les sorties sont $y_i=L_i u$. Une entrée peut être un vecteur de coefficients d'une histoire choisie à l'avance. Coût quadratique positif $J$u$=u^T R u$, $R>0$, et métrique de lecture $W>0$. On pose $M_i=W^{1/2}L_iR^{-1/2}$. Ces métriques portent les unités et étalonnages ; aucun coût n'est assimilé arbitrairement à une énergie. Les projections de sortie peuvent réunir des mesures mécaniques, thermiques et électromagnétiques après normalisations déclarées, sans sommer les agencités. $I_s$ gouverne les opérateurs possibles, $I_{int},I_{pot}$ la préparation et liberté accessible, $I_{caus}$ l'intervention effectivement exercée ; $I_{eff}$ est la sortie. La classe des opérateurs n'est pas identifiée au flux historique $b$.

## D1. Possibilités + coût optimal ne suffisent pas à la réponse

À budget $J\leq r^2$, ensemble de sorties normalisées $\mathcal E_i(r)=M_i\{v:\|v\|\leq r\}$. Sa fonction support est $r\sqrt{w^T G_iw}$, où $G_i=M_iM_i^T$. Il s'ensuit :

$$
\mathcal E_1(r)=\mathcal E_2(r)\ (r>0)\iff G_1=G_2\iff M_2=M_1Q\quad(Q^TQ=I).
$$

Preuve : calcul du maximum par Cauchy-Schwarz ; les supports caractérisent les compacts convexes. L'égalité des formes quadratiques donne celle de Gram par polarisation. Pour la dernière équivalence, diagonaliser le Gram commun, écrire les SVD avec mêmes vecteurs gauches et valeurs singulières non nulles ; compléter chaque famille orthonormée de vecteurs droits, puis les relier par un isomorphisme orthogonal. La réciproque est immédiate.

Le coût minimum d'une sortie $z$ vaut $z^TG_i^+z$ sur l'image de $G_i$, infini hors image (solution de norme minimale par SVD). Donc égalité des possibilités à **tout** budget équivaut à égalité de coût minimum pour **toute** sortie. Pourtant elle n'implique pas égalité des réponses au même $u$. Le quotient oublie précisément une orientation sur l'espace des inputs. $Q$ n'est un simple changement de coordonnées que si les étiquettes/conditions d'intervention sont aussi transportées. S'il faut appliquer le même geste physique, (M_1) et (M_2) peuvent différer réellement.

## D2. Le coût minimal de la distinction, déduit de D1 et D/F

Dans le protocole d'appariement déterministe sans bruit, une séparation de sortie de norme au moins $\delta>0$ est atteignable au coût minimal

$$
J_{\min}(\delta)=\frac{\delta^2}{\|M_1-M_2\|_2^2}
$$

avec $+\infty$ si les opérateurs coïncident. En effet $\|(M_1-M_2)v\|\leq\sigma_{\max}\|v\|$ ; un vecteur singulier droit maximal atteint la borne. Ce coût est celui d’une application de l’entrée ; deux essais indépendants au même coût totalisent deux fois cette quantité, hors préparation et mesure. L'expression est une combinaison précise des couches ressources, possibilités, causalité et mesure, non une loi universelle. Avec erreur de mesure de norme au plus $\epsilon$ dans chaque système, la séparation des deux boules d'observation exige strictement $\delta>2\epsilon$. Ce seuil est exact si l'erreur peut prendre toute valeur de la boule. Pour une séparation garantie stricte, $4\epsilon^2/\|M_1-M_2\|_2^2$ est un infimum non atteint lorsque les deux opérateurs diffèrent et $\epsilon>0$. Une préparation inconnue, bruit structurel, contrainte non quadratique ou intervention non partagée invalide l'application directe.

Témoin : $M_+=\operatorname{diag}(2,1)$ et $M_-=\operatorname{diag}(-2,1)$ : même $G=\operatorname{diag}(4,1)$, même coût de production de toute sortie, mais distinction de coût $1/16$ pour $\delta=1$. En mécanique ce peut être deux transducteurs réciproques passifs de signe opposé mesurés entre un port d'entrée et un port de déplacement orienté ; le signe est physique si branchements et axes matériels sont fixés. Les signes de sortie ne sont pas une énergie négative. Si seul le carré de sortie est observé, cet exemple n'est plus discriminant.

## D3. Dans un contrat réciproque colocalisé passif, l'ambiguïté disparaît sous une condition forte

Si, dans les mêmes coordonnées énergétiques (normalisations de l’entrée et de la sortie préservant la dualité des ports, par exemple $W=R^{-1}$ avec $L$ symétrique positif), $M_1,M_2$ sont **carrés, symétriques semi-définis positifs**, alors $G_i=M_i^2$. L'unique racine carrée semi-définie positive du Gram impose

$$
\mathcal E_1(r)=\mathcal E_2(r)\iff M_1=M_2.
$$

Ainsi, pour une réponse de compliance statique passive réciproque (ports conjugués, mêmes unités normalisées), les coûts/possibilités suffisent déjà à retrouver la réponse linéaire. Il est inutile d'introduire un nouvel observable. On ne transporte pas cette équivalence aux réponses transitoires, aux ports non colocalisés, ni aux réponses dépendant de modes internes. La réciprocité seule sans positivité ne suffit pas : le témoin diagonal signé est symétrique mais non positif. La positivité quadratique sans symétrie ne suffit pas : rotations opposées d'angle inférieur à pi/2 ont même Gram identité et partie symétrique positive.

## D4. Interconnexion : les blocs croisés sont précisément l'information perdue

Pour une même intervention et des sorties séparées $M_{i,1},M_{i,2},\ldots$, le Gram de lecture conjointe a pour blocs $G^{jk}_i=M_{i,j}M_{i,k}^T$. Si chaque territoire a le même Gram diagonal pour deux constitutions, les possibilités conjointes coïncident **ssi** les blocs croisés coïncident aussi. Une expérience qui mesure chaque secteur séparément n'établit donc pas la réalisabilité conjointe. Témoin scalaire à deux sorties $M_+=(1,1)^T$, $M_-=(1,-1)^T$ : dans chaque secteur intervalle identique $[-r,r]$, mais droites réalisables $z_2=z_1$ et $z_2=-z_1$, intersection au seul zéro. Ce n'est ni une addition des flux $b$, ni une hypothèse de covariance empirique : les blocs croisés sont les formes de support du même budget et port d'intervention.

Une condition exacte de préservation de la distinction par lecture partielle $P$ est $P(M_1-M_2)\ne0$. Une équivalence de possibilités peut donc être robuste ou fragile à la modification du protocole. Lorsque $P$ est une projection orthogonale, le coût ne diminue pas sous perte de lecture, par contraction de norme. Ajouter des capteurs n'est monotone qu'à bruit et métrique conservés, sans imputer ici leur prix ni consommation.

## Particularisation dans les sept territoires

- Mécanique : compliance statique réciproque $K^{-1}$ si $K>0$ ; D3 s'applique en force/déplacement colocalisés. Projection déplacement partiel ou inertie dynamique : D1–2 restent conditionnels.
- Thermodynamique : petit signal, réponse flux–forces normalisées près de l'équilibre, matrice Onsager symétrique PSD seulement en régime sans termes antisymétriques ; D3. Un contact thermique de durée finie n'est pas automatiquement cette réponse.
- Électromagnétisme : réseau résistif réciproque au régime stationnaire, conductance de ports PSD ; D3. Réponse complexe/propagation ou signe d'un couplage traversant un port : nécessité de conserver opérateur et phase.
- Thermomécanique : mesures déplacement et température autour d'une préparation, ressources partagées : D4 conserve les blocs croisés. Les signes des coefficients thermoélastiques ne se déduisent pas des deux normes marginales.
- Électromécanique : couplage de transduction signé, D1–2 ; ports matériels étiquetés. Couplage inverse réciproque peut empêcher l'ambiguïté si la réponse complète est une compliance PSD.
- Thermo-électromagnétisme : Onsager colocalisé vs mesures partielles ; deux réponses mixtes de matrices $\begin{pmatrix}a&\pm c\\\pm c&d\end{pmatrix}$ avec $ad>c^2$ sont positives. Les diagonales des Grams sont identiques, blocs croisés opposés, D4 les distingue. Ces matrices satisfont la positivité dissipative au régime linéaire ; la réalisation matérielle de chaque cas doit être qualifiée.
- Triple : une pile de trois réponses linéarisées ; l'équivalence conjointe exige toutes les formes croisées de Gram. En régime linéaire-quadratique il n'y a pas de terme ternaire supplémentaire pour le support ellipsoïdal ; hors de cette classe (contraintes logiques, dépendances non linéaires) les marges binaires ne suffisent pas. Exemple distribution sur signes ±1 de parité paire vs impaire : toutes les paires uniformes, triplets disjoints. Ne pas transposer la simplification au cas général.

## Antériorité, limites et décision

Sources consultées : Boyd & Vandenberghe, *Convex Optimization* (2004), https://web.stanford.edu/~boyd/cvxbook/ : fonctions support, ellipsoïdes, norme spectrale. *Discriminating between rival biochemical network models: three approaches to optimal experiment design* (2010), https://doi.org/10.1186/1752-0509-4-38 : maximise l'écart de sorties entre modèles pour une entrée bornée. Cheong & Manchester, *Input design for discrimination between classes of LTI models* (2015), https://doi.org/10.1016/j.automatica.2014.12.005 : discrimination à horizon fini, cas plus général avec classes. Ces antériorités excluent une revendication de nouveauté internationale de la technique spectrale. La racine positive et les SVD sont classiques. La contribution de la campagne est leur articulation explicite : **le même objet de Gram caractérise les possibilités et coûts minimaux, mais pas généralement la réponse causale appariée ; une condition physique précise, réciprocité positive colocalisée, rétablit cette équivalence.** Elle se transpose aux sorties conjointes via les blocs croisés. C'est une réduction exacte d'une partie des architectures, pas une mesure nouvelle b.

Avant : optimisation et identification apportent déjà leurs outils et garanties. Après, pour le programme : un critère compact élimine les répétitions entre C/E et établit quand D est indispensable ou redondant. Sans ce résultat, aucun phénomène nouveau ne serait perdu à l'échelle mondiale sur la preuve actuelle, mais nos architectures risqueraient de confondre coût, réponse et composition. Une expérimentation passive de petit signal, avec deux constitutions et historique nominal identique, peut tester la discrimination prédite. Aucune expérimentation physique ni originalité internationale n'est revendiquée.

## Contrôle numérique exécuté

455 cas (dimensions 1–6, rangs admissibles, rotations orthogonales), résidus de Gram au plus 1,25e-14, coût 4,27e-14, seuil 8,89e-16 ; racine PSD 6,43e-8 due au calcul flottant au rang déficient. Le témoin de coût 0,0625, les blocs croisés ±5 et les deux classes de parité ont été vérifiés. Programme et résultats JSON joints. Les preuves analytiques, non ces échantillons, justifient les équivalences générales dans leur domaine.
