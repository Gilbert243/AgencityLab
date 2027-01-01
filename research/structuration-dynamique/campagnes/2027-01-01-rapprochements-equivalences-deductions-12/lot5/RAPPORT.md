# Campagne 12 — Lot 5 : du complément de Schur au coût irréductible de commande contrainte
Direction scientifique Ir Gilbert BEMWIZ, AgencityLab. Contribution indépendante, résultat analytique sous contrat. Aucun calcul ou changement de l'agencité historique, aucune force ni énergie nouvelle.

## 1. Question et continuité

Les architectures 09–10 ont déjà démontré que la réduction statique et le bilan énergétique ne déterminent pas toute réponse dynamique. T04/T05 ont particularisé Relaxation + Schur sur des couplages thermo- et électromécaniques, T06 a distingué fermeture locale/globale des courants par cycles, T07 réduction du stockage modal et dépôt thermique, T01 et T02 ressources et maintien sous contraintes, T03 composition ordonnée des champs et observations. Le candidat E de 11 avait également distingué coûts, préparation et réalisation sous contraintes partagées. Relus : rapports T01–T07 de 10 et socle FA01–FA32 de 09, maturation T06/08 et constructions E/11. Il ne faut pas recompter simplement ces antériorités.

Question discriminante : **même complément de Schur, même courbure statique éliminée, même coefficient dissipatif de basse fréquence : suffisent-ils à prévoir le coût incompressible d'une transition à durée finie ?** Non. Nous établissons une obstruction quantitative qui dépend de l'orientation du sous-espace des commandes disponibles par rapport à la relaxation interne. Elle relie une structure de réduction, le budget temporel et le coût de réalisation, sans transposer arbitrairement les équations d'un substrat vers un autre.

Démarches de rapprochement D02/D08/D15, changement de représentation D20/D21, variation des hypothèses D04, contrainte et limites ST04/ST08/ST10/ST14/ST16 ; FA01/29 bilan, FA14–19 état/possibilités/ressources/maintien, FA20–25 interface, modèle et réduction, FA30–32 invariance et non-identifiabilité. Distinction entre support, mécanismes internes, possibilité d'intervention, causalité réelle et manifestation. Aucune identification de la capacité ou du coût à b.

## 2. Classe de systèmes : relaxation passive quadratique à ports

Soient un paramètre piloté u∈R^m, un état interne y∈R^n, énergie ou disponibilité quadratique (selon le contrat)
```
F(u,y)= (uᵀ A u)/2 + uᵀ B y + (yᵀ H y)/2,
H=Hᵀ>0, A=Aᵀ, A−B H⁻¹ Bᵀ >=0,
ẏ=−L(Bᵀu+Hy), L=Lᵀ>0.
```
Le port conjugué à u est f=∂F/∂u. Ce modèle gradient réciproque à paramètres constants peut décrire des mécanismes internes de viscoélasticité, circuits RC, relaxations diélectriques, ou des modes thermiques linéarisés autour d'une température positive de référence. Lorsque F est une disponibilité, la dissipation décrite est une perte de disponibilité ; elle n'est pas toute chaleur ni une entropie brute. Les lois de conversion physique et les bilans thermiques doivent être séparément établis. H, L, B ont les unités requises pour les états choisis.

Passons aux coordonnées énergétiques ξ=H^{1/2}y, S=H^{1/2} L H^{1/2}, C=H^{-1/2}Bᵀ. On a
```
F= uᵀ K₀ u/2 + ||ξ+Cu||²/2, K₀=A−Cᵀ C;
ξ̇=−S(ξ+Cu), S=Sᵀ>0,
f=Au+Cᵀξ,
Ḟ=fᵀ u̇−ξ̇ᵀ S⁻¹ ξ̇.
```
L'état d'équilibre interne à u fixé est ξ_eq=−Cu. Le coût dissipatif (J si F est en J) sur une durée τ>0 est Q=∫₀^τ ξ̇ᵀS⁻¹ξ̇ dt. Les transitions entre équilibres aux frontières u₀,u₁ imposent ξ₀=−Cu₀, ξ₁=−Cu₁ ; donc Δξ=−CΔu. L'apport net au port vaut ΔF+Q (sous continuité, ou travail exact des sauts idéalisés de u à ξ constant). Capacité d'action signifie ici seulement possibilité de choisir les u admissibles ; aucun contrôle mental ou autonomiste implicite.

L'élimination statique de y donne K₀. La réponse harmonique f̂=K(ω)û, issue de la même dynamique, donne
```
K(ω)=K₀+iω Cᵀ(S+iωI)⁻¹ C.
K(∞)=A ; K(0)=K₀ ; K(ω)=K₀+iω G+O(ω²),
G=Cᵀ S⁻¹ C.
```
Le coefficient G est le coefficient de friction de très basse fréquence, non une preuve que tout protocole est réalisé à cette friction ni une mesure de tout le spectre. Les identités peuvent être vérifiées dynamiquement sur une petite excitation ; aucune nouvelle force ni b n'intervient.

## 3. Théorème : pénalité de réalisation en temps fini

**Hypothèses.** Toute trajectoire réalisable est absolument continue en ξ, à Q fini, avec u tel que l'équation de mouvement soit satisfaite presque partout, et les deux états limites d'équilibre imposés. Pas de perturbation cachée, impulsion de ξ, ajout de ressources physiques non comptées ni saturation qui changerait S. Soit N une base de ker Cᵀ (colonnes indépendantes, orthonormées ou non). Si ker Cᵀ est vide, le terme N est nul par convention.

Pour T=τ, la relation démontrée est
```
Q >= Δuᵀ G Δu/T
 + (12/T³) (Nᵀ S⁻¹ C Δu)ᵀ (Nᵀ S N)⁻¹ (Nᵀ S⁻¹ C Δu).    (1)
```
Le second terme est une pénalité positive explicite du désalignement des commandes et du mécanisme de relaxation. Les deux termes sont des énergies, pas des stocks d'agencité. La borne est nulle dans la direction Δu si CΔu=0 (aucune modification de l'équilibre interne) ; un dispositif réel peut néanmoins avoir d'autres coûts hors contrat.

**Preuve.** Écrivons z(t)=ξ(t)−ξ₀−tΔξ/T, de sorte que z(0)=z(T)=0. L'identité d'orthogonalité sous intégration donne
Q=(Δξᵀ S⁻¹Δξ)/T + ∫ żᵀ S⁻¹ ż dt.
La réalisation impose Nᵀ(ξ+S⁻¹ξ̇)=0, car ξ+S⁻¹ξ̇=−Cu. ξ₀ et Δξ appartiennent à im C. D'où
∫₀^T Nᵀ z dt=−Nᵀ S⁻¹ Δξ.
Avec z nul aux extrémités, ce même vecteur égale ∫₀^T (T/2−t) Nᵀ ż dt. Pour tout vecteur v, Cauchy-Schwarz donne
```
[vᵀ Nᵀ S⁻¹Δξ]² <= (T³/12) (vᵀ Nᵀ S N v) ∫₀^T żᵀ S⁻¹ ż dt.
```
Choisir v=(Nᵀ S N)⁻¹Nᵀ S⁻¹Δξ (ou v=0 si ce vecteur est nul). Cela donne (1). La formule est indépendante de la base N et des coordonnées initiales, si transformations covariantes et métrique d'énergie transportées. Elle demeure valable si des contraintes supplémentaires restreignent u, mais ces contraintes peuvent accroître le minimum ou rendre le problème impossible.

**Condition d'atteignabilité de la première borne.** L'égalité Q=ΔuᵀGΔu/T exige ξ(t) affine et donc Nᵀ S⁻¹ CΔu=0. Si ce critère échoue, (1) prouve un écart strict. S'il est satisfait, avec port de commande arbitraire dans R^m (pas de limites de puissance/amplitude), les trajectoires de la droite sont réalisables en choisissant u pour satisfaire Cu=−ξ−S⁻¹ξ̇, avec éventuellement des sauts aux frontières, ou au sens infimum par lissage satisfaisant ξ̇=0 aux extrémités. Pour toutes directions Δu, le critère équivaut à l'invariance de im C sous S⁻¹ (donc S). Une commande de rang déficient ne crée donc pas nécessairement une pénalité ; c'est son désalignement dynamique qui est décisif. Si im C est invariant et donne des modes passifs invisibles hors sous-espace, ces derniers ne sont pas mobilisés dans ce contrat.

Si seules les valeurs propres instantanées extrêmes λ_min,λ_max de S sont disponibles, l'inégalité spectrale donne aussi
(Δuᵀ Cᵀ C Δu)/(λ_max T) <= Δuᵀ G Δu/T <= (Δuᵀ Cᵀ C Δu)/(λ_min T).
Le premier minorant relie le défaut de rigidité statique à la dissipation minimale lorsque l'on connaît une borne de vitesse de relaxation. Sans information de S, K₀ ou Cᵀ C seuls ne donnent pas de borne strictement positive indépendante des mécanismes : multiplier uniformément S par un facteur arbitrairement élevé rend le coût idéal très faible. Ce n'est pas une preuve que les systèmes réels disposent gratuitement de relaxation infiniment rapide.

## 4. Contre-exemple précis : même réduction, même friction lente, coût fini différent

Prenons en coordonnées réduites deux modes, commande scalaire u, A=3, C=(1,1)ᵀ. Dans les deux réalisations, K₀=1, K∞=3, même équilibre interne ξ_eq=−(u,u) et même friction G=3/2. Comparer :
- R1 : S=(4/3) I₂. im C invariant, aucune pénalité supplémentaire, coût dissipatif infimum Q=3/2 à T=1 et Δu=1.
- R2 : S=diag(1,2). im C non invariant, N=(1,-1)ᵀ. Nᵀ S⁻¹ C=1/2, Nᵀ S N=3. Pour T=1 et Δu=1, le premier terme vaut 3/2, le second vaut 1. Ainsi Q >= 5/2, strictement supérieur à l'infimum R1. Le même coefficient de friction lente coexistait avec deux relaxations différentes : ce coefficient ne remplace pas le spectre de réponse ni les moyens réels de commande.

Mieux : le problème R2 est effectivement réalisable et son coût optimal est calculable. Posons w=ξ₁−ξ₂ (indices des deux coordonnées, non temps initial/final); la contrainte dynamique de la commande commune donne w+ẇ+ξ̇₂/2=0. Ainsi ξ̇₂=−2(w+ẇ), ξ̇₁=−2w−ẇ. Les conditions aux extrémités imposent w(0)=w(T)=0 et ∫w dt=1/2 pour Δu=1. La dissipation se réduit à
Q=∫₀^T (6w²+3ẇ²) dt,
car le terme croisé total 8w ẇ a intégrale nulle. C'est un problème quadratique strictement convexe à une contrainte intégrale. Le minimiseur de la classe H¹₀ (avec sauts idéalisés de u aux extrémités autorisés) est
```
w(t)=α [1−cosh(√2(t−T/2))/cosh(√2 T/2)],
α= 1/[2 (T−√2 tanh(√2 T/2))].
Q_min=3α=3/[2 (T−√2 tanh(√2 T/2))].
```
Preuve : équation d'Euler-Lagrange −3w''+6w=6α, conditions w(0)=w(T)=0, intégrale fixe normalisant α ; multiplier par w et intégrer donne Q=6α∫w=3α. Avec u continu et u₀,u₁ d'équilibre fixes, ajouter ẇ(0)=ẇ(T)=0 ; le minimum relaxé peut ne pas être atteint, mais une suite lissée H¹₀, à dérivée nulle aux extrémités et intégrale renormalisée, produit le même infimum sous amplitude/débit non bornés. Les sauts de paramètres ne signifient pas saut de l'état physique, et leurs travaux instantanés idéaux ne sont pas omis.

À T=1 en unités du modèle, Q_min=10,79580729 contre 1,5 (R1), rapport ≈7,1972. Une trajectoire régulière explicitement réalisable sans sauts est w=15t²(1−t)², puis ξ₂=−2∫w−2w, ξ₁=−2∫w−w, u=−ξ₁−ξ̇₁. Elle vérifie les deux équations dynamiques, les états limites et u(0)=0, u(1)=1 ; Q=15, ΔF=1/2, travail au port W=31/2. Les u intermédiaires peuvent dépasser les valeurs d'équilibre, d'où nécessité de vérifier les limites réalistes avant toute expérience. Ce contre-exemple est plus fort qu'une différence de relaxation : deux modèles ont la même élimination statique, la même métrique lente et le même déplacement interne cible, mais des coûts de réalisation strictement différents.

À petite durée T, le coût optimal R2 varie comme 9/T³ (développement tanh), tandis que R1 évolue comme 3/(2T). Le terme additionnel en T⁻³ apparaît dans la borne (1), mais son coefficient 1 dans cet exemple n'est pas le coefficient asymptotique exact 9. À grande T, R2 retrouve asymptotiquement 3/(2T) au premier ordre. Ne pas extrapoler la pénalité comme une constante universelle.

## 5. Rapprochement des sept territoires et limites physiques

| Territoire de 10 | Parenté et contrat de transfert de (1) |
|---|---|
| T01 mécanique | Un matériau viscoélastique linéaire, deux branches ressort-amortisseur passives partageant un paramètre de déformation, réalise la structure d'énergie et deux relaxations. Le coût mécanique du travail dissipé à transition fixée relève de (1); un oscillateur inertiel libre, impact ou maintien de réserve T01 exige d'autres équations. |
| T02 thermodynamique | Relaxation multimodale de variables thermiques avec commande de températures/conditions externes communes autour d'un équilibre stable peut être écrite gradient de disponibilité locale. Q peut correspondre à T_ref Δ_iS au second ordre si toutes productions sont comptabilisées et T_ref fixée. Les réseaux de contacts avec ressources finies, température variable ou flux discontinus exigent contraintes additionnelles; pas de loi universelle en U,V,n. |
| T03 électromagnétisme | Réseau quasi-statique RC ou polarisation Debye linéaire à champ/tension commune, énergie quadratique des charges et dissipation résistive, est une instance naturelle. Le comportement de propagation de couches et les états des champs Maxwell ne sont pas représentés par S>0 gradient seul (oscillations, ports et transport). |
| T04 thermomécanique | Relaxation d'une variable thermique ou interne sous déformation imposée, couplage libre énergie/availability et réciprocité comme T04; la friction lente et le spectre sont familiers. Le nouveau terme intervient quand plusieurs modes liés au même port ne sont pas invariants sous leur relaxation. Il n'autorise pas d'ignorer les pertes supplémentaires ou d'inventer une chaleur totale. |
| T05 électromécanique | Au voisinage d'un équilibre avec coordonnée mécanique ou charge imposée, modes dissipatifs électriques éliminés sous hypothèse concentrée, (1) relie coût de transition, défaut statique et relaxation. Les forces de Lorentz et les modes inertiels/non réciproques ne satisfont pas automatiquement cette hypothèse. |
| T06 thermo-électromagnétisme | Réseau thermoelectrique réciproque sous variables conjuguées et petites excursions peut associer gradient dynamique de stockage et ports contrôlés ; sa fermeture statique (cycles) ne suffit pas à déterminer S et rang de commande. Les circuits ouverts et les interfaces restent distincts. Le cas Schur non symétrique/maximal-monotone de 08 ou les bilans entropiques multi-réservoirs ne sont pas couverts par (1) sans pas de dérivation supplémentaire. |
| T07 triple | Un bloc relaxant interne passif du système multi-énergie peut recevoir la borne locale ; si d'autres blocs autorisent des transferts, contournements ou des commandes additionnelles, le sous-espace C et les contraintes changent. Aucun coût total triple ni somme des agencités n'est déduite. |

Ces rapprochements montrent une **relation particulière commune à une classe** de mécanismes, non une unification de toutes les architectures. En particulier, une transformation de mécanisme physique qui change S ou l'image de C doit inclure son propre coût de préparation/reconfiguration. La borne ci-dessus suppose S,C fixes sur l'intervalle ; permuter le mécanisme en cours de chemin peut contourner la pénalité, mais ne peut être déclaré gratuit. Un contrôleur imposant une voie indépendante élargit im C et peut rendre accessible la droite ; cela ne signifie ni une énergie supplémentaire abstraite ni qu'une augmentation de capacité d'intervention accroît nécessairement l'agencité historique.

## 6. Qualification, comparaison et décision

Exécution `python verify.py > results.json` : SymPy vérifie exactement la trajectoire polynomiale de R2, ses équations, états limites, coût 15, travail 31/2 et bilan ; calcul de la borne 5/2, formule optimale ≈10,79580729 et 1200 vérifications spectrales rationnelles. La comparaison numérique du minimum ne remplace pas la démonstration variationnelle. Aucune expérience matérielle; no claim de priorité internationale.

Antériorités scientifiques primaires vérifiées (résumés et extraits, non corpus exhaustif) :
- Salamon & Berry 1983, [Thermodynamic Length and Dissipated Availability](https://doi.org/10.1103/PhysRevLett.51.1127) : durée, longueur et dissipation liée à relaxation.
- Sivak & Crooks 2012, [Thermodynamic Metrics and Optimal Paths](https://arxiv.org/abs/1201.4166), DOI [10.1103/PhysRevLett.108.190602](https://doi.org/10.1103/PhysRevLett.108.190602) : friction tensor dans régime linéaire réponse et trajectoires optimales.
- Schmiedl & Seifert 2007, [Optimal Finite-Time Processes in Stochastic Thermodynamics](https://arxiv.org/abs/cond-mat/0701554) : changements finis et sauts de paramètres optimaux. Précaution d'interprétation : leur cadre stochastique n'est pas automatiquement notre gradient déterministe.
- [Thermodynamics and optimal protocols of multidimensional quadratic Brownian systems](https://doi.org/10.1088/2399-6528/ac72f8), article primaire : le nombre limité de paramètres de commande empêche d'atteindre certains minorants du contrôle complet, avec exemples quadratiques. Antériorité directe du problème général.
- [Limited-control optimal protocols arbitrarily far from equilibrium](https://arxiv.org/abs/2205.08662), DOI [10.1103/PhysRevE.106.044135](https://doi.org/10.1103/PhysRevE.106.044135) : contrôle optimal sous restrictions, bornes et équations du problème. Le concept de pénalité due à la commande limitée est connu, pas inventé ici.
- Willems et théorie dissipative antérieure, FA01/29, T04/T05/T06 de 08/10 : bilan et interconnexion passive déjà expliqués. La relation de Schur et le coefficient lent sont établis par algèbre linéaire et réponse linéaire ; aucune priorité revendiquée.

**Apport interne concret.** On a ajouté une relation explicite entre défaut de commandabilité géométrique (projection NᵀS⁻¹C), coût irréductible et durée, ainsi qu'un contre-exemple à deux modes dont l'infimum est analytique, même réduction et même paramètre lent. Ce n'est pas le simple constat « les mêmes données ne déterminent pas la réponse » de 10 : les deux coûts et l'écart nécessaire sont quantifiés, la condition de commutation est démontrée, et l'on sait quel mécanisme rend la compensation impossible dans la classe. Le principe scientifique général du contrôle limité est déjà connu. L'originalité exacte de la formule (1) pour cette classe et sa portée comparative nécessiteraient revue exhaustive, notamment contrôlabilité et coûts quadratiques à horizon fini; ne pas la proclamer. Si le modèle classique et un protocole optimal donnent exactement le même pouvoir prédictif à coût égal, aucune justification de nouvelle grandeur agencitique ne découle de cette relation.

La suite féconde est conditionnelle : mesurer séparément K₀,K∞, réponse complexe et contrainte de commande sur une réalisation passive sûre (mécanique viscoélastique ou circuit RC de faible puissance), vérifier les hypothèses de la classe et tester coût à durées variées, en comparant meilleur contrôle classique. Les variables historiques d'agencité ne peuvent être identifiées au supplément de coût ; toute éventuelle relation avec elles devrait être distinctement qualifiée et comparée au modèle physique et à l'information complète. Pas de nouvelle loi universelle, pas de quantum, relativité ni constante fondamentale arbitrairement ajoutée.
