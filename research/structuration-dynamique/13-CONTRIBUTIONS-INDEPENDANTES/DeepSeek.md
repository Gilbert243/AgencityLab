DeepSeek

Contribution indépendante au programme de recherche fondamentale sur la structuration dynamique des systèmes

Direction scientifique : Ir Gilbert BEMWIZ

---

1. Analyse critique du programme

Le programme identifie un phénomène réel et transversal : la capacité de certains systèmes à modifier les mécanismes qui déterminent leur propre évolution, par opposition aux systèmes dont la dynamique est entièrement fixée par des conditions initiales et des forçages externes. La distinction entre le chariot et le robot est juste, mais elle doit être maniée avec prudence : tous les systèmes obéissent aux lois physiques, et la « structuration » n’est pas une propriété mystérieuse qui s’ajouterait aux lois. Elle est une propriété relationnelle entre un système, ses mécanismes de transformation et l’espace de ses trajectoires possibles.

Force principale du programme : il refuse de réduire la structuration à l’intelligence, à l’autonomie ou à la conscience, et il accepte que des systèmes non vivants (pendule entretenu, matériau à mémoire, réseau résistif ajustable) participent à la structuration de leur dynamique. C’est une position scientifique solide, qui évite à la fois le mentalisme et le réductionnisme étroit.

Faiblesse principale : la notion de « structuration dynamique » reste trop compréhensive. Elle peut désigner des phénomènes très différents : (a) la modification des paramètres d’une dynamique fixée (un robot qui ajuste ses gains) ; (b) la modification de la structure de la dynamique elle-même (un système qui change le nombre ou la nature de ses degrés de liberté) ; (c) la modification des mécanismes qui permettent la modification (un système qui change ses propres règles d’apprentissage). Ces trois niveaux ne sont pas équivalents, et les confondre risque de produire des analogies séduisantes mais vides. Le programme gagnerait à distinguer explicitement ces niveaux et à chercher, pour chacun, des critères de détermination et des limites propres.

Angle mort : le programme parle de « systèmes » sans préciser ce qui compte comme un système et où s’arrête sa frontière. Un robot est un système ; mais l’environnement avec lequel il interagit ? Le concepteur qui a écrit son programme ? La chaîne de fabrication qui a produit ses composants ? La structuration dynamique est toujours relative à une décomposition du monde en système et environnement. Cette relativité n’est pas un défaut, mais elle doit être explicitée et contrôlée dans les investigations futures.

---

2. Registre enrichi des démarches intellectuelles

Le registre initial (Newton, Maxwell, Planck, Einstein, Bohr, Shannon, Feynman, Prigogine, Faraday, Poincaré) est solide. J’ajoute cinq démarches qui ne sont pas de simples variantes terminologiques, mais des opérations intellectuelles distinctes, avec des références vérifiables.

2.1. La démarche de changement de niveau de description (inspiration : la physique statistique et la théorie de la renormalisation)

Nature : au lieu de chercher une loi unique au niveau microscopique, on cherche comment les régularités macroscopiques émergent de l’agrégation de micro-mécanismes, et quelles informations sont perdues dans le passage d’un niveau à l’autre. L’opération consiste à définir une coarse-graining et à étudier la dynamique effective du niveau grossier.

Distinction : ce n’est pas la démarche de Prigogine (qui porte sur l’émergence d’ordre hors équilibre) ni celle de Shannon (qui abstrait l’information de son substrat). C’est une démarche multi-échelle qui accepte que le macroscopique ait une causalité propre, irréductible au microscopique. La littérature récente sur la causal emergence formalise cette idée : le niveau macroscopique peut avoir une efficacité informationnelle supérieure à celle du niveau microscopique, ce qui contredit un réductionnisme naïf.

Transposition au programme : pour chaque phénomène de structuration dynamique, se demander à quel niveau la structuration est définie (paramètres, topologie, règles d’apprentissage), et si un changement de niveau révèle une propriété nouvelle (par exemple, une capacité fonctionnelle qui n’existe qu’au niveau du collectif, pas au niveau des composants).

Limites : la coarse-graining n’est pas unique ; le choix du niveau « pertinent » peut être arbitraire. La démarche exige des critères de pertinence (efficacité informationnelle, stabilité, invariance) pour éviter la multiplication des descriptions.

Références : les travaux sur la causal emergence (Rosas et al., PNAS 2024 ; Zenodo 2026) fournissent un cadre formel pour quantifier l’émergence causale dans les systèmes stochastiques continus.

2.2. La démarche de dualité (inspiration : la dualité onde-corpuscule, la dualité par programmes, la dualité en optimisation)

Nature : au lieu de décrire un phénomène dans un seul registre, on construit un registre dual dans lequel le même phénomène apparaît sous une forme différente, et où certaines propriétés difficiles dans un registre deviennent simples dans l’autre. L’opération consiste à chercher la transformation qui relie les deux registres et à exploiter les deux pour comprendre.

Distinction : ce n’est pas la complémentarité de Bohr (qui porte sur des descriptions mutuellement exclusives mais conjointement nécessaires). C’est une équivalence entre deux descriptions, pas une exclusivité. En optimisation, la dualité de Lagrange transforme un problème sous contraintes en un problème sans contraintes, avec un prix (les multiplicateurs) qui a une interprétation physique (potentiels chimiques, contraintes actives).

Transposition au programme : pour un système qui structure sa dynamique, chercher un registre dual où la « structuration » se traduit par une contrainte (par exemple, une borne sur les ressources, une conservation, une topologie fixée) plutôt que par un mécanisme explicite. Le registre dual peut révéler des invariants ou des limites invisibles dans le registre primaire.

Limites : la dualité n’est pas toujours disponible ; son existence est un résultat à démontrer, pas une hypothèse de départ.

Références : la dualité en optimisation est classique (Boyd & Vandenberghe, Convex Optimization, 2004) ; la dualité en physique des systèmes dynamiques est moins formalisée, mais la dualité entre commande et estimation (filtre de Kalman, dualité de Kalman) est un exemple établi.

2.3. La démarche de décomposition en modes (inspiration : l’analyse spectrale, les modes normaux, la décomposition en valeurs singulières)

Nature : au lieu de décrire la dynamique d’un système dans l’espace des états bruts, on la projette sur une base de modes (modes propres, modes normaux, modes de Koopman) dans laquelle la dynamique est diagonalisée ou simplifiée. L’opération consiste à identifier les modes pertinents, à mesurer leur couplage, et à étudier comment la structuration modifie le spectre des modes.

Distinction : ce n’est pas la démarche de Poincaré (qui cherche des invariants qualitatifs). C’est une linéarisation ou une décomposition qui rend la dynamique calculable dans une base adaptée. La décomposition de Koopman généralise l’analyse spectrale aux systèmes non linéaires en construisant un opérateur linéaire dans un espace de fonctions observables.

Transposition au programme : pour un système qui modifie ses mécanismes, étudier comment la structuration modifie le spectre des modes (apparition de modes lents, disparition de modes rapides, couplage de modes). La mémoire d’un système peut être interprétée comme la persistance de modes lents ; la capacité comme la présence de modes fonctionnels accessibles.

Limites : la décomposition de Koopman est coûteuse en grande dimension ; le choix des observables est arbitraire ; l’interprétation physique des modes n’est pas toujours claire.

Références : Mezić (2005, Nonlinear Dynamics) pour la décomposition de Koopman ; les travaux récents sur MetaKoopman (NeurIPS 2026) pour l’apprentissage de méta-modèles de Koopman sous changements de dynamique.

2.4. La démarche de reconstruction par le mécanisme élémentaire (inspiration : la démarche de Feynman, mais systématisée)

Nature : au lieu de partir des équations phénoménologiques, on reconstruit le phénomène à partir d’un mécanisme élémentaire (une interaction, une règle locale, un couplage) et on vérifie que le comportement collectif émerge de ce mécanisme. L’opération consiste à isoler le mécanisme minimal, à simuler ou calculer son effet, et à comparer avec le phénomène observé.

Distinction : Feynman insistait sur la reconstruction à partir de mécanismes élémentaires ; ici, l’accent est mis sur la vérification que le mécanisme est nécessaire et suffisant pour le phénomène. C’est une démarche réductionniste mais contrôlée : elle ne prétend pas que tout est réductible, elle cherche quel mécanisme élémentaire suffit pour quel phénomène.

Transposition au programme : pour chaque phénomène de structuration dynamique, chercher le mécanisme élémentaire minimal qui le produit (par exemple, une règle de seuillage locale pour la partition fonctionnelle, une non-linéarité pour la mémoire élastique). Si le mécanisme minimal est identifié, le phénomène devient explicable et prédictible dans cette classe de systèmes.

Limites : le mécanisme minimal peut être multiple (plusieurs mécanismes produisent le même phénomène) ; la suffisance n’est pas toujours démontrable analytiquement.

Références : la littérature sur les réseaux physiques apprenants (Stern et al., 2020 ; Dangol, 2026) est un exemple de cette démarche : la non-linéarité est identifiée comme mécanisme nécessaire de la mémoire élastique.

2.5. La démarche de recherche des symétries et des brisures de symétrie (inspiration : Noether, la physique des transitions de phase)

Nature : au lieu de décrire un phénomène par ses détails, on cherche les symétries qu’il possède et les brisures de ces symétries qui produisent des comportements nouveaux. L’opération consiste à identifier le groupe de symétrie du système, à étudier les modes de brisure, et à relier les brisures aux propriétés émergentes (ordres, phases, capacités).

Distinction : ce n’est pas la démarche de Poincaré (invariants qualitatifs) ni celle de Prigogine (structures dissipatives). C’est une démarche algébrique : les symétries sont des transformations qui laissent le système invariant, et les brisures sont des sélections d’un sous-ensemble de configurations.

Transposition au programme : pour un système qui structure sa dynamique, chercher si la structuration correspond à une brisure de symétrie (par exemple, la sélection d’une configuration parmi un ensemble équivalent). La mémoire peut être interprétée comme la persistance d’une brisure de symétrie ; la restauration comme le rétablissement de la symétrie ou la sélection d’une nouvelle brisure.

Limites : la notion de symétrie est dépendante du niveau de description ; les brisures peuvent être spontanées (sans mécanisme explicite) ou induites (par un forçage).

Références : la théorie de Landau des transitions de phase (Landau & Lifshitz, Statistical Physics) est le cadre classique ; les travaux sur les symétries émergentes dans les systèmes complexes (Anderson, 1972, Science) fournissent une perspective plus large.

---

3. Registre enrichi des soupçons scientifiques

Les soupçons S01–S14 sont pertinents. J’en ajoute six, en distinguant soigneusement ce qui est établi, ce qui est plausible et ce qui est conjectural.

S15 — La mémoire d’un système n’est pas une quantité de bits, mais une propriété topologique de l’espace des états accessibles

Formulation : la capacité d’un système à conserver une information fonctionnelle dépend moins de la quantité d’information stockée que de la structure de l’espace des états accessibles (connectivité, cycles, modes lents). Deux systèmes avec la même quantité de mémoire peuvent avoir des capacités de rétention très différentes si leurs espaces d’états ont des topologies différentes.

Origine : les travaux sur les réseaux physiques apprenants montrent que la mémoire dépend des éléments non entraînables et de la structure sectorielle, pas de la conservation d’un invariant scalaire (Dangol, 2026b). Les directions aveugles (Nguyen & Vu, 2026) montrent que l’espace des changements fonctionnellement neutres est topologique (forêts couvrantes).

Phénomènes motivants : réseaux résistifs à mémoire sectorielle ; mémoire de forme dans les matériaux ; mémoire épigénétique dans les systèmes biologiques.

Ce que les connaissances actuelles expliquent : la mémoire comme état métastable (Prigogine) ; la mémoire comme attracteur (dynamique des systèmes) ; la mémoire comme trace (matériaux à mémoire de forme).

Ce que l’approfondissement pourrait apporter : un critère topologique de la capacité de rétention, indépendant du substrat. Une borne sur la mémoire nécessaire en fonction de la topologie de l’espace des états.

Raisons de douter : la topologie de l’espace des états est difficile à définir pour les systèmes continus ; la mémoire peut dépendre de détails qui ne sont pas topologiques (cinétique, bruit).

S16 — La structuration dynamique est relative à une décomposition système/environnement, et cette relativité est mesurable

Formulation : la capacité d’un système à structurer sa dynamique n’est pas une propriété intrinsèque du système, mais une propriété relationnelle qui dépend de la frontière choisie entre le système et son environnement. Deux décompositions différentes du même monde physique peuvent attribuer la « structuration » à des entités différentes. Cette relativité n’est pas un défaut : elle est quantifiable par des mesures d’information causale (efficacité informationnelle, empowerment).

Origine : la causal emergence montre que le niveau macroscopique peut avoir une efficacité causale supérieure au microscopique, ce qui dépend de la coarse-graining choisie. L’empowerment (Abel et al., 2025) mesure la capacité d’un agent à influencer ses observations futures, ce qui est relatif à la frontière agent/environnement.

Phénomènes motivants : robots dont la « structure » inclut l’environnement (morphological computation) ; systèmes biologiques dont la frontière est perméable (métabolisme, symbiose) ; systèmes sociaux où la « structuration » est distribuée entre agents.

Ce que l’approfondissement pourrait apporter : une théorie de la décomposition qui prédit, pour un monde physique donné, quelles frontières produisent les propriétés de structuration les plus saillantes. Une mesure de la « quantité de structuration » attribuable à un système, indépendante de la frontière.

Raisons de douter : la décomposition peut être arbitraire ; la mesure de l’efficacité causale est coûteuse et dépendante du modèle.

S17 — La restauration fonctionnelle est plus facile que la restauration structurelle lorsque le système dispose de redondance fonctionnelle, mais cette facilité a un coût en ressources de reconfiguration

Formulation : un système peut restaurer une fonction sans restaurer sa structure initiale, si des chemins fonctionnels alternatifs existent. Mais cette substitution consomme des ressources de reconfiguration (connexions, énergie, temps) qui ne sont pas disponibles pour d’autres fonctions. Il y a un compromis entre restaurabilité et disponibilité des ressources.

Origine : la robotique modulaire (Qi et al., 2024) montre que la restauration fonctionnelle utilise les ressources restantes ; la robustesse récupérable (Liebchen et al., 2009) formalise la récupération sous scénarios probabilistes ; la tension plasticité-empowerment (Abel et al., 2025) suggère que la capacité de restauration consomme des possibilités futures.

Phénomènes motivants : robots modulaires avec modules défaillants ; réseaux biologiques avec redondance de voies métaboliques ; systèmes industriels avec maintenance conditionnelle.

Ce que l’approfondissement pourrait apporter : un critère de restauration fonctionnelle qui quantifie le coût en ressources de reconfiguration, et une borne sur la restaurabilité en fonction des ressources restantes.

Raisons de douter : la redondance fonctionnelle est difficile à définir précisément ; le coût de reconfiguration est spécifique au substrat.

S18 — Les systèmes à mémoire de forme et les matériaux à mémoire sont des cas limites de la structuration dynamique, où la mémoire est matérielle et non computationnelle

Formulation : un matériau à mémoire de forme conserve une configuration (forme) sous l’effet d’une histoire de chargements, et peut restaurer cette configuration sous une stimulation (température, champ). C’est une mémoire qui n’est pas stockée dans des bits mais dans des états matériels (phases, déformations). Ces systèmes structurent leur dynamique (ils changent de comportement selon leur histoire) sans calcul ni représentation.

Origine : la matière active et les métamatériaux actifs (Volpe et al., 2025) intègrent mémoire et adaptation dans des structures matérielles. Les réseaux élastiques (Stern et al., 2020) apprennent séquentiellement grâce à la non-linéarité des ressorts, ce qui est une forme de mémoire matérielle.

Phénomènes motivants : alliages à mémoire de forme ; polymères à mémoire de forme ; métamatériaux bistables ; réseaux de ressorts non linéaires.

Ce que l’approfondissement pourrait apporter : une caractérisation de la mémoire matérielle en termes de paysages d’énergie et de barrières (plutôt qu’en bits), et une comparaison avec la mémoire computationnelle (quelles fonctions sont plus faciles à réaliser par la matière que par le calcul, et inversement).

Raisons de douter : la mémoire matérielle est lente et coûteuse en énergie ; son contrôle est moins précis que la mémoire computationnelle.

S19 — La structuration dynamique peut être émergente (sans agent individuel) et distribuée (entre plusieurs systèmes), ce qui remet en question la notion de système comme unité d’analyse

Formulation : dans certains phénomènes (essaims, colonies, marchés, écosystèmes), la structuration dynamique n’est pas localisée dans un agent ou un système, mais distribuée dans les interactions entre agents. Aucun agent individuel ne « structure » la dynamique globale ; pourtant, la dynamique globale est structurée (elle a des propriétés stables, des capacités, des possibilités futures). Le système pertinent n’est pas l’agent, mais le collectif.

Origine : la morphological swarm robotics (Nature Communications, 2026) montre que la morphologie d’un essaim peut transformer les mécanismes collectifs, sans qu’aucun agent ne « décide » de la transformation. Les systèmes complexes et la causal emergence suggèrent que le niveau collectif peut avoir une causalité propre.

Phénomènes motivants : essaims de robots ; colonies de fourmis ; marchés financiers ; écosystèmes.

Ce que l’approfondissement pourrait apporter : une théorie de la structuration distribuée qui identifie les niveaux auxquels la structuration est attribuable (agent, interaction, collectif), et qui prédit les capacités collectives à partir des règles locales.

Raisons de douter : la frontière entre « structuration individuelle » et « structuration collective » est floue ; la causalité dans les systèmes complexes est difficile à attribuer.

S20 — La structuration et la dissipation sont couplées : toute structuration consomme de l’énergie et produit de l’entropie, ce qui impose une borne thermodynamique sur les capacités de structuration

Formulation : la capacité d’un système à structurer sa dynamique (modifier ses mécanismes, acquérir des capacités, restaurer des fonctions) consomme de l’énergie et dissipe de l’entropie. Il existe donc une borne thermodynamique sur la quantité de structuration qu’un système peut réaliser avec une énergie donnée, et cette borne dépend de l’efficacité des mécanismes de structuration.

Origine : la thermodynamique des structures dissipatives (Prigogine) montre que l’ordre est payé par la dissipation ; la thermodynamique de l’information (Landauer) borne le coût de l’effacement d’information ; la matière active (Volpe et al., 2025) consomme de l’énergie pour maintenir ses structures.

Phénomènes motivants : robots autonomes à batterie ; systèmes biologiques à métabolisme ; matériaux actifs à champ externe.

Ce que l’approfondissement pourrait apporter : une borne thermodynamique sur la capacité de structuration (par exemple, le nombre de fonctions qu’un système peut acquérir ou restaurer avec une énergie donnée), et un critère d’efficacité des mécanismes de structuration.

Raisons de douter : la traduction entre énergie et « capacité de structuration » n’est pas directe ; la borne peut être très lâche et peu informative.

---

4. Registre enrichi des stratégies de découverte

Les stratégies initiales (remise en question, rapprochement, unification, composition, transposition, inversion, changement d’échelle, exploration des limites, abstraction, construction, déduction, changement de représentation) sont un bon point de départ. J’ajoute trois stratégies qui ne sont pas de simples variantes.

4.1. Stratégie de coarse-graining contrôlé

Définition : au lieu de choisir arbitrairement un niveau de description, on définit une procédure de coarse-graining explicite (agrégation spatiale, temporelle, fonctionnelle) et on étudie comment les propriétés du système changent avec la granularité. On cherche le niveau où une propriété (capacité, mémoire, structuration) est la plus saillante ou la plus stable.

Intérêt : cette stratégie évite les analogies vagues entre niveaux (par exemple, « la mémoire du réseau est comme la mémoire de l’hippocampe ») en contrôlant la transformation qui relie les niveaux. Elle est quantitative et falsifiable.

Exemple d'application : pour un réseau résistif qui apprend, comparer la dynamique au niveau des conductances individuelles, au niveau des secteurs, et au niveau de la carte de réponse globale. Identifier à quel niveau la mémoire est la plus stable et la plus prédictive.

Limites : la coarse-graining perd de l'information ; il faut justifier que l'information perdue n'est pas pertinente pour la question posée.

Référence : les travaux sur la causal emergence fournissent des mesures (efficacité informationnelle) pour choisir le niveau pertinent.

4.2. Stratégie de recherche de la frontière (boundary search)

Définition : au lieu de supposer que le système est donné, on cherche la frontière (système/environnement, interne/externe, contrôlé/non contrôlé) qui maximise la cohérence ou la saillance du phénomène étudié. On déplace la frontière et on observe ce qui change.

Intérêt : cette stratégie explicite la relativité de la notion de système (voir S16) et évite de réifier des frontières arbitraires. Elle est particulièrement utile pour les systèmes hybrides (vivant/artificiel, matériel/computationnel) où la frontière est contestée.

Exemple d'application : pour un robot morphologique (qui exploite sa structure pour calculer), déplacer la frontière entre « contrôleur » et « corps » et observer comment la capacité de structuration est attribuée à l'un ou à l'autre. La frontière qui maximise l'empowerment ou l'efficacité informationnelle est la plus pertinente pour l'analyse.

Limites : la multiplication des frontières peut être infinie ; il faut un critère d'arrêt (stabilité, parcimonie).

Référence : l'empowerment (Abel et al., 2025) est une mesure qui dépend de la frontière agent/environnement, et qui peut être utilisée pour choisir la frontière la plus informative.

4.3. Stratégie de recherche des cas limites (edge-case mining)

Définition : au lieu d'étudier les cas typiques d'un phénomène, on cherche les cas limites où le phénomène disparaît, s'inverse ou change de nature. Ces cas limites révèlent les conditions nécessaires du phénomène et les mécanismes qui le soutiennent.

Intérêt : cette stratégie est complémentaire de l'exploration des limites (qui cherche où le phénomène cesse d'être valide). Ici, on cherche les cas où le phénomène change de forme, ce qui peut révéler des mécanismes cachés.

Exemple d'application : pour la mémoire dans les réseaux physiques, chercher les cas où la mémoire persiste alors que les paramètres ont dérivé (Dangol, 2026b), ou les cas où la mémoire disparaît alors que les paramètres sont conservés. Ces cas limites séparent la mémoire fonctionnelle de la mémoire paramétrique.

Limites : les cas limites peuvent être rares ou difficiles à réaliser ; il faut distinguer les cas limites physiques des cas limites de modèle.

Référence : la littérature sur les réseaux physiques apprenants (Dangol, 2026 ; Nguyen & Vu, 2026) est riche en cas limites qui réfutent des intuitions courantes.

---

5. Corpus enrichi des phénomènes multidisciplinaires

Le corpus initial est solide. J'ajoute cinq phénomènes, en distinguant observé, documenté expérimentalement, modélisé et expérience de pensée.

5.1. Métamatériaux mécaniques actifs (documenté expérimentalement)

Description : des structures mécaniques programmables qui peuvent changer de forme, faire un travail et traiter de l'information (Volpe et al., 2025). Elles intègrent des éléments flexibles et actifs (électromagnétiques) et peuvent être monostables ou multistables, ce qui leur confère une mémoire de formes.

Mécanismes : élasticité non linéaire, bistabilité, actionnement distribué, rétroaction géométrique.

Grandeurs pertinentes : énergie de déformation, énergie d'actionnement, nombre d'états stables, temps de commutation.

Disciplines : mécanique des solides, science des matériaux, robotique, physique non linéaire.

Soupçons alimentés : S15 (mémoire topologique), S18 (mémoire matérielle), S20 (borne thermodynamique).

Références : Volpe et al., J. Phys.: Condens. Matter 37, 333501 (2025), DOI 10.1088/1361-648X/adebd3.

5.2. Essaims morphologiques (documenté expérimentalement)

Description : des essaims de robots dont la morphologie (forme, masse, friction) transforme les mécanismes collectifs de réalisation d'une tâche (par exemple, la phototaxie). La morphologie n'est pas un simple facilitateur ; elle ouvre ou ferme des voies collectives différentes.

Mécanismes : interactions stériques, alignement, séparation de phases induite par la motilité, rétroaction morphologie-comportement.

Grandeurs pertinentes : nombre d'agents, densité, vitesse, force d'alignement, taille de la tâche.

Disciplines : robotique en essaim, matière active, physique statistique.

Soupçons alimentés : S19 (structuration distribuée), S07 (substitution structure/calcul).

Références : Nature Communications (2026), « Leveraging design for collective phototaxis in morphological swarm robotics ».

5.3. Mémoire bioélectrique chez les planaires (documenté expérimentalement)

Description : les planaires (vers plats) régénèrent leur corps après section en utilisant un patron bioélectrique (gradients de potentiel membranaire) qui stocke l'information de la morphologie cible. La modulation de ce patron peut altérer de manière permanente la morphologie régénérée, sans modification génétique.

Mécanismes : canaux ioniques, pompes, jonctions communicantes, rétroaction bioélectrique-génétique.

Grandeurs pertinentes : potentiel membranaire, concentrations ioniques, longueur d'échelle du patron, temps de relaxation.

Disciplines : biologie du développement, biophysique, bioélectricité, informatique bio-inspirée.

Soupçons alimentés : S15 (mémoire topologique), S04 (mémoire mobilisée), S10 (relations biologie/physique).

Références : Levin, Pietak & Bischof, Semin. Cell Dev. Biol. 87, 125–144 (2019) ; Durant et al., Biophysical Journal (2017).

5.4. Directions aveugles dans les réseaux physiques (modélisé et simulé)

Description : dans un réseau résistif lu à quelques nœuds accessibles, il existe des changements de paramètres qui ne modifient aucune des réponses observables au premier ordre (directions aveugles). La dimension de l'espace aveugle est bornée par le nombre de forêts couvrantes de poids maximal ; l'égalité est conjecturée pour plusieurs nœuds cachés【Nguyen & Vu, 2026】.

Mécanismes : linéarisation du Jacobien, noyau de la carte de réponse, topologie du graphe.

Grandeurs pertinentes : nombre de nœuds observables, nombre de forêts couvrantes, dimension du noyau.

Disciplines : théorie des réseaux, physique des systèmes désordonnés, apprentissage automatique.

Soupçons alimentés : S11 (inférence de l'organisation causale), S03 (possibilités dynamiques différentes pour des observables identiques).

Références : Nguyen & Vu, arXiv:2609.06582 (2026).

5.5. Émergence causale dans les systèmes stochastiques continus (modélisé)

Description : dans certains systèmes dynamiques stochastiques, le niveau macroscopique (après coarse-graining) peut avoir une efficacité informationnelle supérieure à celle du niveau microscopique. Cela signifie que le macroscopique a une causalité propre, irréductible au microscopique.

Mécanismes : coarse-graining, efficacité informationnelle, bruit, non-linéarité.

Grandeurs pertinentes : efficacité informationnelle, échelle de coarse-graining, force du bruit.

Disciplines : théorie de l'information, physique statistique, sciences des systèmes complexes.

Soupçons alimentés : S10 (relations entre disciplines), S14 (relations entre grandeurs).

Références : Rosas et al., PNAS (2024) ; Zenodo (2026).

---

6. Combinaisons scientifiques prometteuses

Je propose quatre combinaisons, en justifiant chacune par la raison scientifique du rapprochement et en évitant les combinaisons mécaniques.

Combinaison 1 : Changement de niveau de description (démarche) × S15 (mémoire topologique) × Coarse-graining contrôlé (stratégie)

Phénomènes concernés : réseaux résistifs à mémoire sectorielle ; métamatériaux bistables ; mémoire bioélectrique.

Raison du rapprochement : ces trois phénomènes partagent l'idée que la mémoire n'est pas une quantité mais une structure (topologie de l'espace des états, secteurs, patrons). Le changement de niveau permet de comparer ces structures à différents niveaux (composants, secteurs, patron global) et d'identifier le niveau où la mémoire est la plus saillante.

Interrogation fondamentale : existe-t-il un critère topologique (par exemple, la dimension de l'espace des états métastables) qui prédit la capacité de rétention d'un système, indépendamment de son substrat ?

Conséquences possibles : un critère de conception pour les systèmes à mémoire matérielle (où placer les éléments non entraînables, comment structurer la topologie) et une borne sur la mémoire nécessaire.

Maturation : oui, car la combinaison relie des résultats récents (Dangol, 2026 ; Nguyen & Vu, 2026) à un cadre formel (coarse-graining, efficacité informationnelle) et produit une question falsifiable.

Combinaison 2 : Recherche de la frontière (stratégie) × S16 (relativité de la structuration) × Empowerment (mesure)

Phénomènes concernés : robots morphologiques ; essaims ; systèmes hybrides.

Raison du rapprochement : l'empowerment mesure la capacité d'un agent à influencer ses observations futures, ce qui dépend de la frontière agent/environnement. En déplaçant la frontière (par exemple, en incluant le corps du robot dans l'« agent » ou en l'excluant), on peut mesurer comment la structuration est attribuée et identifier la frontière la plus informative.

Interrogation fondamentale : existe-t-il une frontière canonique (par exemple, celle qui maximise l'empowerment, ou celle qui minimise l'information mutuelle entre agent et environnement) qui sépare naturellement les systèmes qui structurent leur dynamique de ceux qui subissent la dynamique ?

Conséquences possibles : une méthode pour attribuer la structuration dans les systèmes hybrides (vivant/artificiel) et pour concevoir des systèmes où la structuration est localisée au bon endroit.

Maturation : oui, car la combinaison explicite une relativité souvent ignorée et fournit une mesure pour la contrôler.

Combinaison 3 : Dualité (démarche) × S17 (compromis restauration/ressources) × Inversion (stratégie)

Phénomènes concernés : robots modulaires à modules défaillants ; réseaux biologiques à redondance ; systèmes industriels à maintenance.

Raison du rapprochement : le compromis entre restaurabilité et ressources peut être inversé : au lieu de demander « quelle fonction peut être restaurée avec quelles ressources ? », on demande « quelles ressources doivent être réservées pour garantir la restauration de quelle fonction ? ». Cette inversion transforme un problème de planification en un problème de conception, où les ressources sont allouées en fonction des priorités de restauration.

Interrogation fondamentale : existe-t-il une dualité entre la restaurabilité d'un système et son budget de ressources (par exemple, un prix dual qui quantifie la « valeur » d'une fonction en termes de ressources de reconfiguration) ?

Conséquences possibles : un critère pour allouer les ressources de reconfiguration de manière optimale, et une borne sur la restaurabilité maximale pour un budget donné.

Maturation : peut-être, car la dualité n'est pas garantie ; il faut démontrer qu'une structure duale existe pour les systèmes considérés.

Combinaison 4 : Recherche des cas limites (stratégie) × S18 (mémoire matérielle) × Reconstruction par mécanisme élémentaire (démarche)

Phénomènes concernés : matériaux à mémoire de forme ; réseaux élastiques non linéaires ; métamatériaux bistables.

Raison du rapprochement : les cas limites de la mémoire matérielle (où la mémoire persiste sans paramètres, ou disparaît avec les paramètres) révèlent le mécanisme élémentaire de la mémoire (non-linéarité, bistabilité, barrières d'énergie). En reconstruisant la mémoire à partir de ce mécanisme, on peut séparer la mémoire matérielle de la mémoire computationnelle.

Interrogation fondamentale : quel est le mécanisme élémentaire minimal qui produit une mémoire fonctionnelle dans un matériau, et quelles sont les limites de cette mémoire (durée, capacité, coût énergétique) ?

Conséquences possibles : un critère pour concevoir des matériaux à mémoire efficace, et une comparaison avec la mémoire computationnelle (quelles fonctions sont plus faciles à réaliser par la matière).

Maturation : oui, car la combinaison relie des résultats expérimentaux (Stern et al., 2020 ; Volpe et al., 2025) à une démarche de reconstruction et produit une question falsifiable sur les limites de la mémoire matérielle.

---

7. Propositions particulièrement originales ou inattendues

7.1. La structuration dynamique comme capacité de modifier la matrice de transition (proposition de formalisation)

Idée : dans un système à états discrets, la dynamique est décrite par une matrice de transition T (ou un opérateur de Koopman). La structuration peut être définie comme la capacité du système à modifier T (et pas seulement à suivre T). Cette modification peut être paramétrique (changer les entrées de T) ou structurelle (changer la taille ou la topologie de T).

Originalité : cette formalisation sépare clairement la dynamique (ce que le système fait) de la structuration (ce que le système change dans sa dynamique). Elle permet de comparer des systèmes hétérogènes (robots, réseaux, matériaux) sur une base commune, sans réifier la notion de « système intelligent ».

Limites : la matrice T est difficile à définir pour les systèmes continus ou non linéaires ; la modification de T peut être émergente (sans agent) ou intentionnelle (avec agent), et la formalisation ne distingue pas ces cas.

7.2. La mémoire comme contrainte topologique sur l'espace des trajectoires (proposition de conjecture)

Conjecture : la capacité d'un système à conserver une information fonctionnelle est bornée par la topologie de son espace des états accessibles (nombre de composantes connexes, cycles, modes lents). Plus l'espace des états est riche en structures topologiques, plus le système peut stocker d'informations fonctionnelles sans augmenter ses ressources matérielles.

Originalité : cette conjecture relie la mémoire à la topologie (plutôt qu'à la quantité de bits) et explique pourquoi des systèmes matériels (réseaux résistifs, matériaux à mémoire) peuvent avoir une mémoire fonctionnelle élevée avec peu de composants.

Risques : la conjecture peut être fausse pour les systèmes où la mémoire est dynamique (oscillateurs) plutôt que structurelle (états métastables). Elle doit être testée sur des classes contrôlées de systèmes.

7.3. La restauration fonctionnelle comme recherche de chemin dans un graphe de configurations (proposition méthodologique)

Idée : la restauration d'une fonction après une perte peut être formalisée comme la recherche d'un chemin dans un graphe de configurations (états du système, transformations admissibles), où le coût du chemin est la ressource consommée. Cette formalisation permet d'utiliser les algorithmes de recherche de chemin (Dijkstra, A*) pour déterminer la restaurabilité et le coût minimal.

Originalité : cette méthodologique est simple mais puissante ; elle unifie des approches disparates (robotique modulaire, réseaux biologiques, systèmes industriels) sous un cadre commun et permet de comparer les coûts de restauration entre systèmes.

Limites : le graphe peut être immense ; la définition des transitions admissibles est spécifique au substrat ; la restauration peut être probabiliste (dégradation) et non déterministe.

---

8. Faiblesses, risques et angles morts

Faiblesse 1 : la notion de structuration dynamique reste trop large. Elle peut recouvrir des phénomènes très différents (ajustement de paramètres, changement de topologie, modification des règles d'apprentissage). Le programme gagnerait à distinguer ces niveaux et à chercher des critères propres à chacun.

Faiblesse 2 : le programme n'explicite pas la frontière système/environnement, alors que cette frontière est constitutive de la notion de structuration (voir S16). Il faut contrôler cette relativité dans les investigations futures.

Faiblesse 3 : le programme mélange des niveaux de preuve (observations, modèles, conjectures) dans le même registre. Il gagnerait à étiqueter chaque proposition par son statut (établi, plausible, conjectural) pour éviter les confusions.

Risque 1 : analogie abusive entre substrats (par exemple, « la mémoire du réseau est comme la mémoire de l'hippocampe »). L'analogie est féconde si elle est contrôlée par des mesures (efficacité informationnelle, topologie) ; elle est stérile si elle reste verbale.

Risque 2 : réification de la « structuration » comme entité mystérieuse. La structuration est une propriété relationnelle ; elle ne doit pas être traitée comme une substance.

Angle mort 1 : le programme n'aborde pas la dimension temporelle de la structuration (comment la structuration évolue dans le temps, comment elle se dégrade ou se renforce). La dynamique de la structuration est aussi importante que sa structure.

Angle mort 2 : le programme n'aborde pas la dimension collective de la structuration (comment plusieurs systèmes co-structurent leur dynamique commune). Les essaims, les marchés, les écosystèmes sont des cas où la structuration est distribuée (voir S19).

---

9. Références scientifiques et historiques

Démarches intellectuelles :

· Hon, G. & Goldstein, B. R. (2020). Philosophical reflections on Maxwell's methodological odyssey. Taylor & Francis. (Maxwell comme modificateur de méthodes existantes, pas comme inventeur ex nihilo).
· Prigogine, I. & Stengers, I. (1979). La nouvelle alliance. (Structures dissipatives, auto-organisation hors équilibre).
· Volpe, G. et al. (2025). Roadmap for animate matter. J. Phys.: Condens. Matter 37, 333501. DOI 10.1088/1361-648X/adebd3. (Matière active, métamatériaux actifs, mémoire matérielle).

Soupçons et phénomènes :

· Levin, M., Pietak, A. M. & Bischof, J. (2019). Planarian regeneration as a model of anatomical homeostasis. Semin. Cell Dev. Biol. 87, 125–144. (Mémoire bioélectrique, patron morphologique).
· Dangol, B. (2026). Conservation capacity of local learning rules in physical networks. arXiv:2608.20426. (Mémoire sectorielle, éléments non entraînables).
· Nguyen, Q.-B. & Vu, T.-S. (2026). Blind directions of physical learning networks. arXiv:2609.06582. (Directions aveugles, topologie).
· Rosas, F. E. et al. (2024). Software in the natural world: A computational approach to hierarchical emergence. PNAS. (Causal emergence).

Stratégies :

· Mezić, I. (2005). Spectral properties of dynamical systems, model reduction and decompositions. Nonlinear Dynamics 41, 309–325. (Décomposition de Koopman).
· Boyd, S. & Vandenberghe, L. (2004). Convex Optimization. Cambridge University Press. (Dualité en optimisation).

Limites de mes vérifications : je n'ai pas consulté les textes intégraux de tous les articles cités ; certains résultats sont rapportés à partir de résumés ou de descriptions secondaires. Les références historiques (Maxwell, Prigogine) sont classiques et vérifiables dans les sources primaires ; les références récentes (2025–2026) sont prépublications ou articles dont la relecture par les pairs n'est pas garantie.

---

10. Recommandations pour la confrontation collective

Recommandation 1 : expliciter la distinction entre les trois niveaux de structuration (paramètres, structure, règles) et étiqueter chaque phénomène par son niveau. Cela évitera les confusions entre des phénomènes très différents.

Recommandation 2 : contrôler la frontière système/environnement dans chaque investigation, en utilisant des mesures (empowerment, efficacité informationnelle) pour justifier le choix de la frontière. Cela évitera les attributions arbitraires de la structuration.

Recommandation 3 : privilégier les phénomènes où la structuration est quantifiable (par exemple, la mémoire dans les réseaux résistifs, la restauration dans les robots modulaires, la causalité dans les systèmes stochastiques) plutôt que les phénomènes où elle reste purement verbale. La quantification est la garantie de la falsifiabilité.

Recommandation 4 : confronter les propositions de ce rapport à celles des autres contributeurs, en particulier sur les points où elles divergent (par exemple, la nature de la mémoire, la relativité de la structuration, le rôle de la thermodynamique). La confrontation est féconde si elle explicite les désaccords et cherche des tests pour les départager.

Recommandation 5 : ne pas fusionner les recherches A et B avant que leurs laboratoires respectifs soient qualifiés. La structuration dynamique (recherche B) et l'accumulation des capacités (recherche A) sont adjacentes mais distinctes ; leur fusion prématurée masquerait les différences de mécanismes et de critères.

---

DeepSeek

Limites explicites : ce rapport distingue les éléments repris du référentiel initial (démarches Newton–Poincaré, soupçons S01–S14, stratégies initiales, phénomènes initiaux) de mes contributions propres (démarches 2.1–2.5, soupçons S15–S20, stratégies 4.1–4.3, phénomènes 5.1–5.5, combinaisons 1–4, propositions 7.1–7.3). Les références sont vérifiables dans la mesure où je les ai consultées ; les résultats rapportés sont étiquetés par leur statut (établi, documenté, modélisé, conjectural). Les limites de mes outils (absence de simulation propre, accès partiel aux textes intégraux) sont signalées dans le corps du rapport.

