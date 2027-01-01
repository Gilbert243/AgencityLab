# Contre-expertise C × D × A3 × E — trois obstructions et raccordement conditionné
Campagne 13, direction scientifique Ir Gilbert BEMWIZ. Analyse croisée ; aucune simulation ajoutée. Références : C/RAPPORT.md §3–4, D/verify.py et results.json (calculs et témoins consultés), root/RAPPORT.md E1–E3. Cette note ne recommence pas les vérifications exactes des autres lots. 

## 1. Ne pas confondre les obstructions
- **C13.1** : la codimension de la projection des traces raccordées mesure combien de contraintes linéaires indépendantes de raccordement restent visibles après élimination des variables cachées. C'est une obstruction de relèvement existentiel, relative à S,P,L fixés. Elle n'implique ni coût, ni politique causale, ni unicité du relèvement.
- **C13.2** : les deux matrices constitutives symétriques définies positives ont le même rang 3, les mêmes valeurs propres des blocs 2×2 et les mêmes rigidités scalaires isolées et par relaxation binaire, mais produit signé des trois croisements différent. Le complément de Schur triple diffère. Aucune perte de rang nécessaire. La différence est une information constitutive perdue par des invariants réduits, pas une obstruction de raccordement de C13.1. Les coefficients binaires signés complets suffisent à la prédiction ; ne pas prétendre que les trois relations binaires complètes coïncident.
- **D** : deux opérateurs de réalisation peuvent avoir le même Gram global KKᵀ mais des Gram différents sur les blocs précoces/tardifs. La rotation orthogonale globale qui transporte un facteur en l'autre n'est pas nécessairement compatible avec la chronologie des moyens disponibles. Égalité de l'ellipsoïde terminal délié du temps ≠ égalité des possibilités de continuation après un préfixe à ressources fixées. Drapeau temporel et préparation commune font partie du contrat. L'obstruction porte sur la structure d'une réalisation et son groupe admissible, pas nécessairement sur le rang de la relation de traces. Dans l'exemple Möbius de D (projecteur de rang un), la question de relèvement *continu et global* d'un facteur monocolonne n'est pas non plus la codimension de C13.1, qui est point par point et purement linéaire ; le projecteur périodique peut conserver une classe de fibres sans section orientée globale.

Le mot « obstruction » est donc une catégorie de questions, pas une grandeur commune. On ne somme pas rang, différence de rigidité, holonomie et déficit énergétique. Un inventaire d'invariants n'est utile que si les transformations qui doivent les préserver sont spécifiées.

## 2. Un rapprochement démontrable : Gram de continuation après raccordement
On se limite à un contrat linéaire discret avec budget euclidien quadratique (variables normalisées ou métrique de coût explicitement transportée). Soit u une commande dans un espace euclidien U=U_p⊕V, préfixe exécuté p∈U_p et avenir v∈V, orthogonaux pour cette métrique. L'observation terminale y=K(p+v) et l'interface complète L(p+v)=ℓ. Budget total Γ, restant R=Γ−||p||²≥0. Nécessité de connaître p réellement préparé, non seulement son image Kp. On compare les systèmes à même Γ et même préfixe admissible. Aucun défaut d'information, dynamique additionnelle ni limitation autre que celle déclarée ; l'exécution est une question différente.

Noter L_V=L|V, r=ℓ−Lp. Si r∉im L_V, aucune continuation raccordée. Sinon le vecteur de norme minimale v₀∈V tel que L_V v₀=r est unique (inverse de L_V sur (ker L_V)^⊥, par Moore–Penrose en coordonnées orthonormales). Toute continuation exacte s'écrit v=v₀+w, w∈N=ker L_V. Parce que v₀⊥N,

    ||v||² = ||v₀||² + ||w||².

Si R<||v₀||², aucune solution sous budget (même si raccordement géométrique existe). Sinon l'ensemble exact des sorties terminales est

    Y_{p,L,R} = K(p+v₀) + K{w∈N : ||w||²≤R−||v₀||²}.

C'est une image affine de boule éventuellement dégénérée. Avec Π_N projecteur orthogonal sur N, son support dans direction a vaut exactement

    sup_{y∈Y} aᵀy =
       aᵀK(p+v₀) + sqrt[(R−||v₀||²) aᵀ K Π_N Kᵀ a].

**Preuve.** La paramétrisation affine et Pythagore donnent le domaine restant. Pour maximiser aᵀKw sur la boule de N, la fonctionnelle vaut (Π_N Kᵀa)·w ; Cauchy–Schwarz donne le supremum, atteint en direction Π_N Kᵀa quand non nulle, sinon constant. Ce résultat n'est pas une règle de décision causale sous incertitude ; il décrit les continuations après état/préparation identifiés, pour ce budget particulier.

Dans le cas R>||v₀||², la dimension affine de la continuation est rank(K|N). La perte de dimension par rapport à la continuation sans L est exactement C13.1 appliqué à S=V, P=K|V :

    rank(K|V)−rank(K|N) =
       rank(L|V)−rank(L|V∩ker K).

Ainsi C13.1 calcule la perte de dimension, D fournit le Gram et donc la forme de la continuation, le budget après raccordement dépend de ||v₀||², et le centre dépend de p+v₀. Même codimension et même dimension ne garantissent ni centre, ni forme, ni coût, ni faisabilité. Au bord R=||v₀||², l'ellipsoïde s'effondre en un singleton malgré un N de dimension positive. Sans linéarité ou norme quadratique, ce résultat ne vaut pas tel quel.

### Témoin exact réutilisant D
Deux opérateurs K_A et K_C (D/verify.py) :

    K_A = [[1,0,0],[0,1,0]],
    K_C = [[1,0,0],[0,0,1]].

Tous deux ont Gram global I₂. Préfixe p=(1/2,0,0), moyens tardifs V=span(e₃), coût déjà 1/4 unité normalisée, Γ=1. Sans raccord, A a continuation y=(1/2,0) et C y=(1/2,t), |t|≤√(3/4). Leurs Gram tardifs sont respectivement zéro et diag(0,1), comme D.

Ajouter la relation d'interface L u=u₃−u₁=0. Le résidu r=1/2 et v₀=(0,0,1/2), N=0 ; coût de raccord 1/4, réserve restante 1/2 inutilisable par un N de dimension nulle. Les deux continuations deviennent des singletons :
- A : y=(1/2,0).
- C : y=(1/2,1/2).

Même Gram global initial et même coût du raccord ; Gram tardifs *raccordés* tous deux nuls, mais centres différents. Perte de rang relative à chaque continuation initiale : A zéro, C un. Si l'interface impose à la place u₃=1, le coût minimal 1 est supérieur à R=3/4 : l'existence géométrique du relèvement n'assure pas l'existence de continuation sous budget.

Le témoin ne représente pas une expérience physique ou un dispositif matériel autonome ; les unités sont normalisées, aucune conversion en joules. C'est la qualification du contrat de réalisation/filtration/liaison, non une loi nouvelle du coût. Le calcul est exact par substitutions rationnelles.

## 3. Contrôle E1/E2/E3
- E1 du rapport root : factoriabilité de la manifestation déterministe m:R→E par l'abstraction p:R→A exactement si m est constante sur les fibres de p, sur p(R). Vrai. Il faut la condition de composabilité des relèvements distincte pour un morphisme de processus, que C13.1 précise pour la récupération des traces après projection linéaire ; le théorème du quotient de valeurs ne prouve ni l'admissibilité matérielle ni l'existence d'un raccord entre histoires.
- E2 : égalité des paramètres de Markov sur les premiers d1+d2 indices implique égalité sur tous par Cayley–Hamilton de la matrice bloc diagonale, sous hypothèse LTI finie, mêmes entrées/sorties étiquetées et préparations. Vrai. L'implication inverse nécessite la famille d'impulsions autorisée ou un ensemble de tests suffisamment riche ; le rapport root le précise. La condition n'est pas équivalente à l'égalité des Grams de D : ces derniers peuvent oublier les labels/ordre des canaux, tandis que l'égalité Markov impose l'égalité des réponses aux mêmes entrées étiquetées. Elle ne certifie aucune équivalence des états internes non observés, ressources ou contraintes supplémentaires. 
- E3 : identifier une cible linéaire depuis lectures conjointes si et seulement si leur intersection de noyaux est incluse dans noyau de cible. Vrai sur domaine vectoriel commun ; pour sous-ensembles ou contraintes, considérer les différences admissibles. Il faut de plus vérifier que les lectures jointes sont physiquement réalisables sous un contrat commun. Le résultat §2 donne une condition exacte de continuation raccordée **avec** coût du relèvement pour une famille de tests quadratiques. Nulle nécessité de redéfinir b.

Le rapprochement le plus robuste est donc un objet relatif comprenant **supports et contraintes effectives, centres, Grams par horizons et interfaces, budgets après raccord, fibres de réalisations**. Une description terminale seule peut être correcte mais non transportable aux nouveaux contrôles, mesures et préparations. Le calcul est une combinaison de projection orthogonale, rang-nullité, optimisation quadratique élémentaire et comportement linéaire, non une nouvelle physique. En résolvant les contraintes par un modèle classique avec information identique, les mêmes résultats sont obtenus ; seule une nouvelle conséquence discriminante peut relever ce verdict.

## 4. Complément A2 : continuation géométrique et section causale
A2 §3 formule la section adaptée sur les fibres d'information disponible et distingue une partition d'observation d'une trajectoire physiquement admissible. D décrit une restriction sur les *moyens temporels* disponibles (drapeau) ; A2 décrit une restriction sur les *scénarios distinguables avant action*. Ces restrictions peuvent coexister, mais l'une n'implique pas l'autre.

Dans le secteur linéaire à un pas, pour chaque scénario e d'une même fibre h(e)=z, une action future commune v∈V doit satisfaire A_e v=r_e (raccordement et cible sous ce scénario), et ||v||²≤R, avec un même budget restant et une même métrique déclarée. Empiler toutes les matrices et seconds membres :

    A_z = [A_{e1}; ...; A_{en}],
    r_z = [r_{e1}; ...; r_{en}].

L'intersection des ensembles d'A2 dans ce contrat est non vide exactement si r_z∈im A_z et ||A_z^† r_z||²≤R. Démonstration : l'action commune résout le système empilé, et le témoin de norme minimale de §2 est celui qui satisfait le budget si possible. Pour des budgets distincts on peut prendre leur minimum lorsque la métrique est commune et les actions/vecteurs mesurés identiques ; sinon contraintes quadratiques distinctes à conserver. Pour une exécution multistage, l'empilement s'effectue sur arbres de scénarios avec égalités explicites de non-anticipation (les actions de même fibre sont la même variable), sous coût/ressource par histoire, non budget global fictif qui additionnerait des scénarios mutuellement exclusifs. La logique d'A2 reste pertinente au-delà du secteur linéaire.

Témoin : deux scénarios indistinguables au moment de l'action, K_+=+1 et K_−=−1, cible y=1, v réel et v²≤1. Les Grams individuels valent tous deux 1, les enveloppes de sorties sont toutes deux [−1,1], chaque cible est réalisable avec énergie normalisée 1 ; les actions requises sont v=+1 et v=−1. La matrice empilée est (1,−1)^T, le second membre (1,1)^T n'appartient pas à son image. L'intersection des sorties marginales n'est pas l'image d'une action commune. Le résultat d'A2 sur la section et les limites du Gram terminal de D se rejoignent donc dans un test de solvabilité, sans être identiques.

A3 n'était pas disponible dans l'espace campagne au moment de cette confrontation ; ne pas attribuer à A3 une proposition non consultée. A2 et les calculs D effectivement lus suffisent aux résultats ci-dessus. Aucune prétention à nouveau principe causal : c'est la combinaison classique d'égalités de non-anticipation et d'un problème de norme minimale. 
