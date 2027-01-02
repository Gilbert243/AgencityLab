# Campagne 22 — Origine intrinsèque d'une géométrie complexe et compatibilité des trois secteurs

Direction scientifique : Ir Gilbert BEMWIZ, 2 janvier 2027. Branche research/structuration-dynamique. Continuité C18–21, dernier commit dce5e5d3296903c08262b18e266f170f57f02cda. Le résultat de C17 (polarisation d'un commutateur de trois formes) est acquis : ne pas le revendiquer nouveau. C20 a construit la géométrie des mécanismes admissibles relativement au conteneur; C21 a relié cette structure à la formule historique sous hypothèses. Ici, on recherche une géométrie complexe indépendante de la formule historique et d'Ieff.

## 1. Question et cadre

Les configurations Iint, Ipot et Icaus interviennent dans les processus gardés et leur composition, avant les histoires effectives. Le conteneur S fixe les ressources et interfaces; A porte les possibilités de structuration, les chemins, les relations de continuation; W garantit éventuellement l'incorporation et la réalisation E. Aucun nouveau champ de force ou substance. L'architecture ne suppose ni conscience, ni intention, ni origine interne. La capacité et l'exercice sont distincts.

Question : l'ordre des mécanismes et une métrique autorisée par le conteneur peuvent-ils déterminer une multiplication par i sur les directions agencitiques? Comment en découlent trois orientations et trois évaluations complexes? Ne pas définir b de manière circulaire depuis les observations, ni identifier un nouvel indice au b historique sans preuve.

Hypothèses du secteur étudié : espace réel H des variations mécanistiques de dimension finie, métrique g positive déterminée par un contrat de ressources normalisées (pas une somme d'unités incompatibles). Les opérations linéaires P,Q sont supposées admissibles dans les deux ordres au même contexte et horizon; P,Q auto-adjointes pour g. Ce sont des transformations de directions de mécanismes, pas les dérivées q,v,U,V,n,E,B. Les interfaces peuvent, dans une classe spéciale, fournir une décomposition orthogonale en secteurs. Ces conditions ne sont pas présupposées universelles. Méthodologie : Poincaré (compositions), Hamilton/Riemann (géométrie), Maxwell (articulation), Einstein (invariance), Noether (propriété structurelle), Feynman/Planck (contre-exemples). Séparer découverte et qualification.

## 2. Émergence de la multiplication complexe à partir de l'ordre

Pour P,Q auto-adjoints, OP=PQ−QP est g-antisymétrique car (PQ)*=QP. La différence des deux ordres est intrinsèque au contrat; elle change de signe si les deux actes sont échangés. Ce n'est pas un produit de grandeurs classiques. Poser K=PQ−QP.

Sur H_or=im K=(ker K)^⊥, la décomposition polaire est

    R=(-K²)^(1/2)>0 ; J=K R^(-1).

R commute avec K. J*=-J, J²=-Id, J*J=Id. La géométrie sur H_or devient complexe : (a+i d)x=a x+d Jx est une action de C; h(x,y)=g(x,y)+i g(Jx,y) est un produit hermitien (linéaire en seconde variable). Ce n'est ni une phase absolue ni une supposition : J est le facteur orthogonal canonique de K sur son secteur non nul, compte tenu de g et de l'ordre P,Q. Si K=0, aucun J n'est produit. Si K dégénère, ne pas inventer J sur le noyau (en dimension impaire K ne peut être inversible). Le tenseur de force d'orientation R doit rester présent; J seul perd l'intensité de la non-commutation. Aucune integrabilité globale démontrée pour un fibré variable; une structure presque complexe par fibres exige notamment rang constant et régularité.

Construction de réalisabilité abstraite : tout K0 antisymétrique réel non nul, même un J cible, est proportionnel au commutateur de deux contractions positives strictes. Dans une base g-orthonormale choisir P=diag(p_i) avec 0<p_i<1 distincts. Définir F_ij=(K0)_ij/(p_i-p_j), F_ii=0; F symétrique. Q=I/2+ε F avec ε>0 assez petit pour ||εF||<1/2, alors 0<Q<I et [P,Q]=εK0. Ainsi même deux transformations séparément dissipatives, sans rotation propre, peuvent faire émerger une orientation. Ce n'est pas la génération d'énergie : les transformations contractent la norme. Si l'on dispose d'un stockage quadratique E0||x||²/2, chacune peut être réalisée dans un modèle de gradient linéaire sur un créneau de durée 1 par dot x=-H x, H=-log P ou -log Q positif; la perte va à un réservoir. C'est un exemple idéal de dynamique de continuation; la réalisation simultanée des trois interfaces matérielles concrètes n'a pas été démontrée. On ne présume pas que toute antisymétrie est réalisable dans un système donné. Inverser l'ordre conjugue h pour un couple fixé mais modifie éventuellement le couple lui-même.

## 3. Trois structures locales : critère nécessaire et suffisant

Considérer H_or=H, et H=H_m ⊕ H_t ⊕ H_e g-orthogonal. E_j est le projecteur orthogonal de secteur. Ne pas supposer que cette décomposition existe pour une géométrie de ports non orthogonale ou redondante : il s'agit d'une classe à vérifier; les interfaces indirectes de W doivent rester déclarées. Définir la compression T_j=E_j J|H_j et les blocs J_kj=E_k J|H_j. T_j est antisymétrique, ||T_j||≤1. J*J=I donne

    I_j+T_j² = Σ_{k≠j} J_kj* J_kj.

Preuve : pour x∈H_j, ||Jx||²=||T_j x||²+Σ ||J_kj x||²=||x||²; polarisation. Et T_j*T_j=-T_j². La somme est PSD. En particulier T_j²=-I_j ssi tous les blocs J_kj sont nuls, ssi H_j est J-invariant. C'est le critère pour que la multiplication complexe commune descende exactement au secteur; pour une projection quotient, même condition d'invariance du noyau. Sinon la polarisation du T_j non nul produit une structure complexifiable LOCALE, mais normaliser efface la perte directionnelle et n'est pas le même J. Ne pas la présenter comme trois projections complexes autonomes.

Pour un secteur de dimension deux, choisir un plan orienté de référence par deux directions orthonormales ordonnées x_j,y_j; T_j=c_j J2, c_j=g(Jx_j,y_j)∈[-1,1]. L'orientation de cette paire de référence doit être physiquement déclarée; c_j change de signe si on renverse l'orientation du plan. Alors

    Σ_{k≠j} ||J_kj||_HS² = 2(1-c_j²).

Ce bilan de norme est géométrique, non un bilan d'énergie ni une loi de conservation des b. Plus la compression locale perd sa rotation, plus les composantes de rotation sont hors du secteur. Les couplages peuvent être intrinsèques à l'agencité avant toute manifestation. L'égalité classique est analogue aux angles de Kähler (angle entre Jx et le sous-espace).

## 4. Théorème du domaine conjoint des orientations : un tétraèdre exact

Cas six dimensions, trois plans orientés de dimension deux, bases x_j,y_j. J0 envoie x_j vers y_j et y_j vers -x_j. Fixer la composante de J dans laquelle son orientation complexe est celle de J0. Alors l'ensemble exact des (c_m,c_t,c_e) pour TOUS les J orthogonaux complexes de cette composante est le tétraèdre

    conv{(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)}.

Preuve de nécessité indépendante de la construction. Pour tout signe s=(s1,s2,s3) avec produit -1, J_s=diag(s_j J2) est d'orientation complexe opposée. Il existe x≠0 tel que Jx=-J_s x : sinon le segment de matrices antisymétriques (1-t)J+tJ_s serait inversible tout du long (une annulation exige par égalité des normes t=1/2 et Jx=-J_s x); sa polarisation fournirait un chemin entre les deux orientations, impossible. Le plan engendré par x,Jx est invariant par J,J_s et les deux opérateurs y sont opposés. Sa contribution à (1/2)tr(J_s* J) vaut -1. Sur son complément orthogonal de dimension quatre elle est au plus 2, par Cauchy–Schwarz de Hilbert–Schmidt. Donc

    s1 c1+s2 c2+s3 c3 ≤ 1  (s1 s2 s3=-1).

Les quatre inégalités donnent précisément les barycentriques

    w0=(1+c1+c2+c3)/4, w1=(1+c1-c2-c3)/4,
    w2=(1-c1+c2-c3)/4, w3=(1-c1-c2+c3)/4,

non négatifs et de somme un. Nécessité prouvée.

Suffisance constructive. En coordonnées groupées x1,x2,x3,y1,y2,y3, choisir R∈SO(3) et J_R=[[0,-R^T],[R,0]], conjugué à J0 par diag(I,R) donc même orientation et J_R²=-I. Pour quaternion unitaire (a,b,c,d), la rotation R a diagonale

    (2(a²+b²)-1, 2(a²+c²)-1, 2(a²+d²)-1).

Choisir a=√w0,b=√w1,c=√w2,d=√w3. Cela réalise tout point du tétraèdre. L'autre composante est le tétraèdre opposé (J→-J en dimension réelle six). Il ne s'agit donc pas d'une restriction universelle de signes des b, et changer de composante de J dans une famille continue issue de K requiert quitter le secteur inversible. Les rotations de référence des plans sont données par le contrat et non imposées au monde physique.

Exemples : (1,1,1), autonomie complexe locale; (0,0,0), trois compressions locales nulles mais J global non dégénéré; (-1/3,-1/3,-1/3), les trois orientations locales inversées partiellement sans changer la composante globale; (-1,-1,-1) impossible dans CETTE composante, possible dans l'opposée. Deux orientations locales entièrement déterminées à ±1 forcent la troisième (produit +1). Une orientation première fixée à +1 impose c2=c3. Ces propriétés résultent de la géométrie, pas d'une recherche de corrélation. Antériorité majeure : cas de projection d'orbite adjointe de SO(6) sur Cartan torale, cas de convexité de Kostant (voir §7), donc pas de revendication de priorité mondiale.

## 5. Trois valeurs complexes intrinsèques — nature et limites

Pour deux directions mécanistiques x,y (par exemple direction de départ et continuation y=PQx), avant toute réalisation physique, h(x,y)=g(x,y)+i g(Jx,y). La décomposition fournit

    Z_j(x,y)=g(E_jx,E_jy)+i g(J E_jx,E_jy).

Il s'agit des trois contributions complexes locales, naturellement issues de h. On peut écrire h=Σ Z_j+i Σ_{k≠j} g(J E_jx,E_ky) (somme de TENSEURS et termes de comparaison, pas somme des b). La donnée de tous les blocs est indispensable. ||Z_j||≤||E_jx|| ||E_jy||, car E_jx et J E_jx sont orthogonaux et de même norme, et la projection de E_jy sur ce plan dans H satisfait Bessel. Si x,y sont identiques, aucune partie imaginaire : g(Jx,x)=0. Une véritable phase nécessite deux directions (ou un chemin), et un scalaire pour une seule direction n'est pas canonique sans référence. Même si le couple est donné, ce produit n'est pas le b historique : il est bilinéaire et reflète une comparaison mécanistique, non l'intensité logarithmique et les corrélations de la théorie. Il peut être nul pour un mécanisme actif. On ne l'appelle pas b et on ne le multiplie pas automatiquement par Pc (on pourrait exprimer une échelle physique si un contrat de puissance était justifié; cela ne prouve aucune identité). Le point positif est que la nature complexe peut émerger AVANT Ieff. La comparaison des deux directions, et non l'imposition de i, explique ce caractère dans ce régime.

Témoin exact renforcé. R est la permutation cyclique 1→2→3→1 et R^-1 l'inverse. J_R et J_R^-1 (notation J associé à R inverse, non inverse de J) ont c=(0,0,0), même métrique, même rang, même orientation globale, et T_j=0 pour chaque secteur. Pourtant J_R x1=y2 tandis que J_{R^-1} x1=y3. Les trois contributions locales sont identiques comme formes, mais la destination du couplage change. Leur génération par P,Q contractions est explicitement construite §2. Pour le cas cyclique, choisir x=x1, y=PQx1, P=diag(1/7,...,6/7) dans la base groupée, Q=I/2+εF construite avec ε=1/28. Le programme donne Z_m=1/14, Z_t=Z_e=0, alors que h(x,y)=1/14+i·5/112. Toutes les parties imaginaires locales sont nulles malgré une partie imaginaire globale non nulle. L'inverse cyclique produit aussi les mêmes Z locaux dans ce test mais h=1/14+i·3/35 avec ses propres P,Q et ε; aucune affirmation que les deux matériels ont les mêmes coûts physiques. C'est une impossibilité de reconstruire l'orientation conjointe depuis les trois lectures locales, pas une réfutation de l'utilité de b historique. La direction de couplage est identifiable par une lecture croisée ciblée (x1,y2), pas par les trois locales seules.

## 6. Vérification exécutée et reproductibilité

verification.py : 624 quadruplets entiers non nuls de [-2,2]^4 (pas 624 rotations distinctes), rotations rationnelles et quaternions normalisés implicites. Calculs Fraction exacts : antisymétrie, J²=-I, inégalités du tétraèdre, poids barycentriques, équation des défauts, construction positive contractante et identité du commutateur pour chacun. Six exemples rationnels détaillés, avec contractions et valeur complexe locale/globale. En supplément 500 conjugaisons SO(6) synthétiques tirées par QR (seed=22, correction déterminant); contrôles numériques des inégalités et bilans de blocs dans domaine plus général que J_R. Max résidu de défaut 3.997e-15; minimum des barycentriques 7.248e-5 dans l'échantillon aléatoire. Aucun contre-exemple, mais les preuves ne reposent pas sur ces contrôles. Commande OPENBLAS_NUM_THREADS=1 python verification.py > resultats.json. Python3, NumPy, aucune mesure physique. Les exemples sont des variations d'actes normalisées et non des valeurs historiques de b.

## 7. Qualification, antériorités et décision

Antériorités recherchées avant l'investigation et sur l'énoncé : A. Weinstein, notes symplectiques, https://math.berkeley.edu/~alanw/GofQ.pdf p.19, polarisation et produit hermitien (extrait); B.-Y. Chen et S. Uddin, Publ. Math. Debrecen 2018, https://publi.math.unideb.hu/paper/2202/download/10_5486_PMD_2018_7882.pdf (extrait, compression de J et angle de Kähler); Preprint When is a Hamiltonian matrix the commutator..., https://eprints.maths.manchester.ac.uk/2117/1/ottavpreprint.pdf (extrait, toute matrice antisymétrique commutateur de deux symétriques; vérifier métadonnées complètes si publication); convexité de Kostant et Atiyah–Guillemin–Sternberg, cf. E. Meinrenken notes symplectiques, https://abel.math.harvard.edu/archive/139_spring_05/Meinrenkensympl.pdf ch.7, et exposé https://perso.univ-rennes1.fr/guy.casale/ANR/ANR_html/Hanoi-Talks/ratiu.pdf (extraits). La projection d'orbite sur Cartan est le convexe de l'orbite de Weyl, ici signes de parité paire (type D3). L'identité du défaut et la construction quat sont classiques. Pas de revendication d'originalité internationale; le résultat géométrique est un cas de mécanismes connus, avec preuve élémentaire indépendante. Aucun différentiel prédictif face aux modèles classiques ni test de réduction de coût.

Ce qui change pour le programme : la nature complexe ne nécessite plus d'être importée de la formule historique dans cette classe; elle découle d'une différence d'ordres sur les directions, puis la multiplication i produit trois restrictions avec un critère exact d'autonomie et une frontière conjointe. Elle peut résider uniquement dans les interactions; les trois nombres locaux ne suffisent pas. Ce que le monde perdrait sans ce résultat : pas encore de connaissance mondiale unique; notre programme perdrait une articulation et un critère mathématique de non-réduction, évitant de forcer trois grandeurs autonomes. La géométrie complète dépend de g, des mécanismes P,Q admissibles, de leur ordre et de l'incorporation; pas de métrique universelle, pas de formulation globale hors rang constant, pas de correspondance prouvée entre Z_j et b historique. Ne pas imposer orientation, puissance, somme, ni conservation des b. La construction n'implique pas que tous les systèmes ou substrats aient une complexité géométrique non nulle.

Décision : consolider la géométrie (g,K,R,J, blocs) et les trois formes locales comme candidat structurel. Garder la frontière du tétraèdre dans son domaine exact. Étape discriminante : établir une incorporation physique et une famille de mécanismes dont la géométrie interne prédirait des différences de réalisabilité (compensation, réorientation, disponibilité future) mieux ou plus économiquement que la description classique; vérifier le rapport entre angle/ordre intrinsèque et phase historique seulement ensuite. Suspendre toute assimilation à une nouvelle loi ou définition universelle de b. Main intacte, historique préservé.
