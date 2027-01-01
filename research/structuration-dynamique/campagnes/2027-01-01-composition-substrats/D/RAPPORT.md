# Investigation D — Composition des substrats et des structures qui gouvernent les transformations

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.**  
**Statut :** campagne de découverte et maturation conceptuelle, 1 janvier 2027. Trois séances de raisonnement menées dans cette perspective indépendante des trois investigations disciplinaires. Aucune expérimentation matérielle, aucun nouveau calcul d'agencité et aucune loi originale attestée.

## 1. Point de départ et acquis qui contraignent la découverte

Le problème n'est pas de rajouter une variable aux équations de la physique mais de comprendre ce qui distingue les descriptions de la transformation, de la formation de ses possibilités et de la structuration de sa réalisation. Une structure composite peut offrir un terrain commun aux trois substrats sans rendre leurs manifestations équivalentes.

Référentiel méthodologique au [commit 4ad22b7](https://github.com/Gilbert243/AgencityLab/tree/4ad22b7/research/structuration-dynamique), avec programme, D01–D26, S01–S31, ST01–ST18, F01–F38, registre des grandeurs, G01–G06, contrats de découverte et qualification, patrimoine des quatre IA et synthèse. Les registres et les contributions historiques ont fourni les matériaux des séances ; le présent document n'attribue pas les raisonnements nouveaux aux quatre IA historiques. Les sections 12.2–12.6 et 14 du volume I établissent les fonctions informationnelles ; le volume II, notamment 11.3–11.5 et 12, établit le caractère non injectif de la représentation et les extensions multivariées. La notation historique est conservée ; la directive scientifique récente précise l'ordre conceptuel suivant.

L'information est la **configuration d'un substrat réalisé**, pas une substance indépendante. Is est la configuration structurelle qui donne support et contraintes, Iint sa configuration interne organisée, Ipot la configuration potentielle accessible, Icaus la configuration causalement actualisée. L'agencité caractérise l'articulation d'Iint, Ipot et Icaus, sur le support Is, par laquelle la dynamique peut être structurée. Elle précède Ieff dans l'ordre conceptuel, sans être Icaus ni nécessairement une cause supplémentaire à isoler par une équation. L'information effective Ieff est la manifestation réalisée dont la mesure nous permet éventuellement d'estimer cette caractéristique. Les conséquences effectives peuvent réorganiser la boucle suivante. La préséance conceptuelle ne suffit pas à établir une chronologie expérimentale de la mesure ni une nouvelle grandeur indépendante de l'observable. Un phénomène naturel, passif, externe ou computationnel matériellement réalisé peut participer à cette boucle ; nul besoin de conscience, d'intention ou de choix psychologique.

| Substrat de manifestation | Manifestations effectives privilégiées par le mandat | Agencité correspondante | Limite du choix |
|---|---|---|---|
| Mécanique | Position et vitesse | b_mec | Un état réduit peut omettre les déformations, contraintes et structures internes. |
| Thermodynamique | Énergie interne, volume, quantité de matière | b_th | Les gradients, phases, composition chimique et variables internes peuvent être requis hors équilibre. |
| Électromagnétique | Champs E et B | b_em | Les frontières, distributions de charge, polarisation, matériaux et sources peuvent être nécessaires. |

Ce ne sont pas trois espèces d'information distinctes correspondant chacune à une forme I. Un même commutateur matériel peut contribuer à Is, son état courant à Iint, les configurations accessibles de son circuit à Ipot et le couplage qui actualise un effet à Icaus ; sa température, le champ associé et son déplacement peuvent simultanément appartenir aux manifestations Ieff choisies. Les rôles sont relatifs à la frontière et à la boucle étudiées. On garde les trois b séparés, sans établir une métrique globale du vecteur, une somme, une moyenne, une transformation d'unités ni une grandeur universelle. L'éventuelle propriété commune reste un soupçon. Θ ne se confond pas avec arg(b).

### Résultats précédents conservés, et leur conséquence méthodologique

- [02](https://github.com/Gilbert243/AgencityLab/blob/95b859afaad0cbdcfd78f2843ecaa8001d2ff814/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-compositions-physiques-02/RAPPORT.md) : 65 trajectoires de point matériel, 130 paires de mêmes histoires énergétiques scalaires mais bilans agencitiques distincts, et borne analytique conditionnelle énergie-puissance. Cela exclut certaines substitutions d'histoires scalaires, pas toutes les représentations classiques.
- [03](https://github.com/Gilbert243/AgencityLab/blob/95b859afaad0cbdcfd78f2843ecaa8001d2ff814/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-relations-mixtes-03/RAPPORT.md) : région admissible issue d'une matrice de Gram, impossibilité affine conditionnelle et absence d'avantage prédictif robuste face aux représentations temporelles classiques sur les évaluations effectuées. Ne pas reprendre les mêmes ajustements sous d'autres noms.
- [04, fondements mixtes](https://github.com/Gilbert243/AgencityLab/blob/95b859afaad0cbdcfd78f2843ecaa8001d2ff814/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-fondements-mixtes-04/RAPPORT.md) : problématique galiléenne, composition hiérarchique, force conditionnelle et séparation entre reversibilité de description et irréversibilité physique. L'investigation PCA 04 est distincte ; ses 48 composantes, 120 relations, 82 expressions ne sont pas des lois.
- [05](https://github.com/Gilbert243/AgencityLab/tree/52a4d918d49fb83edd3cb8bf5749e67f99df6c40/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-structures-mixtes-05) : équivalence de réalisations physiques, impossibilité d'une égalité analytique universelle dans une région ouverte des coordonnées étudiées, ordre conditionnel et témoin de même histoire effective mais réactions différentes. Une structure nouvelle devrait expliquer la distinction entre ces systèmes, ou apporter une représentation utile sans en prétendre reconstruire toutes les différences.

Nous ne refaisons pas ces expériences ; les conclusions de l'investigation 05 sont particulièrement déterminantes : si les historiques de position sont identiques, un estimateur déterministe fondé exclusivement sur eux est identique également. La propriété conceptuelle caractérisée et cet estimateur ne peuvent être identifiés sans hypothèses.

## 2. Séance D1 : séparer les transformations, les possibilités et leur actualisation

**Opération intellectuelle réalisée.** Rapprochement à la Newton/Maxwell, abstraction à la Shannon, puis retour aux hypothèses à la Einstein. D02, D05, D06, D08, D14, D24 ; S05, S09, S10, S14, S20 ; ST03, ST04, ST08, ST09, ST13. F02 (convection), F07 (commutations bistables), F20 (pendule libre ou entretenu), F22 (régulation), F23 (moteur moléculaire). Ces combinaisons sont motivées par la question : deux systèmes peuvent-ils avoir le même espace descriptif et le même comportement actuel, et néanmoins des structures différentes qui contraignent leurs avenirs ?

### Ce qu'une composition des formalismes existants apporte

GENERIC, développé par Grmela et Öttinger, distingue la contribution réversible de la dynamique de celle qui produit de l'entropie, avec contraintes de dégénérescence et potentiels physiques. Il donne une représentation cohérente de nombreuses dynamiques hors équilibre, mais non une identification de ce qui, dans un système particulier, réalise une structuration informationnelle au sens de notre mandat. Une dynamique GENERIC demeure une dynamique spécifiée à un niveau de description, pas une description exhaustive de toutes les architectures physiques qui la réalisent.

Les systèmes port-hamiltoniens donnent une structure d'interconnexion conservant la puissance lorsque les ports et leurs relations sont correctement construits. Le réseau combine éléments de stockage, dissipation, frontières et échanges. Cette approche unit effectivement mécanique, électricité et autres réseaux physiques au moyen de structures compatibles ; elle ne nécessite pas de créer une puissance agencitique. GENERIC et port-hamiltonien ne sont pas deux noms d'un seul objet : le premier met notamment en évidence l'articulation réversible-irréversible et les exigences thermodynamiques ; les seconds mettent en évidence les ports, la composition et les bilans. Leur recouvrement doit être qualifié au cas par cas, non présupposé.

L'approche comportementale de Willems part de familles de trajectoires admissibles plutôt que d'une séparation préalable entrée/sortie. Cette perspective paraît adaptée aux systèmes ouverts où une même variable peut simultanément exprimer interaction et contrainte. Elle interdit une erreur fréquente : confondre la relation physique qui borne les comportements avec le mécanisme particulier qui en fait advenir un.

### Construction conceptuelle

Distinguons trois niveaux, qui ne sont ni trois nouvelles substances ni trois formes informationnelles supplémentaires :

1. **L'espace des transformations physiquement admissibles**, déterminé par les lois, les conditions matérielles et frontières choisies, les ressources et les interactions possibles.
2. **La structure matérielle de l'actualisation**, qui permet à des configurations internes, potentielles et causales de participer à la structuration de transformations. Elle restreint ou rend accessibles certaines transformations, en tenant compte des ressources et de l'histoire. Ce niveau ne constitue ni une psychologie ni une sélection volontaire.
3. **La dynamique effectivement réalisée**, dont les observables choisis manifestent le résultat ; elle peut ultérieurement changer les structures des deux niveaux précédents.

Cette séparation est d'abord descriptive. Le premier niveau n'est pas Ipot tout entier, le second n'est pas Icaus, et le troisième est une description choisie d'Ieff. L'agencité conceptuelle appartient à l'interprétation du deuxième niveau, mais une mesure expérimentale peut partir du troisième. Ce diagramme est une construction conceptuelle, pas une définition remplaçant la théorie.

**Expérience de pensée.** Deux dispositifs extraient le même travail d'un écart de température, avec un piston et un circuit électromagnétique assurant conversion. Le premier réalise à un instant un réglage fixe de décharge ; le second contient un élément qui conserve et utilise une configuration mesurée pour changer le couplage après une modification de la température. Choisissons des histoires nominales identiques sur l'intervalle observé et des ressources initiales compatibles, y compris l'énergie de préparation et du dispositif de réglage, ou comptabilisées séparément. À cet instant un observateur externe ne peut déduire du seul déplacement, de la température moyenne ou du courant nominal l'existence de cette structure. Une sollicitation admissible ultérieure peut toutefois séparer les réponses. Il ne s'agit pas de violer un bilan : les deux dispositifs ont des configurations internes différentes et les lois les gouvernant restent les mêmes. Le même raisonnement vaut en inversant la frontière : le dispositif structurant peut être externe.

**Objections.** La théorie du contrôle, les comportements ouverts et l'identification des systèmes décrivent déjà cette différence ; le caractère non observable est un fait classique. La distinction n'est donc pas une découverte originale. La structure matérielle peut, si suffisamment connue, être intégrée à l'état d'un modèle classique ; parler d'une « loi de possibilité » distincte peut alors n'être qu'un choix de représentation. Enfin, l'agencité historique calculée sur la position ne peut départager deux histoires identiques sur le même intervalle.

**Soupçon D-S01.** Une représentation comparant des systèmes non par leurs ressources ou trajectoires seules mais par ce que des configurations matérielles rendent possible sous des sollicitations explicitement admissibles pourrait clarifier la structuration informationnelle. À conserver comme problème ; ne pas présenter comme une nouvelle grandeur.

## 3. Séance D2 : composition typée et non-réductibilité du comportement conjoint

**Opération intellectuelle réalisée.** D05, D09, D12, D15, D18, D20 ; S10, S14, S18, S21, S23 ; ST04, ST05, ST10, ST12, ST13, ST18. F01 (métamatériaux), F11 (synchronisation), F13 (reprogrammation), F26 (valves), F34 (configuration bioélectrique). Question : est-ce que décrire chacun des trois substrats permet de comprendre leur composition, ou une structure irréductible d'interaction doit-elle être conservée ?

### Composition physique ou simple agrégation de nombres

Considérons un transducteur piézoélectrique couplé à une structure mécanique, un circuit de charge et une conduite de chaleur. Dans une description électromécanique classique, les conditions de circuit ouvert et de circuit chargé peuvent modifier la réponse mécanique ; les pertes électriques et mécaniques contribuent à la chaleur, et la température peut modifier les propriétés constitutives. Les invariants physiques de la composition doivent inclure la conservation des échanges et les contraintes aux interfaces ; il n'est pas permis de combiner indépendamment ces manifestations comme si chacune possédait son propre budget de ressources. Un port électromagnétique exprime une interface d'échange, pas la totalité du champ.

Si chaque substrat possède une famille de transformations possibles avec ses propres variables, le produit libre de ces familles contient en général des combinaisons conjointes inadmissibles. Par exemple, une même énergie récupérée ne peut simultanément être stockée dans le circuit et dissiper exactement la même contribution dans une résistance sans un autre apport ; le signe des flux doit aussi être cohérent. Cette difficulté n'est pas résolue en ajoutant les b individuels. La structure d'interaction détermine la compatibilité conjointe, tandis que les manifestations agencitiques dérivées des observables peuvent perdre cette structure.

Baez et Fong donnent un précédent mathématique précis : dans une classe de circuits linéaires passifs, une composition de circuits par interfaces est représentable dans une catégorie, et un foncteur de boîte noire oublie le détail interne en préservant le comportement aux terminaux. Les morphismes peuvent porter des relations, non des fonctions uniques. C'est un matériau particulièrement intéressant pour la composition de descriptions réduites ; leur résultat n'autorise pas un passage automatique à tous les systèmes couplés, variables dans le temps, actifs ou hors équilibre. Dans notre investigation, une « boîte noire agencitique » serait un abus si l'on supposait déjà qu'elle préserve les compositions.

### Témoin d'ordre des transformations

Dans le transducteur précédent, distinguons deux opérations physiques : une phase d'échange thermique finie, puis un changement d'état du circuit de charge. Si la température modifie les caractéristiques du transducteur, intervertir les opérations peut modifier le travail électrique, la dissipation et les déformations à l'issue de la phase ; cela se comprend par les lois constitutives et les conditions aux frontières. Un transducteur présentant une rémanence matérielle, dans un régime approprié, pourrait même offrir deux états présentant le même triplet d'observables grossières au terme d'un protocole et des réponses ultérieures différentes à une sollicitation. Un tel exemple nécessite une variable interne et un modèle appropriés. Il ne constitue pas une preuve quantitative de non-commutation universelle et il ne produit aucune observation chiffrée.

Cette réflexion distingue quatre types de composition qu'il ne faut pas assimiler :

- composition physique par interconnexion simultanée et contraintes mutuelles ;
- composition temporelle d'opérations successives sur une structure, éventuellement dépendante de l'état ;
- composition des descriptions partielles à une frontière de mesure ;
- composition de descripteurs agencitiques calculés localement.

La première peut être parfaitement définie et la deuxième dépendre de l'ordre, sans que les deux dernières préservent l'interconnexion. Une quantité ou représentation n'est « composable » que relativement à l'opération et au contrat d'observation considérés. Des mêmes b_mec, b_th et b_em ne permettent pas d'inférer l'équivalence des mécanismes d'interconnexion : l'analyse de 05 suffit déjà à rendre cette implication suspecte.

**Soupçon D-S02.** Ce qui pourrait être commun aux substrats n'est pas d'abord une grandeur, mais certaines relations de compatibilité entre transformations, mécanismes, manifestations et interfaces. La préservation de ces relations serait une propriété à rechercher dans une future théorie de représentation de la structuration. Une catégorie ou une structure relationnelle peut éventuellement aider à déterminer les données minimales à ne pas oublier ; elle ne doit pas être choisie avant d'établir ce qu'elle permet de conserver.

**Objection / limite.** Port-hamiltonien, comportement ouvert, catégories de réseaux, modèles à état interne et théorie de l'identification possèdent déjà des instruments pour chacune de ces distinctions. La seule nouveauté potentielle serait une représentation réduite substantiellement plus efficace de la structuration ou une condition de préservation que les descriptions actuelles ne donnent pas aussi directement. Si elle réinvente une composition existante, elle doit être abandonnée au bénéfice de cette dernière.

## 4. Séance D3 : composer les transformations qui changent les moyens de transformation

**Opération intellectuelle réalisée.** Réexamen de fondements, changement d'échelle, dynamique qualitative et causalité. D03, D04, D10, D16, D17, D18, D23, D24, D25 ; S12, S15, S17, S18, S20, S22, S23, S30, S31 ; ST06, ST07, ST13, ST14, ST15, ST17, ST18. F06 (mémoire de cisaillement), F13 (reprogrammation), F21 (stabilisation dynamique), F30 (effet mémoire), F34 (mémoire bioélectrique). Question : une interconnexion peut-elle non seulement guider une dynamique mais changer durablement les futures transformations admissibles du système ?

### Changement de niveau et coût physique

Une évolution de la température peut entraîner un changement de phase ou de conformation d'un matériau, ce qui change ensuite sa réponse mécanique et son interaction électromagnétique. Une configuration électrique peut commuter une connexion physique qui change les possibilités de conversion, etc. Le processus est une transformation ordinaire du système complet, mais au niveau d'une description réduite il modifie la « règle » applicable. Ce terme ne signifie pas que la loi physique fondamentale change. On peut souvent rétablir une dynamique fixe élargie en incluant les variables internes ou les modes de fonctionnement. Cette objection est essentielle : une « dynamique sur les lois » n'est pas automatiquement un objet indépendant du système d'état augmenté.

**Construction par deux histoires.** Dans un matériau qui présente une hystérésis, préparons conceptuellement deux configurations internes par des histoires thermique et mécanique différentes, puis rapprochons les observables externes (déplacement, volume ou température moyenne, par exemple) à une tolérance définie. Des chargements ultérieurs identiques peuvent donner lieu à des réponses différentes. La température, les contraintes mécaniques et les champs éventuellement couplés, les réserves d'énergie, le temps de préparation et les effets sur la microstructure doivent être inclus ou explicitement exclus de la frontière. Un troisième état peut retrouver la réponse initiale sous une petite sollicitation sans retrouver les mêmes capacités sous un autre régime. Il s'agit du même type de problème général que le témoin de boucle de l'investigation 05, mais dans un terrain où la mémoire matérielle modifie le constituant et non seulement une politique de commande.

Deux conséquences conceptuelles sont utiles :
1. La restauration d'une manifestation ne garantit pas la restauration de ses possibilités de transformation.
2. L'identité d'une réponse à une intervention n'implique pas l'identité des réponses à une classe plus large d'interventions. La classe d'équivalence change avec le contrat d'intervention.

Ces faits sont compatibles avec les acquis sur l'hystérésis, la mémoire, la théorie des systèmes hybrides, l'identification et la viabilité. Aucun nouveau théorème n'est revendiqué. Ce qui serait intéressant est d'établir si une représentation commune peut préserver un ensemble pertinent de possibilités, de manière assez économique pour qu'elle apporte une capacité de comparaison et de prédiction qui dépasse les descripteurs classiques correspondants.

### Réexamen par la boucle informationnelle

Le matériau et son arrangement jouent le rôle Is ; des états de phase ou de liaison peuvent contribuer à Iint ; les agents, sollicitations et configurations environnementales accessibles contribuent à Ipot ; les configurations qui rendent l'effet actuel causalement possible contribuent à Icaus. La manifestation macroscopique peut être mécanique, thermique ou électromagnétique. L'agencité ne devient pas l'un de ces champs ni la dépense énergétique de reconfiguration. Le changement physique peut modifier les rôles, les frontières et les possibilités de la boucle suivante. Le caractère physiquement réalisé est déterminant : une règle écrite dans le logiciel de simulation mais non réalisée par le système ne constitue pas à elle seule une configuration du système expérimenté.

**Soupçon D-S03.** Une notion de « généalogie des possibilités » pourrait caractériser les transformations des structures qui rendent possibles d'autres transformations, sans préjuger d'une propriété scalaire. À examiner dans un contexte concret où elle évite de reconstruire tout l'état interne ou donne une prédiction falsifiable plus simple qu'une représentation classique. Cette piste rejoint la question centrale de la structuration, mais ne réactive pas automatiquement les projets historiques A/B/M-SLAB.

**Critère d'abandon.** Si une modélisation hybride conventionnelle ou un modèle à variables internes offre la même prédiction et la même interprétation au même coût de mesure, la nouvelle représentation ne constitue pas une contribution substantielle. Si les faits requis pour départager sont inobservables, le résultat doit être formulé comme impossibilité conditionnelle, ou suspendu, et non sous une forme générale invérifiable.

## 5. Confrontation interne des trois séances

Les trois constructions ne constituent pas trois découvertes. Elles dégagent un problème commun mais des niveaux distincts : D1 concerne la différence entre admissibilité, actualisation et réalisation ; D2 les conditions de compatibilité et les pertes produites par l'interconnexion et l'observation ; D3 la transformation historique de ces conditions.

| Piste | Ce que le monde possède déjà | Ce qu'une réussite nouvelle apporterait | Risque / décision |
|---|---|---|---|
| D-S01, comparaison par possibilités et actualisation | Contrôlabilité, viabilité, systèmes ouverts, identification et états étendus | Une représentation opérationnelle particulièrement simple des différences de structuration entre réalisations | Risque fort de reformulation du contrôle ; poursuivre seulement sur contrat discriminant. |
| D-S02, préservation structurelle sous composition | Relations composables, Dirac, ports, GENERIC et modèles de réseaux | Un critère permettant de décider quelles descriptions réduites conservent la distinction entre comportements des constituants et de leur composition | Piste centrale, à maturer sans supposer de catégorie universelle ni de loi d'agrégation. |
| D-S03, généalogie des possibilités | Variables internes, états hybrides, mémoire, reconfiguration | Prévision ou diagnostic de perte/restauration de possibilités après transformation avec mesure ou coût réduits | À rapprocher de D-S02, sans imposer qu'elles soient identiques. |

### Conjecture de travail et programme discriminant futur

L'intérêt ne réside peut-être pas dans une grandeur agencitique globale mais dans la **compatibilité structurale des représentations après composition et changement de configuration**. Examiner la question : quand une représentation réduite d'une manifestation conserve-t-elle les distinctions nécessaires pour prévoir la réponse du système une fois interconnecté ou reconfiguré ? L'agencité historique est une candidate de représentation, pas son résultat obligé. Le fait qu'un observateur ne puisse pas reconstruire un état interne ne prouve aucune supériorité de cette candidate.

Pour qualifier une piste (ultérieurement, non dans ce premier passage) : délimiter le système matériel et les ports ; fixer les transformations admissibles et le scénario historique ; expliciter les réserves, pertes et contraintes ; construire des familles de descriptions qui concordent en nominal ; comparer leur comportement lorsqu'un couplage ou mécanisme varie ; confronter la représentation aux meilleures descriptions comportementales, modèles à variables internes, méthodes d'identification et réductions classiques, à budget d'information et de mesure comparable. Conserver les b_mec, b_th et b_em séparément si leurs calculs sont théoriquement et métrologiquement établis. Vérifier la présence des observables nécessaires, l'histoire, les repères et les paramètres ; ne pas inventer les champs, les thermodynamiques ou une mesure. Exiger une conséquence discriminante avant d'investir dans une expérimentation. Réfuter la réduction si elle ne survit pas au changement de contrat d'interconnexion, ou si une description classique résout la même question sans coût supplémentaire.

### Orientations suspendues ou écartées

- Chercher une énergie, force ou source agencitique dans les équations : erreur de catégorie selon les fondements et aucune nécessité physique identifiée.
- Identifier b à Icaus : rejet conceptuel. Confondre Ieff mesurée avec sa cause : rejet.
- Postuler une somme des trois agencités, une norme globale ou une métrique universelle : rejet en l'état, faute de règle de compatibilité dimensionnelle, informationnelle et physique.
- Postuler une géométrie symplectique unique ou supposer les trois substrats intégralement équivalents : rejet ; les contraintes de dissipation, les champs distribués et les niveaux d'observation s'opposent à une identification immédiate.
- Employer un descripteur calculé sur la seule trajectoire mécanique pour identifier toute organisation interne ou l'irréversibilité : déjà infirmé par l'expérience ou hors domaine.
- Recherche de nouvelles corrélations sur les 194 472 lignes : mise en réserve ; aucune telle analyse nouvelle n'est justifiée par ce passage.
- Appeler l'état augmenté une nouvelle physique : rejet. La construction n'a d'intérêt que si elle permet une nouvelle conséquence, un contrat de réduction ou un avantage vérifiable.

## 6. Sources primaires internationales consultées et limites

Recherche documentaire ciblée portant sur les résumés des publications et les PDF indexés ; pas une revue exhaustive ni une validation complète des théorèmes à ce stade. Les rapprochements ci-dessus sont des interprétations de la présente campagne, non des affirmations de ces auteurs sur l'agencité.

1. M. Grmela, H. C. Öttinger (1997), « Dynamics and thermodynamics of complex fluids. I. Development of a general formalism », Physical Review E 56, 6620. [DOI](https://doi.org/10.1103/PhysRevE.56.6620). Structure des dynamiques réversibles et irréversibles à un niveau de description établi.
2. H. C. Öttinger, M. Grmela (1997), « Dynamics and thermodynamics of complex fluids. II. Illustrations of a general formalism », Physical Review E 56, 6633. [DOI](https://doi.org/10.1103/PhysRevE.56.6633). Exemples d'application et identification des éléments de la dynamique.
3. A. van der Schaft, B. Maschke (2013), « Port-Hamiltonian Systems on Graphs », SIAM Journal on Control and Optimization 51, 906–937. [DOI](https://doi.org/10.1137/110840091). Interconnexions géométriques, stockage, dissipation et conditions aux ports.
4. M. Dalsmo, A. van der Schaft (1999), « On Representations and Integrability of Mathematical Structures in Energy-Conserving Physical Systems », SIAM Journal on Control and Optimization. [DOI](https://doi.org/10.1137/S0363012996312039). Composition conservant la puissance et structures implicites.
5. J. C. Baez, B. Fong (2018), « A Compositional Framework for Passive Linear Networks », Theory and Applications of Categories 33. [Article](https://tac.mta.ca/tac/volumes/33/38/33-38abs.html), [prépublication](https://arxiv.org/abs/1504.05625). Composition par interfaces et oubli du détail interne préservant le comportement extérieur, dans la classe indiquée.
6. J. C. Willems (2007), « The Behavioral Approach to Open and Interconnected Systems », IEEE Control Systems Magazine 27(6). [Article](https://ieeexplore.ieee.org/document/4384643/), [texte auteur](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf). Description par trajectoires conjointement admissibles et variables partagées.

## 7. Verdict indépendant

**Acquis classiques :** comportement admissible, contraintes d'interconnexion et de bilan, possibilité de représenter réversibilité et irréversibilité, état interne/histoire, perte de distinctions par une projection.

**Définitions et doctrine du mandat :** cinq rôles de l'information dans la boucle, information matériellement réalisée, agencité conceptuellement entre articulation structurante et manifestation effective, trois manifestations distinctes et non agrégées.

**Résultat de maturation :** distinction de trois niveaux (admissibilité, actualisation, réalisation), de quatre opérations de composition, et problème de préservation des distinctions nécessaires au comportement conjoint et après transformation. Deux exemples de dispositifs électrothermomécaniques et un exemple de matériaux à mémoire ont servi à mettre les concepts en tension avec les lois connues. Ce sont des expériences de pensée, pas des mesures ou des démonstrations quantitatives.

**Priorité scientifique proposée :** D-S02, puis D-S03, avec D-S01 comme fondement de méthode. Une éventuelle réduction caractérisant des compositions de possibilités sans perdre les réactions pertinentes constitue une orientation fertile, uniquement si elle dépasse les formalismes classiques à contrat égal. Dans le monde actuel, ces formalismes permettent déjà d'expliquer les phénomènes imaginés ; le monde ne perdrait rien de scientifique si nous ne faisions que les renommer. En revanche, une condition vérifiable de réduction qui préserverait une structure pertinente et diminuerait la quantité d'information nécessaire aurait un intérêt réel pour comprendre et comparer des systèmes hybrides. Aucun tel avantage n'est démontré ici.

**Aucune formule nouvelle, aucune agrégation, aucun changement de théorie, aucune expérience numérique ou physique déclarée ; aucune priorité internationale revendiquée.** D'autres perspectives disciplinaires peuvent démentir ou restreindre ces orientations lors de la confrontation, sans obligation d'unification.
