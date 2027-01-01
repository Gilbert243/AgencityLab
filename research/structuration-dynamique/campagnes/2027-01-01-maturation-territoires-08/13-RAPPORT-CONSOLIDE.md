# Campagne 08 — Rapport de maturation intégrale et compositions avancées
**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab**  
**1er janvier 2027, branche research/structuration-dynamique.**

## 1. Mission, exécution et limite

La campagne 06 a construit 29 entrées regroupées en 25 unités provisoires. La campagne 07 a approfondi trois compositions (quotients de compatibilité, régularisation de contraintes, stabilité statique ternaire). Le présent travail revient sur l'ensemble, sans transformer ces entrées en résultats à confirmer et sans chercher une géométrie de l'agencité.

Six investigations indépendantes et la coordination ont couvert sept territoires, puis six confrontations croisées ont été menées. La voie A a étudié les objets, axiomes, opérations et invariants ; la voie B a produit des compositions, généralisations et contre-exemples analytiques. Les carnets indépendants sont conservés, ainsi que leurs preuves, codes et résultats exacts. La coordination a rejoué les programmes et confronté leurs hypothèses. Les 26 démarches, 31 soupçons, 18 stratégies et 38 phénomènes ont été consultés à partir des registres et explicitement mobilisés dans les séquences documentées ; une revue des éléments moins directement exploités a ajouté des stress tests sur mode spatial, mémoire, horloge et changement de frontière. Cette couverture **ne signifie pas** que 38 phénomènes aient été expérimentalement reproduits, ni que toutes les publications référencées aient été relues intégralement. Certaines sources ont été vérifiées seulement au niveau du résumé ou restent inaccessibles ; les rapports le signalent.

Le but est un patrimoine mathématique défendable : aucune nouvelle loi physique revendiquée, aucune priorité mondiale établie. L'identité d'un objet mathématique classique reste utile. Le présent passage clôt sa maturation pour les contrats déclarés, non les questions ouvertes en mathématiques/pure physique.

## 2. Les sept territoires et leurs résultats

| Territoire et unité | Maturation intrinsèque et composition |
|---|---|
| **Mécanique** M1–M3 | Frontière exacte d'holonomie géométrique sous variations de forme ; trois couches calibrées suffisent dans la classe conforme mécanique considérée alors que deux peuvent laisser une transformation fractionnaire du potentiel ; projection successive de deux contraintes unilatérales exacte uniquement pour orientations colinéaires ou orthogonales métriques ; cônes singuliers orientés. |
| **Thermodynamique** T1–T3 | Cône de vitesses passives et criterion de coupures ; mêmes états et premier jet mais frontières 100 J/150 J ; famille affine complète de Laplaciens indiscernables, partition dissipative directe 25%/75% à mêmes trajectoires. Le complément T3 marqué démontre le défaut KL et une borne exacte sous plafond d'affinité. |
| **Électromagnétisme** EM1–3 | Électrostatique : m−1 modes invisibles à la seule donnée tangentielle, matrice capacité et élimination ; deux mesures spectrales positives identiques sur une famille arbitraire finie de sondes/moments mais différentes ailleurs, identification sous borne d'ordre n ; diffusion singulière et phase avec temps de préparation. |
| **Mécanique–thermodynamique** MT1–3 | Forme de travail non exacte sur chemins d'une distribution pourtant dω|D×D=0 ; caractérisation nécessaire/suffisante des canaux gaussiens harmoniques et capacité commune instantanée ; ordre Markov dissipatif et embeddabilité, determinant et borne de norme. |
| **Mécanique–électromagnétisme** ME1–3 | Classification cohomologique des cotangents magnétiques, invariance de classe par Faraday sous hypothèses ; terminaison passive et ordre de rigidité réduit, stabilité dynamique ; image conjointe de forces modales et critère de suffisance sous transformations. |
| **Thermodynamique–électromagnétisme** E1–3 | Legendre singulier ; correction dissipative du Schur non symétrique exacte et fermeture relationnelle maximalement monotone si bloc interne singulier ; bilans multipuits et gamme exacte d'entropie. Réponse thermique complexe RC relie les ensembles statiques à une relaxation finie. |
| **Triple** neuf familles | Hypergraphes de compatibilité et de réduction exacte ; coûts et catégories de chemins; congruence comportementale pondérée ; différences mixtes et crochets ; dualité chemins/coupures ; stabilisateur au quotient commun ; relations de Dirac à rang variable et limite effective ; holonomies affines ; cycles et stabilité statique/dynamique distinctes. Parité généralisée et Helly complètent T7.1. |

Voir [cartographie exhaustive](01-CARTOGRAPHIE-STRUCTURES.md) pour tous les identifiants d'origine. Les dossiers 02/03/04 donnent les démonstrations et limites. Les trois compositions de 07 ont été approfondies : A devient géométrie combinatoire d'obstructions, B devient limite générale effective et plusieurs extensions contradictoires, C devient classification par cycles et comparaison statique/dynamique.

## 3. Les trois ensembles de résultats qui me paraissent les plus féconds

### 3.1 Structures de compatibilité et de réduction exactes

Nous savons désormais séparer des propriétés qui étaient auparavant juxtaposées. Une relation finie de contraintes possède des noyaux minimaux incompatibles. Leurs témoins engendrent un hypergraphe dont les colorations propres sont exactement les partitions préservant l'existence de témoins. Il peut ne pas exister de plus grosse partition exacte. Conserver l'existence, conserver chaque fibre et conserver tous les contextes extérieurs sont trois contrats distincts.

La catégorie enrichie des chemins montre un autre défaut : l'optimisation min-plus sur un quotient peut utiliser deux minimisateurs intermédiaires incompatibles et annoncer un coût fictif. Le témoin abstrait donne zéro au lieu de neuf. Dans une autre classe, un réseau de chaleur persistant oblige à un coût de taux joint 2 alors que les optima indépendants donnent 7/6. Dans les canaux gaussiens, deux programmes qui réalisent rigoureusement le même canal, le même cumul et le même pic peuvent être compatibles avec des partenaires différents du fait de leur horaire. Rien n'est supposé gratuit. Le profil temporel peut être l'information minimale pour tous les partenaires dans le contrat étudié.

La confrontation T02/ME3/T7 donne une obstruction encore différente : un quotient qui prédit tous les mots de transformations et leurs coûts peut masquer l'impossibilité d'une préparation commune. Les holonomies affines ont alors une classe de défaut dans un quotient du système empilé restreint au noyau d'observation. Deux réflexions cachées peuvent être individuellement réalisables et toutes leurs réponses visibles identiques sans point fixe commun. Le critère de relèvement est une condition algébrique exacte.

La valeur de cette famille est de distinguer **prédiction, composition et réalisation**. Ce n'est pas une propriété d'une nouvelle grandeur et les antériorités en théorie des contraintes, abstraction, automates et optimisation sont fortes.

### 3.2 Géométrie des transformations singulières

Le résultat spécifique le plus général de la coordination prolonge 07-B. Pour A(t)=A0+t A1+o(t), λt²→γ strictement positif, le limiteur (I+λ A(t)*A(t))^−1 converge vers l'opérateur sur ker A0 donné par l'inverse de I+γ E*E, où E est la projection de A1|ker A0 sur le complément de l'image de A0. La première variation brute n'est donc pas la première variation effective : une correction d'ordre t dans les directions éliminées peut compenser une partie du signal. La preuve variationnelle est générale en dimensions finies, revue indépendamment et contrôlée sur 90 exemples rectangulaires.

La confrontation ajoute quatre limites importantes :
- **Inégalités unilatérales :** la bonne réduction est une pénalité sur le cône quotient/polaire des lignes identiquement actives, et la limite devient en général non linéaire. Les deux orientations d'un point singulier ne sont pas interchangeable.
- **Second ordre :** deux restrictions simultanées de préparation et de lecture génèrent une sensibilité t² malgré une perte de premier ordre dans chacune isolément. Pour le témoin bilinéaire, les deux échelles λt² et λt⁴ conduisent à des limites distinctes (coefficient effectif 1/4 après élimination des nuisances).
- **Fermeture accrétive :** MB peut être vu comme une résolvante de fermeture passive et s'étend à une partie non symétrique accrétive. La fermeture des blocs limites n'est pas nécessairement la limite des graphes de fermetures.
- **Diffusion complexe :** des boucles à Gram positif exactement identique peuvent donner des réponses de phase opposées. La régularisation positive n'est donc pas une représentation universellement suffisante. Le temps de préparation, la circulation et l'amortissement déterminent la portée du contraste. Une limite stationnaire ne certifie pas un résultat à horizon fixé.

Ces objets sont des structures de transformations, de rang, de relations linéaires ou monotones et de limites. Leurs modèles physiques particuliers restent à établir. Les perturbations SVD, méthodes de pénalité, relations monotones et réseaux passifs sont des antériorités majeures. Nous ne confondons pas cette maturation avec une découverte mondiale.

### 3.3 Espace des descriptions, identifiabilité et invariances

Les résultats suivants montrent des formes différentes de perte d'information dans les représentations :
- Dans une classe mécanique conforme, les **trois** couches géométriques calibrées suffisent au pire cas où deux ne suffisent pas. En présence d'un champ magnétique non nul et de courbes orientées complètes, la parité des termes donne un seuil **deux** (antériorités fortes de rigidité magnétique, déclassé comme nouveauté).
- Pour des corps thermiques de capacité égale, la trajectoire excite un sous-espace de Krylov ; les laplaciens compatibles diffèrent par des opérateurs symétriques qui l'annihilent. Le réseau positif fournit un témoin exact où 25% ou 75% de la production sont localisés dans une liaison, même trajectoire et même somme.
- En électromagnétisme, l'interpolation finie des moments/sondes peut être exacte sans déterminer la réponse ailleurs. Sous borne d'ordre n, 2n contraintes adéquates et exactes suffisent. En dehors d'une zone uniformément régulière, une faible différence constitutionnelle peut devenir une différence de phase macroscopique.
- Sur un opérateur symétrique inconnu H, observer ⟨v,Hu⟩ avec u∈U et v∈V mesure un espace de rang rs−k(k−1)/2 où r=dim U, s=dim V, k=dim(U∩V). Même U+V=E ne garantit pas l'identification de H ; une restriction d'expérience double peut engendrer un effet de second ordre dans le conditionnement.
- Pour les systèmes contrôlés stochastiques, l'égalité de toutes les lois **conjointes** des histoires sous interventions prédéterminées implique (et réciproquement) l'égalité pour les politiques adaptatives bornées qui consomment exactement les mêmes informations ; les marges terminales ne suffisent pas. Il faut distinguer coût d'action, résultat et préparation.
- Le stabilisateur de la jonction idéale L=ΣL_i impose un automorphisme commun des quotients de port. Préserver la puissance localement n'est pas préserver l'interconnexion. Les holonomies affines et la classification des signes cycliques sont d'autres formes de symétrie à ne pas identifier à la stabilité physique.

Ces énoncés sont pour la plupart des reconstructions ou extensions internes de théories connues. Ils constituent des conditions et obstructions à conserver lorsque l'on change de représentation, plutôt qu'une justification immédiate d'une théorie nouvelle.

## 4. Confrontation, résultats négatifs et décision

Les six [contre-expertises](11-CONTRE-EXPERTISE/INDEX.md) n'ont pas effacé les contributions individuelles. Elles ont confirmé les preuves dans leurs hypothèses, ajouté des contre-modèles et des extensions, déclassé les rapprochements déjà fortement couverts. Les [contre-exemples](08-CONTRE-EXEMPLES/INDEX.md) montrent notamment :
- un test de fermeture local ou une paire peut perdre une condition globale ;
- une réduction exacte sur son langage n'est pas toujours exacte pour la réalisation physique ;
- une même représentation quadratique peut perdre une phase ;
- l'identifiabilité algébrique exacte ne fournit pas la robustesse au bruit ;
- la stabilité statique d'une Hessienne et la stabilité spectrale d'un système différent ne sont pas interchangeables ;
- division par un pivot singulier, inversion de flots dissipatifs ou agrégation d'une entropie sans préciser frontière sont des extrapolations invalides.

Les [décisions](12-REGISTRE-DES-DECISIONS.md) distinguent ce qui demeure comme structure mathématique, ce qui est réfuté sous contrat et ce dont la qualification physique ou internationale est suspendue. Les références primaires établissent de fortes familles d'antériorité ; les recherches n'autorisent aucune affirmation d'originalité à l'échelle internationale. Les symboles et définitions historiques ne sont pas modifiés.

## 5. Vérification et patrimoine

Les programmes associés ont réellement été exécutés; la coordination a rejoué les scripts des territoires 1 à 7 et les scripts de confrontation accessibles. Les valeurs concordent avec les sorties initiales; les contre-expertises sans script distinct sont indiquées comme telles. [Inventaire de vérification](10-VERIFICATIONS-REPRODUCTIBLES/REPLAY.md). Une vérification numérique contrôlée n'est ni une preuve par simulation ni une expérience matérielle. Les démonstrations se trouvent avec les objets et leurs conditions.

Ce passage laisse à disposition des objets de plus grande profondeur et information sur leurs rapports : ordres, catégories, fibres, groupoïdes, cônes, espaces de contraintes, quotient, opérateurs, transformations et limites. La prochaine mission éventuelle pourra choisir de les particulariser, construire de nouvelles structures ou approfondir certaines antériorités, mais nous ne lui imposons pas une application à l'agencité.

**Aucune géométrie agencitique n'a été construite.** Is, Iint, Ipot, Icaus, Ieff et l'ordre conceptuel de la théorie demeurent distincts. Les manifestations mécanique, thermodynamique et électromagnétique ne sont ni sommées ni ramenées à une norme commune. La lettre réservée à l'agencité demeure réservée. Le patrimoine historique et la branche main sont intacts.
