# Axe III — Transformations sélectives et frontière circulaire

Direction scientifique : Ir Gilbert BEMWIZ. Construction analytique sur point matériel contraint, et vérification sur pipeline historique (paramètres fixés). Aucun changement théorique, aucune priorité internationale revendiquée.

## 1. Classe exacte

Position r(t)=R(cos(ωt),sin(ωt)), R>0, ω>0. Réaction centripète idéale (ou force centrale prescrite) : F=mRω², K=mR²ω²/2, puissance instantanée résultante nulle. On ne confond pas cette puissance avec le coût de fabrication du guide, le coût de préparation, ou les pertes d'un actionneur réellement alimenté.

Deux fenêtres CRM de même longueur, séparées par w, possèdent des séries de positions centrées liées par la rotation de φ=ωw. La vitesse centrée par le stencil historique est (sin(ωh)/h) J90 r(t), où J90 est la rotation de π/2. Sur chaque fenêtre non dégénérée, et pour 0<ωh<π :
- M=cos φ, par x·Rot(−φ)x=cosφ ||x||² ;
- O=sin φ, par x·J90 Rot(−φ)x=sinφ ||x||², et le facteur positif sin(ωh)/h disparaît à la normalisation ;
- S=1, indépendamment de la fraction de période couverte par une fenêtre.
- La seconde différence centrée est parallèle à r, donc orthogonale à la première dérivée centrée. D=τ R sin(ωh)/(h Aref).
- β=log((e+D)/(e+1)) exp(iφ), Θ=arg exp(iφ), b=Pcβ.

La formule est exacte pour les échantillons analytiques, modulo les arrondis numériques, lorsque w/h est entier et n≥2. Le signe de ω est indiscernable : ω négatif change à la fois la rotation relative et le signe du stencil de vitesse, donnant O=sin(|ω|w), M=cos(|ω|w). Pour h→0, D=τv/Aref, v=R|ω|. Les points de bord où un stencil non centré est appliqué sont exclus.

## 2. Transformations

- À vitesse v fixée en temps continu, changer ω et choisir R=v/ω : K et module de β préservés, Θ parcourt le cercle, force centripète change. Au pas fini, fixer plutôt R=v h/sin(ωh), avec v vitesse centrée ; K physique ne reste alors qu'approximativement constant lorsque h→0.
- À ω fixé, changer R : phase Θ conservée ; le module du flux varie, s'annule lorsque D=1 et n'est pas monotone en D sur tout son domaine.
- ω' = ω+2πk/w et R'=v/ω' préservent toutes les sorties agencitiques et la cinétique, mais changent la force. Ainsi le même flux complexe, même accompagné de Θ, ne permet pas la reconstruction unique de la contrainte ni de la fréquence de rotation, même pour cette famille simple. Dans le cas discret, conserver le D centré plutôt que la vitesse physique donne des sorties exactement identiques.
- La réflexion ou le changement de sens de révolution préservent b. Θ n'est donc pas l'angle spatial réel de déplacement.
- À b non nul et Pc fixé, une variation de Θ préservant b, β et |b| ne peut être qu'une inversion de π (modulo 2π), accompagnée de q' = −q. Elle est physiquement réalisable dans la famille circulaire si 0<|q|<ln((e+1)/e) : choisir une fréquence dont la phase est décalée de π et D'=(e+1)²/(e+D)−e. On obtient le même produit complexe puisque q' exp(i(Θ+π))=q exp(iΘ). Les vitesses et les énergies cinétiques diffèrent. Au contraire, à D=1, b=0 pour toutes les orientations, avec vitesse strictement positive ; la configuration au repos possède une orientation indéfinie.

## 3. Frontière sous énergie et force (modèle continu)

Soit q=Re(β exp(−iΘ)), φ=Θ modulo 2π dans [0,2π). Pour la famille de cercles de vitesse strictement positive, ωmin=φ/w si φ>0, sinon 2π/w. Fréquences compatibles : (φ+2πk)/w >0. Pour des budgets Emax>0 et Fmax>0, définir

Dmax=(τ/Aref) min(sqrt(2Emax/m),Fmax/(m ωmin)).

Une configuration (β,Θ) est réalisable dans cette famille si et seulement si Im(β exp(−iΘ))=0 et

log(e/(e+1)) < q ≤ log((e+Dmax)/(e+1)).

Les autres sorties suivent des définitions conservées. La preuve de suffisance est explicite : choisir ωmin et
v=(Aref/τ)((e+1)exp(q)−e), R=v/ωmin. Nécessité : toutes fréquences compatibles sont au moins ωmin, tandis que K≤Emax et F≤Fmax impliquent les deux restrictions sur v. Aucun cercle de rayon nul ne réalise la borne inférieure stricte. C'est un résultat de réalisabilité sous hypothèse de mouvement circulaire uniforme, et non une frontière universelle pour tous mouvements. Aucune contrainte de rayon n'est incluse ici. Si le rayon est borné par Rmax, prendre le plus petit élément de la suite de fréquences compatibles qui soit ≥v/Rmax, ce qui donne un coût de force par paliers F_min=m v ω_admissible_min. Un mouvement rectiligne ne fait pas partie de la famille circulaire.

Dans le modèle, le coût initial cinétique associé à la cible est exactement mv²/2 si la seule énergie préparatoire comptabilisée est K. La puissance mécanique résultante de maintien est nulle, alors que la réaction centripète est non nulle. Ne pas extrapoler au coût électrique complet.

## 4. Comportement limite

À ω fixé, R→0+, énergie et réaction →0, mais β→log(e/(e+1)) exp(iωw) non nul. Au repos exactement, S=0 et b=0 suivant la convention du pipeline. C'est une discontinuité à la trajectoire constante, caractéristique de la normalisation des corrélations, non une preuve d'énergie ou d'information causale indépendante. Pour une tolérance positive arbitraire autour de cette configuration limite non nulle, le coût cinétique et la force nécessaires ont un infimum nul dans la famille ; l'infimum n'est pas atteint avec R=0. La mesure de CRM devient mal conditionnée à amplitude faible en présence d'une résolution instrumentale non nulle. Ce comportement est une limite de qualification importante.

Cette singularité n'est pas spécifique au cercle : pour tout historique régulier non dégénéré, l'homothétie physique r_ε=r0+ε(r−r0), ε>0, à paramètres caractéristiques fixes, préserve M,O,S et Θ par normalisation des produits scalaires. Elle donne D_ε²=ε²||X||²+ε⁴(A·X)². Pour S>0, β_ε tend vers log(e/(e+S)) exp(iΘ) non nul. À ε=0, l'historique devient constant et b=0. Sur point matériel horizontal idéal, K et travail résultant positif sont multipliés par ε² tandis que la force est multipliée par ε. Ce résultat dépend du maintien du même contrat de mesure, d'un continuum mécanique et d'une résolution arbitrairement fine. Il ne définit pas une borne de coût pour un instrument réel de taille ou de résolution limitée.

## 5. Vérification effectivement exécutée

Script cercle.py ; 210 cas (3 pas ; 5 vitesses centrées ; 7 fréquences ; 2 sens). Paramètres historiques Aref=1 m, τ=1 s, m=12 kg, Pc=6 W, w=2,5 s. Les échantillons flottants sont convertis en chaînes décimales puis entiers exacts par le calcul stabilisé. Les résultats sont comparés à la prédiction analytique discrète, pas à une régression. Écart maximal b=1,894e−13 W·nat ; orientation complexe=1,660e−15 ; S−1=1,644e−15.

Reproduction depuis ce dossier : python cercle.py --pipeline ../vectoriel/stabilisation/calcul_stable.py --out resultats (adapter chemin au placement du fichier). La source canonique historique n'est pas modifiée.

## 6. Statut

Résultats démontrés dans la classe circulaire, vérification numérique du stencil. La physique centripète est classique ; la périodicité et le comportement limite proviennent des définitions historiques. La valeur scientifique porte sur la caractérisation des possibilités, des coûts et des ambiguïtés du descripteur, non sur une nouvelle loi universelle. Une qualification internationale et une expérience matérielle restent non effectuées.
