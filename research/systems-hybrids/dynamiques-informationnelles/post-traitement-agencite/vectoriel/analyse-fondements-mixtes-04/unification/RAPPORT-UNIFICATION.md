# Composition des symétries mécaniques et des grandeurs agencitiques : covariance galiléenne, non-fermeture, référence physique

**Séance indépendante — Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab.** 1 janvier 2027. Résultat analytique et qualification numérique, pas validation matérielle. La formule existante est intégralement conservée ; aucun réglage des paramètres.

## 1. Découverte : revenir au principe physique plutôt qu'à une corrélation

Référentiel méthodologique lu : [branche structuration-dynamique, 9791de6](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique), particulièrement les fichiers 01, registres D/S/ST et composition 07. Séance de type G01/G02 : D04 (Einstein : réexaminer le présupposé), D11 (Noether : symétrie), D02 (Maxwell : unification des descriptions), D03 (Planck : examiner l'incompatibilité), S11/S14/S18 (information observable, simplification, coût déplacé), ST01/ST03/ST08/ST10/ST11/ST12/ST13/ST18 (révision de l'hypothèse, unification, limite, construction, déduction, changement de représentation, indiscernabilité contrôlée, invariant rompu). La combinaison est motivée : le changement de repère ne change pas la réalité dynamique ; il permet de distinguer une loi physique d'une propriété de représentation.

Lecture des deux volumes (volume avancé prioritaire) : volume II §1 CRM, §5.1 translation fixe, §5.2 échelle, §5.3 dilatation, §5.4 inversion du temps, §6.2 amplitude faible, §11.3 non-injectivité, §12.1 discret/multivarié. Le qualificatif « intrinsic » ne constitue pas automatiquement une démonstration d'indépendance du repère. Le volume II démontre l'invariance sous translation **constante** de l'observable (r+c), mais cela ne couvre pas les transformations entre repères inertiels à vitesse relative constante (r−ct). La même distinction existe en mécanique pour vitesse, quantité de mouvement, énergie cinétique. Il ne faut donc pas écarter l'agencité simplement parce qu'elle est covariante : il faut établir sa loi de transformation et préciser à quel repère ou relation physique elle se rapporte.

Soupçons examinés, avant simulation :

- **H1** : β, Θ, complétées de l'état cinétique local, suffisent à changer de repère. Il suffit de deux trajectoires au même état final et à mêmes grandeurs agencitiques dans un repère mais à valeurs différentes dans un autre pour réfuter H1.
- **H2** : la composition des lois de Galilée avec la définition CRM permet de fermer exactement cette transformation au moyen d'un nombre fini de grandeurs classiques de l'histoire. Démontrer puis comparer avec le calcul stable sur les positions transformées, pas ajuster des coefficients.
- **H3** : puisque β est construit à partir d'une position, le caractère intrinsèque peut se lire comme une indépendance du repère sous condition d'une observable relative physiquement motivée. Exiger que cette interprétation ne supprime pas artificiellement le phénomène à mesurer.
- Une autre piste, la conservation thermodynamique d'un flux b pour un corps libre, est un cas limite discriminant ; une force identiquement nulle n'implique pas a priori b nul.

## 2. Théorème : transformation exacte de β et Θ à travers les covariances historiques

Dans le cadre newtonien, r' = r−ct+d, c constant, d quelconque (rotation orthogonale également possible, voir ci-dessous). En découpant la fenêtre passée en deux blocs de même longueur w, écrire r₊(s), r₋(s), v₋(s) les positions récentes et anciennes et les vitesses anciennes centrées dans leurs fenêtres respectives. Ici s∈[0,w] est une coordonnée temporelle commune ; ℓ(s)=s−w/2 (version discrète : suite des temps centrée) ; E désigne la moyenne sur le bloc et non l'énergie.

Définir les **moments classiques** suivants :

```text
Q₊ = E||r₊||² ; Q₋ = E||r₋||² ; V = E||v₋||²
C = E(r₊·r₋) ; U = E(r₊·v₋)
H₊ = E(ℓ r₊) ; H₋ = E(ℓ r₋) ; Hᵥ = E(ℓ v₋)
L = E(ℓ²)          (continu : w²/12).
```

Les unités sont respectivement m², (m/s)², m², m²/s, m·s, m·s, m et s². En notant la transformation par indice c,

```text
Q₊,c = Q₊−2 c·H₊+L||c||²
Q₋,c = Q₋−2 c·H₋+L||c||²
C_c = C−c·(H₊+H₋)+L||c||²
U_c = U−c·Hᵥ ; V_c=V
H₊,c=H₊−L c ; H₋,c=H₋−L c ; Hᵥ,c=Hᵥ.
```

**Preuve.** La position centrée de chaque bloc devient r₊,c=r₊−cℓ, r₋,c=r₋−cℓ ; le terme constant de vitesse s'annule sous centrage, v₋,c=v₋. Développer les produits scalaires et normes. La composition de deux boosts reproduit exactement les mêmes polynômes avec c₁+c₂ ; les rotations orthogonales ne changent pas les scalaires, et font tourner les vecteurs H, c, v, a. La translation d disparaît. Les expressions sont donc une représentation fermée de ce groupe sur les moments classiques, contrairement à la seule paire β,Θ.

À l'instant terminal, les grandeurs mécaniques obéissent simultanément à

```text
p_c=p−mc ; a_c=a
K_c = K − c·p + m||c||²/2
P_c^rés = P^rés − c·F,  P^rés = F·v ; F=ma.
d_c = sqrt[(τ/Aref)² ||v−c||² + (τ³/Aref²)² (a·(v−c))²].
```

Attention : P^rés est une puissance résultante centrale, distincte de la puissance caractéristique Pc (6 W inchangés). Avec les différences centrées, (m a·v) reproduit la variation d'énergie cinétique des intervalles adjacents divisée par le pas temporel. d_c est adimensionnel.

Les coefficients CRM transformés, auxiliaires et non objets principaux de l'étude, sont

```text
M_c = C_c / sqrt(Q₊,c Q₋,c)
O_c = U_c / sqrt(Q₊,c V)
s_c = sqrt(M_c²+O_c²)
u_c = (M_c+i O_c)/s_c 
β_c = log[(e+d_c)/(e+s_c)] u_c, b_c=Pc β_c, Θ_c=arg(u_c).
```

Conserver exactement les conventions historiques aux variances nulles ou s_c=0 (β=0 ; Θ non défini). Cela donne une loi de transformation conjointe **calculable sans réexécuter la convolution historique** lorsque les moments ci-dessus sont déjà disponibles. Il s'agit d'une covariance du CRM vectoriel opérationnel et de la mécanique newtonienne, non d'une nouvelle conservation.

Une conséquence explicitement mixte, éliminant les intermédiaires : si j_c=Re(β_c exp(−iΘ_c)), alors

```text
[(e+d_c)exp(−j_c)−e] cos Θ_c sqrt(Q₊,c Q₋,c) = C−c·(H₊+H₋)+L||c||²
[(e+d_c)exp(−j_c)−e] sin Θ_c sqrt(Q₊,c V) = U−c·Hᵥ.
```

Il faut Θ structurel et non arg(b), même quand j<0. Les membres ont les unités m² et m²/s. Cette forme permet une vérification croisée de la covariance, et révèle la quantité historique nécessaire pour transporter la description. Ce n'est pas un enrichissement de la mécanique par une variable indépendante : il s'agit d'une réduction exacte de la transformation.

## 3. Réfutation constructive de H1 : aucun changement de repère fermé sur β,Θ et l'état mécanique local

Considérer r_λ(t)=λ t³ e₁ (t=0 à l'instant considéré), λ>0 et constante physique avec unités compatibles. À t=0, position, vitesse, accélération et donc force résultante, énergie cinétique et puissance résultante sont toutes nulles, indépendamment de λ. Les CRM normalisés étant invariants par changement d'amplitude positif, β et Θ sont également les mêmes pour tout λ, avec d=0. Le coefficient O historique est non nul car les blocs polynomial t³ et sa dérivée t² ont des covariances temporelles non nulles sur les fenêtres négatives (t³ strictement croissant et t² strictement décroissant ; covariance négative par l'identité des différences appariées).

Dans un repère de vitesse c orthogonale à e₁ et non nulle, d_c est le même pour toutes les trajectoires, mais
```text
O_λ,c = λ U₁ / [sqrt(λ² Q₊,1 + L||c||²) sqrt(V₁)]
M_λ,c = (λ² C₁+L||c||²) /
        sqrt((λ² Q₊,1+L||c||²)(λ² Q₋,1+L||c||²)).
```

Lorsque λ→0+ dans la famille et c fixé, O→0, M→1, donc Θ→0. Lorsque λ→∞, O et M convergent vers les valeurs initiales, notamment O₁≠0 ; Θ diffère. Il existe donc au moins deux λ ayant la même paire (β,Θ), les mêmes x,v,a,F,K,P à l'instant, mais une paire transformée différente. Même un opérateur qui connaît c, les paramètres fixes et l'état local dans les deux repères ne peut déterminer la transformation universellement. L'obstacle correspond à une information historique que les CRM normalisés ont éliminée : le rapport d'échelle entre amplitude physique de l'histoire et déplacement relatif du repère. Cela ne présuppose pas que β était physiquement indépendant de l'histoire.

**Témoin discret exact**, sans ambiguïté avec approximation de dérivée : prendre t=k/2 s, k de −12 à 2 et r_λ(k) = λ k(k²−1)e₁/100 m. Les trois échantillons k=−1,0,1 sont nuls, donc les différences centrées et secondes différences sont exactement nulles à k=0. Exécution avec calcul stable :

| λ | repère c_y (m/s) | Re β | Im β | Θ (rad) | module b (W·nat) |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | −0,285979 | 0,277947 | −0,771156 | 2,392778 |
| 2 | 0 | −0,285979 | 0,277947 | −0,771156 | 2,392778 |
| 1 | 3 | 0,487847 | −0,062601 | −0,127624 | 2,951085 |
| 2 | 3 | 0,506212 | −0,160765 | −0,307511 | 3,186762 |

À c=3, les deux trajectoires ont bien la même vitesse (-3e₂), énergie 54 J pour m=12 kg, force et puissance résultante nulles. Ici la force antérieure, et non l'état local, est différente. Les trajectoires polynomiales sont des témoins cinématiques réalisables par forces externes lisses prescrites, mais on ne prétend pas les avoir réalisées matériellement.

Ce résultat de non-fermeture est plus fort que la seule non-injectivité de la fonctionnelle : il cible une transformation physique bien définie, avec état mécanique local identique et une conséquence calculable pour l'interopérabilité des mesures.

## 4. Cas limite fondamental : mouvement libre et orientation

Pour un point matériel qui se déplace uniformément relativement à un repère, v non nul, M=1, O=0 (vitesse constante, variance nulle), Θ=0. Ainsi

```text
β = ln[(e+τ|v|/Aref)/(e+1)],   b=Pc β.
```

Au repos exact, S=0, β=0 par convention. Avec τ=1 s, Aref=1 m, Pc=6 W : vitesse 0,01 m/s → −1,858 W·nat, 1 m/s → 0, 10 m/s → +7,379 W·nat. Même mouvement libre vu depuis des repères inertiels distincts, force résultante nulle, puissance résultante nulle ; la variation de b n'est ni une dissipation ni une transformation organisationnelle du corps. Le cas de faible amplitude et la discontinuité au repos étaient déjà connus du volume II §6.2 ; leur conséquence en termes de changement inertiel est explicitée ici.

La limite mathématique des boosts de grande amplitude révèle en outre une correspondance avec un moment de force. Pour c=Rn, ||n||=1 et R→∞ (limite newtonienne formelle, non expérience relativiste), V>0 :

```text
M_c → 1
O_c → ρₙ = −n·Hᵥ / sqrt(L V)
tan Θ_c → ρₙ ∈ [−1,1]
exp(Re(β_c exp(−iΘ_c)))/(τ R/Aref)
   → sqrt[1+(τ² a·n/Aref)²] / [e+sqrt(1+ρₙ²)].
```

La borne |ρₙ|≤1 vient de Cauchy–Schwarz. Dans le modèle continu, en intégrant par parties, Hᵥ=(1/(2w)) ∫₀ʷ s(w−s) a₋(s) ds, soit un moment temporel pondéré de la force résultante divisée par la masse. En discret, la formule exacte précédente avec les moyennes de vitesse centrée s'applique ; ne pas substituer l'intégrale continue sans préciser approximation. L'orientation asymptotique est ainsi reliée au moment historique classique de force et à la variance de vitesse. L'équivalence est formelle, et son intérêt pratique n'est pas démontré : elle explique la direction de l'agencité relative au repère dans un cas limite, sans fournir une mesure de force plus économique. Quatre directions de boost sur un témoin polynomial à accélération non nulle, cinq amplitudes : à 10 000 m/s, erreur relative maximale 2,73×10⁻⁴ sur l'expression normalisée et 2,53×10⁻⁵ rad en Θ. Voir [calcul](asymptote.py) et [résultats](resultats/asymptote.csv). Ne pas interpréter une vitesse de boost tendant à l'infini comme physiquement réalisable.

## 5. Qualification dans les données historiques, sans réentraînement

194 472 observations, 72 trajectoires ; quatre changements inertiels exacts, en arithmétique sur les décimales enregistrées. Le script extrait d'abord les moments du repère initial, calcule la transformation réduite, puis indépendamment passe les positions transformées à la chaîne stable. Pas d'ajustement. Les points sans historique complet et le point terminal (dérivée extrapolée) ne sont pas inclus ; 191 352 points par boost, soit 765 408 comparaisons déterministes. Ce ne sont pas 765 408 expériences physiques indépendantes. L'indépendance de l'accélération et les lois K/P ci-dessus sont vérifiées séparément.

| c (m/s) | Moyenne du module de b_c−b (W·nat) | Part > 0,1 W·nat | Maximum du module de b_c−b | Erreur max β prédite |
|---|---:|---:|---:|---:|
| (1,0,0) | 1,019 | 79,01 % | 12,648 | 2,61×10⁻¹⁶ |
| (0,−3,0) | 2,880 | 99,988 % | 11,166 | 1,12×10⁻¹⁸ |
| (4,3,0) | 4,238 | 99,9995 % | 17,127 | 4,85×10⁻¹⁹ |
| (0,0,10) | 7,432 | 100 % | 12,953 | 4,51×10⁻¹⁹ |

Erreur accélération maximale 8,68×10⁻¹⁹ m/s², énergie 1,67×10⁻¹⁶ J, puissance résultante 5,56×10⁻¹⁷ W. Les résultats concernent un changement de coordonnées des mêmes trajectoires, y compris leurs régimes dissipatifs et robotisés ; ce n'est pas une modification du mouvement physique du robot par rapport au sol. Le premier lancement a été tué (code 137) après lecture inutile de la matrice entière sous contrainte mémoire ; le second a sélectionné uniquement les huit colonnes nécessaires, sans changer l'algorithme, et a réussi sur l'ensemble. Journal initial conservé.

![Exemples de non-fermeture et de mouvement libre](resultats/boost_nonclosure.png)

## 6. Composition, solution conditionnelle et conséquences

**H1 réfutée. H2 démontrée dans la convention CRM vectorielle. H3 délimitée** : si l'observable est r_rel=r_système−r_référence, avec la même vitesse de translation du repère pour les deux positions et les mêmes paramètres, les transformations galiléennes s'annulent sur r_rel ; sa paire β,Θ est alors exactement invariante (ainsi que b si Pc l'est). Cette solution n'altère jamais la formule ; elle explicite le sens de la mesure. Cependant une référence n'est pas automatiquement physique. Prendre le centre de masse d'un système entier pour étudier son propre déplacement rend le déplacement identiquement nul. Pour mesurer le déplacement d'un robot, le sol ou l'environnement de tâche est généralement la référence pertinente, non un repère arbitraire. Un système isolé peut être étudié via positions des parties relativement au centre de masse. Si aucun référent physique n'est identifié, une lecture « intrinsèque » absolue ne peut être défendue par ce calcul. Des normes scalaires de grandeur également relatives (énergie cinétique, quantité de mouvement) exigent le même contrat.

**Pas de loi thermodynamique nouvelle.** Une conservation absolue de b ne suit pas de la covariance. Une équivalence à une énergie interne ou une dissipation qui resterait invariante entre repères est incompatible avec le mouvement libre témoin. Une relation à une grandeur mécanique elle aussi relative demeure possible, mais doit respecter les lois de changement de repère par sa forme complète. Les hypothèses relativistes, les référentiels accélérés/rotatifs et la thermodynamique de champ ne sont pas couverts par ce résultat newtonien.

## 7. Comparaison internationale et importance

- A. Einstein, *Zur Elektrodynamik bewegter Körper* (1905), [traduction historique du texte original](https://sites.pitt.edu/~jdnorton/teaching/HPS_0410/chapters_June_6_2024/origins_pathway/On-the_electrodynamics/index.html) ; principe de relativité et critique d'une dépendance injustifiée au repère. Nous utilisons ici uniquement la symétrie galiléenne de la mécanique newtonienne et n'affirmons aucune covariance de Lorentz.
- MIT, 8.01, [chapitre sur les repères inertiels](https://s3.amazonaws.com/edx-textbooks/mit_801_textbook/chapter11_inertial%20frames_v03.pdf) ; transformation de vitesse/accélération usuelle, comparaison aux grandeurs classiques. Lire l'énergie cinétique dans le repère concerné est donc un acquis, pas une découverte.
- Le calcul des covariances sous addition d'une tendance linéaire est de l'algèbre bilinéaire et s'inscrit dans les méthodes classiques de centrage/régression. Le transport fermé de moments est une composition de cet acquis avec la fonctionnelle agencitique, et non une priorité revendiquée.
- Le volume II établit déjà la translation constante, l'échelle et la non-injectivité ; le résultat de non-fermeture spécifique à la transformation inertielle, avec état mécanique local conservé dans chaque repère et une loi de transport réduite, précise une conséquence non explicitée dans les passages consultés. Ne pas en déduire l'originalité internationale d'une loi fondamentale.

**Monde avant :** la mécanique disposait des symétries de Galilée et des quantités dépendantes du repère ; le programme calculait β et Θ via le CRM dans un cadre fixé. **Après cette composition :** on sait exactement quels moments suffisent pour transporter ces grandeurs, et qu'elles ne transportent pas elles-mêmes suffisamment l'histoire. On dispose d'un témoin et d'un protocole de changement de repère permettant d'éliminer des relations mixtes incompatibles avant une campagne coûteuse. **Sans cette contribution spécifique :** une comparaison entre systèmes mesurés dans des repères différents pourrait produire des effets artificiels d'agencité (plusieurs W·nat sur le corpus) ou une prétention d'intrinsécité injustifiée. Le monde ne perdrait pas une nouvelle loi autonome de la physique ; l'utilité est principalement une condition de validité du programme et une simplification exacte dans son contrat.

Suite recommandée : conserver le transport comme contrôle de cohérence et de provenance des observables. Une relation physique candidate doit être soit invariante, soit covariante avec des grandeurs classiques correctement transportées et une référence explicite. Ne pas recommencer les campagnes dans des repères arbitraires pour « améliorer » une corrélation. Aucune comparaison de performance avec une compression conventionnelle (moments dérivés à la volée) ni aucun gain de calcul réel n'a été mesuré ; ne pas prétendre avoir un algorithme plus rapide. Pas d'indépendance à l'échelle relativiste ou aux fenêtres différentes. Aucune revendication d'originalité internationale.

## 8. Reproduction

Le programme source [boost_covariance.py](boost_covariance.py) et [asymptote.py](asymptote.py) utilisent sans modification le moteur stable des travaux antérieurs. Depuis ce dossier, fournir explicitement leurs chemins :

```bash
python boost_covariance.py --pipeline /chemin/vers/stabilisation/calcul_stable.py --source /chemin/observations_fusionnees.parquet
python asymptote.py --pipeline /chemin/vers/stabilisation/calcul_stable.py
```

Archives source : 194 472 lignes, SHA256 6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2 ; moteur SHA256 193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688. [Manifeste de calcul](resultats/manifest.json) · [preuve par trajectoire](resultats/boost_archive_checks.csv) · [synthèse](resultats/boost_summary.csv) · [témoin non-fermeture](resultats/synthetic_nonclosure.csv) · [mouvement libre](resultats/free_flight.csv) · [journal](execution.log).

## 9. Confrontation inter-agents : critique indépendante de l'inversion de l'hélice uniforme

À la demande du coordinateur, lecture de la contribution indépendante dynamique (ellipse/cercle/hélice), après dépôt du résultat précédent. La confrontation n'a pas présupposé sa validité. La démonstration analytique est confirmée dans sa famille : si une trajectoire est une hélice uniforme relative à son axe (r⊥=R exp(iωt), r∥=v_z t), avec v_z non nul et domaine 0<ωw<2π, 0<ωh<π, alors centrer les positions conserve la composante linéaire axiale dans les deux fenêtres alors que centrer les vitesses supprime la vitesse axiale constante. λ désigne la part de variance de position transversale, non la fraction d'énergie cinétique. On obtient M=1−λ+λ cosφ, O=√λ sinφ, φ=ωw. Poser x=1−M et y=O ; 2x−y²=λ(1−cosφ)², donc λ=x²/(2x−y²) et φ déterminable à une branche près. Les formules discrètes sont valides pour la norme de force résultante dans ce contrat. La fréquence de rotation n'est pas identifiée en général sans borne a priori ; le signe de la vitesse axiale ne l'est pas non plus, même dans ce contrat.

**Test effectué indépendamment** (script [helix_frame_review.py](helix_frame_review.py), aucune importation de l'estimateur de l'autre agent). À partir d'une même trajectoire synthétique à ω=0,8 rad/s, vitesse transversale centrée 2,2 m/s, axiale 1 m/s, masse 12 kg, pas 0,1 et 0,025 s, application de neuf transformations inertiales exactes par pas, puis calcul de β et Θ, énergie et force dans le nouveau repère. Dans les cinq cas réguliers de transformation axiale testés par pas, reconstruction de la force par l'inverse d'hélice avec erreur relative P95 ≤7,51×10⁻¹¹ %. À c_z=v_z=1 m/s la composante axiale s'annule (λ=1) : l'estimateur d'hélice strict doit s'abstenir. Sous le contrat du cercle, l'inverse spécialisé par Θ et K permet encore une reconstruction (écart maximal 2,28×10⁻¹¹ N). Les boosts c_z=0 et 2 représentent v_z relatifs +1 et −1 m/s : ils donnent les mêmes β, Θ, K, sans que le signe du pas hélicoïdal puisse être identifié. La force est la même ; ce n'est pas un défaut si la cible est sa norme.

**Objection substantielle** : la condition « hélice uniforme » n'est pas invariante sous un changement de référentiel inertiel **transverse** à l'axe matériel. L'observation x'=x−ct comprend maintenant une dérive de l'axe lui-même ; force et accélération restent rigoureusement les mêmes. Pourtant **tous** les points de nos six conditions transverses passent des conditions algébriques admissibles de l'inverse d'hélice, et de fausses valeurs de force en résultent :

| h (s) | boost transversal (m/s) | P95 erreur relative de force | Points classés admissibles |
|---:|---:|---:|---:|
| 0,1 | 1 | 62,15 % | 48/48 |
| 0,1 | 2 | 114,16 % | 48/48 |
| 0,1 | 3 | 176,63 % | 48/48 |
| 0,025 | 1 | 62,85 % | 198/198 |
| 0,025 | 2 | 115,28 % | 198/198 |
| 0,025 | 3 | 178,45 % | 198/198 |

La force vraie issue de la chaîne discrète varie de moins de 4,08×10⁻¹⁵ N entre repères ; il n'est donc pas question d'une force modifiée par le boost. Les seules β,Θ,K ne sauraient constituer un certificat d'appartenance à la famille. Pour une application physique, exiger l'axe matériel, une rotation uniforme et le mouvement relatif à cet axe confirmés indépendamment, une bande de fréquence non repliée et le traitement distinct des cas λ→1, λ→0 et φ→0 mod 2π. Les paramètres de la théorie ne changent pas. La qualification de l'inverse dans une famille admissible ne prouve pas la capacité à reconnaître la famille ni l'invariance de son domaine. Le test renforce la proposition mathématique sous contrat et réfute son extrapolation.

[Résultats complets](resultats/helix_frame_review.csv) · [journal](execution_helix_review.log).
