# Lot 3 — Recollement, holonomie et capacité visible : caractères relatifs aux observations et aux préparations

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Campagne 12. Maturation des candidats B (relèvements), G (recollement), A (composition typée), C (possibilités), et de leur confrontation avec D (contre-tests appariés) de la campagne 11. **Deux critères exacts d'obstruction et de relèvement sous un contrat de transports réversibles ; modèle général par relations lorsque l'inverse n'est pas disponible.** Aucun nouveau phénomène matériel, aucune grandeur universelle d'agencité ni agrégation des trois manifestations.

## 1. Problème scientifique et déplacement du niveau

Les campagnes 08–11 ont déjà établi que des holonomies affines distinctes peuvent n'avoir aucun point fixe commun ; B a donné un exemple d'holonomie cachée par une projection de la manifestation et une borne de longueur sous connexion particulière; G a décrit le cokernel et les sections, A les jointures et C la dépendance aux préparations et aux interventions. Nous ne répétons ni la condition linéaire de point fixe, ni la géométrie d'une boucle carrée, ni une généralité sur la projection.

La question est désormais **quand une obstruction au recollement réel disparaît exactement dans une observation quotient, et quelles préparations/observations sont suffisantes pour la refaire apparaître, sans nécessairement reconstruire toute la configuration**. Cela relie une holonomie potentiellement non commutative, la capacité de parcourir/reconfigurer les interfaces et le contrat expérimental. Le résultat doit distinguer l'existence d'une configuration globale matérielle, l'existence d'une apparence de configuration globale et la possibilité de détecter leur écart.

Les fondements FA01, FA02, FA20–26, FA29–32 sont appliqués : contraintes de physique et de frontière, distinction configuration et manifestation, transformations réalisables, contrats d'observation et équivalence conditionnelle, transport correct des coordonnées ; Is est support, Iint et Ipot sont des configurations pertinentes, Icaus la configuration agissante, Ieff sa manifestation. L'articulation des trois rôles sous Is se situe conceptuellement en amont d'Ieff. Nous ne postulons pas que cette articulation est une holonomie, une classe de cohomologie ou un degré de liberté. La capacité inclut des préparations et opérations disponibles, l'exercice est un chemin réellement réalisé, la manifestation sa projection, la mesure le contrat de connaissance. Une structure de transport réversible est seulement une classe de mécanismes admissibles.

Séquence effectivement employée : D10/D11 (géométrie qualitative et invariance de transport), D02/D15 (composition et découpage), D06/D04 (abstraction, réexamen de suffisance), D25 (inversion et visibilité), D23/D03 (limite de préparations et contre-exemples), avec ST03/ST04/ST08/ST09/ST10/ST11/ST12/ST13/ST15/ST16/ST18 et S03/S09/S11/S12/S15/S17/S18/S21/S24/S26. F11, F13, F30, F35 inspirent les problèmes d'interconnexion, reconfiguration et modes cachés. Références de continuité : [08](https://github.com/Gilbert243/AgencityLab/tree/516721662ebb08ec48f09797188e14e5cb0956fc/research/structuration-dynamique/campagnes/2027-01-01-maturation-territoires-08), [09](https://github.com/Gilbert243/AgencityLab/commit/8189371b76c78bbb6fb4c4649e4d83672e283b61), [10](https://github.com/Gilbert243/AgencityLab/commit/4d0d9bf11e646eb206b595c287727d6c2b36adba), carnets 11-B,G,A,C relus et préservés.

## 2. Structure réduite : transport homogène, holonomie, observations et préparations

Soit un graphe fini connexe Γ, racine o, et un groupe G d'orientations, de relabelings ou de transformations de fibre. Cette notation G désigne ici le groupe, pas le carnet G. Pour chaque sommet v, l'espace de configuration est un G-torseur (action libre transitive). Choisissons des références identifiant les fibres à G, et pour une arête orientée u→v un transport g_e∈G agissant à gauche :

    x_v = g_e x_u.

L'arête inverse mathématique porte g_e^{-1}. Ceci décrit des contraintes de transport; l'inverse est un outil de calcul de section, **pas** une permission physique de parcourir les arêtes dans les deux sens. Les transports doivent être justifiés par les lois de l'interface : alignement de repères, rotation de modes, permutation de canaux matériels sous conditions, etc. Aucun mélange de grandeurs incompatibles n'est permis.

Choisir un arbre couvrant. Écrivons t_v le transport ordonné de la racine vers v, t_o=1. Toute section compatible sur l'arbre est x_v=t_v x_o. Pour les arêtes hors arbre, les contraintes restantes sont

    h_e x_o = x_o,    h_e = t_v^{-1} g_e t_u.

Le sous-groupe H_Γ engendré par ces h_e est l'holonomie de tout le graphe pour cette famille de transports. Son action peut être non commutative; aucun produit ne peut être réordonné. Le choix de racine transporte H_Γ par conjugaison. Le choix d'arbre donne des générateurs différents mais le même groupe des transports le long des mots fermés à la racine : les trajets sur arbre peuvent être insérés entre les arêtes de tout mot et se simplifier par inverses. Cette construction est une spécialisation de la compatibilité G de 11 à une géométrie homogène, permettant des critères plus précis de visibilité.

## 3. Théorème 1 — obstruction réelle, obstruction observée et domaine admissible

Une observation homogène conserve la classe xK dans G/K, pour un sous-groupe K de G. Les classes sont les classes à gauche xK (multiplication à gauche par le transport), et K représente les transformations de droite invisibles **dans ce contrat d'observation**, pas nécessairement des jauges physiques. Les ports d'observation sont transportés de manière cohérente avec les fibres. Le quotient est équivariant : π(gx)=gπ(x). Une observation arbitraire n'a pas cette propriété.

### a. Section complète et section observée

Sans autre contrainte, une section complète existe si et seulement si H_Γ={1}, parce que le transport par action libre impose h x_o=x_o donc h=1. Une section observée dans G/K existe si et seulement si

    ∃x∈G : H_Γ ⊆ x K x^{-1}.

**Preuve.** Sur l'arbre, l'état observé est t_v(xK). Les autres arêtes imposent h_e xK=xK. Cette égalité équivaut à x^{-1}h_e x∈K ; K étant un sous-groupe, cela vaut pour tous les générateurs exactement lorsque cela vaut pour H_Γ. Dans le torseur complet, le stabilisateur de x est trivial. 

La conclusion n'est donc pas « une holonomie non triviale est toujours observable » : un sous-groupe de transformations non triviales peut être invisible sur certaines classes. L'obstruction observée peut dépendre du point de préparation x. On ne doit pas remplacer la condition de conjugaison par l'inclusion H_Γ⊆K sans préciser le repère initial.

### b. Préparations et gardes de réalisation

Pour des contraintes de configuration P_v⊂G aux sommets, leur recollement sur l'arbre réclame

    P=∩_v t_v^{-1}P_v.

Inclure dans P les gardes d'arête et états de réserve **si leur satisfaction est déterminée par cette préparation**. Alors la section complète admissible existe si et seulement si H_Γ={1} et P≠∅. Une section observée qui provient d'une préparation compatible sur l'arbre existe si et seulement si

    ∃x∈P : H_Γ⊆xKx^{-1}.

Ces conditions sont nécessaires et suffisantes **pour les contraintes de configuration et gardes déjà encodées**, pas pour une évolution physique qui n'est pas dans le modèle. Si un transport consomme une réserve, le graphe doit porter aussi son état ; si cela détruit la structure de torseur, on sort de ce théorème.

Objection importante à la réduction autonome des gardes : le modèle ne doit pas remplacer π(P)=π(∩_v t_v^{-1}P_v) par ∩_vπ(t_v^{-1}P_v) sans justification. L'inclusion de gauche vers la droite est vraie, l'autre peut être fausse. Dans une classe xK, différentes contraintes peuvent être satisfaites par des préparations différentes sans témoin commun. C'est précisément l'obstruction relationnelle d'A, désormais située dans la fibre où une holonomie peut déjà être invisible.

Témoin : arbre avec deux sommets, transport identité, G=S₃, K={1,(23)}. Les deux gardes imposent respectivement x=1 et x=(23). Leurs images réduites sont la même classe K, et H_Γ est trivial, donc le quotient naïf annonce un recollement. Mais P est vide. Le défaut est **de préparation commune, non d'holonomie**. Il est invisible si la seule observation est l'étiquette 1 fixée par K.

### c. Plusieurs observations sur une même réalisation

Pour des sous-groupes K₁,…,K_l, des observations simultanées xK_i ne sont pas une liste de mesures indépendantes. L'application

    G/(∩K_i) → ∏_i G/K_i,    x(∩K_i) ↦ (xK_i)_i

est injective et équivariante. Son image est l'orbite diagonale de la préparation commune. Preuve : les images égales imposent x^{-1}y∈K_i pour tout i ; réciproquement leur intersection suffit. La projection complète se réduit donc au sous-groupe K_* =∩K_i **si les observations concernent bien la même configuration** ; toutes les tuples du produit ne sont pas nécessairement accessibles. Dans la condition a, remplacer K par K_* ; dans la condition b, respecter P. Cela précise mathématiquement pourquoi la juxtaposition d'observations nominales ou de réponses marginales ne suffit pas à démontrer un contraste commun. 

Exemple : deux capteurs de labels distincts d'une permutation de trois éléments. Chacun peut observer 1 isolément, mais deux labels distincts du même cadre ne peuvent simultanément être envoyés vers 1. La composition du contrat de lecture n'est pas le produit de toutes valeurs locales admises. Un test réellement apparié ou une preuve de préparation commune est indispensable.

## 4. Théorème 2 — quelles préparations permettent de détecter un transport caché ?

Le théorème précédent demande une section. Le problème expérimental inverse est différent : un transport fermé τ, inconnu mais dans une famille physique déclarée L⊂G, peut-il être distingué de l'identité par des boucles effectivement réalisables sur plusieurs préparations ? L peut être un ensemble (et non un sous-groupe) parce que le temps, les ressources et l'irréversibilité restreignent la réalisation. Pour un point de départ p, on mesure avant/après pK et τpK. La fermeture visible est exactement τ∈pKp^{-1}. Pour une famille finie de préparations P_test, l'ensemble des éléments non détectés est donc exactement

    L ∩ ∩_{p∈P_test} pKp^{-1}.

**Corollaire.** Le test certifie que τ est l'identité (parmi L) si et seulement si cet ensemble est inclus dans {1}; si 1∈L, égalité avec {1}. Si L=G et si toutes préparations sont autorisées, trouver un nombre minimal de préparations revient à trouver une base de l'action de G sur G/K. Cela est une notion classique de théorie des groupes de permutations, pas une mesure physique nouvelle. Sous préparations permises P_phys, un certificat existe seulement si L∩(∩_{p∈P_phys}pKp^{-1}) ne contient aucun élément non trivial. En ensemble infini, l'égalité de l'intersection totale ne garantit pas une famille **finie** suffisante sans hypothèse supplémentaire. Pour un groupe fini, sélectionner un témoin pour chaque élément non trivial restant donne un test fini. Si toutes préparations partagent le même stabilisateur (par exemple K normal), répéter le même type de mesure ne rend pas un élément de K visible.

**Hypothèses physiques centrales :**
- Le même transport τ, ou la même loi d'intervention sur la classe de mécanismes, doit être réutilisé sur les diverses préparations. Si préparer p modifie le transducteur et donc τ, les intersections ci-dessus ne s'appliquent pas comme test d'une quantité fixe.
- Chaque couple (p, opération testée) doit être physiquement admissible, et la préparation initiale réellement restaurée ou reproductible. Si la réalisation épuise une réserve ou modifie une phase, prendre cet état en compte. Il ne suffit pas de multiplier des opérateurs autorisés séparément avec des configurations incompatibles.
- P_test dépend du budget, du temps et de ce que l'observateur peut contrôler. La taille minimale d'une base n'est pas un coût matériel minimal. L'égalité des réponses sous tous mots physiques autorisés est le contrat comportemental de C, différent de l'identification d'un τ fixe. Si chaque opération a son ensemble propre de préparations, il faut utiliser les intersections relatives à chaque opération.
- Observer τpK≠pK démontre une transformation visible du système dans le contrat, non une cause autonome ou un degré d'agencité. L'absence de changement d'observation ne démontre pas l'identité du transport, ni une absence de structuration. Si K contient une vraie liberté de jauge physique, et non une manifestation perdue, l'identité recherchée doit déjà être formulée modulo cette jauge; ne pas déclarer un phénomène matériel caché qui n'est qu'une redescription.

Ces théorèmes relient B et G (transports et recollements), A (clé commune de témoins), C (préparations, tests accessibles et horizon). Ils ne les fusionnent pas en un objet universel : l'obstruction algébrique, la décision d'identification et la réalisabilité temporelle demeurent distinctes.

## 5. Témoins non commutatifs et conséquences réfutables

### 5.1 Groupe S₃ : obstruction cachée, obstruction révélée et préparation commune

Considérons un graphe de deux cycles avec un bouquet ou, équivalemment, transports d'arbre identité et holonomies h₁,h₂ sur les arêtes indépendantes. G=S₃ agit naturellement sur trois labels ; K est le stabilisateur de 1 (ordre 2). Sur la fibre complète, x est une permutation (cadre de trois labels). Sur la fibre observée, on distingue seulement l'image d'un label. 

- H_Γ engendré par (23) : H_Γ non trivial, aucune section complète, mais la classe représentant le label 1 est fixe. La fermeture est invisible pour ce canal.
- H_Γ engendré par (12) et (23) : les deux permutations ne commutent pas ; chacune possède un point fixe, respectivement 3 et 1. Pourtant aucun point de l'ensemble de trois labels n'est fixe pour les deux. Le groupe engendré est S₃ et **même le recollement observé est impossible**, bien que chaque contrainte cyclique soit individuellement compatible après réduction. C'est une différence vis-à-vis d'un seul bilan d'énergie ou d'une moyenne de mesures de cycle; l'intersection des contextes de fixation est vide.
- Un test sur un seul label laisse toujours une permutation non triviale invisible : échanger les deux autres. Observer deux labels distincts de la même permutation (ou deux préparations qui transportent effectivement le label observable vers ces deux positions distinctes tout en gardant τ fixe) garantit τ=1 si les deux observent la fermeture. Taille minimale exacte : 2. Si seul le label 1 est accessible, la transposition (23) ne devient jamais visible en répétant le test.
- Observer l'image des deux labels en expériences séparées sans preuve d'un même τ ne donne pas le certificat : τ_1=(23) fixe 1 et τ_2=(13) fixe 2, chacune non triviale. Cela exemplifie la distinction entre une pluralité de lectures et leur appariement.

Les théorèmes impliquent, dans un dispositif de commutation à trois canaux effectivement étiquetés avec transformations de permutation reproductibles, la nécessité conditionnelle de deux distinctions de préparation pour certifier la fermeture complète face à toutes permutations admissibles. C'est réfutable par une observation qui identifie la permutation entière en un seul test de trois labels (contrat modifié, pas contradiction), ou si les opérations physiquement disponibles forment un sous-ensemble qui exclut déjà toutes permutations cachées par un seul label. Aucun dispositif matériel n'a été testé.

### 5.2 SO(3) : géométrie et réduction du cadre

Un repère rigide orienté appartient à SO(3), observation d'une seule direction unitaire dans S²=SO(3)/SO(2). Le stabilisateur est le groupe des rotations autour de cet axe. Une rotation non triviale de cette fibre ne change pas la direction observée. Deux directions non colinéaires du même repère fixées après un même transport certifient l'identité d'une rotation propre : elles fixent aussi leur produit vectoriel, ce qui donne trois vecteurs indépendants. Deux directions parallèles ne donnent pas ce certificat. Une rotation impropre n'appartient pas au groupe SO(3), elle serait un autre contrat.

Pour un cadre de rotation possédant deux boucles donnant des rotations de π/2 autour des axes x et z, chaque boucle fixe un axe; aucun vecteur unitaire commun n'est fixé par les deux. Les matrices ne commutent pas. Les deux cycles peuvent donc admettre séparément une orientation observable fixe sans section observée commune. La holonomie d'un corps à connexion mécanique peut produire un transport de cadre ; cependant les manipulations permettant ces rotations, leurs ressources et leurs conditions de préparation ne sont pas démontrées pour un système particulier. Le résultat décrit un test géométrique, pas une mesure de l'agencité mécanique.

Le calcul est distinct de l'holonomie abélienne d'une boucle dans B11 : ici l'orientation des sous-groupes invisibles et leur intersection deviennent la condition de visibilité, et l'ordre de composition importe. Il ne s'étend pas sans précaution aux flots irréversibles.

## 6. Hors du contrat de groupe : relationnel plutôt qu'une holonomie imposée

Pour un graphe d'interfaces portant des relations R_e⊂V_u×V_v, non inversibles ou multivoques, la section globale est la jointure des relations avant projection, comme dans A. Les gardes de préparation doivent partager les vrais états, ressources et variables de jonction. L'intersection des stabilisateurs n'est plus définie si l'opération n'a pas d'action inversible; utiliser le profil C de continuation et les relations de compensation réellement disponibles. Un quotient O est compositionnel si la réduction conserve les témoins nécessaires à chaque relation et aux opérations suivantes ; une condition suffisante est le relèvement pour tout état d'une fibre de chaque transition abstraite annoncée avec les mêmes ports et gardes, comme établi en 09. Les problèmes d'atteinte avec consommation, de dissipation et d'étiquettes de contexte ne se résolvent pas par inversion mathématique d'une relation.

Ce garde-fou est essentiel dans les sept territoires : la structure commune proposée est une distinction entre **transports cohérents sur une fibre, visibilité du transport, véritable préparation commune et relèvement physique**. Il ne s'agit pas de forcer toute dynamique dans une géométrie de groupe. Les candidats B,G,A,C peuvent résoudre des problèmes différents; le théorème classe seulement leurs points de recouvrement exacts.

## 7. Particularisations aux sept territoires

| Territoire | Structure particulière et test induit | Réserve de réalisation |
|---|---|---|
| M | Repères mécaniques et transport SO(3) ; une direction peut cacher rotation autour de cet axe, deux directions non colinéaires certifient fermeture du repère sous même transport. | Le lien entre holonomie et dynamique doit être dérivé d'une connexion mécanique et des contraintes; période ou retournement physique et coût ne suivent pas d'un algèbre de cadres. |
| Th | Canaux de contact étiquetés et configurations de commutation; une permutation de configuration de ports peut être invisible si seul un inventaire total est lu. Le test de labels est applicable à l'architecture de permutation si son transport est physiquement réversible. | Les échanges thermiques dissipatifs et les évolutions de températures ne sont pas des actions de groupe; utiliser T02 (coupures, relèvement, ordre des contacts). Ne pas invoquer l'inverse mathématique pour restaurer entropie ou réserves. |
| EM | Transport cohérent de modes/polarisations par matrices unitaires dans une classe sans pertes, fréquence et bases fixées. Un seul vecteur/polarisation peut laisser un stabilisateur non trivial ; observation de phases relatives et de plusieurs modes peut distinguer une modification de transfert. | Un théorème de propagation Maxwell complet ne résulte pas d'un groupe réduit; pertes, résonances, amplitudes évanescentes, couple phase-gauge et contraintes de frontière requis. La phase globale physique vs convention doit être spécifiée. |
| MT | Cadre d'orientation d'une structure thermoélastique et étiquettes de déformations; une mesure thermique scalaire isotrope peut ne pas voir une rotation matérielle, alors qu'une mesure mécanique directionnelle conjointe la révèle. | Le capteur thermique peut être passif mais les réponses mécaniques/thermiques dépendent du matériau, interfaces et contraintes. La rotation des coordonnées seule n'est pas une réorganisation matérielle. |
| ME | T05-10 : permutation matérielle de deux branches identiques ; S,N invariants pour tension commune, groupe S₂ invisible; une observation étiquetée ou opération sélective détruit cette équivalence. Le stabilisateur de l'observation doit être recalculé sous nouvelle famille de ports. | Les permutations n'opèrent pas la totalité des dynamiques RC; ce sont des symétries conditionnelles des réalisations ou des reconfigurations physiquement justifiées. Les nouvelles terminaisons peuvent modifier les mécanismes. |
| Th–EM | Canaux thermoélectriques marqués : un total de courant ou de chaleur peut conserver une symétrie de permutation; mesure par branche ou nouvelle frontière peut réduire le stabilisateur. Les bilans d'interface et cycles thermomoteurs de T06 restent des contraintes indépendantes. | Un groupe de relabeling transporte toutes les constitutives ; permuter des matériaux ou contacts réellement non identiques est une autre architecture. Entropie et dissipation empêchent l'assimilation à une holonomie réversible universelle. |
| Triple | T07-10 et T05–T07: permutations/mélanges de modes électriques compatibles avec mesure d'énergie totale mais invisibles sous quotient; une nouvelle connexion mécanique ou un transfert thermique sélectif peut rendre visible l'étiquette. Une famille de lectures simultanées doit être appariée. | Le critère de groupe est valide seulement dans la classe de transformations effectivement disponibles avec ports et constitutives transportés, pas sur les relaxations de R(T) variables ni les ressources consommées. Le relèvement par relations et la fermeture des moments démontrés en 10 sont distincts. |

Le tableau ne prétend pas produire sept géométries d'agencité. Il transporte une même **question de visibilité des transformations** vers des mécanismes particuliers, avec des cas où le formalisme de groupe est inapproprié. Les trois manifestations effectives restent séparées et chacune peut ne retenir qu'une projection de la réalité du système.

## 8. Vérification, antériorités, portée et décision

Le script [verify.py](verify.py) énumère exactement toutes les paires ordonnées d'holonomies dans S₃ (36), toutes les classes observées et préparations complètes, compare le test d'inclusion de groupes avec le test direct de point fixe, vérifie les tailles minimales de bases sur tous sous-ensembles de labels, le défaut de recollement des gardes, la compatibilité du quotient diagonal et le témoin non-commutatif SO(3). Les démonstrations ne reposent pas sur ces énumérations. Aucune expérimentation matérielle.

Antériorités primaires consultées au niveau résumés/textes indexés :
- Hansen & Ghrist, 2019, [Toward a Spectral Theory of Cellular Sheaves](https://doi.org/10.1007/s41468-019-00038-7) : structures de sections et compatibilité de recollement, antériorité de G.
- Singer, 2011, [Angular synchronization by eigenvectors and semidefinite programming](https://www.sciencedirect.com/science/article/pii/S1063520310000205), [texte auteur](https://www2.stat.duke.edu/~mukee002/Group%20actions/Angular%20Synchronization%20by%20Eigenvectors%20and%20Semidefinite%20Programming%20copy.pdf) : intégration cohérente de transports sur graphes et problèmes de synchronisation. Les critères de cycle sont classiques, pas une première.
- Burness, 2018, [On base sizes for almost simple primitive groups](https://doi.org/10.1016/j.jalgebra.2018.08.032) : taille de base comme stabilisateur ponctuel trivial, et Bailey/Cameron, [On base sizes for symmetric groups](https://academic.oup.com/blms/article-abstract/43/2/386/758857). Le théorème 2 reformule cette structure connue sous contrat de visibilité de transports; il n'améliore pas la théorie des bases.
- Montgomery, [Optimal Control and Gauge Theory, The Gauge-theoretic Cat](https://peopleweb.prd.web.aws.ucsc.edu/~rmont/papers/Montgomery1993.pdf), passage sur connexion mécanique et transport de repère ; la phase de retour géométrique est un acquis. Aucun dispositif de rotation nouveau certifié.
- Willems et Baez–Fong, références de A11, assurent les comparateurs pour le cas relationnel ; l'équivalence comportementale et les contraintes de préparation de C11 demeurent nécessaires hors du contrat des groupes.

**Verdict.** Le résultat de conjugaison H_Γ⊆xKx⁻¹ et le test d'intersection de stabilisateurs sous préparations fournissent un critère explicite de visibilité d'obstruction, plus nuancé que la seule existence d'une section, le cokernel linéaire ou une norme d'holonomie. Le contre-exemple où une observation est cohérente malgré une holonomie réelle non triviale, le contre-exemple de gardes incompatibles malgré holonomie triviale et le test minimal de deux labels sont démontrés. Leur amplitude scientifique est mathématique et conditionnelle, largement classique ; aucun théorème international inédit ni propriété d'agencité indépendante n'est établi.

La piste féconde serait de trouver une famille physique de mécanismes dont les transformations réellement disponibles et les gardes ne sont pas connues a priori, établir un certificat de fermeture robuste et comparer ses coûts complets aux méthodes de synchronisation, identification, calcul des bases et contrôle. Un gain d'observation ou de prédiction est exigé ; si ces méthodes fournissent déjà le même résultat au même coût, conserver seulement le patrimoine mathématique. L'agencité ne doit pas être identifiée au groupe, à son holonomie, à la taille d'une base, au cokernel ni à une somme des manifestations. La distinction des cinq rôles et entre exercice, possibilité et estimation demeure intacte.
