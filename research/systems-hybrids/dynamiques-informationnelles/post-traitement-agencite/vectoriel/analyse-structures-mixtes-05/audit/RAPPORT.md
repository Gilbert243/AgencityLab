# Audit scientifique indépendant des quasi-relations moteur–agencité

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** Continuation du dépôt sur la branche `research/dynamiques-informationnelles` (HEAD de référence `2fd028df4f52986c9f31cd9a6212f12ce900c17d`). Ne revendique ni une nouvelle loi générale des moteurs, ni une grandeur physique indépendante.

## Verdict

La meilleure quasi-relation historique tension–courant–partie imaginaire de b–cosΘ ne bénéficie pas d'une invariance élémentaire du modèle électromécanique ; elle se détériore malgré une dynamique, une thermodynamique, une énergie et une agencité mécaniques **exactement identiques**. Le mécanisme est une similitude des paramètres de bobinage qui réduit correctement les grandeurs électriques à des variables sans dimension. Elle fournit une condition nécessaire et un test de falsification des futures équations physiques mixtes, sans ajustement de coefficients et sans modification de la théorie.

La formulation normalisée permet de distinguer les équations qui doivent rester valides sous cette symétrie de celles qui ne prétendent à la validité que pour un matériel fixé. On ne prétend pas que tout changement de matériel doit conserver l'agencité ni que la symétrie constitue une loi de tous les moteurs.

## 1. Méthode et matériau

- Référentiel méthodologique historique de structuration dynamique : [dépôt AgencityLab](https://github.com/Gilbert243/AgencityLab/tree/research/structuration-dynamique/research/structuration-dynamique). Soupçons de composition, invariance, limites de description ; confronter une représentation par un système indistinguable, changer les paramètres physiques sans changer les manifestations mécaniques, rechercher une obstruction avant d'ajuster.
- Deux volumes de la théorie : volume I chapitres 12–14, distinguer information structurelle du matériel, interne du contrôleur, potentielle environnementale, causale des commandes/actions effectives, effective du mouvement observable. Le volume avancé formalise une fonctionnelle de l'histoire du signal, indépendamment de l'intention. Le présent β mécanique n'est pas un observateur complet de l'information structurelle et causale électrique.
- Données exactes `observations_fusionnees.parquet` (194472×112, SHA256 6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2). L'inventaire statistique historique, 48 SparsePCA, 120 faibles variances, 82 expressions symboliques, est relu sans réajustement. Les fenêtres ne sont pas des observations indépendantes.
- Paramètres de l'agencité inchangés : Pc=6 W, τ=1s, w=2,5s, Aref=1m, modèle stabilisé SHA256 193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688. Les relations emploient seulement les grandeurs agencitiques finales b, β=b/Pc, Θ, |b|. Pas de nouvelle mesure, pas d'utilisation des auxiliaires CRM en tant qu'entrées, ni de position/vitesse comme entrées d'équations mixtes. Les variables de position/vitesse sont uniquement des états nécessaires à l'exécution du simulateur et à la vérification de la conservation du mouvement.
- Sources logicielles : `campagne-001/campagne001.py`, `campagne-002/moteur.py`, `campagne-002/campagne002.py` dans le dossier `research/systems-hybrids/dynamiques-informationnelles/`; empreintes exactes archivées dans les manifestes. Les variantes s'exécutent en modifiant seulement des constantes de l'objet modèle en mémoire ; aucun fichier historique modifié.

## 2. Les équations classiques dominent la structure des données

La classe Material fixe initialement R=1,2Ω, k=0,18 N·m/A, tension maximale 12V, conductance thermique 1,5W/K et deux moteurs identiques en convention quasi-statique. Dans ce rapport Vt est la tension terminale et Vcem la force contre-électromotrice **en volts**, pas les grandeurs V ou E du substrat.

Introduisons les nombres sans dimension v = Vt/√(R Pc), i = I√(R/Pc), f = Vcem/√(R Pc), pX=PX/Pc. Les six identités du code sont, sans ajustement :

- v − i − f = 0 ;
- pJoule − 2 i² = 0 ;
- pélec − 2 vi = 0 ;
- pméc − 2 fi = 0 ;
- pélec − pméc − pJoule = 0 ;
- [F/(2 k/rayon) + couple/(2 k voie/(2 rayon)) − I] √(R/Pc) = 0 pour les conventions du simulateur (force de translation ou couple de virage, mutuellement exclusifs dans le pas).

La dernière agrège deux mécanismes de traction distincts ; ses facteurs sont connus, non estimés. Les résidus dimensionless des six identités sur 194472 lignes sont au plus 2,8422×10⁻¹⁴. Aucun point ne dépasse 10⁻⁹. La chaleur du modèle est évaluée au milieu du sous-pas : flux=G(T_milieu−T0), et non à la température de fin de pas enregistrée. L'écart normalisé au point final atteint respectivement 0,00402 et 0,02282 sur 001/002 ; ceci ne demande pas un terme agencitique, c'est un effet de discrétisation et d'événement. Tous les contrôles de ces identités figurent dans `resultats/residus_classiques.csv`.

L'audit de toutes les expressions produit trois registres. Les 48 composantes sont statistiques et non des lois ; les 120 quasi-relations ont des résidus non nuls et des supports qui recouvrent les familles connues de cinétique, moteur, thermique, pertes et potentiel. Les 82 expressions symboliques se répartissent en 34 approximations de sorties agencitiques, 8 reconstructions exactes de l'identité moteur, 16 approximations de l'équation thermique dont une avec terme mixte, et 24 approximations de bilans dont trois avec terme mixte. Les étiquettes sont des familles de mécanismes plausibles, non le verdict que chaque coefficient est déduit d'une loi classique.

Sur les 24 comparaisons jumelées d'un même objectif physique, 4 formules dites mixtes utilisent vraiment b/Θ. Les deux gains correspondants sont +5,35 % pour Pélec à 30s (001→002), +2,95 % pour Pméc à 30s (001→002) ; deux dégradations sont −33,57 % pour T à 10s (002→001) et −3686 % pour Pélec à 10s (002→001), rapport de petites erreurs de référence à des erreurs beaucoup plus élevées. Un troisième gain de +0,197 % concerne une comparaison de température ne contenant pas d'agencité ; les deux bibliothèques d'ajustement peuvent sélectionner des expressions différentes même si aucune variable agencitique n'est retenue. Ne pas attribuer ce gain aux grandeurs agencitiques. La prédiction visée, lorsqu'elle existe, est une reconstruction contemporaine et non future. Aucune nouvelle loi mixte démontrée par ces expressions.

### Attention aux identités « artificiellement mixtes »

Pour toute fonction poids g(β,Θ) finie, g(β,Θ)(Pélec−Pméc−PJoule)/Pc=0 suit de la cinquième identité. Cela donne une infinité de relations mixtes exactement vraies, sans relation physique supplémentaire. Cinq poids Reβ, Imβ, |β|, sinΘ, cosΘ ont été éprouvés sur les mêmes données, par campagne ; résidu maximal 2,39×10⁻¹⁴. Il faut éliminer ces héritages algébriques avant d'annoncer une découverte. Ce test est coefficient-free et ne fait intervenir aucun nouveau paramètre.

## 3. Similitude de la réalisation électrique : proposition et preuve

Pour λ>0, considérons la famille de paramètres

```
R' = λ²R, k' = λk, Vmax' = λ Vmax,
I' = I/λ, Vt' = λ Vt, Vcem' = λ Vcem.
```

La commande de tension calculée par le moteur est homogène sous cette transformation : résistance×demande/(constante moteur) et force contre-électromotrice sont tous deux multipliés par λ. La saturation est multipliée par λ, et la limite de courant correspondant à l'adhérence est multipliée par 1/λ. Le terme d'amortissement électromécanique 2(a k)²/R et le terme de force 2 a k Vt/R restent invariants, où a est le facteur géométrique mécanique. D'où la même intégration de l'équation mécanique et les mêmes temps d'événements en arithmétique exacte.

Deux courants multipliés par 1/λ et tensions par λ laissent les trois produits physiques Pélec=2 VtI, PJoule=2 RI², Pméc=2 VcemI intacts ; la commande de traction et le couple restent intacts car kI est inchangé. Le bilan thermique, la batterie et les branches qui dépendent de ces états sont donc inchangés. La loi du contrôleur dépend des mêmes observations et décisions mécaniques ; elle reçoit la même information potentielle, et sa réalisation causale électrique est redimensionnée. L'agencité du **seul observable mécanique** et son orientation restent par construction identiques. L'information structurelle électrique est pourtant différente. Rien ne permet d'affirmer par ce résultat que l'agencité électrique serait identique si elle était calculée avec son propre contrat.

Le code quasi-statique ne prend pas en compte l'inductance, la géométrie détaillée des matériaux du bobinage, les pertes fer, ni la variation thermique de R ; cette proposition ne vaut pas automatiquement pour des moteurs matériels réels. Une inductance proportionnelle à λ² et une source adaptée seraient nécessaires pour une éventuelle extension, qui n'est ni imposée ni testée ici.

### Résultat mathématique de quotient — filtre pour les futures relations

Les trois invariants électriques adimensionnels sont

```
v = Vt/√(R Pc),  i = I√(R/Pc),  f = Vcem/√(R Pc).
```

Le plafond v_max=Vmax/√(R Pc) et la constante de conversion κ=k/[τ√(R Pc)] sont invariants aussi. Si deux systèmes ont les mêmes valeurs v,i,f,v_max,κ et R,R'>0, alors le choix λ=√(R'/R) relie exactement les six paramètres/observables électriques mentionnés : ce sont des coordonnées complètes du quotient pour ce groupe positif à un paramètre, dans ce domaine. Toute relation insensible à la similitude doit se factoriser à travers ces coordonnées et les observables mécaniques/thermiques/agencitiques invariants. L'ensemble des relations admissibles n'est pas seulement un ensemble de monômes ; pour un monôme électrique, le poids de transformation est p(Vt)−p(I)+2p(R)+p(k)+p(Vmax)+p(Vcem). Les monômes à poids nul sont des candidats invariants, non automatiquement des lois. Les relations non invariantes qui ne concernent qu'un matériel fixé ou comportent leur propre covariance restent possibles.

**Impossibilité affaiblie mais exacte.** Une équation supposée universelle a(β,Θ,K,…)Vt + c(β,Θ,K,…)I + h(β,Θ,K,…)=0, dont a,c,h ne dépendent que des variables invariantes, doit rester vraie sur toute l'orbite λ. En multipliant par λ, on trouve le polynôme aVt λ²+hλ+cI=0 pour tout λ>0. Ses trois coefficients sont nuls. Si Vt≠0 et I≠0, elle ne peut donc associer de manière non triviale tension et courant avec coefficients indépendants des paramètres transformés. C'est une obstruction à la généralisation de la forme affine des meilleurs quasi-noyaux, pas l'exclusion de toute relation mixte. L'équation d'Ohm, qui transforme R et Vcem, n'est pas contredite.

## 4. Qualification effective

### 4.1 — Transformations exactes des 194472 observations et stress des expressions historiques

Les 194472 observations sont transformées algébriquement suivant la famille λ=.25,.5,2,4. Les variables dimensionless et les produits énergétiques sont invariants à l'arrondi du calcul IEEE, enregistré par variable dans `resultats/covariance_electrique.csv`. Ce ne sont pas de nouvelles expériences matérielles.

Les 23 anciens quasi-noyaux contenant la tension ou le courant ont été reconstruits à partir de leur formule originale, même centrage et réduction historiques appris sur la campagne d'entraînement, même sélection de fenêtres/observations de la campagne de test et mêmes coefficients. Aucun réajustement à λ≠1. À λ=1, les 23 RMS historiques sont reproduits à 8,75×10⁻⁹ près (coefficients exportés à huit décimales). L'expression la plus favorable est (apprise sur 002, 10s, transférée à 001) :

```
−0,65911398 z(Vt)+0,70876984 z(I)+0,18501895 z(Im b)+0,17024119 z(cosΘ) ≈ 0.
```

À λ=1 son RMS est 0,286471. À λ=.25,.5,2,4, il devient 3,336671, 1,386811, 1,802465, 4,599631. Un ordre de grandeur est perdu sans qu'aucune variable agencitique, mécanique ou énergétique change. Il ne s'agit pas d'une simple conversion d'unités : ce sont des paramètres physiques distincts dans le même modèle SI. En restandardisant chaque nouvelle distribution on pourrait faire disparaître une part de cet échec, mais alors la relation serait un résultat dépendant de la distribution et non une formulation universelle à paramètres fixes.

![Échec des relations figées sous similitude](resultats/stress_motor.png)

### 4.2 — Exécution du simulateur archivé

Il ne suffit pas de transformer les fichiers a posteriori. Le programme `motor_symmetry.py` a exécuté le simulateur C002 effectivement, avec ses classes City, Traffic, Mobile and Robot inchangées ; seuls R, k et Vmax sont modifiés en mémoire. Deux graines 901/1901 ; trois contrôleurs distincts (Short, Explorer, JERPAT-9) ; cinq facteurs 1,.25,.5,2,4 ; durée réelle simulée 90 s, pas .05 s, observation .5 s. 30 scénarios, 5430 observations.

- Tension, contre-fem et courant exactement covariants, résistance exactement covariante.
- Toutes les autres colonnes numériques et non numériques du simulateur, y compris position, forces, couple, énergie électrique, thermique, entropie, batterie, compteurs d'événements, états et routes échantillonnés sont identiques à la trace de référence après rescaling.
- b calculé par la chaîne stabilisée et Θ identiques au bit représenté (écart maximum **0**). 30/30 comparaisons de traces échantillonnées sans écart. Les cas λ=1 sont les six références ; 24 sont les contre-épreuves transparamétriques. Pas d'allégation sur des mesures à des temps non enregistrés ; la preuve porte sur les équations du modèle.

Le choix de facteurs puissances de deux évite des arrondis supplémentaires dans les produits. Il ne restreint pas la preuve mathématique à ces facteurs. `resultats/simulateur_symetrie_brut.csv.gz` conserve les variables physiques et agencitiques utiles, tandis que le script a comparé toutes les colonnes ; `manifest_symetrie.json` conserve les résultats et empreintes des trois sources. Ces tests n'ont pas été effectués sur un moteur physique et ne certifient pas le matériel.

### 4.3 — Contre-exemple distinct : même mouvement, même β, autres pertes

Faire varier la seule résistance, en maintenant le gain moteur et en imposant une commande de courant/force équivalente, n'est pas la similitude précédente. Dans un régime mécanique soutenu où le contrôle compense la force résistante, la même force et le même courant peuvent nécessiter une tension différente. La chaleur dissipée n'est alors pas conservée.

Dans le code moteur archivé, `counterexamples.py` appelle directement la méthode physics (pas .05s, 20s, 400 pas, 6 résistances, alimentation non saturée), pour une translation stationnaire théorique. Force 3 N, courant 0,833333 A, puissance mécanique 6 W, K=24 J, b=1,429098 W·nat réel, Θ=0 restent identiques. Résistance 0,3→9,6Ω : PJoule 0,416667→13,3333 W, Pélec 6,416667→19,3333 W, température finale 293,192644→294,514607 K, entropie cumulée 0,301323→1,180613 J/K. Écart maximum de la trajectoire numérique par rapport à la solution mécanique prescrite 2,98×10⁻¹³m. Le flux b est calculé sur la représentation décimale exacte de cette solution idéale commune ; ne pas transformer cet arrondi numérique en fausse organisation. Ce témoin ne suppose pas l'égalité de toute l'information du système : seul le port mécanique est tenu fixe.

Ainsi le remplacement des tensions/courants par leurs invariants dimensionless est **nécessaire** pour chercher une loi insensible à la première symétrie du modèle, mais **pas suffisant** pour prédire énergie électrique et dissipation à partir de la seule agencité. Ne pas transformer les valeurs mécaniques en identité complète des systèmes.

## 5. Antériorités et décision scientifique

- E. Buckingham, *On Physically Similar Systems*, Phys. Rev. 4, 345 (1914), [article original APS](https://doi.org/10.1103/PhysRev.4.345) : la réduction en nombres sans dimension et l'examen des transformations de similitude sont classiques. Notre test n'est pas une redécouverte revendiquée du théorème Π.
- M. Drela, *Second-Order DC Electric Motor Model*, [document technique d'origine MIT](https://web.mit.edu/drela/Public/web/qprop/motor2_theory.pdf) : circuit équivalent de moteur CC, chute ohmique, force contre-électromotrice et puissance ; un modèle plus réaliste inclut notamment la dépendance de résistance en température. La relation de tension historique ne constitue pas à elle seule une loi physique inconnue.
- [MIT OCW 6.007, notes d'origine, conversion électrique–mécanique](https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/b4132ccb7c2a99ab241ce8c934003642_MIT6_007S11_lec03.pdf) : relation puissance/couple et conversion liée à la contre-fem, modèle sans inductance.
- [Purdue, Krause et al., modèle général de machine CC](https://engineering.purdue.edu/KWPO/animationA/indexEquiv.html) : explicite l'inductance et la constante de machine ; le présent contrat quasi-statique est une restriction, pas un remplacement de ces équations.

Avant : les modèles moteur et similitudes électriques étaient établis ; les quasi-relations historiques étaient candidates, mais leur dépendance aux paramètres de moteur n'avait pas été testée. Après : un filtre invariant explicite et un contre-exemple réellement exécuté écartent la famille affine brute tension/courant–agencité de la prétention universelle. On démontre aussi que les termes d'agencité qui multiplient un bilan nul n'apportent aucune information supplémentaire. Sans ces résultats, les relations de faible variance au sein d'une motorisation commune pourraient être prises à tort pour des lois inter-matériels.

Conserver la **condition de covariance et le quotient adimensionnel** comme règle de qualification ; écarter la quasi-relation moteur affine brute comme loi universelle. Réexaminer une formulation mixte normalisée uniquement sur des matériaux et modalités causales réellement variés et si elle démontre un différentiel par rapport à des observables de conversion classiques à coût égal. Aucun résultat de ce rapport n'établit une nouvelle loi générale en électromagnétisme ni une capacité prédictive indépendante. Une telle expérience sur machines réelles demanderait des mesures synchronisées et des coûts, non autorisés ici.

## Reproductibilité

```bash
python audit.py --source /chemin/observations_fusionnees.parquet --prior /chemin/rapport_anterieur
python motor_symmetry.py --simulation /chemin/campagne-002/campagne002.py --stable /chemin/calcul_stable.py
python counterexamples.py --source /chemin/observations_fusionnees.parquet --simulation /chemin/campagne-002/moteur.py --stable /chemin/calcul_stable.py
```

Dépendances : NumPy 2.3.5, pandas 2.2.3, PyArrow 25.0.1, Matplotlib 3.10.8, scikit-learn 1.8.0 (import du préparateur historique, pas d'ajustement). Les journaux, données dérivées et manifestes sont dans ce dossier. Les données historiques ne sont pas dupliquées.
