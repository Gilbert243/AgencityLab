# G/H — Ce que la manifestation historique permet (ou non) de reconstruire

Campagne 13, direction scientifique Ir Gilbert BEMWIZ. Investigation indépendante. **Statut : reconstruction mathématique conditionnelle, stress numérique synthétique exécuté, aucune validation matérielle.**

## 1. Sources et frontière conceptuelle

Socle : branche `research/structuration-dynamique`, SHA 56723b735a610fa1f8539bd36892e2cfcf7c01e0 ; rapport F/11 relisant le volume avancé (SHA256 2e7a522a9d22ba4ab6d3ab7efaebbfc198357f97b1fb6952dba737022f6bc0e8, notamment chap. 0.1, 2–5, 23.6.1). Campagnes 11 et 12 : répertoire de possibilités, causalité, coûts, Gram, fibres et transport. Calcul vectoriel historique stabilisé : [source épinglée](https://github.com/Gilbert243/AgencityLab/blob/243e749bd65348aef2463f1a20d203769e44af6d/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py), blob 108d2ee997ed101ca6555f606bbc18e597a66100, SHA256 193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688. La formule demeure inchangée.

Is supporte les configurations ; Iint, Ipot, Icaus s'articulent en structuration de la dynamique ; Ieff en est manifestation réalisée. Le calcul à partir d'Ieff relève de **l'ordre de caractérisation**, pas d'une inversion générale de l'ordre causal. Un historique positionnel ne restitue pas sans contrat l'ensemble des interventions disponibles, l'origine de la dynamique, ses ressources ou sa préparation. Les agencités mécanique, thermodynamique et électromagnétique restent séparées. Aucune somme, norme globale, ni force nouvelle.

Démarche pratiquée : réexamen des fondements (Einstein), représentation alternative (Feynman), invariance (Noether), rapprochement structurel (Maxwell), puis changement expérimental discriminant et réfutation (espace de qualification). Les observations antérieures de circularité nulle, d'indiscernabilité énergétique et de singularité d'amplitude sont conservées ; ni réplication de ces observations seule, ni conjecture d'unification, ne sont présentées comme découverte.

## 2. G1 — Reconstitution exacte d'un Gram à partir du flux historique, dans une classe contrôlée

Hypothèses : position mécanique dans un repère euclidien fixe ; réponse strictement monoharmonique en régime stationnaire, horloge de phase connue, fenêtre W et retard de comparaison égaux à une période, références caractéristiques positives connues et constantes, aucune variation de paramètres entre observations. Écrivons q/L = a cos θ + d sin θ, où θ=ωt, L=Aref. Les lettres a,d désignent des vecteurs réels, et b demeure réservé à l'agencité.

Posons X=α(-a sin θ+d cos θ), A=-η(a cos θ+d sin θ). En continu α=τω et η=τ²ω². Pour différences centrées à pas h=W/n, δ=2π/n : α=τ sin δ/h, η=4τ² sin²(δ/2)/h² ; n≥9, dérivée non dégénérée et fréquences 0,2,4 distinctes sur la grille. Dans la transcription historique, une périodicité exactement égale à W assure M=1, O=0, S=1, Θ=0 pour une réponse non nulle. La réponse identiquement nulle est régie par la branche S=0, β=b=0.

Notons f=||X||²=c₀+c_c cos 2θ+c_s sin 2θ. Avec λ=η/α, A·X=λ(-c_c sin 2θ+c_s cos 2θ). La définition historique D²=||X||²+(A·X)² donne donc :

D² = f + λ²(-c_c sin 2θ+c_s cos 2θ)².

Le terme carré contient exactement les fréquences 0 et 4, aucune fréquence 2. Comme Θ=0, β=J est réel signé et b=P_c J. À S=1, J=ln((e+D)/(e+1)), donc D=1+(e+1)expm1(Re(b)/P_c). Attention : le module |b| ne suffit pas à cette inversion signée.

La projection de D² sur cos 2θ et sin 2θ restitue exactement c_c,c_s. Son terme constant diminué de λ²(c_c²+c_s²)/2 restitue c₀. Par identification des coefficients :

G(a,d) = α⁻² [[c₀−c_c, −c_s], [−c_s, c₀+c_c]].

Les composantes d'ordre 4 sont imposées par le carré et constituent un résidu de cohérence testable. En particulier, la positivité de G et ce résidu sont des contrôles nécessaires, pas une preuve que la classe de modèle soit exacte.

**Fibre.** Ce Gram ne contient ni l'orientation absolue ni la parité spatiale. Deux paires de vecteurs ayant le même Gram sont reliées par une isométrie étendue de leur sous-espace engendré à l'espace ambiant. Cela utilise un argument classique : l'application linéaire envoyant les colonnes d'une réalisation sur celles de l'autre est bien définie (égalité des noyaux par le Gram), préserve les produits scalaires, puis une complétion orthonormale l'étend à O(d).

**Singularité du zéro.** Une réponse circulaire non nulle dont D=1 donne b identiquement nul, comme une réponse immobile. L'exclusion de la branche S=0 est donc indispensable à l'inversion. Une deuxième excitation d'amplitude distincte lève cette ambiguïté **dans la seule classe linéaire harmonique stationnaire à références fixes** : multiplier physiquement la réponse par k>0 multiplie D² selon k²f+k⁴(A·X)². Pour réponse non nulle, cette expression est strictement croissante en k au moins à une phase. Elle ne peut être identiquement 1 à deux amplitudes distinctes. Si les deux observations historiques sont identiquement nulles, la réponse est nulle dans ce modèle. Un zéro numérique avec seuil ne constitue pas cette preuve. La singularité de la limite en amplitude au repos reste présente ; on ne prétend pas robustifier la formule.

Θ=0 décrit ici l'orientation structurelle historique, et non le déphasage mécanique par rapport à une excitation ni l'argument de b (qui peut être π lorsque J<0). Au zéro, arg b n'est pas défini ; il ne faut pas lui attribuer une signification physique.

## 3. G2 — Fibre exacte d'une réponse complexe et limite des rapprochements avec Gram/holonomie/coûts

Soit H∈C^{d×m} la réponse positionnelle linéaire harmonique à force/commande phasorielle z. q/L=Re(H z exp(iθ)), donc a=Re(Hz), d_sin=−Im(Hz). Avec G1 et le protocole de deux amplitudes si trace nulle, le Gram donne s(z)=||Hz||² et t(z)=(Hz)^T(Hz) (respectivement G₀₀+G₁₁ et G₀₀−G₁₁−2iG₀₁). Ces formes déterminent deux matrices :

P=H*H, hermitienne ; T=H^TH, symétrique.

Mesures sur e_i, e_i+e_j, e_i+i e_j, soit m² excitations complexes (au plus deux amplitudes chacune). P_ii=s(e_i), Re P_ij=[s(e_i+e_j)−P_ii−P_jj]/2, Im P_ij=[P_ii+P_jj−s(e_i+i e_j)]/2. T_ii=t(e_i), T_ij=[t(e_i+e_j)−T_ii−T_jj]/2.

Si H=A+iC, le Gram réel de [A,C] est entièrement déterminé : AᵀA=(Re P+Re T)/2, CᵀC=(Re P−Re T)/2, AᵀC=(Im P+Im T)/2. Par l'argument d'isométrie précédent, deux réponses donnent les mêmes données calibrées **si et seulement si** H'=QH pour une matrice réelle orthogonale Q, sous les hypothèses de G1 et protocole discriminant ; la réciproque est l'invariance exacte du calcul euclidien historique.

Cette fibre O(d) n'est pas la fibre unitaire d'une mesure de puissance seule : la forme bilinéaire T réduit l'ambiguïté complexe, mais ne retrouve pas la réalisation spatiale. Si r=rank([A,C]), le stabilisateur de H *en tant que réalisation vectorielle* est O(d−r) agissant dans le complément orthogonal. La mesure b reste insensible à toute transformation orthogonale Q commune des sorties, même lorsque r=d. Une observation vectorielle orientée additionnelle peut identifier l'action de Q sur l'image et, en rang plein, Q exactement.

Conséquences pour campagne 12 :

- Gram d'entrée H*H ≠ Gram de sortie HH* dans un repère de cible fixe. Les deux ne doivent pas être identifiés. Pour un opérateur réel positif symétrique colocalisé, P=H² et la racine positive fournit H : hypothèse substantielle, pas loi universelle.
- Une holonomie qui agit sur la réalisation de sortie par un Q orthogonal constant peut être physiquement observable par un capteur orienté et pourtant invisible au flux historique, même avec toutes les excitations ci-dessus. Cela ne démontre ni inexistence ni présence d'une holonomie réelle. Une holonomie agissant autrement, sur l'entrée/les ressources/le temps, exige un autre contrat.
- Les coûts attachés à des cibles physiques fixes ne se transportent pas automatiquement dans le quotient. Une équivalence de manifestations, y compris de formes P,T, n'est pas une équivalence des préparations, garanties de réponse ou coûts.

## 4. G3 — Témoin mécanique passif : mêmes traces, coûts de cible différents

Deux oscillateurs mécaniques amortis de masse unité en plan, fréquence ω=2π/W, amortissement γ=0.2/ω >0, raideurs diagonales ω²+4 et ω²+1. Les ports d'excitation sont définis dans les axes propres du dispositif. La réponse stationnaire H=diag((4+0.2i)⁻¹,(1+0.2i)⁻¹). Une rotation physique de 90° du dispositif et de ses axes de force dans **un même repère de laboratoire fixe** donne K'=QKQᵀ, F'=Qz, H'=QH. Il ne s'agit pas d'un renommage du repère du laboratoire.

Toutes les traces b pour les mêmes entrées étiquetées sont identiques, par invariance orthogonale. Cependant atteindre le phasor positionnel de laboratoire y=(1,0) nécessite ||z||²=16.04 dans le premier dispositif et 1.04 dans le second, ratio 15.4230769. Il s'agit de la norme carrée de l'amplitude de force, **pas d'un coût énergétique ou travail**. À entrée correspondante, la dissipation visqueuse demeure invariante sous rotation ; la différence porte sur la ressource nécessaire à une cible vectorielle fixée, pas sur une violation du bilan d'énergie.

Ce contre-exemple analytique sépare équivalence de manifestation et frontière de ressources relative à une tâche. Il est mécanique et passif ; aucune extrapolation au substrat thermodynamique ni électromagnétique n'est effectuée. La généralisation multi-substrat nécessiterait des métriques, références et conditions de manifestation justifiées par chaque substrat, et non la transplantation de cette formule.

## 5. Exécution et réfutation de l'avantage métrologique

`verify.py` a exécuté en mémoire le **fichier historique exact**, vérifié par SHA256, avec NumPy 2.3.5/Pandas 2.2.3 et les paramètres historiques (W=2.5 s, τ=1 s, Aref=1 m, Pc=6). Reproduction : Python + dépendances du fichier historique, `python verify.py --stable /chemin/calcul_stable.py > resultats.json`. Le JSON conserve les résultats complets.

- 15 cas exacts sur n=25,50,100 : erreur maximale Gram 3.34×10⁻¹³.
- 18 cas de formes complexes : erreur maximale Gram réel 5.21×10⁻¹².
- Zéro : cercle D=1, |b|max ≤3.79×10⁻¹⁴ ; deuxième amplitude ×2, |b|max ≈1.429098. Réponse nulle b exactement zéro aux deux amplitudes. Cela qualifie la différence dans le modèle, non une détection physique.
- Oscillateur : différence de traces calculées 0 ; coût d'amplitude carrée 16.04 vs 1.04.
- 144 essais bruités synthétiques (12 répétitions × 3 discrétisations × 4 niveaux de bruit positionnel). À bruit de 0.001 m, erreur maximale Gram par b : 0.558 / 4.893 / 736.818 respectivement n=25/50/100 ; par analyse harmonique du carré de vitesse : 0.002206 / 0.001980 / 0.002013 ; par ajustement harmonique direct de position : 0.000831 / 0.000530 / 0.000423. La dérivée seconde amplifie sévèrement le bruit et l'inversion n'est pas une amélioration de capteur.
- Troisième harmonique d'amplitude 0.01, 0.05, 0.2 : erreurs 2.975 / 79.457 / 5394.688 ; Gram estimé non positif dans les trois cas et résidus 19.72 / 505.04 / 34077.72. Pourtant Im(b) reste de l'ordre de 10⁻¹⁴ : une phase structurelle nulle ne garantit pas la monoharmonicité. Aucune réparation opportuniste de la théorie.

## 6. Antériorités et verdict

La polarisation des produits scalaires et la reconstruction de formes quadratiques à partir d'intensités sont classiques ; voir Alexeev, Bandeira, Fickus, Mixon, [Phase Retrieval with Polarization](https://doi.org/10.1137/12089939X), 2014, [prépublication](https://arxiv.org/abs/1210.7752), lemme 2.1 ; Candès, Strohmer, Voroninski, [PhaseLift](https://doi.org/10.1002/CPA.21432), [prépublication](https://arxiv.org/abs/1109.4499). Le principe de Gram invariant sous le groupe orthogonal s'inscrit dans la théorie classique des invariants, p.ex. Weyl, [The Classical Groups](https://press.princeton.edu/books/paperback/9780691057569/the-classical-groups), 1939. Aucun résultat d'originalité internationale générale ne découle de ces outils préexistants.

Ce qui est spécifique au programme : la factorisation spectrale exacte de **l'expression historique** assure que ce descripteur complexe, sous un contrat très strict, restitue un Gram ; sa fibre et son zéro sont désormais caractérisés par une expérience discriminante et une impossibilité de ressource. Ce n'est pas une nouvelle information au-delà de q(t), ni un avantage par rapport au capteur direct ou aux méthodes classiques. Dans la classe étudiée, la simple analyse Fourier de ||X||² donne d'ailleurs les mêmes c₀,c_c,c_s plus directement et plus robustement. L'ajustement de q donne même les vecteurs orientés. Ce que le programme perdrait sans ce résultat : une frontière démontrée entre la mesure historique, une structure intrinsèque reconstruite conditionnellement et les coûts qui restent hors de sa fibre ; ce que la science internationale perdrait : aucun gain instrumental défendable à ce stade.

**Conserver G1–G3 comme qualification de la place du descripteur historique et des conditions d'identifiabilité**, pas comme preuve d'une géométrie universelle d'agencité. Suspendre toute prétention d'avantage métrologique de cette inversion ; ne poursuivre qu'avec un problème indépendant où l'historique brut est indisponible et les contraintes de compression explicitement établies. Les états β, Θ, b, la boucle conceptuelle et les architectures de possibilités/coûts restent distinctes. Aucune modification de théorie, aucun modèle fourni en tant que loi de la nature, aucune expérience matérielle réalisée.
