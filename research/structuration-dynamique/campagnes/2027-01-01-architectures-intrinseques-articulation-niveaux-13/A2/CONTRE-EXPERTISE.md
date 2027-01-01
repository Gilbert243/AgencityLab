# A2/C/D/E — Contre-expertise : relèvement physique et section adaptée

Campagne 13, après dépôt des résultats indépendants. Sources confrontées : A2/RAPPORT.md (§3), A1/RAPPORT.md (§3), C/RAPPORT.md (C13.1), root/RAPPORT.md (E1/E3), D/RAPPORT.md (§1 et transports filtrés), D/verify.py et results.json (témoins de Gram et obstruction par bloc). Le calcul ci-dessous est une confrontation, non une répétition des preuves indépendantes.

## 1. Critère de composition adapté

Pour chaque scénario e d'une classe de configurations exogènes, on a une relation de réalisation matérielle R_e(y,a,v), où y est la manifestation demandée ou un profil admissible, a une opération à résoudre avant que l'information future soit connue, et v les variables privées pouvant être réalisées après cette opération. La relation inclut les conditions de contenance (support, ports, préparation et ressources) et les équations de manifestation. Il n'y a pas d'implication causale de la seule appartenance à R_e ; elle certifie d'abord la compatibilité matérielle déclarée.

Une projection sur les réalisations de chaque scénario donne M_e(y)={a:∃v R_e(y,a,v)}. Pour une famille de cibles y_e, une règle adaptée à h:E→Z existe dans la classe de toutes les règles admissibles **exactement** lorsque chaque intersection ∩_{e:h(e)=z} M_e(y_e) est non vide. Les témoins v peuvent être distincts par scénario **seulement** s'il s'agit de réponses physiques passives, d'états déjà déterminés par le contexte, ou d'opérations de recourse autorisées après distinction des scénarios. Si v contient une décision supplémentaire avant distinction, elle doit être ajoutée à a, ou contrainte par sa propre partition et son instant. Si v désigne une perturbation incontrôlée, l'existence d'un v favorable ne constitue pas une garantie : remplacer la condition par disponibilité et quantification robuste sur toutes ses réalisations admissibles. Cette rectification est impérative pour rapprocher C et A2.

Preuve : la relation de composition impose a_e=a_f si h(e)=h(f), puis les relations R_e avec clés matérielles conservées. Projeter les v réellement privés depuis la jointure, puis les actions communes ; leur indépendance à action fixée autorise cette élimination. Projeter d'abord chacune des actions a_e (sans égalités) transforme la condition nécessaire ∀e ∃a_e,v_e R_e en une condition différente, plus faible. Le rapprochement n'est pas l'affirmation que toute relation de contenance réalise une causalité ; c'est la façon de préserver cette différence lors d'une composition.

### Secteur linéaire : récupération de C13.1 sous adaptation

Soit S_e espace linéaire des traces constitutives (dimension finie) et R_e défini par L_e x_e=ℓ_e. L'action résolue en temps causal est r_e x_e (application linéaire) et la manifestation P_e x_e. Mettre S=⊕S_e, L=diag L_e, P=diag P_e, et construire N tel que Nx=0 exprime r_e x_e=r_f x_f pour tous e,f à même h. Le sous-espace admissible est S_ad=S∩ker N. Le système de réalisation adaptée est alors

    X_ad(ℓ)= {x∈S_ad : Lx=ℓ}.

Si ℓ∉L(S_ad), impossible, indépendamment des sorties. Sinon la famille de sorties adaptées est un translaté affine de P(S_ad∩ker L). Le critère de C13.1 s'applique **sur S_ad**, pas sur chaque S_e isolément. La condition résiduelle de raccordement observable est

    rank(L|S_ad) − rank(L|S_ad∩ker P).

Cette formule ne compte que les contraintes supplémentaires de raccordement sur P(S_ad) : les égalités de non-anticipation peuvent avoir déjà diminué P(S_ad) par rapport à P(S). Pour comparer à la projection libre P(S) dans le cas homogène, utiliser directement L_aug=[L;N] et la formule C13.1, ou compter en deux temps codim(P(S_ad),P(S)) puis codim(P(S_ad∩ker L),P(S_ad)) : l'additivité des codimensions d'espaces emboîtés est exacte.

La condition de descente E1 (manifestation constante par fibre de contenu) est indépendante : même si la manifestation est parfaitement déterminée par chaque réalisation, les réalisations décidées séparément ne composent pas forcément en une règle physique adaptée. Inversement, la règle peut exister mais la manifestation rester indéterminée si d'autres perturbations subsistent. Il faut qualifier séparément existence, appartenance au conteneur, robustesse, descente et identification.

### Témoin minimal exact : obstruction invisible par projection individuelle

Deux scénarios e∈{−1,+1}, même information avant mobilisation. Variables (y_e,u_e)∈R², contrainte affine y_e+u_e=e. L'action u_e doit être décidée avant que e soit distinguable. Chaque scénario a projection P_e(y_e,u_e)=y_e sur R, codimension 0, pour toute cible on trouve un relèvement. Les deux réalisations de cible y_- = y_+ =0 exigent u_-=-1 et u_+=+1. La règle commune exige u_-=u_+, donc elle n'existe pas.

Le modèle joint impose y_+−y_−=2, relation affine de codimension 1. Si h sépare les scénarios avant mobilisation, N est absent et l'obstruction disparaît. Le même modèle avec h séparant e après mobilisation reste impossible : la partition doit être datée. Un changement de signe ou de repère transportant toutes contraintes et observations ne supprime pas cette obstruction.

Interprétation : témoin mécanique d'A2 réécrit avec convention u de compensation opposée, y vitesse finale normalisée. Les solutions y_±=0 sont toutes physiquement possibles, les bilans énergétiques des histoires sont admissibles, mais la disponibilité temporelle de la configuration pertinente décide si une règle commune existe. Le résultat exact de rang ne garantit pas la réalisabilité matérielle des actions d'amplitude arbitraire ; ajouter les bornes spécifiques à A2. Il ne s'agit pas d'une nouvelle loi physique.

## 2. Pont avec la géométrie de D

Les résultats de D vérifient qu'une même matrice de Gram de manifestation peut cacher une répartition différente des voies disponibles avant et après une date. Son témoin K_A=[[1,0,0],[0,1,0]], K_C=[[1,0,0],[0,0,1]] possède Gram globale identité, mais troisième colonne tardive nulle dans A, non nulle dans C. Avec préparation commune (1/2,0) et réserve quadratique restante 3/4, la seconde composante a rayon tardif 0 dans A et √(3/4) dans C. Un isomorphisme orthogonal global des facteurs échange une voie précoce et une voie tardive, donc n'est pas un transport du contrat temporel.

Convergence précise : le critère de section adapté peut utiliser comme M(e) les opérations encore disponibles dans chaque fibre temporelle de D. Égalité de Gram globale est insuffisante à transporter ce critère ; l'égalité des Grams par blocs est suffisante pour une isométrie **algébrique** bloc par bloc lorsque les facteurs ont mêmes tailles, mais non pour une équivalence de décisions matérielles. Il faut aussi transporter les états d'information h, les gardes, les clés de préparation communes, le budget, les effets intermédiaires éventuellement observés, la disponibilité et les mécanismes de mobilisation. Des rotations internes qui respectent le temps peuvent néanmoins modifier la connectique matérielle ou rendre les opérations interdites, et sont alors exclues, sans contradiction avec D.

Contre-exemple supplémentaire : deux systèmes avec même K=I, mêmes actions de signes ±, mais observation disponible avant l'action dans le premier et seulement après dans le second. Tous leurs Grams, même par blocs, sont identiques, tout comme les projections de C pour chaque scénario ; A2 distingue leur possibilité de compensation garantie. La différence porte sur la structure de l'information accessible et non sur le rang d'un espace de sortie. Réciproquement, un accès informationnel parfait ne restaure pas une voie tardive matériellement nulle du modèle D : la section peut encore échouer, car M(e) est vide. Les deux architectures sont complémentaires, aucune ne subsume l'autre.

### Limite topologique de la suffisance : D2

D2 prouve par la ligne de Möbius qu'un facteur minimal unidimensionnel existe localement à toute configuration θ, mais qu'un facteur orienté global continu non nul n'existe pas. La section de A2 est une sélection ensembliste sur une image finie d'observation et n'exige aucune continuité entre valeurs. Il n'y a donc pas conflit : si le contrat exige une réalisation continue au cours d'une reconfiguration, localement disponible ne suffit pas. Dans le témoin de D2, n(θ)=(cos(θ/2),sin(θ/2)) et toute sélection unitaire dans sa ligne a signe constant sur [0,2π] par continuité ; n(2π)=−n(0), incompatible avec une section périodique. Une sélection ensembliste discontinue est possible, mais ne satisfait pas le contrat. Une réalisation redondante à deux canaux ou une section s'annulant peut satisfaire un autre contrat. Cette obstruction ne doit pas être comptée comme impossibilité de toute mobilisation ni comme preuve d'une topologie universelle de l'agencité. Elle précise la restriction de suffisance de A2 : en espace continu, exiger une sélection dans la classe de régularité physique, pas seulement des intersections non vides.

## 3. Lien avec A1 et limite

A1 donne un nombre de symboles minimal par coloriage du graphe de conflits lorsque la réponse demandée est unique pour chaque paire (x,e). A2 donne au contraire une classe d'actions compatibles M(e) potentiellement large, donc une obstruction hypergraphique (une intersection globale peut être vide alors que toutes les intersections par paires existent). Le graphe des conflits binaires de réponses est récupéré dans le cas univoque ; il ne faut pas étendre son chiffre exact au cas multivalué. À information initiale distribuée entre x et e, conserver la relation de compatibilité des préparations et la date d'accès à chaque composante, plutôt que juxtaposer un nombre de bits et un nombre de possibilités.

Le test discriminant est donc une famille de réalisations conjointes avec même préparation, budget et observation au moment de mobiliser, puis changement contrôlé de date d'accès ou de disponibilité matérielle d'une voie. Le gain attendu est la prédiction de faisabilité d'une garantie, comparée à tout modèle classique causal à information partielle avec mêmes ressources. La théorie des jeux, la viabilité et l'élimination linéaire offrent déjà ces outils ; aucune originalité internationale ni grandeur d'agencité nouvelle n'est établie.

## 4. Exécution indépendante

Le script contre_expertise.py vérifie exactement par élimination rationnelle les rangs du contre-exemple avec et sans adaptation, et les Grams de D. Le cas de cible nulle résout l'incompatibilité par le rang augmenté, pas par une tolérance numérique. Les résultats chiffrés sont des témoins algébriques, aucune recette matérielle.
