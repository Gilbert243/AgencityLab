# Déduction transversale — le noyau commun entre contenu et manifestation

Direction scientifique : Ir Gilbert BEMWIZ. Suite des réalisations de E1–E3 ; ce rapprochement est un travail de coordination, non une reformulation automatique des autres lots. Il fournit une architecture caractéristique lorsque les contraintes le permettent, et une obstruction précise lorsqu'elles ne le permettent pas.

## 1. Un contenu et une manifestation ne constituent pas deux espaces indépendants

À conteneur, frontière, échelle, préparation admissible et lois déclarés, soit V l'espace **des histoires réalisables** dans une classe linéaire (ou l'espace de variations autour d'une réalisation admissible lorsque le linéaire est une approximation). Ceci incorpore déjà les contraintes physiques ; ce n'est pas la totalité des histoires imaginables. Soient deux lectures linéaires

$$
a=Cv,\quad e=Pv,\qquad A=C(V),\quad E=P(V).
$$

C représente une famille de caractères intrinsèques du contenu agencitique dont la réalisation matérielle est qualifiée, P une projection effective, et non forcément le b historique. Les espaces d'unités peuvent être différents ; les quotients ne les additionnent pas. La relation caractéristique est

$$
R=(C,P)(V)\subset A\times E.
$$

Définir deux sous-espaces \(A_0=C(\ker P|_V)\) et \(E_0=P(\ker C|_V)\). A_0 caractérise ce que le contenu peut changer sans manifestation de P ; E_0 ce que la manifestation peut changer sans modification du caractère C. Ces définitions concernent des variations sous le contrat linéaire, pas toutes les transformations finies d'un système non linéaire.

**Théorème E4 (quotient commun).** La relation induit une isomorphie linéaire canonique

$$
\varphi:A/A_0 \xrightarrow{\;\simeq\;} E/E_0,\qquad
[Cv]\mapsto[Pv].
$$

Et la relation entière est retrouvée comme le produit fibré

$$
R=\{(a,e):\varphi([a])=[e]\}.
$$

**Preuve.** Choisissons v réalisant a. Un autre représentant v' de même C diffère dans ker C, donc P(v−v')∈E_0. Si a est changé d'un élément Cw de A_0 avec Pw=0, choisir v+w, même classe P. Ainsi φ est linéaire bien définie. Surjectivité par définition de E. Si Pv∈E_0, il existe z∈ker C avec Pz=Pv, donc v−z∈ker P, Cv∈A_0 ; injectivité. Enfin, si φ([a])=[e], choisir v avec Cv=a, alors e−Pv∈E_0 ; ajouter z∈ker C réalisant e−Pv et obtenir (a,e). Réciproque immédiate.

**Ce noyau commun est précis, pas une loi naturelle ni une grandeur nouvelle.** Il ne désigne ni l'agencité entière ni un « substrat agencitique » matériellement indépendant. Il est une architecture de correspondance intrinsèque au contrat. Il caractérise exactement ce qui est partagé entre les deux représentations et ce qui demeure spécifique à chacune. Il peut être zéro même si le contenu et la manifestation existent.

Dimensions :

$$
d_{\rm commun}=\operatorname{rank} C+\operatorname{rank} P-\operatorname{rank}\binom C P
=\dim A-\dim A_0=\dim E-\dim E_0.
$$

La dimension des variations manifestatives à contenu fixé est \(\dim E_0=\operatorname{rank}\binom C P-\operatorname{rank} C\). La dimension d'ambiguïté du contenu à manifestation fixée est \(\dim A_0=\operatorname{rank}\binom C P-\operatorname{rank} P\). Ces nombres dépendent du domaine V, de la mesure et du choix de caractères de contenu C. Ce sont des invariants de changements de représentation linéaires bijectifs transportant tout le contrat, pas du nombre de variables inscrites dans une équation. Aucun caractère informationnel au sens de Shannon n'est attribué à ces dimensions sans loi probabiliste.

Conditions : E est une fonction de A seul sur R si et seulement si E_0=0 ; A est identifiable par E si et seulement si A_0=0. Les deux sont équivalents si les deux noyaux s'annulent. Si d_commun=0, alors R=A×E **dans cette représentation linéaire** ; ceci ne prouve pas une indépendance causale ni matérielle dans un contrat plus riche. Avec contrainte d'interface L sur un espace V plus large, remplacer V par V∩ker L et recalculer. Le quotient ne peut être transporté à un autre conteneur sans une équivalence de réalisations prouvée.

## 2. La condition d'existence d'un quotient commun n'est pas générale

Pour une relation finie arbitraire R (projections A et E restreintes à leur image), une architecture de correspondance exacte par égalité d'une classe commune existe si et seulement si R est **rectangulaire** :

$$
(a,e),(a',e),(a',e')\in R\quad\Longrightarrow\quad(a,e')\in R.
$$

C'est équivalent à la difonctionnalité \(R\circ R^{-1}\circ R=R\), en notation relationnelle. Nécessité : si deux quotients prennent la même classe pour les trois coins, le quatrième est compatible. Suffisance : construire le graphe biparti des couples R ; la propriété des trois coins permet, par induction sur la longueur d'un chemin, de compléter chaque composante connexe en graphe biparti complet. Les composantes définissent alors les fonctions sur A et E vers un même ensemble Q. La relation est exactement leur produit fibré sur Q. Ce Q est le plus fin des invariants communs au sens d'une égalité de clés sur toute arête : toute paire d'applications ayant même valeur sur chaque arête est constante sur chaque composante. Si la relation n'est pas rectangulaire, fermer les composantes crée des réalisations supplémentaires fictives.

Une relation linéaire est rectangulaire (addition des trois éléments avec coefficients +1,−1,+1), d'où E4 et son isomorphie d'espaces vectoriels en plus de cette propriété ensembliste. Pour une famille physique non convexe ou à ressources partagées, le rectangle peut être interdit. **Exemple** : deux usages binaires a,e∈{0,1} d'une réserve commune normalisée 1, avec la loi de faisabilité a+e≤1. Couples permis (0,0),(1,0),(0,1), mais jamais (1,1). Les marges sont complètes et la composante commune est unique. Remplacer R par l'égalité de classes sur Q autorise fictivement (1,1). Cette obstruction demeure même si toutes les représentations locales sont parfaitement qualifiées. Le témoin n'identifie ni a ni e à b ; il montre pourquoi le contrat de contenance et les contraintes doivent rester explicites. Le résultat se rattache à la non-indépendance des possibilités de 11/12 et à la qualification de mesure du chantier A1.

## 3. Témoins d'articulation et critères pratiques

Considérons V=R³ dont les variables (r,u,v) décrivent, dans un contrat de réalisation linéaire, un caractère partagé de port r, un état d'organisation interne u non vu à la sortie, et un degré de liberté effectif v non fixé par le caractère interne C. C(r,u,v)=(r,u), P(r,u,v)=(r,v) (les unités sont normalisées dans leurs espaces, pas additionnées). A=E=R², R={a_1=e_1}, A_0=span(0,1), E_0=span(0,1), d_commun=1. La manifestation ne reconstruit pas tout le contenu, et le contenu retenu n'impose pas toute la manifestation. Le rapport partagé a une structure **canonique de quotient**, même sans choisir une métrique. Si on modifie la réalisation du support pour P'=(−r,v) dans le même repère physique étiqueté, les marges demeurent identiques mais l'isomorphie commune inverse le signe. Cette modification peut correspondre à l'inversion d'un port de transduction orienté ; réalisation physique particulière à justifier. Ce n'est pas un changement de coordonnées si le repère et le sens observé sont fixes. Le laboratoire ne peut conclure à l'égalité des architectures à partir de la dimension commune seule.

Les deux projections plus ou moins fines peuvent donc être reliées par un **objet commun Q**, sans que le passage soit une fonction dans les deux sens. Cette construction n'est pas une « universalisation » : avec garde non rectangulaire, temporalité, hystérésis ou coûts incompatibles, le simple Q perd de l'information. La relation située R doit rester le niveau supérieur. La proposition E1 correspond au cas E_0 trivial en régime linéaire ; sections de mobilisation A2 sont une exigence distincte de non-anticipation (existence de couples pour tous scénarios ne garantit pas le choix à temps). La qualification de C13.1 (défaut de recollement) doit précéder E4 si l'espace V est composé de plusieurs ports : autrement on calcule un quotient d'états fictifs.

Cette formulation fournit un critère de construction : pour chaque territoire, identifier V et les caractères C autorisés, l'effectif P observable et ses fibres, puis vérifier la classe des relations. Si linéaire, calcul des trois rangs ; si non linéaire, rechercher contre-rectangles et gardes ; si plusieurs conteneurs, comparer les relations et transport des rôles et non uniquement leurs marges. On ne cherche b que comme éventuelle fonctionnelle sur une manifestation structurée.

## 4. Qualification et antériorités

Architecture classique de relations linéaires et de produits fibrés, analogue au lemme de Goursat pour groupes et modules, et à la difonctionnalité des relations. Sources primaires consultées : Bauer, Sen, Zvengrowski, *A generalized Goursat lemma* https://arxiv.org/abs/1109.0024 (antécédent de la structure de produit fibré), Baez et Fong, *A Compositional Framework for Passive Linear Networks* https://tac.mta.ca/tac/volumes/33/38/33-38abs.html (relations linéaires de réseaux), article de relation algebra *The Index and Core of a Relation. With Applications to the Axiomatics of Relation Algebra* https://fi.episciences.org/17198/pdf (référence aux constructions de Riguet ; exhaustivité historique non revendiquée). La preuve ci-dessus est reprise indépendamment pour le problème de réalisation conteneur–contenu–manifestation. Aucune priorité scientifique mondiale. L'utilité interne est de distinguer la relation intrinsèque, sa part commune identifiable, et les hypothèses nécessaires pour la simplifier en morphisme ou produit fibré.

Le script associé teste exhaustivement toutes les relations biparties 3×3 (512), équivalence du rectangle et du produit par composantes, et 81 couples de matrices C,P scalaires sur deux dimensions : dimensions du quotient et des fibres. Aucun banc matériel. La relation de réserve et le témoin linéaire sont des constructions analytiques. Pour b, le calcul historique reste dans une fibre effective ; il ne devient un caractère du noyau commun que si son invariance sur les fibres requises est démontrée. Ne pas assimiler d_commun à une quantité d'agencité.
