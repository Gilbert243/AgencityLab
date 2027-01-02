# Axe B — Géométrie orientée des germes et hiérarchie des ordres de manifestation

Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab. Campagne 17. Base : 27b2ba5e64b60d583aea484d6d1e26303a10c4c7. Continuité de la carte de réalisation des mécanismes (15) et des formes induites (16). Les sept domaines se traitent par restrictions des cartes, pas par addition de b.

## B1. Le tangent isolé ne suffit pas : profil de contact d'une transformation

Dans un secteur lisse, soit M l'espace des organisations/mécanismes admissibles sous un contrat S fixé ; a_0 est une référence matériellement disponible, pas un zéro universel d'agencité. Les cartes F_j:M→E_j sont calculées *en avant*, par le modèle physique complet avec même préparation, horizon H et contexte. On considère une courbe effectivement admissible a(ε) dans M, a(0)=a_0. ε est un paramètre de variation d'organisation, **distinct du temps physique t**. S'il est sans dimension on doit normaliser les paramètres a avec les unités physiques déclarées. Le germe garde la courbe admissible, ses témoins et domaines ; il n'est pas l'histoire effective calculée.

Dans une carte locale de E_j, définir y_j(ε)=F_j(a(ε)), le premier ordre de contact ν_j=min{k≥1: y_j^(k)(0)≠0}, si cet ordre existe, et c_j=y_j^(ν_j)(0)/ν_j!. Sinon écrire ν_j=∞ (plat à tout ordre), en distinguant **germe constant** du **germe plat non constant**. Pour ν_j fini, y_j(ε)=y_j(0)+ε^ν_j c_j+o(ε^ν_j). Le profil joint

    ℐ(a) = ((ν_mec,c_mec),(ν_th,c_th),(ν_em,c_em))

est attaché à la courbe admissible dans A, pas à un échantillon de mesure. Il conserve trois objets dans leurs espaces physiques distincts. Pour une restriction à un couple de domaines ou au triple, utiliser les composantes correspondantes ; si un produit local de cartes est valable, son ordre est le minimum des ordres de ses composantes (aucune somme). Des contraintes conjointes peuvent exclure certains profils obtenus indépendamment : retenir l'image conjointe des **mêmes** courbes réalisables.

**Proposition B.1 — Covariance et orientation du premier jet non nul.** Pour un changement lisse inversible de représentation ψ_j, jet dominant transformé c̃_j=dψ_j|_{y_j(0)}c_j, et ν_j invariant. Pour un reparamétrage ε=η(s), η(0)=0 et η'(0)=λ≠0, c̃_j=λ^ν_j c_j et ν_j invariant. Preuves : développement de ψ_j au premier ordre en l'incrément y_j−y_j(0), terme quadratique d'ordre 2ν>ν ; substituer η(s)=λs+o(s). L'inversibilité conserve la non-nullité ; les coordonnées de M doivent transporter la courbe entière, non son accélération seule. Si λ>0, le rayon orienté ℝ_{>0}c_j est intrinsèque. Si λ<0, le signe change exactement pour ν_j impair, lorsque la courbe des deux côtés est admissible. Une variation à un seul côté sous garde n'autorise pas automatiquement l'autre signe. Une reparamétrisation singulière s↦s² double les ordres (et supprime l'orientation du domaine), donc est exclue de cette équivalence. La direction ne nécessite aucune phase complexe arbitraire. Les jets supérieurs non dominants ne sont en général pas des vecteurs covariants sans connexion : il faut conserver les jets eux-mêmes ou préciser la connexion.

L'ensemble des directions de départ de courbes admissibles forme un cône sous dilatation positive ; il n'est pas nécessairement convexe, ni un sous-espace vectoriel. Exemple garde dans ℝ² : K={x≥0,y=0}∪{x=0,y≥0}. Les directions (1,0) et (0,1) sont admises, leur somme ne l'est pas. Une moyenne de mécanismes n'est pas nécessairement réalisable. Si K est non lisse, on garde les courbes et leurs jets réalisables, plutôt qu'une extension tangentielle arbitraire. L'ordre ν=∞ ne prouve pas la neutralité : a(ε)=exp(−1/ε²) pour ε≠0, a(0)=0, F(a)=a, donne une variation non nulle dont tous les jets au point de référence sont nuls. Même une infinité de jets ne reconstitue pas une courbe C∞ plate sans analyticity ou hypothèses supplémentaires. Ce contre-exemple n'est pas une loi physique ; c'est une limite de représentation.

**Proposition B.2 — Retrouver les formes induites de 16 et prolonger leur lecture.** Pour un contraste D_j(y,y_0) avec D_j(y_0,y_0)=0, d_y D_j=0 au point, Hessienne H_j, et ν_j fini,

    D_j(y_j(ε),y_j(0)) = ½ ε^(2ν_j) H_j(c_j,c_j) + o(ε^(2ν_j)).

Preuve : substituer l'incrément dans le développement de Taylor d'ordre deux, utiliser c_j≠0. Si H_j(c_j,c_j)>0, le premier ordre du contraste est 2ν_j et le coefficient conserve sa signification physique (dimension de D_j) si ε est sans dimension. Si la forme semi-définie positive s'annule sur c_j, ce terme disparaît et il faut analyser des ordres ultérieurs ; il n'y a pas de conclusion automatique d'invisibilité. Pour ν=1, c_j=J_j d avec d=a'(0) et l'on retrouve exactement G_j=J_j^T H_j J_j et le terme de campagne16. Cette proposition distingue géométrie de transformation et lecture quadratique d'un stockage ; H_j ne provient pas du germe seul. Le coefficient se transforme selon la vitesse de paramétrage ; aucune magnitude universelle d'agencité n'en résulte. La covariance de B.1 ne produit pas une métrique absolue des mécanismes.

## B2. Contre-épreuve triple analytique : même tangent, ordres effectifs différents

On reprend les lois et valeurs SI de l'actionneur 14–16 : m=L=R=k=d_v=C_th=h=1 dans leurs unités, T_a=300 K, f=0, q=v=i=U=0. Le conteneur est identique, seule varie l'organisation de consignes réalisables (interne/externe sans présupposé d'intention). Trois créneaux r=(r_1,r_2,r_3) constants d'une seconde chacun, avec u=Rr+kv. Les équations dimensionnées sont données en 14 ; en unités normalisées :

    q'=v, v'=i−v, i'=r−i, U'=i²+v²−U.

État effectif mécanique final complet du modèle (q,v), thermique (U,V,n avec V,n constants), EM concentré (tension et courant/flux, **pas** champ Maxwell spatial complet). Les réponses indicielles à une consigne unitaire après s≥0 sont i_s=1−exp(−s), v_s=1−(1+s)exp(−s), q_s=s−2+(s+2)exp(−s). Elles sont nulles avant le départ ; le créneau est différence de deux réponses décalées. À t=3 s, z=exp(−1), les trois lignes de la carte terminale sont :

    q_row=(1−4z²+5z³, 1−3z+4z², −1+3z)
    v_row=(3z²−4z³, 2z−3z², 1−2z)
    i_row=(z²−z³, z−z², 1−z).

En normalisant les composantes terminales (m, m/s, A), le déterminant vaut exactement z(1−z)^4>0 ; expansion polynomialement vérifiée. L'espace des consignes est ℝ³, et les directions des deux lectures mécaniques sont indépendantes. Construire d=q_row×v_row à partir de ces lignes numériques normalisées (r en ampères de l'unité déclarée). Ainsi q_row·d=v_row·d=0, tandis que i_row·d=z(1−z)^4≠0. Le cross product est seulement une recette de construction dans ces coordonnées, pas un vecteur indépendant de toutes conventions métriques ; la droite noyau mécanique est l'objet intrinsèque. Le calcul de d n'utilise aucune trajectoire mesurée.

Deux organisations proches de la référence r=0 :

    r_lin(ε)=εd,      r_curv(ε)=εd+ε² e_1.

Elles possèdent le même tangent d et, pour ε suffisamment petit, peuvent respecter les mêmes bornes ouvertes de consigne autour de 0. Pour la première, (q,v)(3)=0 exactement pour tout ε ; pour la seconde, (q,v)(3)=ε²(q_row1,v_row1) avec vecteur non nul. Leur **profil mécanique diffère** : germe constant vs ordre 2, alors que la première manifestation EM magnétique est d'ordre 1 pour les deux, même coefficient i_row·d. Le champ électrique concentré peut aussi varier selon r_3 ; on ne réduit pas le champ EM à i sans le préciser.

Thermique : U(3)=r^T Q_3 r, où Q_3 est l'intégrale pondérée des carrés des réponses linéaires i,v sur les 3 secondes, poids exp(−(3−t)). Positive-définie : si l'intégrale est nulle, i=v=0 presque partout puis continûment, donc la consigne r est nulle sur chaque segment via i'=r−i. Pour les deux courbes l'ordre thermique est 2 et le même jet dominant d^T Q_3 d>0. Pour le contraste d'exergie φ(U)=U−300 ln(1+U/300), il est 4 avec coefficient (d^T Q_3 d)^2/600. Ce résultat est une particularisation exacte des règles B.1/B.2 ; il ajoute à campagne16 une distinction entre courbes de **même direction tangentielle** et un noyau de la carte mécanique complète (q,v) terminale, non seulement du contraste cinétique. En contraste mécanique quadratique positif sur (q,v), la seconde courbe commence à l'ordre 4 ; la première reste nulle. Dans la première, l'histoire mécanique n'est pas identiquement nulle : q et v évoluent sur les créneaux avant le raccord final. Le caractère invisible porte sur le contrat terminal, pas sur un exercice nul. La campagne C–F doit donc prendre en compte la composition, les domaines et les histoires, et non simplement classer d comme direction « invisible » universelle.

Bilan conservé du modèle complet : H_tot=v²/2+i²/2+U, H_tot'=u i−U. Le modèle ouvert dissipe vers le bain, aucun principe de conservation totale n'est supposé. Aucun changement des lois ni des coefficients de b historique ; coûts de capteurs, consigne et organisation non intégralement évalués.

## B3. Contrôles exécutés, résultats et qualification

Le script `controles_AB.js` exécuté en V8 a vérifié exactement la formule du déterminant par arithmétique polynomiale entière. Il a également testé 3 résolutions RK4 (50,100,200 pas/s), 4 amplitudes chacune et les deux courbes (24 intégrations) plus 3 intégrations de d ; contrôle terminal analytique des trois lignes, erreur maximale au pas 200/s ≈2,30×10^-13 (vérification de cohérence, non certificat absolu). Valeurs au pas fin :

    d ≈ (0,0814840281; −0,1655371122; 0,1427891940)
    i_row·d ≈ 0,0587361098763 A (coefficient normalisé)
    (q_row1,v_row1) ≈ (0,707594208893 m; 0,206857576238 m/s)
    d^T Q_3 d ≈ 0,00209689786169 J
    coefficient du contraste thermique ≈ 7,32830107×10^-9 J.

A ε=0,025, la courbe linéaire a q,v ≈(-2,10×10^-14;2,86×10^-14) (zéro analytique), courant 0,00146840275 A, U≈1,31056116×10^-6 J ; la courbe incurvée a q≈4,42246381×10^-4 m, v≈1,29285985×10^-4 m/s, i≈0,00152187038 A, U≈1,25816414×10^-6 J. Les ratios mécaniques à ε² restituent le coefficient théorique de la seconde ; ratio thermique approche le même coefficient de la première dans la limite, sans être égal pour ε fini. Résidu de bilan maximal 1,44×10^-13 J au pas fin pour les 8 simulations testées. Données numériques brutes jointes ; aucun essai matériel, aucune mesure, aucune supériorité statistique sur le modèle classique établi.

Antériorités primaires pertinentes : [Prieto-Martínez & Román-Roy, Unified formalism for higher-order dynamical systems (2011)](https://arxiv.org/abs/1106.3261) (espaces de jets de courbes et projections) ; [Manno & Vitolo, The geometry of finite order jets of submanifolds (2006)](https://arxiv.org/abs/math/0602127) (reparamétrisations et jets) ; [Ein, Lazarsfeld, Mustaţă, Contact loci in arc spaces (2003)](https://arxiv.org/abs/math/0303268) (ordre de contact dans un cadre algébrique distinct) ; [Hermann & Krener (1977), nonlinear controllability and observability](https://www.math.ucdavis.edu/~krener/1-25/11.AMES77.pdf) (sensibilité et dérivées de Lie, déjà recensée 15). Les ordres de contact, le terme de Taylor et la factorisation de la déterminance sont des outils établis, non priorité internationale. La contribution interne est leur articulation orientée et conditionnée par les trois projections d'une transformation de mécanisme, avec un témoin analytique et numérique qui invalide la suffisance du seul tangent. Les conditions physiques exactes (validité concentrée, contrat de préparation, trois créneaux, horizon terminal, énergie/exergie) interdisent la généralisation immédiate.

Démarches : D04 Einstein (réexaminer direction = tangent), D10 Poincaré/Riemann (géométrie locale), D11 Noether (covariance de représentation), D02 Maxwell (trois domaines articulés), D09 Faraday (variation d'organisation), ST08 (directions dégénérées), ST10 (contre-modèle à 3 créneaux), ST11 (déduction exacte), ST18 (domaine de l'invariant). Soupçons S03/S11/S12/S17 sollicités sans transformer les résultats en postulats. La géométrie orientée sert à distinguer les transformations ; pour passer d'un germe à une grandeur b, il faut une fonctionnelle physiquement justifiée et un protocole de mesure/identification. Cette construction permet de retrouver la campagne16 sans l'abolir.
### Contre-expertise transversale : germes de difféomorphismes
Le coordinateur a retrouvé Agrachev & Gamkrelidze (1993), [Local Controllability and Semigroups of Diffeomorphisms](https://www.people.sissa.it/~agrachev/agrachev_files/semigroup.pdf), §5 p.7–8 : germes paramétrés proches de l’identité et composition. Cette antériorité confirme que la géométrie des transformations locales orientées et leur ordre ne sont pas en soi inédits. Ici, on sépare les ordres de contact des manifestations sous contrat fixé, on n'impose pas des difféomorphismes physiquement inversibles et on distingue l'invisibilité terminale de l'invisibilité sous continuations. Le résultat constitue une articulation interne au programme, et non une revendication de priorité.
