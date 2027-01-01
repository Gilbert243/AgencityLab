# Deuxième passage — contre-expertise indépendante de la composition des structures

Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab — 2027-01-01.

**Statut : investigation indépendante déposée avant confrontation.** Constructions et énoncés sous hypothèses, preuves mathématiques explicites, calculs exacts de témoins. Ni loi physique nouvelle, ni expérience matérielle, ni définition de l'agencité. La capacité de structuration et ses manifestations demeurent distinctes ; aucune somme des trois agencités, aucune grandeur nouvelle appelée b.

## 1. Patrimoine lu, question de départ et séquence de découverte

Socle [9791de6](https://github.com/Gilbert243/AgencityLab/commit/9791de605b17c44c3c21f2aa06473b8f326c7ce1), plan [498be5c](https://github.com/Gilbert243/AgencityLab/commit/498be5ccfdd4da5e7b48625150eff49fd6037798), mandat [8132c2](https://github.com/Gilbert243/AgencityLab/commit/8132c2411eaf968c3d264d29dea4e2881f4a9d59), rapport consolidé du premier passage [0ee919b](https://github.com/Gilbert243/AgencityLab/commit/0ee919bc67f6dfc6e6ae7b38ad1b818e439ffdcf). Registres D (26), S (31), ST (18) et F (38) consultés à 8132c2. Aucun carnet contemporain d'un autre agent consulté pour cette production indépendante.

Acquis préservés : la forme symplectique mécanique, la géométrie de contact thermodynamique d'équilibre, les formes différentielles électromagnétiques ne sont pas identiques ; énergie et entropie peuvent être construites en GENERIC sous conditions, sans cela assurer un quotient autonome ; non-commutation des transformations et obstruction locale/globale ont déjà des témoins. Les comportements ne sont pas déterminés par la seule géométrie.

J'examine deux questions différentes de la projectabilité déjà établie : (i) peut-on reconstruire les configurations admissibles d'une composition à partir de ses seules descriptions partielles ? (ii) même si les descriptions locales sont isomorphes deux à deux, leurs correspondances désignent-elles un objet global compatible ? Ce ne sont ni la même question, ni une recherche de scalarisation.

Séquence effectivement utilisée :

1. D06 Shannon + ST09 : abstraction de la nature matérielle de l'interface, sans supposer qu'elle soit un scalaire, commode ou universelle.
2. D04 Einstein + ST01 : suspendre le présupposé que trois descriptions pair-à-pair suffisent à reconstruire la triple.
3. D12 Turing + D15 Simon + S09/S21/S25/S29 + ST04/ST10 : reconstruire une composition à partir de relations et de contraintes locales ; fabriquer un témoin où la troisième relation change irréductiblement la composition.
4. D11 Noether + ST12/ST18 : changer les coordonnées de chaque interface et distinguer ce qui reste invariant d'une contrainte physiquement modifiée.
5. D07 Feynman + D20 Legendre/Hamilton + ST11 : établir les énoncés, une solution exacte dans le cas linéaire et une conséquence mécanique de la compatibilité cyclique.
6. D22 Landau/Wilson + S03/S17/S18 + ST13/ST16 : contrôler la perte en éliminant un port, ne pas confondre absence dans la description et absence matérielle. Réexaminer la limite du modèle à lumière des antériorités.

F11/F20 (oscillateurs, phases, interconnexions), F01/F13 (contraintes matérielles, reconfiguration) et F23 (transduction) orientent ces questions. Le corpus ne prouve pas que les constructions spécifiques ci-dessous décrivent ces systèmes réels.

## 2. Construction A : relations d'admissibilité, projections et ordre irréductible

Soient X_m, X_t, X_e les ensembles de **descriptions admissibles locales** (états, configurations ou histoires selon le contrat). Il existe éventuellement une relation R contenue dans X_m × X_t × X_e exprimant les compatibilités conjointes. X_i n'est pas forcément un espace d'état complet. Aucune identification de variables hétérogènes n'est présupposée. On peut construire R en assemblant lois locales et relations d'interconnexion, ou dériver R en éliminant explicitement des variables d'un système complet.

### 2.1 Fermeture par projections : trois couples ne suffisent pas nécessairement

Pour n ensembles X_i, définir, pour un sous-ensemble I d'indices, la projection p_I. Pour k=1,...,n :

C_k(R) = intersection, sur les I de cardinal k, des p_I^{-1}(p_I(R)).

Il s'agit du plus grand ensemble de tuples compatible avec toutes les observations de k composantes de R, pas d'une dynamique ni d'une mesure physique.

**Proposition A1.** R ⊆ C_k(R), C_{k+1}(R) ⊆ C_k(R) et C_n(R)=R. De plus, il existe une représentation de R comme conjonction de contraintes chacune portée par au plus k composantes si et seulement si C_k(R)=R.

**Preuve.** Chaque tuple de R appartient à chacune des préimages. Pour k+1>k, tout sous-ensemble I de taille k s'étend à J de taille k+1, donc appartenance à C_{k+1} garantit sa compatibilité sur I. L'égalité finale est la projection identité. Si R est l'intersection de relations portant sur au plus k indices, toute projection correspondante de R est contenue dans la relation prescrite ; un tuple de C_k respecte alors chacune (agrandir l'index à k si nécessaire), donc appartient à R. Réciproquement, les projections de taille k offrent une telle représentation lorsque C_k(R)=R. □

**Témoin discret.** X_i={0,1}. R_even contient les quatre tuples dont la somme est paire. R_odd contient les quatre dont la somme est impaire. Chaque projection sur un couple est {0,1}² dans les deux cas et chaque fermeture C_2 contient huit tuples. Les deux R ont pourtant une intersection vide. Le tableau de tous les couples ne peut même pas distinguer deux relations ternaires incompatibles. La conjonction réelle peut être purement ternaire.

**Témoin linéaire continu indépendant de l'arithmétique binaire.** R = {(x,y,z) ∈ ℝ³ : x+y+z=0}. Chacun des trois couples prend arbitrairement toute valeur dans ℝ² (le troisième est déterminé). C_2(R)=ℝ³, R est un plan. On ne peut donc pas exprimer cette relation par des contraintes purement binaires sur les mêmes trois variables, même non linéaires. En revanche, un port auxiliaire de dimension deux peut porter une représentation en étoile avec trois relations binaires : l'élimination du port augmente la taille minimale de la relation sur le bord. Cet effet est une propriété de la **représentation choisie**, pas d'une nouvelle interaction élémentaire.

**Invariance et non-redondance.** Sous des bijections séparées h_i:X_i→X'_i, le produit h envoie C_k(R) sur C_k(h(R)); preuve par commutation des projections avec ces bijections. La plus petite arité k pour laquelle l'égalité tient est donc invariant de ces reparamétrisations, à partition fixée. Pas d'invariance lorsqu'on mélange les substrats, introduit/élimine un port ou change le contrat d'observation : pour R linéaire ci-dessus, les nouvelles coordonnées (x,y,x+y+z) transforment la relation en une contrainte sur la dernière coordonnée seule. La dépendance ternaire n'est alors pas absolue, et aucun changement de coordonnées n'a modifié le système physique. Dans le plan historique, cette distinction interdit de traiter une propriété de représentation comme une nouvelle constante de la nature.

Précaution : les projections p_I(R) sont des **projections de la relation globale**, et non obligatoirement les lois indépendamment construites des sous-systèmes isolés. Elles sont parfois coûteuses à connaître. Leur fermeture ne dit pas comment obtenir R à partir de mesures incomplètes ; elle dit ce que les projections contiennent et ne contiennent pas. Les relations de R peuvent porter sur des histoires, et donc coder la temporalité et les bilans ; l'énoncé ne permet pas de supposer la convexité de ces ensembles.

### 2.2 Une condition d'exactitude positive : compatibilité d'un témoin partagé

Considérons une situation plus structurée. Une description visible y est accompagnée d'un témoin latent z ∈ Z, qui doit être **le même** pour tous les domaines. Pour chaque i, C_i(y)⊂Z est l'ensemble des témoins permettant au domaine i de satisfaire ses contraintes, à y fixé. L'admissibilité globale de y exige intersection_i C_i(y) non vide.

Eliminer séparément z donne la condition : tous les C_i(y) sont non vides. Elle est nécessaire, pas suffisante. Examiner les couples donne : chaque C_i(y)∩C_j(y) non vide. Elle est également insuffisante en général. La différence est celle de **choisir un témoin propre à chaque couple** et de choisir un témoin global commun. Ainsi, composition et élimination ne commutent pas en général. Exactitude pour une famille fixée signifie précisément que l'existence de témoins séparés entraîne l'existence d'un témoin commun ; une condition suffisante est que tous les C_i(y) admissibles saturent au moins un même témoin canonique, ce qui doit être démontré et non postulé.

**Proposition A2 (Helly fini, version pertinente).** Si Z est un espace affine réel de dimension d et les C_i(y) sont des convexes (famille finie), la non-vacuité de toutes les intersections de sous-familles de taille au plus d+1 implique la non-vacuité de l'intersection totale. Le résultat ne suppose pas des ensembles fermés ni bornés dans le cas fini.

**Preuve par dépendance affine (Radon).** Supposons l'intersection totale vide et prenons une sous-famille minimale vide de m éléments. Par hypothèse m≥d+2. Pour chaque j, choisir p_j dans l'intersection de tous les convexes sauf C_j ; la minimalité le permet. Les m points dans un espace affine de dimension d sont affinement dépendants : existent des coefficients α_j, pas tous nuls, de somme nulle et de combinaison vectorielle nulle. Les coefficients non nuls ont les deux signes. Les parties positive et négative définissent deux combinaisons convexes égales au même point q (diviser par la somme des coefficients positifs). Pour tout C_j, au moins un des deux ensembles d'indices des combinaisons ne contient pas j. Tous les points de cette combinaison appartiennent à C_j. Par convexité q appartient à C_j. Contradiction. □

**Borne optimale.** Pour tout d≥1, prendre d contraintes x_i≥0 et une contrainte Σ_i x_i≤−1. Le système entier est impossible, mais supprimer la dernière autorise x=0, et supprimer la ième permet x_i=−1, autres coordonnées nulles. Toute sous-famille propre est donc compatible. En d=1, les paires d'intervalles suffisent ; en d=2 les trois demi-espaces x≥0, y≥0, x+y≤−1 sont tous compatibles deux à deux mais pas conjointement. Pour des ensembles non convexes même en dimension un : {0,1}, {1,2}, {0,2}. Pour une famille infinie, (n,+∞), n entier positif, révèle qu'une propriété finie ne suffit pas sans hypothèses supplémentaires.

**Sens structurel.** Dans un modèle où toutes les interfaces découlent de contraintes conjointes sur un même port affine, le **nombre de contraintes à croiser** dépend de la dimension de l'interface et de sa géométrie, pas du nombre de substrats par définition. On peut donc avoir trois mécanismes localement valides, chacun convexe sur la même interface, mais exiger une triple qualification. La validité de cette hypothèse d'interface commune et de convexité doit être dérivée des lois et du modèle, non attribuée à la physique en général. Les contraintes formées sur des fibres historiques de dimension infinie, ou des unions de régimes discontinus, peuvent échapper à cette garantie.

## 3. Construction B : transport des représentations et compatibilité cyclique

On considère maintenant un cas différent, où des paires de représentations sont réellement reliées par des transformations **bijectives**. Ce n'est pas le cas de toutes les interconnexions thermiques, électromagnétiques ou mécaniques. Soit G un graphe fini connexe. A chaque sommet i un ensemble X_i, et à chaque arête i→j une bijection T_{ji}: X_i→X_j, avec T_{ij}=T_{ji}^{−1}. Les arêtes représentent des relations mathématiques vérifiées, pas nécessairement des évolutions dans le temps. Une configuration globale compatible (section) associe x_i∈X_i et impose x_j=T_{ji}(x_i) pour toutes les arêtes.

### 3.1 Condition nécessaire et suffisante et indépendance des coordonnées

**Proposition B1.** Choisissons une racine r et un arbre couvrant. Soit P_i:X_r→X_i la composition des bijections le long du chemin de l'arbre r→i, P_r=id. Pour chaque arête hors arbre i→j, définissons H_{ij}=P_j^{−1}∘T_{ji}∘P_i sur X_r. L'ensemble des sections globales est en bijection avec intersection_{ij hors arbre} Fix(H_{ij}), par x_i=P_i(x_r). Si G est un arbre, tout x_r donne une section et il n'existe aucune contrainte additionnelle de cycle.

**Preuve.** Les contraintes de l'arbre imposent x_i=P_i(x_r) et sont satisfaites par cette prescription. Une arête supplémentaire exige P_j(x_r)=T_{ji}P_i(x_r), équivalente à H_{ij}(x_r)=x_r. Les arêtes hors arbre complètent exactement les contraintes. □

La condition est indépendante du choix de l'arbre : chaque représentation détermine l'ensemble des sections du même système de relations. En revanche les générateurs individuels H_{ij} dépendent de l'arbre et de l'orientation. Avec un changement de coordonnées séparé h_i, la relation devient T'_{ji}=h_j∘T_{ji}∘h_i^{−1}, P'_i=h_i∘P_i∘h_r^{−1} ; il s'ensuit H'_{ij}=h_r∘H_{ij}∘h_r^{−1}. Donc l'existence des points fixes communs, leur cardinalité, et pour des isomorphismes linéaires la dimension de leur sous-espace, sont préservées. Une transformation matérielle qui change les T et leur holonomie n'est pas un simple changement de coordonnées.

**Triangle.** Avec trois représentations, H=T_{m,e}∘T_{e,t}∘T_{t,m}. Sur X_i=ℝ², prendre T_{t,m}=T_{e,t}=id et T_{m,e} une rotation d'un quart de tour. Chaque paire isolée est isomorphe, mais x_m=H(x_m) exige x_m=0. Tous les modes non nuls ont disparu dans la composition ; en choisissant les trois identités, tout x_m est admissible. Autre exemple affine X_i=ℝ : le troisième T(x)=x+1, les autres identités. Aucun point fixe, pas même zéro, donc pas de section. Il ne suffit pas que les transformations soient inversibles, et non pas toutes les sections locales peuvent être étendues.

Une section ponctuelle peut exister sans que tout le domaine soit compatible : H≠id et Fix(H) non vide. Pour plusieurs cycles, le fait que chacun possède un point fixe n'assure pas un point fixe commun. Exemple : H1(x)=−x, H2(x)=2−x sur ℝ fixent respectivement 0 et 1, pas de point fixe commun. Cela distingue compatibilité de **toutes** réalisations et compatibilité de **certaines** configurations. Une invariance de structure linéaire est une propriété des relations d'interconnexion, pas une conservation physique garantie. Un graphe avec cycles cohérents n'a pas de difficulté supplémentaire ; les cycles ne sont pas intrinsèquement des anomalies.

### 3.2 Conséquence dans un modèle matériel démonstratif : précontrainte élastique

Pour un exemple de structure où l'obstruction devient un phénomène énergétique classique, considérons trois coordonnées scalaires x_1,x_2,x_3 dans un modèle élastique linéarisé. Les liaisons idéales préférées sont x_{i+1}−x_i=d_i (indices cycliques, d_i déplacements relatifs signés, pas longueurs positives additionnées). Chaque liaison isolée peut être à sa configuration préférée. Trois ensemble sont compatibles si et seulement si D=Σd_i=0. Le cycle est la translation de valeur D. Il s'agit d'un modèle mécanique réduit avec offsets de précontrainte, pas une description exhaustive d'un dispositif tridimensionnel.

Dans le modèle complété par une élasticité quadratique réelle, k_i>0 avec unité énergie/longueur², résidu r_i=x_{i+1}−x_i−d_i, H_el=1/2 Σ k_i r_i². Les résidus globalement accessibles sont exactement ceux de somme −D : nécessité en sommant, suffisance par reconstruction séquentielle de x_i à translation commune près. Par Cauchy–Schwarz,
(Σ r_i)^2 ≤ (Σ k_i r_i²)(Σ 1/k_i).
Ainsi H_el≥D²/[2Σ(1/k_i)], valeur atteinte aux r_i=−D/[k_i Σ(1/k_j)]. Ce résultat dérive de la compatibilité globale et d'une constitutive quadratique ; ce n'est pas une loi supplémentaire ni une énergie créée par la structuration. Les déplacements absolus gardent une symétrie de translation ; on peut choisir un repère x_1=0 sans changer la précontrainte.

Pour k=(1,2,4), offsets d=(1,0,1), D=2, le minimum est 8/7 et les résidus (−8/7,−4/7,−2/7), exacts sous unités compatibles. En supprimant la troisième liaison, les deux restantes peuvent avoir résidu nul. Modifier physiquement un offset ou le mode de liaison change les situations compatibles ; changer seulement la convention de coordonnées ne les change pas. Une boucle d'interfaces peut donc être associée à une propriété collective qui n'est pas la somme des minima isolés. Ce phénomène est déjà connu comme incompatibilité/précontrainte/frustration de contraintes ; aucune nouveauté historique.

**Distinction déterminante.** B1 suppose des transports réversibles, les dispositifs dissipatifs n'ont en général pas d'isomorphisme entre leurs histoires. Ils demandent des relations non bijectives où le théorème ne s'applique pas. Une condition de cycle ne garantit pas de stabilité temporelle, de viabilité, de coût minimum, de conservation ou de passage d'une solution à l'autre. L'exemple élastique obtient un minimum par la constitutive et la relaxation posées, non de la seule structure de transport.

## 4. Réintroduction des trois substrats : ce qui est possible, ce qui reste inconnu

| Terrain | Porte d'entrée pertinente pour A ou B | Limite |
|---|---|---|
| Mécanique | Relations de contraintes de configuration, interfaces de corps, choix de repères; modèle élastique ci-dessus. | TQ, T*Q, contraintes et champ vectoriel ne sont pas interchangeable. |
| Thermodynamique | Ensemble d'histoires de transfert et de transformations admissibles; une interface partagée peut imposer une compatibilité commune. | Contact à l'équilibre ne fournit pas la cinétique ; production d'entropie non négative ≠ convexité ni bijection. |
| Electromagnétisme | Champs, sources et conditions de bord admissibles, changements de jauge ou de repère, compatibilités globales; des ports d'un modèle réduit peuvent présenter des contraintes de boucle. | Les transformations de jauge ne sont pas des changements matériels; les champs complets ne se réduisent pas nécessairement à un circuit. |
| Mécanique–thermodynamique | Dans une réalisation thermoélastique, état de déformation et constitutive thermique contraignent un même ensemble de réalisations; description marginale peut effacer liaison. | Force et température ne sont pas des coordonnées interchangeables. |
| Mécanique–EM | Un transducteur introduit ses propres relations de couplage; le port commun et le travail de préparation doivent être déclarés. | Aucune bijection universelle champ↔mouvement, ni égalité de coût. |
| Thermo–EM | Joule et température modifiant une résistance : histoires conjointes et critères de bord/source; les variables de flux d'un port ne résument pas toute la matière. | Dissipation ≠ transport isomorphe; une dépendance unilatérale est possible. |
| Triple | Construire la relation R de compatibilité sur états/histoires dans un modèle précis; comparer ses projections C_2, ou les fibres sur une interface partagée selon la partition retenue. | Le cas ternaire est mathématiquement possible, mais la présence d'une relation ternaire irréductible doit être vérifiée pour chaque système physique, non déduite de l'existence de trois substrats. |

Ce tableau est une transposition de méthode, pas une démonstration que chaque modèle réel possède A ou B. Ils constituent des langages différents de structures, compatibles avec le plan sans prétendre les unifier. Dans le cadre informationnel, Is décrit notamment les relations et leurs supports; Iint/Ipot/Icaus peuvent intervenir dans la constitution de ces relations, Ieff est une manifestation. La compatibilité d'une description n'est pas une cause de l'agencité, et n'en mesure ni l'intensité ni l'orientation. Le passage ordre de constitution → manifestation, et l'inférence inverse, restent distincts.

## 5. Qualification internationale et confrontation anticipée (sources primaires)

- J. C. Willems, *The Behavioral Approach to Open and Interconnected Systems*, IEEE Control Systems Magazine 27, 46–99, 2007, [DOI 10.1109/MCS.2007.906923](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf). Texte original consulté, introduction et exemple hydraulique : les relations de comportement et le partage de variables fondent une description composée, avec variables latentes éliminables. C'est une antériorité directe de la construction A, sans prétention de reproduire toute l'approche.
- C. Beeri, R. Fagin, D. Maier, M. Yannakakis, *On the desirability of acyclic database schemes*, JACM 30(3), 479–513 (1983), [DOI 10.1145/2402.322389](https://research.ibm.com/publications/on-the-desirability-of-acyclic-database-schemes). Notice éditoriale primaire et passages indexés du texte original consultés; PDF complet direct inaccessible dans l'outil. Jointures et cohérence locale/globale ont une théorie existante. A1 est une formulation élémentaire de décomposabilité par projections, aucune priorité.
- J. Radon, *Mengen konvexer Körper, die einen gemeinsamen Punkt enthalten*, Math. Ann. 83, 113–115 (1921), [notice du volume original](https://geodesic.mathdoc.fr/volume/MAN_1921__83/), DOI 10.1007/BF01464231. Notice originale authentifiée; texte individuel et DOI inaccessibles dans l'outil. A2 est le théorème de Helly fini reconstruit par dépendance affine de Radon ; la preuve figure intégralement ici, sans prétendre avoir consulté le texte intégral de 1921.
- J. Hansen, R. Ghrist, *Toward a spectral theory of cellular sheaves*, J. Applied and Computational Topology 3, 315–358 (2019), [texte original, DOI 10.1007/s41468-019-00038-7](https://link.springer.com/article/10.1007/s41468-019-00038-7). Passages sur réduction de Kron et §8.7 consultés. Les auteurs fournissent précisément un exemple où éliminer un sommet introduit une contrainte de bord ternaire non représentable par une simple sheaf de graphes sur ces sommets ; ils traitent également les sections globales et la cohérence de cycles. Il s'agit d'une antériorité très proche et décisive pour A1 et B1.
- A. Singer, *Angular Synchronization by Eigenvectors and Semidefinite Programming*, Applied and Computational Harmonic Analysis 30(1), 20–36 (2011), DOI 10.1016/j.acha.2010.02.001, [manuscrit original](https://arxiv.org/abs/0905.3174). Résumé et notice du manuscrit consultés; texte PMC direct bloqué. Les alignements par paires, notamment en présence d'erreurs, ont déjà une théorie. B1 est le cas élémentaire de transports inversibles sur un graphe, une reconstruction exacte de propriété classique, pas une contribution originale à la théorie de la synchronisation.

Ce contrôle d'antériorités ne constitue pas un examen exhaustif international. Les propositions A1–A2 et B1 demeurent acquises dans leurs hypothèses, mais doivent être **classées classiques**, même si elles sont utiles au programme. L'exemple de précontrainte relève des contraintes élastiques et d'une minimisation quadratique élémentaire.

## 6. Vérifications exécutées et limites

Script `verify.py` (Python bibliothèque standard, calcul exact avec entiers/Fraction, aucun ajustement de coefficients) :

- Relations de parité : 4 états chacun, fermeture binaire de 8, projections identiques et intersection nulle.
- Obstruction affine minimale : dimensions 1 à 6, 27 témoins explicites de sous-familles propres.
- Cycle sur trois ensembles de cardinal 3 et toutes les bijections : 216 triplets d'arêtes ; 72 sans section, 108 avec une section, 36 avec trois sections. Vérification intégrale par comparaison des assignments avec les points fixes.
- 46 656 changements indépendants de coordonnées sur les trois sommets, vérification exacte de la conjugaison.
- Modèle élastique rationnel : minimum et résidus calculés exacts, 49 perturbations de somme nulle vérifient l'accroissement quadratique prévu.

Sortie `resultats.json`. SHA-256 de verify.py : `aea236b8d5d8dec276942512fdd2aceddb130b549feaa5d6a0a55b10cb55200d`; résultat : `58c6bbe0c741dfb26602b0904662f4a01e178c421805953fc8c592af4c0fdd24`. Les énumérations sont des contrôles des témoins, pas des preuves par simulation universelles. Les preuves générales sont ci-dessus. Aucun modèle expérimental, observation externe, ni domaine physique non testé n'est déclaré validé.

## 7. Objections, pistes suspendues et caractère fécond du niveau structural

- « Une relation collective est toujours réductible à des relations par paires » : réfutée à variables/partition fixées par A1. Mais elle peut devenir réductible dans une augmentation de représentation ; ne pas confondre non-décomposabilité avec force d'interaction d'ordre supérieur matériellement élémentaire.
- « Trois couples individuellement valides assurent la compatibilité collective » : réfutée par A2 hors conditions de Helly à dimension un et B1 même avec bijections. Le résultat positif conditionnel (convexes, d+1) évite de transformer cette réfutation en interdiction universelle.
- « Toute boucle crée une contradiction » : réfutée par les holonomies identité. H≠id peut aussi admettre certains points fixes.
- « Toute composition introduit un coût actif non nul » : faux ; la précontrainte non nulle exige D≠0, rigidités positives et modèle spécifique. A1/B1 seuls ne définissent aucun coût.
- « Il faut additionner la mécanique, la thermo et l'EM dans une géométrie universelle » : aucune nécessité dérivée. A et B portent sur une interface et une partition explicites, pas sur une géométrie commune imposée.
- Une représentation qui conserve les variables conjointes, les témoins ou les relations de port peut résoudre une obstruction de manière classique. Elle ne constitue pas automatiquement une caractérisation nouvelle de l'agencité.

**Prochaine question de maturation, non mandat de formalisation :** quels mécanismes physiques permettent à un système de modifier une relation interfaciale ou le nombre de variables latentes nécessaires, en conservant ses lois locales ? Peut-on établir des conditions structurelles où la décomposabilité d'une description change réellement, tout en distinguant la transformation matérielle d'une simple réécriture ? Une étude plus précise devrait partir d'un modèle électro-thermo-mécanique reconnu et de ses ports exacts, comparer les représentations réduites classiques (Willems, sheaves/réduction, port-Hamiltonien), vérifier si une exclusion de compatibilité obtenue sur les histoires demeure une conséquence non triviale, puis seulement décider d'une formulation supplémentaire.

**Monde avant/après/sans :** le monde connaissait déjà la cohérence de jointures, Helly, les sections et transports de graphes et l'incompatibilité élastique. Ce passage les reconstruit dans un dictionnaire transversal et fournit des critères explicites pour ne pas confondre compatibilité locale, fermeture globale et changement de représentation. La perte en ignorant ce rapport serait une fragilité méthodologique interne, non l'absence d'une découverte fondamentale internationale. Il est rationnel de conserver ces deux objets comme matériaux de comparaison et d'abandonner toute revendication de nouveauté portant sur eux seuls. Aucune fusion main ; confrontation après dépôt indépendant.
