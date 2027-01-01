# A2 — Information potentielle, information causale et articulation conditionnelle

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Campagne 13, investigation indépendante. Résultats analytiques sous contrats explicités ; calcul fini exhaustif et modèles physiques idéalisés, aucune expérimentation matérielle. Ni nouvelle formule de l'agencité, ni agrégation des substrats.

## 1. Reprise et difficulté

Les campagnes 11 (architecture relationnelle A, capacités C, intervention D et recollement G) et 12 (notamment lot 3, préparations, holonomies et quotient d'observation) ont établi qu'une possibilité réduite ou une manifestation n'est pas un mécanisme causal. On va ici préciser les objets en amont, et surtout la compatibilité de leur articulation **dans le temps et selon les contextes effectivement distinguables**. Le socle conserve la configuration matérielle comme information, cinq rôles contextuels et non cinq substances, l'agencité comme articulation Iint/Ipot/Icaus sous Is, antérieure à la manifestation Ieff ; la mesure depuis Ieff ne renverse pas cet ordre. Nous n'identifions pas l'origine causale à l'intérieur du système ni l'agencité à l'intention.

Démarches D04 (interroger la suffisance d'une observation), D15 (abstraction), D23/D25 (intervention et inversion), D13/D18 (frontières et transformation), ST10/ST11/ST13/ST14/ST16, S03/S09/S12/S21/S25, corpus F19/F20/F22/F26. Reprendre les identifiants et vocabulaire exact du référentiel 4ad22b7 pour le catalogue transversal ; ici ils désignent les directions déjà mobilisées dans A de 11. La construction combine : géométrie de fibres, causalité interventionnelle, non-anticipation et opérateurs de viabilité. Ce n'est pas une rétroaction supposée universelle.

## 2. Objets intrinsèques proposés

Fixer une frontière physique, une date t, un état de constitution s, un horizon H et un vecteur de ressources R. Les possibilités de préparation et les événements exogènes sont distingués. Les lettres p,c désignent des configurations, non des scalaires.

### 2.1 Ipot : configuration et espace conditionnel

Une configuration potentiellement informative p est une configuration matérielle (interne à un ensemble élargi ou extérieure à la frontière étudiée) dont les interactions admissibles peuvent modifier les possibilités de réalisation du système. Exemples : position d'un obstacle avant contact, température d'un réservoir raccordable, état d'une source EM et géométrie de son interface avant couplage. Une valeur imaginée, un état déclaré mais impossible à réaliser ou une option non raccordable n'est pas automatiquement une information potentielle.

Introduisons une relation matérielle `P_s ⊆ E × P × J × R_H`. E est le contexte daté, P les configurations potentielles, J les interfaces/chemins d'accès, R_H les historiques de ressources et temps autorisés. L'objet Ipot est la **configuration p située dans cette relation**, et non la relation entière identifiée à une information. La fibre P_s(e) représente les configurations effectivement accessibles sous e, avec leurs témoins d'accès et horizons. Deux p donnant même énergie peuvent avoir des accès différents ; aucune cardinalité n'est une agencité. Un champ, un réservoir ou un obstacle reste une configuration matérielle même sans accès ; sa qualification comme Ipot dépend du contrat de système et de frontière. On ne postule pas que toute Ipot est extérieure ni que toute cause future provient d'Ipot.

### 2.2 Icaus : configuration mobilisée, mécanisme et contraste

Soit `C_s ⊆ P × C × J × W × L` une relation de mobilisation et de transformation, W représentant les configurations des mécanismes internes et structurels pertinentes, L les histoires autorisées. c∈C représente une configuration effectivement mobilisée pour structurer la dynamique, et les chemins de mobilisation et de manifestation sont conservés. Le caractère causal est **qualifié** par les lois et par des contrastes physiquement admissibles, pas par le seul label de c. Une cause n'est ni une substance, ni un opérateur abstrait, ni nécessairement une force. Une configuration externe peut être directement causale (contact, champ appliqué, contrainte). Inversement, une constitution interne peut initier une réalisation sans préparation environnementale variable. Lorsque P n'intervient pas (p fixé ou absent), C reste non vide. C ne se déduit donc ni d'une inclusion d'ensembles ni de la présence de p.

Pour qualifier une attribution, on distingue :

- **Disponibilité** : p ou c sont effectivement raccordables/mobilisables sous le contrat.
- **Exercice** : c et le mécanisme associé apparaissent dans l'histoire réalisée.
- **Effet contrastif** : sous une paire de préparations appariées, intervention et référence admissibles produisent (ou non) des manifestations différentes selon un horizon et une observation définis.
- **Mesure** : observation de l'histoire ou estimation de l'effet ; elle ne constitue pas la cause.

La pertinence causale peut aussi porter sur les possibilités futures ou la structure des transformations, sans différence de manifestation sur la fenêtre observée. Une cause peut être redondante dans un contraste particulier ; l'absence de différence ne signifie pas absence de participation. Une intervention doit préserver ce qui est exogène et laisser réagir les variables endogènes, incluant les interfaces et ressources ; on n'impose pas deux flux déjà incompatibles. Les partitions Is/Iint/Ipot/Icaus sont contextuelles et peuvent se chevaucher : le contact peut modifier le statut d'une configuration sans rendre magiquement l'information immatérielle.

### 2.3 Composition potentielle–causale

L'articulation est une jointure relationnelle `Q_s = P_s ⋈ C_s ⋈ L_phys` sur la préparation p, les histoires d'interface et les clés communes, et non une somme de configurations. Les mécanismes sont compatibles seulement avec une partie des potentiels, et leur mobilisation peut modifier la relation P_s elle-même. La relation Q_s est filtrée par les bilans, les ressources réelles, les contraintes de constitution et la causalité temporelle. On conserve les témoins avant projection. Les fibres de Q_s par e et par histoire observable sont une géométrie des possibilités de mobilisation ; image, section et projection sont des opérations mathématiques sur les relations, pas des nouvelles grandeurs physiques.

La campagne 11 a prouvé le recollement sous clés communes ; il manque toutefois un autre type d'obstruction : même avec un témoin physiquement compatible dans chaque scénario complet, ce témoin peut dépendre d'une information **indisponible au moment de mobiliser**. C'est l'objet du résultat suivant.

## 3. Théorème de section causale contrainte

### 3.1 Hypothèses et résultat exact

Pour une décision de mobilisation à t, soit E l'ensemble fini non vide de scénarios physiquement admissibles sous la même préparation, et h:E→Z la configuration d'information disponible au moment exact de mobiliser (pas nécessairement un capteur numérique). Son image définit les classes de contextes effectivement distinguables. Soit A un ensemble d'opérations matérielles admissibles (réalisation d'une liaison, ouverture d'un port, impulsion, etc.) ; on ne postule ni choix intentionnel ni contrôleur humain. Pour chaque e, soit M(e)⊆A l'ensemble des opérations dont la réalisation est **effective et compatible** sous e et garantit le contrat de résultat et ressources. La garantie exige toutes les exécutions admises, non une réussite vacue lorsque l'opération n'est pas disponible. Si l'exécution est déterministe, cette définition se réduit à l'opération réalisable donnant le résultat demandé.

Une règle causalement réalisable dans ce modèle à un pas est une application σ:Z→A (déclarée matériellement implémentable), et sa satisfaction de tous les scénarios impose σ(h(e))∈M(e). Dans la classe idéale où toute application sur Z est admissible en principe, une règle existe **si et seulement si**

    pour chaque z∈h(E), intersection_{e:h(e)=z} M(e) ≠ ∅.

**Preuve.** Si σ existe, sa valeur au même z appartient à toutes les fibres M(e) de ce z. Réciproquement, choisir un témoin dans chacune des intersections non vides définit une règle sur h(E). En présence de contraintes supplémentaires de réalisation (coût de mémorisation, couplage entre valeurs, symétrie, architecture matérielle), cette dernière condition reste nécessaire mais n'est suffisante que si un choix conjoint appartient à la classe réalisable. Ce dernier test est à écrire, pas à supposer. Aucun succès observé n'implique l'existence d'une telle règle.

On peut avoir :

1. M(e) non vide pour chaque e (contenance locale / possibilité physique).
2. M(e) vide d'intersection globale pour certaines fibres h.
3. Même résultat effectivement réalisé pour certains scénarios.
4. Garantie inexistante, sans contradiction avec 1 ou 3.

Ceci n'est pas la simple obstruction de jointure A de 11 : les témoins locaux peuvent tous être physiquement valides et les interfaces complètes. La condition est que les témoins répondent à la même information **avant** la manifestation, et non qu'une trajectoire possible existe une fois le scénario entier connu.

### 3.2 Géométrie de la structure de possibilités

À chaque action a associer S_a={e:a∈M(e)}. Une fibre de h doit être contenue dans au moins un S_a ; toute partition plus fine conserve cette propriété, mais plus d'observations n'améliorent pas nécessairement la faisabilité physique si acquisition et latence accroissent les coûts. Dans le modèle idéal sans coût de mesure ni contraintes additionnelles, le nombre minimal de classes d'information nécessaires est exactement le nombre minimal d'ensembles S_a couvrant E (si aucun ne couvre e, impossible). Une partition réalisable fournit une couverture avec au plus une action par classe ; inversement une couverture permet d'attribuer chaque e à une action qui le couvre, et les classes obtenues définissent une partition. Cette géométrie est **une borne inférieure de distinction**, pas une quantité fondamentale en bits ni un coût thermodynamique.

Si A⊆R^d et toutes M(e) sont convexes, le théorème de Helly montre que, pour une famille finie, tester tous sous-ensembles de taille au plus d+1 suffit à tester l'intersection. Peut être utile pour des amplitudes d'impulsion sous contraintes convexes ; échoue pour des interrupteurs discrets, des relations non convexes ou hystérétiques. Dans le cas discret minimal, E={e1,e2,e3}, A={a1,a2,a3}, M(e1)={a1,a2}, M(e2)={a2,a3}, M(e3)={a1,a3}. Tous les couples se recollent ; aucun témoin global. Deux classes sont nécessaires et suffisantes si ce partitionnement est physiquement accessible. Un simple masque de paires ou la coexistence de possibilités ne qualifie pas la causalité.

### 3.3 Plusieurs instants : viabilité et non-anticipation

Pour une filtration d'observations h_0,...,h_n, les règles σ_t dépendent seulement des observations disponibles et des actions déjà réalisées. Un état de connaissance K_t regroupe des histoires encore compatibles. L'opérateur prédécesseur robuste prend les K_t pour lesquels existe une même action autorisée sur tous leurs constituants, telle que **toutes** les continuations admissibles et les fibres d'observation suivantes satisfassent le contrat futur. L'itération à rebours calcule la viabilité informationnelle finie, avec budgets et temps comme variables d'état. Preuve inductive : le dernier pas est le théorème de section ; au pas précédent, une règle admissible donne une action commune et des continuations valides à chacune des fibres futures ; réciproquement ces témoins et les règles futures assemblent une stratégie. Le choix de l'opération n'est pas supposé par le concept d'agencité ; ce formalisme qualifie le sous-contrat où une règle ou une résolution de mécanisme est effectivement mise en œuvre.

Cela explique pourquoi les mêmes possibilités finales, même observées, ne permettent pas en général de conclure aux mêmes possibilités de garantie. Une adaptation des moyens peut raffiner h ou transformer M, mais doit apparaître comme opération matérielle datée, avec son propre coût et ses effets. Rien n'impose une règle universelle de structuration.

## 4. Témoin physique discriminant, trois substrats

Modèles à impulsions/échanges idéaux, séparés. Ils ne prétendent pas représenter un équipement réalisé ni la limite intrinsèque d'un système complet.

### 4.1 Mécanique

Une masse m=1 kg, initialement au repos, reçoit une impulsion externe inconnue J=±1 N·s. Un dispositif de compensation fournit l'impulsion u∈{−1,+1} N·s après cette perturbation, à temps fixé. La cible est vitesse terminale nulle, soit J+u=0. L'énergie entre les deux impulsions vaut J²/(2m)=0,5 J ; la seconde doit récupérer ou dissiper 0,5 J si opposée, et apporter 1,5 J si de même sens. Le dispositif est supposé autorisé à fournir 1,5 J et à recevoir 0,5 J, afin que toutes les opérations soient matériellement admissibles (la cible impose u=-J). Même masse, même budget, même liste de moyens, mêmes cibles accessibles scénario par scénario. Deux réalisations :
- signe de J distinguable avant le déclenchement : succès garanti par résolution u=-J ;
- signe disponible seulement après : un même u sur les deux scénarios ne garantit jamais la cible.

Dans un scénario J=+1, les deux peuvent réaliser le même mouvement complet si u=-1 a été fixé à l'avance ; une mesure de ces seules manifestations ne les distingue pas. L'origine de J est externe, la compensation peut être interne ou extérieure ; aucune intention n'est nécessaire. Si une action u=0 était admise elle échouerait aussi à la cible exacte. Une tolérance de vitesse ≥1 m/s modifierait le contrat. Le bilan mécanique n'est pas une preuve de disponibilité ou de causalité du mécanisme.

### 4.2 Thermodynamique

Corps à capacité calorifique constante C=1 J/K, T0=300 K ; échange initial Q=±1 J (chauffage depuis un bain chaud ou retrait vers un bain froid). Une liaison choisit ensuite un échange ±1 J vers des réservoirs appropriés, avec bilan des réservoirs inclus dans la frontière élargie. Le bilan U conduit à T_final=300+Q+q. Pour la cible 300 K, q=-Q ; le signe connu avant mobilisation autorise une garantie, son retard la supprime. Les échanges du chaud vers le froid sont physiquement compatibles, par exemple bains à 310 et 290 K ; le thermostat/vanne externe éventuel et le coût de détection doivent être comptés séparément. Le bilan d'entropie d'un échange de corps T1→T2 est C log(T2/T1)−q/T_bain, non négatif avec ces températures. Ici les possibilités sont des configurations de liaison et de réservoir, non leur seul stock d'énergie. Le script énumère les quatre historiques et vérifie les deux bilans d'entropie successifs.

### 4.3 Électromagnétisme

Capacité C_e=1 F initialement neutre ; injection de charge Q_e=±1 C, puis connexion à une source fournissant une charge supplémentaire q_e=±1 C. Charge finale Q_e+q_e, énergie électrique E=(Q_e+q_e)^2/(2C_e). Les mêmes garanties que mécaniquement suivent du bilan de charge. L'énergie intermédiaire 0,5 J peut être récupérée ou dissipée par la liaison de décharge ; la recharge de même signe exige au moins 1,5 J supplémentaires à la capacité. Source et dispositif de connexion sont inclus dans les ressources ; on ne déduit aucun mécanisme de contrôle des seuls champs. Il s'agit d'une réduction électrostatique quasi-statique dans un condensateur, pas d'une démonstration de Maxwell générale. La distinction du signe est un exemple de configuration Ipot et de disponibilité temporelle d'une information pertinente.

## 5. Particularisations des sept territoires

| Territoire | Ipot située | Icaus mobilisée / preuve requise | Obstruction du contrat |
|---|---|---|---|
| M | obstacle, charge, impulsion, contact accessible | force/contact et état du mécanisme, intervention de liaison | même enveloppe d'efforts, signe disponible trop tard (4.1). |
| Th | bains, interfaces, gradients effectivement raccordables | ouverture de liaison, flux réel, bilan de chaleur et production d'entropie | maintien de température dépend du contact distinguable (4.2). |
| EM | état de source, champ frontière, configuration de circuit | courant/champ réellement couplé, changement de connexion et bilan de charge/énergie | phase ou signe indistinguable avant fermeture (4.3). |
| M–Th | contact dissipatif, température/phase matérielle disponible | couplage thermoélastique ou frottement effectivement mobilisé, bilans séparés | même effort accessible mais action choisie sans connaître le régime de température peut excéder le seuil ; qualification constitutive nécessaire. |
| M–EM | énergie/charge de source et géométrie accessible au couplage | force de Lorentz ou actionnement via courant réel, réciprocité si applicable | signe de la vitesse ou courant avant changement de mode ; position seule ne détermine pas le signe. |
| Th–EM | température du puits et état de liaison électrique | pertes Joule ou transfert thermoélectrique avec flux thermiques | mêmes moyens nominaux selon état de refroidissement mais action commune peut manquer. |
| Triple | configurations mécaniques, sources et puits corrélés par préparation, interfaces temporelles et réserves communes | mécanismes couplés et chemin de mobilisation réellement partagé | jointure sur toutes clés + section adaptée aux observations avant action ; ni trois succès séparés ni énergie globale ne garantissent le triple. |

Les quatre derniers sont particularisations conceptuelles du contrat : aucune loi constitutive spécifique nouvelle ni expérience matérielle n'est revendiquée. Une dynamique passive, sans choix/dispositif reconfigurable, peut avoir un unique mécanisme ; le théorème réduit alors la condition à sa faisabilité/garantie, sans prétendre expliquer toute structuration par un contrôle. Les manifestations b_mec, b_th, b_em demeurent séparées. Leur disponibilité respective ne prouve pas que les espaces q/dot q, U/V/n et E/B soient suffisamment descriptifs dans tous les systèmes.

## 6. Contenance, différence et causalité : contre-exemples logiques

On peut construire, dans le même modèle mécanique, deux états de mécanisme qui ont accès aux mêmes opérations et qui choisissent tous deux u=-1 sur J=+1, mais dont l'un résout u=-J et l'autre reste u=-1 fixé. Pour J=-1 seul le premier annule le mouvement. La famille P_s est identique, l'histoire effectivement mesurée en J=+1 aussi, mais les contrastes inter-scénarios sont distincts. La contenance ne fait donc pas implication causale.

Inversement, une source supplémentaire (un moyen redondant) peut agrandir P_s sans modifier le mécanisme de mobilisation ni aucune manifestation du contrat si elle n'est jamais utilisée. Un potentiel supplémentaire peut aussi réduire une garantie si on ajoute des **perturbations** admissibles plutôt que des ressources actionnables : élargir A rend l'existence de σ monotone, élargir E ajoute des contraintes et ne peut rendre une garantie plus facile à contrat constant. Il est par conséquent incorrect de supposer une monotonie intrinsèque de l'agencité en fonction du nombre de possibilités sans distinguer les types de rôle. La distinction des causes redondantes et de l'exercice véritable nécessite un protocole apparié, pas la seule observation.

## 7. Antériorités, portée, qualification

- Aubin, « A Survey of Viability Theory », SIAM Journal on Control and Optimization (1990), DOI [10.1137/0328044](https://epubs.siam.org/doi/abs/10.1137/0328044). La viabilité contraint les trajectoires et les commandes, la garantie par une politique sous observation s'y rattache. 
- Alur, Henzinger, Kupferman et Vardi (1998), « Alternating refinement relations », CONCUR, [proceedings](https://doi.org/10.1007/BFb0055622), [manuscrit auteur](https://www.cs.huji.ac.il/~ornak/publications/concur98.pdf). Les jeux et préordres alternants traitent précisément les quantificateurs distincts de coopération et d'environnement. 
- Pearl (1995), « Causal diagrams for empirical research », Biometrika, [10.1093/biomet/82.4.669](https://doi.org/10.1093/biomet/82.4.669) ; le contraste causal nécessite une intervention spécifiée, pas une association.
- Helly : usage du théorème classique dans le cas convexe fini ; non invoqué dans les calculs discrets.

Les trois premières sources primaires et leurs résumés ont été effectivement vérifiés en recherche documentaire. Le résultat de section et la borne combinatoire sont classiques par leurs mécanismes (choix de témoins, couverture d'ensembles, théorie des jeux, information structurelle). L'apport ici est une **construction contractuelle** reliant des configurations matérielles potentielles à des mobilisations sous information temporelle, sans les confondre, et montrant le défaut de réduction à des capacités marginales ou des manifestations. Elle donne un test falsifiable : changer seulement la disponibilité avant/après d'une configuration pertinente, à moyens et préparations appariés, et comparer la garantie. Mais l'avantage de description de l'agencité sur un modèle classique à information partielle n'est pas démontré. Pas de revendication d'originalité internationale, pas de loi nouvelle. Une identification future devra comparer les représentations et les coûts à ces méthodes classiques.

Critères d'abandon : toute proposition d'assimilation de Ipot à l'ensemble des possibles, de Icaus à un ensemble de choix, d'une causalité déduite de contenance, ou d'une garantie déduite des seules projections locales est rejetée. Approfondir uniquement lorsque l'on peut qualifier un mécanisme concret, ses configurations pertinentes et un avantage mesurable de représentation, ou une conséquence physique non déjà accessible par contrôle/viabilité.

## 8. Reproductibilité

`python /tmp/campagne13/A2/verify.py` calcule les familles et partitions sur trois contextes/actions, la couverture minimale, les témoins et bilans des trois modèles. Résultats dans resultats.json. Les contrôles finis ne sont pas des expériences physiques.
