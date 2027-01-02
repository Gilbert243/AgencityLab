# D18 — Articulation des architectures structurelle, agencitique et effective
Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.

## Démarrage contrôlé

La phase a été ouverte après clôture indépendante des chantiers A, B et C, réunis au commit `72906a9414c5f4678f7132f0dc026a0013e4a369`. Le coordinateur a relu les constructions et rejoué les quatre programmes. L'articulation exploite leurs propriétés plutôt que de les reconstruire. Le mandat s'arrête ici, avant toute déduction de grandeurs d'agencité.

### D1. Trois architectures, plusieurs objets et un contrat

Fixons un contrat k (frontière, échelle, lois et constitutives applicables, préparation, horizon, entrées et environnement, questions). L'espace des conteneurs S_k est la famille des carriers mesurés décorés de C, avec mécanismes de comparaison et correspondances de restructuration. Il n'est pas une simple coordonnée initiale. Pour chaque s et contexte d, A_{s,d,k} est la famille des processus gardés et témoins de A : informations interne, potentielle disponible et causale mobilisable, non nécessairement disjointes, mécanismes, gardes, règles non anticipatives et exercices attestés. Une famille de capacités n'est pas un état effectif. Ipot n'est pas le domaine abstrait des possibles. Pour X parmi les sept territoires, H_{X,k} est la famille de **histoires physiques admissibles complètes au contrat** de B, munie de ses états de continuation et ports, puis d'une observation π_X dans E_{X,k}. La référence (q,q̇), (U,V,n) ou (E,B) ne fixe pas systématiquement une histoire complète. X peut désigner une composition, sans somme ni norme imposée.

On construit d'abord l'incidence de support :
$$
\mathcal I_k=\{(s,d,a,\iota): \iota \text{ est un témoin d'incorporation admissible de }a\text{ dans }s\text{ pour }d\}.
$$
Les applications de départ/arrivée, ressources, typages d'actes, frontières, matériaux, interfaces et contraintes sont préservées par le témoin iota selon le contrat. Cette incidence est **relation de réalisation**, non assertion qu'une constitution produit à elle seule un contenu. On peut la lire comme une famille fibrée de contenus admissibles au-dessus des conteneurs et contextes; il n'est pas démontré qu'elle soit une fibration localement triviale, un fibré vectoriel, ni un foncteur avec relève de toutes les transformations.

Indépendamment, la physique définit
$$
\mathcal L_{X,k}=\{(s_\bullet,d_\bullet,h): h\in H_{X,k},\ h\text{ satisfait les lois, conditions et constitutives de }s_\bullet,d_\bullet\}.
$$
Le bullet indique éventuellement une histoire structurelle ou environnementale, non nécessairement stationnaire. Cette relation directe S–E est indispensable : la dynamique passive, l'équilibre ou l'évolution sous des forces extérieures ne nécessite pas une grandeur additionnelle. On peut considérer le chemin vide d'exercice du mécanisme **considéré** sans affirmer que la formule historique donne numériquement zéro ni nier la physique.

Enfin, pour les témoins incorporés, la relation de manifestation M_X atteste la compatibilité du chemin d'actes, sa temporalité et son marquage avec les mécanismes effectivement réalisés, les entrées disponibles, les ports et l'histoire. Elle n'exige pas un mécanisme agencitique pour chaque transformation de h. Il n'est pas suffisant de nommer un acte pour démontrer sa manifestation : M_X doit s'appuyer sur les relations constitutives et preuves de réalisation.

L'architecture articulée est la jointure à témoins :
$$
\mathcal W_{X,k}=\{(s_\bullet,d_\bullet,a,\iota,h,\xi):
(s_\bullet,d_\bullet,a,\iota)\in\mathcal I_k,\quad
(s_\bullet,d_\bullet,h)\in\mathcal L_{X,k},\quad
(a,\iota,h,\xi)\in\mathcal M_{X,k}\}.
$$
Ici iota peut décrire les incorporations aux différentes dates et xi les raccords physiques/causaux qui restent cachés à l'observation. Le témoin est requis pour distinguer existence, garantie et exercice attesté, et pour relier les ports communs. Les relations d'articulation résultent de projections de W **après** vérification des incompatibilités (et de L seule pour la relation physique directe). Le chemin a n'est pas une variable scalaire. La projection finale est
$$
\mathcal R_{X,k}=\{(s_\bullet,d_\bullet,a,e):\exists\iota,h,\xi\;(s_\bullet,d_\bullet,a,\iota,h,\xi)\in\mathcal W_{X,k},\ e=\pi_X(h)\}.
$$
Dans le sens de réalisation, on part de s, d et possibilités/mécanismes, puis des actes réellement mobilisés suivant des lois et interfaces. Dans le sens observation, e impose seulement une fibre de W. L'ordre conceptuel n'est pas une règle de calcul temporel à sens unique : une mesure effective à t peut modifier la disponibilité informationnelle et la garde à t+1. Ce retour est une nouvelle transition datée du système, pas une rétrocausalité et pas la définition de l'origine de l'exercice antérieur.

## D2. Transport, composition, propriétés préservées

Pour deux modules dont les ports portent les témoins pertinents P, on prend le produit fibré (jointure sur compatibilité de P, pas nécessairement égalité brute) des W avant observation. Si un port possède une dynamique, lui attribuer un module et un stockage distincts. Les domaines gardés, les mesures et le coût de la frontière doivent être conservés. Pour plusieurs modules, conjonction de toutes les contraintes et association des témoins; l'associativité des jointures à témoins s'applique tant qu'une contrainte globale n'est pas éliminée ni dupliquée. Ce résultat ne présume pas que toute composition physique se réduise à des contraintes binaires.

Une transformation de représentation de W préservant les projections jusqu'aux isomorphismes typés transporte les compatibilités, propriétés constantes sur fibres et compositions pertinentes. Une véritable restructuration est une correspondance S→S' qui peut modifier les mesures, les gardes ou les lois constitutives. Un changement des possibilités n'est donc pas nécessairement un changement de la constitution matérielle et réciproquement. Pour un changement de conteneur et préparation, un carré de manifestation commute seulement si les témoins (avec leurs ressources, disponibilité et lois) ont une relève compatible et la nouvelle observation égale l'image prévue. La conservation du nom d'un mécanisme ou d'un état terminal ne suffit pas.

Les fonctions physiques ne sont transportées que sous leurs hypothèses. Par exemple, bilan énergétique global (frontières internes comptées une seule fois) est un prédicat commun si les unités, puissances, ressources et stocks sont adaptés. La conservation de masse est relative à la frontière et aux constituants conservés, la dissipation non nécessaire dans un secteur conservatif, l'entropie du sous-système peut décroître. Une forme de Gram ne devient géométrie commune que dans son contrat de réponse normalisée; holonomie, métrique, phase relative ou spectre restent des enrichissements. Aucun invariant scalaire agencitique commun n'est obtenu ni recherché ici.

### D18.1 — Fonctionnalité et inférence inverse : critère de fibres

Fixer une base de circonstances c (s, d, préparation, lois, horizon, états de continuation et choix de témoins explicitement retenus). Pour un a admissible, soit F_c(a) l'ensemble des e dans la relation R. L'application de manifestation a↦e existe **sur ce domaine** ssi chaque F_c(a) non vide est un singleton. En particulier, un choix de témoin implicite non justifié ne peut rendre une correspondance multivoque fonctionnelle. La reconstruction e↦a existe sur l'image ssi chaque fibre inverse est un singleton. Toute propriété p(a) descend depuis e ssi elle est constante sur les fibres inverses; preuve par définition de p̄(e), et réciproquement. Les conditions portent sur le domaine, non sur un ajustement statistique. A et B avaient qualifié de tels critères séparément ; ici la base c déclare où la constitution et l'environnement font partie du passage.

### D18.2 — Deux quantificateurs différents pour un conteneur non identifié

Pour une classe C de conteneurs/contextes que la description ne distingue pas, fixer les mêmes types communs d'actes et sorties. Pour tout c dans C, soit J_c⊆A×E le graphe relationnel compatible (avec même contrat). La **possibilité sous au moins une réalisation** est U_C=∪J_c. La **compatibilité pour toutes les réalisations** est V_C=∩J_c. Dans la deuxième, les témoins peuvent dépendre de c; une politique unique, non anticipative et réalisable est encore plus exigeante (chantier A). U_C=V_C ssi tous les J_c sont identiques, pour classe non vide. Preuve : chaque J_c est inclus entre intersection et union; l'égalité les force égaux. La réciproque est immédiate. Cette distinction interdit de transformer une ignorance du conteneur en garantie de capacité.

Même si tous les J_c ont mêmes marges A et E, U_C et V_C peuvent être différentes. Témoin exact : A=E={0,1}, conteneurs c0,c1; J_c0={(0,0),(1,1)}, J_c1={(0,1),(1,0)}. Les marges sont complètes, U_C est le produit entier et V_C est vide. Les relations S–A, S–E et A–E, prises séparément, valent les produits entiers. Le véritable joint est seulement quatre triples; aucune paire de niveaux ne révèle la contrainte. Le contre-modèle est combinatoire; le mécanisme physique dépend de la réalisation. Il démontre que les trois projections binaires prises ensemble ne déterminent pas forcément l'articulation triple. C'est la non-décomposabilité relationnelle, connue notamment dans les problèmes de recollement et de marges.

### D18.3 — Substituabilité contextualisée avant projection

Soit un port discret P et la relation complète J_c⊆A×E×P, avec interfaces et conditions du contrat fixées. Un environnement de test impose K⊆P. Les réalisations visibles sont Q_c(K)=π_AE(J_c ∩ (A×E×K)). Si J_c=J_c', alors Q_c(K)=Q_c'(K) pour tout K. Réciproquement, si chaque singleton de P peut être une condition de test et les lectures A,E sont accessibles dans ce modèle, égalité de Q pour tout K impose J_c=J_c' (prendre K={p}, puis retrouver les triplets). Dans un milieu réel où les K admissibles ne séparent pas tous les ports, seule l'équivalence contextuelle relative à la famille de tests est garantie. Cette preuve explique pourquoi la signature de coupe C3, les marges A/E ou une seule manifestation ne peuvent certifier une substituabilité générale. La signature structurale est exacte pour ses propres tests de coupe, pas pour les gardes et sorties multi-niveaux.

Le programme D18 contrôle exhaustivement D18.2, D18.3 et l'insuffisance des trois marges binaires, dans les classes booléennes finies explicites. Antériorités : composition de comportements de Willems, abstraction exacte relative aux observations, jointures relationnelles et problème des marges; aucune revendication de priorité.

## D3. Rétroaction, dynamique et changement de niveaux

Le passage ne se réduit pas à S→A→E. Trois modes doivent coexister :
- S→A : un autre matériau, support, branchement ou organisation rend possibles/interdites des incorporations; ni identité ni détermination complète.
- A→E : des chemins gardés et mobilisations incorporées participent à la réalisation, sous lois et contexte; l'hypothèse d'une manifestation unique doit être vérifiée.
- S→E directe : loi constitutive, forces extérieures et histoire initiale peuvent suffire dans le modèle, même sans exercice de structuration considéré.
Les changements effectifs influencent les disponibilités, la mémoire, les gardes et parfois la constitution ultérieure. Représenter cela par des trajectoires situées s_t,a_{[t,t+Δ]},h_{[t,t+Δ]} avec témoins d'entrée/sortie composables; aucune égalité entre ordre de mesure et ordre de production. Une hystérésis peut exiger un état de continuation enrichi; une trajectoire complète ne prouve pas à elle seule la source causale. Une même étiquette de mécanisme ne garantit pas la même réalisation dans deux conteneurs. Une même manifestation peut être compatible avec des actes ou des supports différents, et une même constitution avec des actes et manifestations différents. Une relation inverse est un ensemble de candidats sous hypothèses, pas une preuve d'une cause.

Verdict : conserver la famille de relations de réalisation **à témoins, gardées, composables et contextualisées**, enrichie des architectures intrinsèques A/B/C. Le diagramme ensembliste seul serait insuffisant : les opérations et propriétés des trois constituants (groupoïdes matériels, mesures, types/ports, processus et nonanticipation, géométries et lois effectives) restent constitutives. Les réductions n'ont lieu qu'après qualification des fibres, des tests et des transformations. Pas de fibré universel, métrique universelle ou nouvelle théorie physique.
