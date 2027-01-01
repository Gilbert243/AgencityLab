# Axe III — Transformation physique à module agencitique terminal constant

**Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab.** Qualification analytique et computationnelle d'un modèle élémentaire bénin. Pas de mesure matérielle. Pas de prétention à une loi universelle, ni de modification de la théorie.

## Maturation : question et domaine

La variation d'amplitude d'une observable, à forme fixe, est déjà étudiée au volume avancé (§§4.2, 5.2, 6.3) : son orientation structurelle est conservée alors que son contraste change. Ce n'est pas une découverte nouvelle. La présente investigation compose cette transformation avec un **changement physique de forme** afin de construire une famille de manifestations ayant le même module final, des orientations différentes et des exigences mécaniques quantifiables. Ce n'est ni la transformation galiléenne du rapport 04, ni la similarité électromécanique du rapport 05 : le mouvement manifesté est ici différent.

D09 (variation contrôlée), D11 (invariances et contraintes), D03 (limites), et les stratégies de composition, inversion et contre-exemple du [patrimoine](https://github.com/Gilbert243/AgencityLab/tree/4ad22b7/research/structuration-dynamique) sont mobilisées. Hypothèse discriminante : l'amplitude peut-elle être choisie analytiquement après modification de géométrie, de sorte qu'une transformation terminale conserve le module ? Le prix de cette transformation doit-il être calculé avec le travail net, l'énergie préparée, la force, ou d'autres budgets distincts ?

Le cadre conceptuel distingue Is, Iint, Ipot, Icaus et Ieff. L'agencité précède conceptuellement sa manifestation effective, sans s'identifier à l'information causale ni à une force. On évalue ici **la caractérisation agencitique mécanique archivée à partir d'une manifestation effective choisie** ; sa possible non-injectivité ne réfute pas le concept. La possibilité de prescrire une force externe est une hypothèse du système idéal ; elle ne prouve pas une autonomie. Les références Aref, τ, w et Pc sont maintenues à 1 m, 1 s, 2,5 s, 6 W comme dans la chaîne existante. Pour un changement de système, la légitimité physique d'un Pc commun doit être qualifiée : le résultat sur β ne réclame pas ce choix de Pc, mais l'égalité numérique des modules de b, oui.

## 1. Transformation physique conditionnelle, construction exacte en continu

Dans un plan inertiel, considérons une masse m, avec l'histoire de position

q(t) = λ (t, r t²), pour −T ≤ t ≤ 0, r>0, λ>0, T=2w.

Ici λ a l'unité m/s et r l'unité s⁻¹. Le mouvement est prescrit par les conditions préparées à −T et une force constante (0,2mλr) (absence d'autres forces résultantes). La vitesse terminale est (λ,0), l'accélération terminale (0,2λr), donc vitesse et accélération sont orthogonales au terminal. Ce qui suit porte sur la convention de calcul CRM vectoriel précisément définie dans les investigations antérieures, non sur une extension à d'autres substrats.

Les deux fenêtres contiguës récentes et anciennes centrées en a=−w/2 et d=−3w/2 ont, pour une coordonnée locale z centrée, un historique centré proportionnel à

(z, r[2az+z²−L]), et (z, r[2dz+z²−L]),

avec L=w²/12 et H=Var(z²)=w⁴/180 pour des fenêtres continues uniformes. L'orthogonalité moyenne entre z et z²−L donne les deux corrélations de la chaîne existante :

M = [L+r²(4ad L+H)] / sqrt([L+r²(4a²L+H)][L+r²(4d²L+H)])

O = 2ar sqrt(L) / sqrt(L+r²(4a²L+H)).

Alors S=sqrt(M²+O²)>0 et Θ=arg(M+iO). Ces auxiliaires servent uniquement à la preuve de l'existence de la transformation ; ce ne sont pas de nouvelles grandeurs explicatives proposées.

M est positif, O négatif. Θ diminue strictement quand r augmente : le carré de tan(Θ) est une constante positive multipliée par u(1+B u)/(1+C u)² avec u=r², B=4d²+H/L, C=4ad+H/L. Sa dérivée a le signe de 1+(2B−C)u>0. Θ tend vers 0 lorsque r→0+, et vers une valeur négative finie lorsque r→∞. Le choix de r change réellement la courbure et la force et n'est ni changement d'unité, ni rotation des axes.

Une homothétie d'amplitude positive λ ne change pas les corrélations normalisées, tant que leurs dénominateurs sont définis. Au terminal, le terme dynamique D vaut τλ/Aref (pour les valeurs numériques existantes, D=λ). Pour une valeur de contraste signé cible j*, la définition historique J=log[(e+D)/(e+S)] donne la construction :

**λ(r) = (Aref/τ) [(e+S(r)) exp(j*)−e].**

Si λ(r)>0, le contraste terminal est exactement j*, et les sorties finales satisfont

β = j* exp(iΘ(r)), b=Pc j* exp(iΘ(r)), |b|=Pc |j*|.

Pour j*>0, λ est positive pour chaque r : il existe une famille continue de formes physiques qui balaie des orientations différentes tout en préservant le module terminal et le signe de la projection structurelle. À r fixé, λ strictement croissant modifie la projection signée, tout en conservant Θ ; le module décroît jusqu'à zéro puis croît (pas nécessairement monotone sous l'augmentation d'énergie). Pour j*=0, Θ peut rester définie tandis que arg(b) cesse de l'être ; cette distinction empêche d'attribuer à b nul une orientation de flux.

Pour j*<0, la condition précise λ>0 équivaut à j*>log[e/(e+S(r))]. Lorsque l'inégalité échoue, cette construction est impossible avec une amplitude physique positive. **Ce n'est pas une impossibilité universelle de la configuration pour une autre famille.** La limite λ→0+ ne doit pas être confondue avec λ=0 : le mouvement identiquement constant rend les corrélations indéfinies et la convention archivée impose b=0.

## 2. Frontière de ressources physique, pas uniquement algébrique

Pour T=2w et cette force constante :

- force : F=2mλr, constante sur l'intervalle ;
- énergie cinétique à préparer K_initial = mλ²(1+4r²T²)/2 ;
- énergie cinétique terminale K_final = mλ²/2 ;
- puissance résultante instantanée P(t)=4mλ²r²t ; elle est négative sur l'histoire précédant le terminal et nulle au terminal ;
- travail net W = K_final−K_initial = −2mλ²r²T², conformément au théorème travail-énergie ;
- le travail mécanique reçu est nul sur ce trajet idéal ; le travail extrait vaut −W, récupérable idéalement mais sans présupposer un rendement ou une consommation électrique. La préparation de l'état cinétique initial exige des ressources suffisantes. Le maintien au-delà du terminal, le stockage réel et la restauration après perturbation ne sont pas qualifiés.

À j*>0, λ(r)≥λ_min=(Aref/τ)e(exp(j*)−1)>0. Par conséquent un budget de force F_max impose nécessairement r≤F_max/(2mλ_min) dans cette famille ; un budget d'énergie initiale K_max impose nécessairement 1+4r²T²≤2K_max/(mλ_min²). La monotonicité démontrée de Θ(r) en traduit une **restriction angulaire conditionnelle**. Ce ne sont pas des bornes optimales pour toutes les trajectoires et tous les états initiaux : elles séparent le domaine réalisable de cette construction du domaine de définition de la grandeur. Le test exact des ressources de chaque r est donné par les expressions physiques ci-dessus avec λ(r), non par une extrapolation du fit.

Si le module est maintenu mais que la géométrie r augmente sans limite, l'orientation approche sa limite sans l'atteindre à r fini, tandis que l'énergie initiale et la force divergent (λ reste finie et positive). Il s'agit d'une asymptote de cette paramétrisation de réalisation, pas d'une frontière universelle du système. Un changement de géométrie peut donc entraîner un coût de préparation élevé, même lorsque le travail signé est négatif et que l'agencité terminale reste dans le même cercle de module.

## 3. Qualification numérique indépendante de la discrétisation continue

Le [script exécuté](verifier.py) charge sans modification le calcul stable identifié par SHA256 dans le [manifeste](resultats/manifest.json). Pour chaque cadence et forme, il calcule les corrélations discrètes sur le mouvement brut, déduit λ **algébriquement** (pas d'optimisation), puis recalcule indépendamment b avec toute l'histoire transformée. La fenêtre est centrée correctement, le point terminal t=0 a des voisins des deux côtés, y compris une marge de calcul après t=0 : le protocole ne revendique donc pas une estimation strictement causale en ligne au terminal (la dérivée centrée l'interdit sans latence). La preuve analytique continue n'utilise aucune donnée future en dehors des limites de dérivation.

Quatre pas 0,1 ; 0,05 ; 0,025 ; 0,0125 s, sept r, cinq j* et trois masses 3/12/48kg pour les cas réalisables. **372 lignes, dont 348 réalisables et 24 branches non accessibles à λ positive**, résidu maximal complexe 1,59×10⁻¹⁴ W·nat. Ces 24 lignes ne représentent pas 24 impossibilités universelles ; ce sont des refus de cette construction. Le calcul matriciel discret possède des moments centrés analogues au continu, mais les centres et moments discrets exacts dépendent du pas. La solution λ utilise les moments effectivement associés à chaque pas.

Exemple dt=.025 s, masse12kg, j*=0,1 (module terminal 0,6 W·nat), T=5s :

| r s⁻¹ | Θ terminale rad | λ m/s | F N | énergie préparée J | énergie terminale J | travail net J |
|---:|---:|---:|---:|---:|---:|---:|
| .02 | −.04964 | 1.387 | .666 | 12.004 | 11.543 | −.462 |
| .10 | −.25455 | 1.338 | 3.212 | 21.491 | 10.746 | −10.746 |
| .20 | −.47012 | 1.361 | 6.533 | 55.572 | 11.114 | −44.457 |
| .50 | −.69783 | 1.597 | 19.164 | 397.848 | 15.302 | −382.546 |
| 1 | −.75479 | 1.740 | 41.751 | 1833.899 | 18.157 | −1815.742 |
| 2 | −.77067 | 1.793 | 86.041 | 7730.804 | 19.279 | −7711.526 |

Même module numérique, orientation modifiée dans le même repère inertiel par des mouvements physiques distincts. Avec les budgets illustratifs (100 N, 200 J d'énergie initiale) : les formes r=.02,.05,.1,.2 passent, r=.5,1,2 échouent sur la grille. L'énergie préparée varie d'un facteur ≈644 entre les extrêmes malgré la même cible de module. L'énergie finale et le travail net signés ne suffisent pas à décrire les coûts. Les contraintes d'encombrement, vitesse maximale, coût de l'actionneur et rendement ne sont pas modélisées. Les différentes masses et cadences peuvent être inspectées dans les [données brutes](resultats/transformation.csv).

**Reproduction** : python verifier.py --stable /chemin/calcul_stable.py --out resultats

## 4. Mise en perspective et décision

Le théorème travail-énergie est un acquis classique ; voir [MIT 16.07, Work and Energy](https://live.ocw.mit.edu/courses/16-07-dynamics-fall-2009/6c3adbdf48feaf3580731511ee9cb776_MIT16_07F09_Lec12.pdf). Le volume avancé reconnaît déjà la dépendance d'amplitude, les invariances et les singularités (§§4–6). Notre composition analytique n'introduit pas un principe physique de conservation du flux b : elle donne une méthode d'inversion explicite du **module terminal visé** sous une famille de trajectoires et distingue sa réalisation de sa préparation. Le monde ne perdrait pas un théorème de mécanique sans elle ; il perdrait un témoin contrôlé de compatibilité entre orientation, module et budgets dans le calcul historique.

Il faut distinguer la comparaison de deux réalisations préparées, ici démontrée, d'une transformation dynamique entre deux états agencitiques sur un même système déjà en cours d'évolution. La seconde exige des conditions initiales communes, un historique compatible, un horizon et un calcul du coût de transition ; elle n'est pas démontrée. Une cible maintenue continûment exige en outre une famille de régimes invariants, pas une valeur terminale. L'intérêt scientifique substantiel serait de sélectionner des transformations de faible coût sous contraintes matérielles réalistes et de comparer ce que le descripteur d'agencité apporte par rapport aux critères classiques de forme/trajectoire, sans présupposer qu'il apporte une information supplémentaire. Aucun avantage comparatif international n'est établi aujourd'hui.

**Statut :** identité dérivée des définitions et des lois mécaniques, théorème conditionnel de réalisabilité d'une famille, vérifié numériquement ; observation de frontières et compromis dans cette famille (pas optimisation globale), pas expérimentation matérielle. Conserver comme témoin de qualification d'axe III articulé à I/II ; ne pas proclamer une nouvelle loi physique majeure.
