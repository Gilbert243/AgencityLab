# Grandeurs physiques et agencitiques : réexamen des fondations et relations mixtes (investigation 04)

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** 1 janvier 2027. Recherche théorique et computationnelle ; non évaluée par les pairs. La théorie, ses volumes, les campagnes et leurs paramètres sont conservés.

## Synthèse scientifique

Après l'investigation 03 publiée au [commit 4fbee70](https://github.com/Gilbert243/AgencityLab/commit/4fbee70bad6b33984e88da99c36128a1edc77a4e), le mandat demandait de dépasser la collecte de corrélations et de revenir aux fondements scientifiques. Cinq investigations indépendantes ont été engagées simultanément, suivies d'une confrontation ; une sixième construction de composition a été réalisée lors de la coordination. Elles ont réellement exploré des phénomènes et effectué des calculs. On ne les assimile pas à six découvertes ni à six expériences matérielles.

**Trois contributions à conserver**, au sens de résultats de recherche dans le cadre étudié :

1. **Covariance et composition :** la paire β, Θ ne constitue pas à elle seule une description fermée pour changer de repère inertiel ou composer un CRM vectoriel. Des lois exactes retrouvent cette fermeture en joignant des grandeurs classiques historiques. Cette observation précise la signification physique de l'agencité mécanique.
2. **Relation inverse entre agencité et forces en mouvement circulaire/hélicoïdal :** en régime géométriquement défini, les deux familles de variables permettent de caractériser une force transverse et la répartition de l'énergie cinétique ; le régime révèle également des familles de forces indiscernables, même avec toute l'histoire des valeurs agencitiques. Les singularités et le bruit empêchent d'en faire un nouveau moyen universel de mesure.
3. **Frontière entre dynamique observée, temporalité et thermodynamique :** les grandeurs agencitiques mécaniques ne déterminent pas la production d'entropie dans un système mécanique-électrique-thermique. Le renversement temporel peut être relié exactement par une identité de bord, mais ne constitue pas un détecteur universel d'irréversibilité. Des contre-exemples physiques idéalisés et les données des campagnes étayent la séparation.

Les relations positives sont exactes sous leurs hypothèses, non des fits statistiques. Les antériorités des éléments mathématiques et physiques sont identifiées. Aucune priorité internationale ni nouvelle loi autonome de la nature n'est revendiquée. Les méthodes peuvent dépasser le cadre de la théorie ; ne pas les baptiser découvertes pour cette seule raison.

## 1. Méthodologie historique réellement utilisée

Référentiel immuable : [01 — méthodologie](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/01-REFERENTIEL-METHODOLOGIQUE.md), [soupçons](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/03-SOUPCONS-SCIENTIFIQUES/REGISTRE.md), [stratégies](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/04-STRATEGIES-DE-DECOUVERTE/REGISTRE.md), [espace de découverte](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/08-ESPACE-DE-DECOUVERTE/CONTRAT.md). Les démarches historiques sont des inspirations intellectuelles, pas l'affirmation qu'une étude reproduit le travail ou les découvertes de ces scientifiques.

| Exploration | Démarche inspiratrice réellement mobilisée | Soupçon et opération discriminante |
|---|---|---|
| Symétries | Einstein : remettre en question le repère ; Galilée/Newton : lois de changement de repère ; Noether : distinguer invariance et covariance | S11/S14/S18 ; ST01/ST03/ST08/ST10/ST11/ST12/ST13/ST18. Deux trajectoires localement indiscernables, puis changement inertiel. |
| Dynamique inverse | Newton : relation quantité de mouvement/force ; Maxwell : rapprochement des descriptions ; Einstein : cas-limites et reconstruction | S03/S11 ; ST06/ST08/ST13. Cercle, ligne et hélice ; conditions de fermeture et de non-identifiabilité. |
| Thermodynamique | Rapprochement des bilans mécaniques, électriques et thermiques ; composition et séparation de frontières | S01/S05/S06/S10/S13/S28 ; ST04/ST08/ST13/ST14/ST16/ST18. Même observables mécaniques et mêmes bilans électriques mais répartition de chaleur différente. |
| Réversibilité | D01 Newton, D04 Einstein, D08 Prigogine, D11 Noether, D16 Curie, D17 Landauer/Bennett, D26 Onsager | S03/S10/S14/S26/S28 ; ST01/ST03/ST04/ST08/ST10/ST13/ST18. Systèmes hamiltoniens fermés et trajectoires circulaires dissipatives entretenues. |
| Contre-expertise | Démarche d'inversion, réciprocité, conditionnement et contrôle des frontières | Déduction indépendante d'une identité de sommation par parties, épreuves numériques et exactes. |
| Coordination / composition | Unification des descriptions, changement de représentation et d'échelle | S09/S15/S29, ST03/ST04/ST06/ST07/ST12. Reconstituer une observation jointe à partir de moments physiques et valeurs finales locales. |

Les cinq agents ont produit indépendamment leurs premiers raisonnements sans recevoir les conclusions d'une autre piste. Les deux déductions de la relation de bord ont émergé indépendamment ; elles ont été rapprochées, non comptées deux fois. Une contre-revue a vérifié le signe du cercle, le domaine de Nyquist, la différence entre force discrète et vraie, ainsi que le témoin discret du changement de repère. La confrontation n'est pas une validation physique indépendante. Les rapports détaillés gardent leurs calculs et limites.

Le corpus de départ est celui de 194 472 observations (72 trajectoires brutes, 38 distinctes) ; exact SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2` et code stabilisé `193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688`. Les mêmes trajectoires sont parfois utilisées dans plusieurs contrôles : les effectifs ne s'additionnent pas en observations indépendantes. Les tests des 03 et 02 ne sont pas relancés ni réattribués comme des expériences nouvelles. Les résultats des nouveaux modèles idéalisés sont séparés des archives ; aucune mesure réelle matérielle effectuée.

## 2. Première contribution : fondements de la covariance et de la composition

### Relativité galiléenne : une nécessité de réexaminer le mot « intrinsèque »

L'état de vitesse et l'énergie cinétique dépendent du repère ; les lois de la mécanique covarient. La translation spatiale constante est différente d'un changement de vitesse inertielle. Dans le CRM vectoriel archivé, le changement de repère r' = r−ct+d altère les corrélations historiques normalisées. Les moments classiques des blocs de position/vitesse et leur covariance avec le temps fournissent une transformation algébrique exacte de β et Θ. La transformation ne se ferme pas sur β, Θ, position, vitesse, accélération, force, énergie et puissance **à l'instant terminal**.

Le témoin discret contient deux trajectoires à x=v_c=a_c=0 et β=−0,285979+0,277947i, Θ=−0,771156. Après le même changement inertiel transverse de 3 m/s, leurs β deviennent 0,487847−0,062601i et 0,506212−0,160765i. Les valeurs mécaniques locales dans le nouveau repère sont encore identiques. Le témoin continu λt³ est distingué du témoin discret (dont l'interpolant polynomial ne garantit pas la dérivée continue nulle).

Sur les archives, quatre boosts ont été vérifiés sur 191 352 points intérieurs chacun, écart de reconstruction de β au plus 2,61×10⁻¹⁶. Le boost de 10 m/s transverse change b en moyenne de 7,432 W·nat. Un mouvement rectiligne libre de force nulle peut même posséder un b non nul et variable selon l'observateur ; au repos exact, l'orientation peut ne pas être définie. Cela ne réfute pas une mesure définie dans un repère donné. Cela réfute une interprétation non qualifiée de β mécanique comme propriété scalaire indépendante de l'observateur.

[Rapport, preuve et données de covariance](unification/RAPPORT-UNIFICATION.md).

### Composition hiérarchique : même état local, deux descriptions jointes

Le volume avancé définit le flux multivarié extensif par somme des flux individuels. **Le CRM vectoriel des campagnes est une autre convention.** Une somme de flux ne doit pas être confondue avec l'application du CRM à un vecteur global.

Pour la somme orthogonale de sous-espaces à références et pas communs, les valeurs finales βᵢ, Θᵢ, la cinétique Kᵢ, la puissance résultante Pᵢ et les dispersions classiques des blocs permettent de reconstruire exactement la grandeur vectorielle jointe. Les sept statistiques classiques dérivées sont additives et autorisent une agrégation hiérarchique. C'est une conséquence des produits scalaires, non une nouvelle loi matérielle ; les moments classiques seuls donnent déjà les mêmes informations.

Dans six constructions contrôlées, βᵢ, Θᵢ, Kᵢ et Pᵢ restent identiques, mais faire varier un ancien bloc de position déplace b_joint de 0,326183+0,432626i à 0,386880−0,419634i W·nat. Écart 0,854418 W·nat. Le calcul joint n'est donc pas fermé sur les grandeurs finales locales et les seuls états cinétiques instantanés. Dans 36 paires virtuelles des campagnes et 95 712 instants, l'équation de composition retrouve exactement le CRM joint à 1,24×10⁻¹⁴ W·nat près. À puissance de référence égale, l'écart du joint à la moyenne des deux flux peut atteindre 9,593 W·nat. Ces paires ne sont pas des robots physiquement couplés et cette divergence ne démontre pas l'émergence d'une nouvelle énergie.

[Rapport de composition et expérience](orchestration/COMPOSITION.md).

**Ce que le monde connaissait et ce qu'on apporte :** lois galiléennes, moments et calcul distribué des covariances sont classiques. Nous déterminons explicitement les conditions de fermeture, leurs obstructions et une forme mixte vérifiable pour la convention actuelle. Le gain possible est la comparabilité des mesures et l'agrégation sans transférer toutes les trajectoires. Le coût et la précision par rapport aux moments classiques ne permettent pas encore de revendiquer une meilleure méthode. Sans ces résultats, on risque de prendre un effet de repère ou d'agrégation pour une propriété dynamique du système. Aucun changement du volume théorique ni de ses définitions.

## 3. Deuxième contribution : loi conditionnelle des forces et régime hélicoïdal

Pour le mouvement circulaire uniforme continu de masse m, vitesse v et pulsation de rotation de module ω, les deux blocs CRM sont des rotations d'angle ωw. Ainsi

```text
Θ = ωw modulo 2π, ω≥0
β = log[(e+τ sqrt(2K/m)/Aref)/(e+1)] exp(iΘ)
F_perp = ω sqrt(2mK)
exp(i w F_perp / sqrt(2mK)) = exp(iΘ).
```

Le sens de rotation n'est pas identifiable (orthogonalité/réflexions). Au pas discret δ, la force issue de la seconde différence et Kc de la vitesse centrée suivent la relation exacte avec atan(δ Fδ/(2√(2mKc))) et w/δ, sous Nyquist strict 0<ωδ<π ; ne pas appeler Kc la vraie énergie instantanée à pas fini. Une unique branche de fréquence connue de largeur <2π/w rend l'inversion possible. Une série de Θ constamment égale ne permet pas de retrouver le nombre de tours perdu par le module 2π. Un mouvement rectiligne et un mouvement circulaire ayant accompli un nombre entier de tours par fenêtre peuvent avoir toutes les valeurs finales identiques, à énergie fixée, et des forces différentes. À Kc=29,04 J et δ=0,025 s, les témoins rectiligne et circulaires ont les mêmes valeurs finales mais les forces discrètes prennent les valeurs 0, 66,37, 199,64, 542,27 et 1 076,12 N. À Kc=6 J, β peut s'annuler alors que la force transversale est non nulle ; Θ doit être conservée distinctement de arg(b). 176 configurations, 110 928 évaluations intérieures, erreur β maximale 1,61×10⁻¹³, erreur de phase maximale 7,95×10⁻¹¹.

**Généralisation constructive :** pour une hélice circulaire uniforme, une fraction λ décrit la part transverse de la variance de position centrée, et φ=ωw. Si s est la quantité déduite de β, Θ et Kc par l'inversion du contraste, alors les deux observables de la structure impliquent M=1−λ+λ cosφ, O=√λ sinφ. Poser x=1−s cosΘ, y=s sinΘ. On obtient

```text
λ = x²/(2x−y²),
exp(iφ) = 1−x/λ + i y/sqrt(λ).
```

Condition : branche de fréquence connue, x>0, dénominateur positif et λ dans son domaine physique. De là, on déduit la fréquence, la partition de l'énergie cinétique transverse/axiale et la force transverse en utilisant la géométrie de la fenêtre. Les cas dégénérés (nombre entier de tours notamment) ne sont pas déclarés "mesurés". Dans 24 cas réguliers sans bruit, quantile P95 maximal d'erreur de fraction ≈1,13×10⁻¹⁰, pulsation ≈1,90×10⁻¹¹ ; six cas à tour entier correctement non identifiables. Pour ω=0,8 rad/s, pas 0,025 s, les trois fractions cinétiques observables 0,991803 ; 0,828767 ; 0,5 sont retrouvées, force discrète 21,120704 N. Contrairement au cercle pur, ces relations inverses composent effectivement grandeur finale, énergie et géométrie de l'historique.

**Qualification sévère :** bruit de position indépendant de 0,1 mm, cas ω=0,8 : erreur de fréquence P95 de 0,159 rad/s, contre 5,8×10⁻⁶ par l'estimateur classique de phase avec axe connu ; erreur de force P95 8,14 %. Près de ω=0,15, erreur de force 316,6 %. C'est un résultat de représentation exacte et d'identifiabilité conditionnelle, pas une nouvelle métrologie universelle et pas un avantage établi sur une trajectoire classique. Le second témoin, 32 hélices à Kc=29,04 J et part transverse entre 1 % et 100 %, confirme l’impossibilité dans le cas entier de tours : mêmes β≈0,279698, Θ≈0 et P=0, mais Fδ de 6,64 à 1 076,12 N ; même en connaissant la branche k=1, les forces diffèrent de 6,64 à 66,37 N. L’information réduite est insuffisante dans plusieurs régimes.

**Contre-expertise inter-agents décisive.** L’inverse reste exact sous boost axial admissible, tandis qu’un boost transversal à l’axe matériel peut briser la famille du mouvement dans ce repère tout en satisfaisant tous les tests algébriques de l’inverse. Les changements de repère de 1, 2 et 3 m/s donnent une erreur de force P95 jusqu’à 178,4 %, malgré la force physique inchangée. C’est une preuve de non-suffisance des seules β, Θ et K pour certifier le régime géométrique. Il faut un repère relatif à l’axe matériel et une admissibilité indépendante. Voir [contre-revue hélice](unification/RAPPORT-UNIFICATION.md) et [mesures](unification/resultats/helix_frame_review.csv).

[Démonstrations, données, stress tests](dynamics/RAPPORT.md).

## 4. Troisième contribution : séparation dynamique, flèche temporelle et thermodynamique

### Composition électromécanique et thermique

Un mouvement prescrit et son histoire intégrale peuvent être les mêmes pour deux alimentations électriques ayant différentes résistances, avec des tensions compensées : la mécanique et son b restent identiques tandis que la chaleur dissipée diffère. Plus instructif : **à résistance totale identique**, distribuer la dissipation entre deux réservoirs isothermes de températures différentes. Le même courant, tension, puissance, énergie et chaleur totale, le même mouvement et les mêmes grandeurs finales ne fixent pas la production d'entropie. Dans le modèle idéal, à chaleur Joule Q, la contribution entropique est Q[α/T_froid+(1−α)/T_chaud] ; la contribution de l'amortissement reste inchangée. Le domaine identifié est Σ∈Q_m/T_m+Q_J[1/T_h,1/T_c] ; l’erreur absolue pire cas de toute estimation à partir des mêmes observables est au moins Q_J|1/T_c−1/T_h|/2. Si un seul bain de température connue est réellement disponible, cette ambiguïté spécifique disparaît. La relation de répartition est classique ; elle devient ici un contre-exemple à des interprétations trop larges du b mécanique et aux réductions qui ignorent les températures et interfaces.

Exemple non résonant, R total=4 Ω, pas 0,025 s, bains à 280/350 K : intégrale |b|=17,775843 J·nat, Joule=9,818095 J et énergie électrique d'entrée=10,670829 J fixes ; l'entropie change de 0,030894 à 0,037907 J/K. Quatre scénarios, 900 lignes de bilan (765 satisfont les limites de tension/courant du modèle), 16 intégrations dynamiques indépendantes de contrôle (Radau, écart position max 1,23×10⁻¹⁰ m) ; résidu maximal du bilan de cycle 5,86×10⁻¹⁴ J. Ni mesure matérielle ni revendication d'originalité des lois électriques/thermiques.

Dans les campagnes, après avoir exigé une position constante sur tout le support CRM, 39 280 intervalles stationnaires avec b(t)=b(t−δ)=0, refroidissement positif et production d'entropie positive ; **16 894** après déduplication. Exemple Safe, graine_901, campagne002 : T≈345,466 K ; chaleur évacuée 39,31873 J en 0,5 s, entropie totale reconstruite 0,02034726 J/K, équivalent T0σ≈11,9296 W, flux b zéro. Inversement un oscillateur hamiltonien conservatif peut avoir b non nul. Ne pas étendre à l'agencité mécanique une conjecture ou borne destinée à une agencité thermodynamique ; celle-ci n'a pas été calculée. Aucun conflit avec les lois de conservation.

[Rapport, construction et preuves](thermo/RAPPORT.md).

### Reversibilité : ce qui s'unifie mathématiquement, ce qui ne s'unifie pas physiquement

Deux déductions indépendantes de sommation par parties relient les agencités calculées aux extrémités opposées d'un même segment : la différence des corrélations position-vitesse non normalisées devient un terme de bord. Pour deux blocs centrés x,y, normes X,Y,Vx,Vy et orientation explicite, dans le domaine régulier,

```text
s_f cos Θ_f = s_r cos Θ_r
X V_y s_f sin Θ_f − Y V_x s_r sin Θ_r
  = x(w)·y(w) − x(0)·y(0).
```

La version discrète avec les quatre échantillons voisins est exacte également. Le facteur s est déduit de β, Θ et cinétique/power des extrémités (étude03). Les agents ont utilisé des conventions de normalisation différentes et des masques légèrement différents, donc les résidus et nombres de lignes ne sont pas agrégés : 146 107 paires admissibles selon la contre-expertise, résidu 2,17×10⁻¹⁸ m² ; 560 tests entiers exacts sans échec. Lorsque les dispersions et la structure approchent zéro, une identité exacte ne suffit pas à une inversion uniforme : 8 195 paires ont une erreur de reconstruction >10⁻⁶ W·nat ; maximum 0,0114 W·nat. L'autre analyse vérifie 146 111 points (résidu 1,23×10⁻¹⁶ m²/s dans sa convention).

80 configurations conservatrices, énergie constante (écart maximal 8,88×10⁻¹⁵ J), cycle à travail net nul (8,53×10⁻¹⁵ J), production entropique nulle par construction ; pour une oscillation linéaire de période 4 s, énergie 12 J, pas 0,0125 s, RMS du changement de module sous inversion à phase physique correspondante **0,414 W·nat**. Une ellipse donne des valeurs intermédiaires, le cercle un écart proche de zéro. Dans des cercles dissipatifs entretenus, le même observable de mouvement peut être compatible avec une dissipation positive, sans différence significative de module sous inversion. L'orientation historique n'est donc ni suffisante ni nécessaire à un diagnostic d'irréversibilité thermodynamique.

[Étude des cycles et de la méthode](method/RAPPORT.md) · [Contre-expertise mathématique indépendante](counterexpert/RAPPORT.md).

## 5. La confrontation : ne pas ériger une nouvelle théorie artificielle

Les trois familles répondent à trois problèmes authentiques et différents : le changement de description, le problème inverse des forces, le changement de frontière entre mécanique et thermodynamique. Elles ne démontrent pas une théorie unifiée des énergies et de l'agencité. Leur rapprochement intellectuel indique une condition commune : une description réduite ne doit pas perdre l'information dont dépend une opération que l'on veut ensuite réaliser. Le CRM peut être exact dans le domaine où il est défini, et insuffisant pour un autre opérateur physique. Cette observation relève des notions classiques de suffisance, quotient et identifiabilité ; elle éclaire la théorie sans prétendre créer une nouvelle grandeur indépendante.

La qualification internationale pertinente inclut la relativité galiléenne, les invariances mécaniques, le problème classique du dépliage de phase, la mécanique du mouvement circulaire, les moments centrés, la sommation par parties et la thermodynamique des réservoirs. Les références primaires et les comparaisons spécifiques sont conservées dans chaque rapport. Les lois qui en résultent pour les variables agencitiques sont des conséquences formalisées et testées de la convention actuelle. La présence de β ne constitue pas par elle-même une priorité scientifique. La limite d'information I(Y;H,β,Θ|P)=I(Y;H|P) de l'étude 03 reste vraie ; aucune prétention à remplacer l'histoire complète.

## 6. Décisions scientifiques et suite

- **Priorité scientifique :** conserver les exigences de covariance et de fermeture de la représentation pour toute relation fondamentale. Examiner si une observable relative justifiée par un mécanisme (pas un changement arbitraire de paramètres) peut rendre certaines relations physiques indépendantes du repère.
- **Piste spécialisée prometteuse :** les régimes circulaire/hélicoïdal produisent une relation inverse explicite entre deux familles de grandeurs. Avant d'ouvrir de nouvelles expériences, le seul motif utile serait d'identifier un régime où les données classiques déjà nécessaires ne donnent pas une inversion plus simple, moins bruitée ou moins coûteuse. Les stress actuels ne le montrent pas. Conserver comme relation conditionnelle, ne pas promouvoir comme découverte majeure.
- **Piste de fondation :** les contre-exemples thermodynamiques et temporels empêchent les extrapolations. Étudier les interactions entre substrats uniquement avec de véritables observables thermiques et électriques, éventuellement une autre agencité explicitement définie, et non en assimilant une mécanique observée à la chaleur ou l'entropie.
- **Suspendre** les recherches de conservation universelle, de compensation affine déjà réfutée et d'un supplément d'information inexistant par construction. Ne pas multiplier les expressions et simulations sans objectif. Les pistes de non-linéarités, changement matériel, pression/volume/champs ou relations d'échelle différentes restent ouvertes, non tranchées par ces données.
- **Pas de modification** de τ, w, Aref, Pc, de la théorie ou des données historiques. Pas de publication externe ni de prétention à la validation matérielle.

Le monde ne perdrait pas une nouvelle théorie de la mécanique si ces résultats n'existaient pas. Il perdrait des règles précises de cohérence, des exemples discriminants et les limites de trois applications possibles de l'agencité. C'est la qualification scientifiquement défendable de ce cycle. Pour justifier une contribution internationale substantielle, il faut maintenant un phénomène ou un problème de mesure où ces relations produisent effectivement une conséquence inconnue ou une amélioration robuste par rapport à l'observation classique.

## 7. Patrimoine, reproduction

Chaque dossier spécialisé conserve ses preuves, programmes, exemples, résultats négatifs et sources. Le notebook de lecture et reproduction donne accès aux vérifications essentielles. Le parquet originel et tous les résultats bruts antérieurs restent dans leur patrimoine ; l'entrée fusionnée a le SHA256 indiqué ci-dessus. Les données synthétiques et les nouveaux résultats sont archivés ici. Les logs sont conservés avec anonymisation des chemins techniques de l'environnement, sans suppression des avertissements ni modification de résultats. Les scripts acceptent des chemins explicites vers le référentiel archivistique, les données fusionnées et la chaîne stabilisée ; se reporter aux commandes propres à chaque rapport.

[Investigation 03](../analyse-relations-mixtes-03/RAPPORT.md) · [Investigation 02](../analyse-compositions-physiques-02/RAPPORT.md).
