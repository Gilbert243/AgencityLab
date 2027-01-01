# Campagne 13 — Construction intrinsèque du niveau agencitique et articulation des architectures fondamentales

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** Acquis 05–12, [base 56723b7](https://github.com/Gilbert243/AgencityLab/commit/56723b735a610fa1f8539bd36892e2cfcf7c01e0). Sept investigations scientifiques (six agents indépendants et le coordinateur), confrontations croisées, constructions analytiques et contrôles reproductibles. Aucune expérience physique nouvellement réalisée. Aucun texte historique modifié.

## 1. Ce qui a effectivement été construit

Nous conservons la clarification de la direction scientifique : le niveau structurel est le conteneur, le niveau agencitique est le contenu d'articulation Iint/Ipot/Icaus, le niveau effectif en est la manifestation selon les mécanismes et la physique effectivement réalisés. **Contenance ne signifie pas causalité**, et le niveau effectif ne produit pas rétrospectivement le contenu. Le calcul à partir d'observations reste une estimation. L'information reste une configuration d'un support ; un rôle peut recouvrir une configuration ayant un autre rôle dans un autre contrat. Le statut interne/externe et le caractère naturel/artificiel n'introduisent pas une exclusion.

Nous avons construit les sept territoires informationnels, puis les avons rapprochés du patrimoine de manifestations :

- L'interne : structure de mémoire prédictive et module de prolongements sous modes accessibles.
- Le potentiel : configuration située dans une géométrie d'accès, avec ressources, gardes et horizon.
- Le causal : configuration effectivement mobilisée, mécanisme et contraste autorisé, distincts de l'estimation.
- Interne–potentiel : mémoire nécessaire avant connaissance du contexte accessible ; graphe, puis hypergraphe de conflits.
- Interne–causal : familles de contrastes et noyaux conditionnels, distinguant potentiel de modification, exercice effectif et impact observé.
- Potentiel–causal : relation de compatibilité physique et section temporellement adaptée à l'information disponible.
- Triple informationnel : famille de relations à domaines partiels, opérateurs conditionnels, obstruction à la séparabilité et compensation des effets.

Ces objets ne définissent pas sept nouvelles grandeurs physiques. Le [catalogue détaillé](02-CATALOGUE-TERRITOIRES-INFORMATIONNELS.md) précise transformations, symétries, dégénérescences et particularisations.

### Proposition d'architecture générale

L'objet \(\mathcal S\) contient une famille de réalisations physiquement admissibles, indexée par la constitution, la frontière, les ressources et l'échelle. L'objet \(\mathcal A\) est une **architecture opératoire et relationnelle** de configurations, possibilités et actes effectivement articulés ; il est réalisé dans ces fibres, et n'est pas une matière indépendante. L'objet \(\mathcal E\) est une famille de comportements et de trajectoires physiques interconnectés, dont les projections retenues sont mécaniques (q,qdot), thermodynamiques (U,V,n) et électromagnétiques (E,B), individuellement et en composition.

La construction générale qui ressort de la campagne n'est pas une simple application \(\mathcal A\to\mathcal E\) ; elle est une famille de relations de réalisation **situées** : contenu et conteneur, témoin physique d'histoire, puis manifestations. Au niveau des processus, les segments sont composables seulement sous compatibilité des états, interfaces, temps, ressources et préparations. Il faut transporter la structure et les rôles lors d'un changement de représentation. Des fibrations, quotient commun, catégories de relations et opérateurs sont des cas particuliers sous conditions précises. Voir [architecture articulée](03-ARCHITECTURES-ARTICULEES.md) et [construction E](root/RAPPORT.md).

## 2. Première déduction directrice : quelle part du contenu et de la manifestation peut être commune ?

Le coordinateur a construit et démontré une forme intrinsèque de l'articulation dans le secteur linéaire. Soit V l'espace des histoires admissibles sous lois et conteneur fixés ; \(a=Cv,\;e=Pv\) les caractères de contenu et de manifestation, \(A=C(V),\;E=P(V)\). Définissons

$$
A_0=C(\ker P|_V),\qquad E_0=P(\ker C|_V).
$$

La relation entière \((C,P)(V)\) est exactement décrite par un **quotient partagé canonique**, et non un produit libre :

$$
\boxed{A/A_0\simeq E/E_0}.
$$

La relation est le produit fibré par égalité dans ce quotient. Les fibres A_0 correspondent à des variations de contenu invisibles dans la manifestation retenue ; E_0 à des variations de manifestation non fixées par le caractère de contenu considéré. Les dimensions et la partie commune se calculent :

$$
d_{\rm commun}=\operatorname{rank} C+\operatorname{rank} P-\operatorname{rank}\binom C P .
$$

Une projection fonctionnelle du contenu vers la manifestation n'existe que si E_0=0 dans ce modèle ; l'identification réciproque exige A_0=0. Cette expression n'est pas une grandeur agencitique, elle caractérise **l'articulation** des deux espaces, sous un contrat. Elle ne prend pas la place d'une architecture complète.

Dans le cas relationnel fini non linéaire, la forme de produit fibré sur un quotient commun est possible exactement si la relation est rectangulaire : trois coins compatibles d'un rectangle imposent le quatrième. Cette condition échoue par exemple pour deux usages 0/1 d'une réserve commune de 1 : (0,0),(1,0),(0,1) réalisables, (1,1) interdit. La description par classe commune crée alors une possibilité fictive. Sur 512 relations biparties, 128 sont rectangulaires, 384 ne le sont pas ; 81 contrôles linéaires exacts. [Démonstration complète](root/ARTICULATION-QUOTIENT-COMMUN.md). Résultat apparenté aux théorèmes classiques de relations linéaires/Goursat et de difonctionnalité ; l'apport de programme est cette application précise à l'architecture S/A/E.

Un exemple physique élimine un postulat trop fort : même contenu (commande de port classique u=−q), conditions initiales q=1,v=0 et ressort structurel absent, deux masses 1 et 2 kg donnent accélérations −1 et −1/2 dans les unités du modèle. La même architecture de commande ne détermine donc pas la manifestation sans le conteneur. Inversement, pour une même masse, répartir la même raideur totale de deux façons entre ressort de constitution et règle de rétroaction produit la même position mais pas le même mécanisme de port. La manifestation n'impose pas la reconstruction de l'intérieur. En classe opératorielle linéaire, la comparaison exacte peut utiliser matrices de Markov et théorèmes de réalisation, sous les excitations réellement admissibles et conditions initiales.

## 3. Deuxième déduction : la structuration dépend de ce qui est effectivement réalisable et connaissable au moment voulu

Un système peut contenir la mémoire et les moyens nécessaires, et néanmoins ne pas pouvoir réaliser un objectif garanti si la configuration potentielle n'est distinguée qu'après le moment de l'action. Le fait que chaque scénario admette un acte compatible ne prouve pas l'existence d'une mobilisation effectivement adaptée au contexte disponible.

Le lot A2 démontre la condition exacte d'existence à un pas, dans une classe idéale de règles réalisables :

$$
\forall z\in h(E),\qquad\bigcap_{e:h(e)=z}M(e)\ne\varnothing .
$$

h est l'information matériellement disponible au moment de mobiliser ; M(e) est l'ensemble d'actes qui garantissent le résultat sous le scénario e. Sans cette intersection, une action adaptée n'existe pas. Les contraintes de mise en œuvre, ressources et continuité doivent encore être satisfaites. La confrontation avec le lot A1 enrichit cette condition : le nombre de symboles de mémoire nécessaires avant le contexte est un coloriage de graphe pour une réponse unique, mais peut exiger un **hypergraphe** lorsqu'il existe plusieurs actes valides. Les conflits de paire peuvent tous être absents et le conflit triple simultané réel. Le témoin des ensembles {a1,a2},{a2,a3},{a1,a3} exige deux classes, alors qu'un graphe de conflits binaires impose seulement une classe. Ce n'est pas une unité de consommation énergétique.

La mémoire pertinente peut également changer sous composition des modes de transformation. Dans l'exemple thermique de quatre corps passifs, les préparations de même énergie totale et observation T_A sont indistinguables si chaque mode de contact est répété séparément. Le rang de l'espace de formes d'observation est 2. Exécuter le contact BC puis AB révèle une différence de **25/8 K**, et le rang passe à 3. Une composante interne préexistante devient pertinente sous une séquence de transformations, sans que l'observation la crée. Dans un autre exemple thermique, connaître le contexte après enregistrement demande 3 symboles (2 bits fixes) au lieu de 2 (1 bit) si connu à l'avance. [A1](A1/RAPPORT.md), [A2](A2/RAPPORT.md), [confrontation hypergraphique](A1/CONTRE-EXPERTISE.md).

Le lot A3 montre à son tour que l'accord des réponses sur les conditions potentielles communes **n'est pas transitif** lorsque les domaines sont partiels. On ne peut donc pas former naïvement un quotient de contenus. Il construit la frontière de séparation additive d'une réponse en contributions interne et contexte par les circulations orientées sur cycles, puis la distance de meilleure approximation uniforme. Un témoin thermique en six-cycle sans rectangle donne une distance de 2/3 W ; 19 683 configurations exactes vérifiées, 11 040 non additives. L'antériorité **exactement équivalente** de Diliberto–Straus/Golitschek a été authentifiée ; l'outil reste acquis pour qualifier les compositions, mais aucune nouvelle formule mathématique n'est revendiquée. La [confrontation A3/E4](A3/CONTRE-EXPERTISE.md) distingue rectangularité des supports et séparabilité des poids ; une extension additive exacte sur des couples manquants reste virtuelle, jamais un certificat de réalisation. Le quotient commun nul ne signifie pas capacité conditionnelle nulle : par exemple C=x,P=x+p sur domaine libre n'a pas de part commune, mais à p fixé la modification de x influe sur P. [A3](A3/RAPPORT.md).

## 4. Troisième déduction : le conteneur possède des propriétés de réalisation irréductibles au seul résultat global

Dans un contrat linéaire à interventions temporelles, le support atteignable à budget quadratique et le coût minimal de réalisation d'une sortie sont déterminés par le Gram total (acquis 12). Le lot D découvre ici qu'une équivalence de **réalisations filtrées**, par isométrie inversible préservant chaque bloc de disponibilité temporelle, exige et équivaut à l'égalité des Grams individuels :

$$
G_t^{(1)}=G_t^{(2)}\quad\forall t,
$$

et non seulement l'égalité de leur somme. Parmi 1 393 paires ayant même Gram global, **232 n'admettent pas ce transport filtré**. Même coût total et même domaine atteignable, mais après fixation d'un préfixe, l'un des témoins n'offre plus de deuxième direction de réponse alors que l'autre conserve une marge de \(\sqrt3/2\) en coordonnées normalisées. Le support global ne détermine donc pas la capacité résiduelle après préparation.

Deuxième obstruction, géométrique : une famille continue de directions de rang 1 qui effectue un demi-tour (ligne de Möbius) admet une réalisation locale à un canal partout, mais pas de facteur réel périodique continu à une seule colonne. Deux canaux globaux suffisent. Dimension locale et nécessité de ressources globales de réalisation ne coïncident pas. Le principe est classique en topologie des fibrés, mais pertinent pour la relation containeur–contenu : la contenance locale n'est pas la continuité globale. [Lot D](D/RAPPORT.md). Cette famille est mathématique ; réalisation matérielle d'un dispositif de ce type non attestée.

La confrontation C/D/A2 donne une équation de continuation sous budget et raccordement (voir [contre-expertise C](C/CONTRE-EXPERTISE.md)) : après préfixe fixé p, résoudre les contraintes \(L_V v=r\) par le témoin minimal v_0 ; les continuations sont \(K(p+v_0)+Kw\) avec \(w\in\ker L_V\) et \(\|w\|^2\le R-\|v_0\|^2\). Un Gram seul ne fixe ni le centre ni la réserve disponible après coût de compatibilisation. Ajouter non-anticipation consiste à imposer que deux scénarios indistinguables utilisent la même commande avant le calcul de recollement ; un témoin affine exact passe de codimension 0 à 1 sans changer la réalisabilité séparée. Ces critères distincts peuvent ainsi être composés sans être confondus.

## 5. Consolidation de la structure effective

Le lot C construit une représentation des manifestations par trajectoires reliées et contraintes d'interface. Une interconnexion de ports conjugués et orientés peut préserver le bilan de puissance, pour les stockages attribués exactement une fois et les échanges dissipatifs comptabilisés explicitement. Cette règle ne fait pas d'une puissance une information agencitique.

Le théorème C13.1 quantifie exactement la perte de réalisation lorsqu'on projette avant de raccorder :

$$
\operatorname{codim}_{P(S)} P(S\cap\ker L)=
\operatorname{rank}(L|S)-\operatorname{rank}(L|S\cap\ker P).
$$

S espace des traces indépendamment admissibles, L les contraintes d'interconnexion, P la projection. Le résultat a été contrôlé sur 19 683 configurations rationnelles. Si le défaut vaut zéro, chaque manifestation marginale possède un relèvement compatible dans ce contrat ; cela n'implique ni l'unicité du relèvement, ni le transport de l'agencité. Lorsque le défaut est non nul, l'architecture est plus riche que les marges.

Exemple constitutif triple stable réciproque : une Hessienne SPD à diagonale 3 et croisements de signe ±1 donne les mêmes spectres des sous-systèmes binaires et les mêmes rigidités réduites binaires 8/3, mais le signe du produit des trois couplages donne des rigidités effectives triples **5/2 ou 2**. Les lois binaires **signées complètes** déterminent déjà ce terme ; seules les descriptions binaires réduites échouent. Ce n'est pas une nouvelle loi naturelle, mais un motif explicite de la nécessité de conserver l'articulation. [Lot C](C/RAPPORT.md).

Les sept territoires effectifs de 10 sont donc récupérés comme **restrictions et particularisations conditionnelles** de relations de trajectoires, ports et opérations, pas déduits de la seule définition de l'agencité. Mécanique analytique, thermodynamique et Maxwell conservent leurs propres lois ; hybride exige conservation de la compatibilité, du temps, des unités, des ressources et de la structure, non une moyenne des trois manifestations. Voir [particularisations](root/RAPPORT.md) et [consolidation C](C/RAPPORT.md).

## 6. La place de la grandeur historique

Le calcul \(b=P_c\beta\) est conservé comme une fonctionnelle de la manifestation observée et de références préétablies. Il ne devient une coordonnée intrinsèque de \(\mathcal A\) que si les propriétés de descente et transport sont établies. La valeur b=0 numérique, l'absence d'exercice de la structuration étudiée, l'absence de capacité de structuration et la nullité d'une manifestation sont quatre énoncés différents.

Un oscillateur libre peut évoluer sans exercer le port de rétroaction étudié. Une modification interne peut être compensée sur un port par une relation de contexte, et une cause peut être active sans effet visible dans une observation. Le cas nul historique peut résulter de ses propres symétries, fenêtres, contrastes et singularités ; il ne doit pas réécrire la conception du phénomène. Nous avons cependant retrouvé une **reconstruction exacte dans une classe étroite**, non une géométrie générale. Pour une réponse mécanique stationnaire strictement monoharmonique et une fenêtre historique égale à une période, les références étant fixées, \(M=1,O=0,S=1,\Theta=0\). En notant \(f=\|X\|^2=c_0+c_c\cos2\theta+c_s\sin2\theta\), la formule historique donne
$$
D^2=f+\lambda^2(-c_c\sin2\theta+c_s\cos2\theta)^2,\quad
D=1+(e+1)\operatorname{expm1}(\Re(b)/P_c).
$$
Le carré ne produit que les fréquences 0 et 4 : les coefficients 2 permettent de retrouver \(c_c,c_s\), puis le terme constant corrigé donne \(c_0\). On reconstruit donc le Gram de l'ellipse. Avec un protocole de plusieurs excitations, on retrouve les deux formes \(H^*H,H^TH\) d'un opérateur de réponse harmonique et sa fibre orthogonale réelle \(H'=QH\). Cela est une **reconstruction d'un quotient effectif** sous un contrat strict, pas une preuve d'une grandeur intrinsèque universelle. Quinze cas et dix-huit cas de forme complexe contrôlés avec erreurs maximales de Gram 3,34×10⁻¹³ et 5,21×10⁻¹² ; deux amplitudes lèvent dans ce modèle la confusion entre un cercle non nul donnant b=0 et une réponse immobile.

Le test négatif est décisif : bruit positionnel 0,001 m, 100 pas par période, erreur de Gram **736,818** par inversion de b contre **0,000423** par ajustement harmonique direct de position. Une troisième harmonique d'amplitude 0,01 invalide le modèle. Aucun avantage métrologique n'est donc démontré ; ne pas substituer cette inversion au capteur classique. Deux oscillateurs amortis physiquement tournés de 90° peuvent même donner les mêmes traces historiques à toutes les excitations convenues, mais exiger des normes carrées de force de 16,04 et 1,04 pour une cible vectorielle fixe dans le laboratoire. Cette norme n'est pas un travail ni une énergie. Le contraste montre ce que le quotient ne conserve pas.

Ces résultats sont [documentés et reproductibles dans G/H](G/RAPPORT.md). Aucune somme des manifestations mec/th/em, aucun Pc interprété comme consommation mesurée. Les formules et paramètres historiques sont demeurés inchangés.

## 7. Verdict et suites

Le programme possède désormais des architectures intrinsèques pour les sept territoires informationnels et une articulation générale **représentée par un système de réalisations**, pas uniquement un dessin des niveaux. Elle permet de déduire des conditions de quotient commun, des problèmes de mémoire/garantie et des obstructions de contenance ou de recollement. Ces résultats ne sont pas une preuve que la formulation historique est universellement valide ou invalide. Les meilleurs outils classiques (théorie des systèmes, opérateurs, viabilité, géométrie/topologie et relations) fournissent les constituants ; l'apport interne est de les articuler en reconnaissant les propriétés non substituables.

À approfondir : (1) quelle(s) propriété(s) de structuration intrinsèque possèdent un avantage scientifique mesurable face aux modèles classiques à moyens égaux ; (2) tests matériels discriminants sur préparation, temps d'information et transformations de support ; (3) identification conditionnelle à partir des manifestations, et traitement de b historique sans lui donner artificiellement la portée d'une architecture complète. Ne pas introduire un nouveau terme de force ou d'énergie ni une géométrie unique à ce stade.

Toutes les antériorités, hypothèses, preuves, résultats négatifs et limites sont dans les rapports indépendants. Les contrôles informatiques et constructions analytiques ne sont pas des expérimentations physiques. Pas de déclaration de découverte internationale ni changement de la théorie historique.

**Livrables** : [catalogue des sept territoires](02-CATALOGUE-TERRITOIRES-INFORMATIONNELS.md), [articulation des niveaux](03-ARCHITECTURES-ARTICULEES.md), [décisions et questions](04-DECISIONS-ET-QUESTIONS.md), [reproductibilité](05-REPRODUCTIBILITE.md), [index](00-INDEX.md).
