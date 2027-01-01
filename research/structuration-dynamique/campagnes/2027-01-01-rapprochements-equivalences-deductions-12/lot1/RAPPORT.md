# Campagne 12 — Relation entre possibilité, causalité appariée et perte de prédiction

Direction scientifique : Ir Gilbert BEMWIZ. Lot 1, contribution indépendante. Sources : campagne 10, T01–T07 et synthèse (4d0d9bf), campagne 11 C, D, F et architecture articulée, confrontation C/F. Cette construction prolonge la suffisance exacte des fibres (11) vers **la perte quantitative sur une cible physique de différence causale**, lorsque la préparation est inconnue et les interventions sont comparées sur la même préparation. N'est ni une définition nouvelle de b, ni une mesure universelle, ni une nouvelle substance. La distribution et la métrique sont hypothèses de contrat, non conséquences de l'agencité.

## 1. Relation principale

Fixer une classe de préparations X, loi μ explicite, et des interventions/continuations w_1,…,w_m physiquement disponibles depuis chacune des préparations retenues. Noter R(X)=(R_1,…,R_m) le vecteur de manifestations contrefactuelles ou fonctions de trajectoires au sens C/D, évaluées dans la **même préparation**; observables instrumentales initiales Y au sens F. Chaque R_i a une unité déclarée. Pour comparer plusieurs sorties dans une perte quadratique, choisir des cibles commensurables, ou fixer une normalisation et des poids de perte justifiés avant l'expérience. Si une continuation est impossible, ne pas remplacer son résultat par zéro : restreindre la cible au domaine commun admissible, ou utiliser une perte séparée sur l'admissibilité. Les mécanismes, coûts d'intervention et conditions de préparation font partie de K, ne sont pas supposés gratuits.

Soit L une application linéaire explicite qui construit la cible de prédiction, par exemple R_1−R_2, ou une collection de différences de réponses. On suppose carré intégrable et perte euclidienne carrée dans l'espace cible. Posons K_Y = E[Cov(R|Y)] (matrice des ambiguïtés conditionnelles des profils conjoints). Alors :

    inf_f E||L R−f(Y)||² = tr(L K_Y Lᵀ).
    K_Y − K_(Y,Z) = E[Cov(E[R|Y,Z] | Y)] ⪰ 0.

Preuve : le minimiseur est f*=E[LR|Y]=L E[R|Y] ; développer la norme autour de cette moyenne, le terme croisé a espérance conditionnelle nulle. La variance résiduelle est la trace de la covariance transformée. Pour le second énoncé, écrire R−E[R|Y] comme (R−E[R|Y,Z])+(E[R|Y,Z]−E[R|Y]); ces deux termes sont orthogonaux en espérance, y compris toutes combinaisons linéaires. La matrice de différence est positive semi-définie. L'identité porte sur une cible fixée, et sur un protocole enrichi **sans changer la distribution des mêmes préparations et réponses**; si l'observation Z perturbe le mécanisme, on doit refaire le modèle physique et non appliquer la monotonie aveuglément.

Interprétation : dans un programme où l'on tente de prédire les effets de la structuration, la perte induite par un quotient n'est pas uniquement la somme des incertitudes séparées. Les covariances sur les réponses **appariées** déterminent l'incertitude des contrastes. Un déploiement de mesures plus informatives peut réduire cette perte dans certaines directions, tout en ne changeant rien dans d'autres. K_Y mesure une incertitude de l'observateur, non une propriété intrinsèque du système et surtout pas une grandeur b. Sa nullité signifie identification μ-presque sûre du vecteur de cibles, pas identité des états ou des mécanismes. Pour garantir sur toute fibre de F, y compris préparations de probabilité nulle, il faut une condition pointwise, non une variance moyenne.

Forme équivalente par deux répliques R,R' indépendantes conditionnellement à Y et distribuées selon le même posterior :

    tr(L K_Y Lᵀ) = (1/2) E||L(R−R')||².

Développer conditionnellement à Y. C'est une interprétation de la métrisation de la fibre : la perte optimale pour le contraste est exactement la demi-distance quadratique moyenne des réponses causales compatibles, pondérée par le posterior. La réplique conditionnelle est une construction mathématique, non deux essais réputés réinitialisables gratuitement. Les deux expressions sont classiques en estimation; leur rapprochement est nouveau dans la chaîne C/D/F de notre programme.

### Relation complémentaire avec l'information

Pour un profil discret R et des observations discrètes, la perte probabiliste logarithmique minimale pour prédire R est H(R|Y) (en bits si log2), et l'enrichissement Z réduit exactement cette perte de I(R;Z|Y). Preuve : le risque log de toute loi prédictive est entropie conditionnelle plus divergence KL moyenne (non-négative), puis identité d'information mutuelle. Cette perte porte sur la loi du répertoire entier, pas sur l'erreur physique d'une cible L R. Une mesure d'information ne remplace donc pas K_Y. Deux bits indépendants R=(U,V) équiprobables, observation Y=U ou Y=V : même I(R;Y)=1 bit, même H(R|Y)=1 bit, mais pour cible U la perte quadratique est 0 versus 1/4. L'information de Shannon ne donne pas le classement des expérimentations pour une cible physique donnée, même sous nombre de bits égal. Un seul scalaire ne peut préserver toutes les directions de K_Y : ces deux matrices sont non comparables par l'ordre PSD (leurs différences diagonales ont signes opposés). Ce témoin n'établit pas un coût matériel égal entre capteurs; uniquement l'égalité de l'information. Ne pas baptiser ce bit agencitique.

## 2. Causalité appariée et frontière exacte de prédiction sous marges connues

D2 de 11 montre que même marges par intervention ne déterminent pas l'effet individuel. Nous en tirons une frontière quantitative sur la **perte de prédiction** du contraste Δ=Y_1−Y_0 lorsque Y_0,Y_1∈{0,1} et seules marges sont connues. Par fibre d'observations z (ici les deux réponses binaires sont notées Y_i et l'observation de préparation z), noter p=P(Y_0=1|z), q=P(Y_1=1|z), r=P(Y_0=Y_1=1|z). Le point moyen optimal du contraste est q−p, identifiable, mais sa perte quadratique minimale conditionnelle est

    V_z = p+q−2r−(q−p)²,
    |p−q|−(q−p)² ≤ V_z ≤ min(p+q,2−p−q)−(q−p)².

Preuve : EΔ²=P(Y_0≠Y_1)=p+q−2r. Les contraintes de non-négativité des quatre probabilités conjointes donnent max(0,p+q−1)≤r≤min(p,q). Chaque r admissible se réalise dans un modèle abstrait déterministe des réponses à quatre types de préparation (probabilités de ces types selon les quatre cellules). Les bornes sont donc optimales sans restriction supplémentaire sur la classe de modèles, et l'intégration sur z donne les bornes de perte globale si les couplages peuvent être choisis indépendamment pour chaque fibre. Une même constitution physique peut empêcher ces couplages : ne pas affirmer atteignabilité matérielle de chaque borne sans modèle. Le fait que la moyenne soit estimable n'implique aucune précision garantie pour une prédiction individuelle.

Cas p=q=1/2 : deux modèles aux marges identiques (Y_0=Y_1, ou Y_0=1−Y_1) ont même prévision moyenne zéro mais pertes 0 et 1. Ce gain conceptuel par rapport à D2 est la relation avec les erreurs d'estimation et le choix de la mesure. Le résultat mathématique suit des bornes de Fréchet déjà qualifiées dans D; aucune originalité internationale proclamée.

## 3. Exemple thermique exact, basé sur T02/10 mais nouvelle interrogation

Corps C_i=1 J/K, trois températures initiales (400,300,300) K. Contact pair de coefficient p=1/4, même dose pour chaque contact, inverse des séquences AB puis BC / BC puis AB. Préparations après les deux séquences :

    x1=(375,318.75,306.25) K, x2=(375,325,300) K.

Les deux ont même observable T_A=375 K et énergie totale; si l'observation Y ne comporte que T_A et cette énergie, elle ne sépare pas les préparations. On suppose ici une répartition équiprobable de l'ordre (hypothèse synthétique), et on définit deux réponses contrefactuelles nouvelles : T_A après un contact supplémentaire AB, ou après AC, à même dose. Les sorties exactes sont respectivement (5775/16,725/2) K et (5725/16,1425/4) K. Les interventions sont comparées depuis la même préparation, pas appliquées successivement. L'usage de R_AB−R_AC est justifié : mêmes unités et même fenêtre de mesure, choix entre deux ports physiques. En fractions :

    Var(R_AB)=Var(R_AC)=625/1024 K²;
    Cov(R_AB,R_AC)=−625/1024 K²;
    Var(R_AB−R_AC)=625/256 K².

La prédiction moyenne ne détermine pas l'incertitude sur le contraste : si l'on couplait les mêmes marges autrement (appariement comonotone, inversion de la seconde liste), la variance du contraste serait zéro. Ce couplage alternatif est **statistique**, pas un second réseau thermodynamique qualifié; les équations et préparations connues imposent ici le vrai couplage négatif. Il expose exactement ce que perd une collecte qui oublie les identités de préparation. Mesurer B ou savoir l'ordre préparatoire sépare les deux états et annule la perte dans ce modèle exact. La connaissance obtenue par cette mesure n'est pas une augmentation de la capacité. Tous transferts demeurent conformes au modèle de contact passif de 10, aucune énergie créée. Aucun test matériel.

## 4. Particularisations des sept territoires

| Territoire | Cible LR et observations Y physiquement pertinentes | Réserve / comparateur |
|---|---|---|
| M | Variation du déplacement minimal au même horizon après désactivation de l'un ou l'autre mécanisme nommé; Y courbe de maintien agrégée. Les covariances des réserves soulagent/aggravent l'incertitude du contraste. | T01 conserve ν et limites d'identification; mesurer les labels sous conditions de préparation répétables. Pas de somme entre force et temps. |
| Th | Différence de température entre deux contacts supplémentaires depuis même préparation (calcul §3). | Corps finis, hypothèses de capacité constante, mesure supplémentaire de B ou ordre. Les bilans restent indépendants de K_Y. |
| EM | Contraste de réflectance ou transmission à fréquence commune sous deux terminaisons admissibles; Y intensité sous une terminaison. | La phase et l'ordre des multicouches sont pertinents, ou matrice de transfert classique; ne pas mélanger module et phase dans une métrique sans convention. |
| MT | Contraste de raideur dynamique réelle à deux fréquences sous même préparation thermique; Y perte cyclique initiale. | Identifiabilité du taux de relaxation et de la constitution, théorie Zener/Biot, pas d'addition raideur/énergie. |
| ME | Contraste de déplacement ou courant sous commandes sélectives de branches, Y réponse symétrique. | Les connexions physiques, autorité des ports et réciprocité doivent être préservées; la mesure de branche peut casser le quotient permutation. |
| Th-EM | Écart de flux thermique à deux conditions de frontière fixées; Y conductance à une ancienne frontière. | Complément de Schur et circulation interne, maintenir le modèle Onsager local; ne pas prendre une différence de rôles pour flux. |
| Triple | Différence de chaleur déposée à deux horizons/conditions de couplage définis, Y énergie totale cachée. | Le profil de taux/moments détermine certaines cibles classiques. Le mélange des unités ou l'addition des trois b sont exclus. |

Les six autres lignes sont des **cibles qualifiables** à partir des modèles 10, pas six nouvelles expériences. Une validation de distribution et de coût des mesures est nécessaire pour chiffrer K_Y en situation réelle. L'exemple thermique fournit le mécanisme et résultat effectifs, non simple analogie. Les cinq rôles demeurent relatifs au support : Is constitution, Iint préparation/réserves, Ipot configuration accessible du milieu, Icaus réalisation de port, Ieff manifestation; Y instrument de connaissance de Ieff; LR une cible dérivée. Profil C en amont, D causal exige intervention spécifiée et appariement, F infère en aval. Ni K_Y, I(R;Z|Y), ni l'effet individuel ne sont l'agencité. Rien n'impose intention ou autonomie.

## 5. Antériorités, verdict, reproductibilité

- Blackwell, *Equivalent Comparisons of Experiments* (1953), [DOI 10.1214/aoms/1177729032](https://doi.org/10.1214/aoms/1177729032), résumé bibliographique consulté (déjà recouvrement en théorie de décision). Le fait qu'un classement des expériences dépende du risque est fondamentalement classique.
- Gneiting & Raftery (2007), *Strictly Proper Scoring Rules, Prediction, and Estimation*, [article auteur](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf), première page/résumé primaire et notice institutionnelle consultés ; pertes propres, entropie, prévision, pas invention d'un nouveau score. L'estimation quadratique par moyenne conditionnelle et la loi de covariance totale sont des identités classiques.
- Tian & Pearl (2000), [Probabilities of Causation: Bounds and Identification](https://escholarship.org/uc/item/44s6x4c7), résumé primaire et article indexé consultés; bornes nettes sur résultats individuels sous hypothèses causales. D2 et son prolongement §2 ne prétendent pas au-delà de Fréchet et du calcul de variance. La contribution ne doit pas être présentée comme un nouvel antidote universel à la non-identification.

Exécuté `python verify.py > resultats.json` : 455 lois conjointes binaires exactes (dénominateur 12), 169 couples de marges; vérification de chaque variance, covariance et atteinte des deux bornes dans la grille. Calcul thermique rationnel ci-dessus, et témoin information/risques distincts. Les résultats appariés sont mathématiques; aucune collecte de données humaines, aucun essai matériel, aucun coût de mesure supposé gratuit.

Avant : la science possède déjà théorie de la décision, identification et contraintes contrefactuelles, matrices de variance et entropies. Après : notre programme a une relation opérationnelle exacte entre ambiguïté de continuation et perte de prédiction causale appariée, ainsi qu'une frontière de perte identifiable sous marges seules et un témoin thermique physiquement particularisé. Une mesure d'information uniforme ne suffit pas à qualifier l'intérêt d'une observation. C'est une progression vers un protocole où la prétendue valeur ajoutée d'une mesure de b pourra être testée sur une cible et un coût précis, mais aucun bénéfice autonome de b n'est démontré. Conserver cette relation comme critère discriminant et déclasser toute prétention de nouvelle identité informationnelle universelle. Le monde ne perdrait pas encore une loi scientifique inconnue en son absence; le programme perdrait un garde-fou quantitatif permettant de distinguer moyenne estimable, précision et causalité individuelle. Ne pas modifier les formules historiques.
