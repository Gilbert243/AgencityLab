# T04 — Particularisation thermomécanique : contact thermique, transmission mécanique et ports complémentaires

Direction scientifique : Ir Gilbert BEMWIZ. Campagne 10. Base exacte [8189371b76c78bbb6fb4c4649e4d83672e283b61](https://github.com/Gilbert243/AgencityLab/commit/8189371b76c78bbb6fb4c4649e4d83672e283b61). La construction part du référentiel FA01–FA32, de l'audit MT et de MT-ME09, ainsi que de MT1–3 et de la contre-expertise T04–T02–T7 de la campagne 08, [5167216](https://github.com/Gilbert243/AgencityLab/commit/516721662ebb08ec48f09797188e14e5cb0956fc). Ni réouverture de leur maturation ni recalcul d'agencité. On particularise ici des architectures couplées à un corps mécanique et des contacts thermiques, pas une quatrième structure universelle.

## 1. Système et données constitutives

Deux lamelles thermoélastiques, avec une cinématique opposée (flexion autour d'un plan neutre ou deux leviers symétriques), sont entraînées par un déplacement généralisé imposé q, en mètres, réversible en l'absence de dissipation. Elles sont thermiquement reliées, par un pont de conductance g, que l'on peut modifier par pression/interface sans nécessairement modifier sensiblement la raideur axiale globale. Ce dernier découplage n'est pas une propriété de tout contact réel : il constitue un protocole de choix de pont indépendant du chemin porteur. Deux volumes thermiques uniformes T_i=T0+θ_i, capacités C identiques, C>0, T0>0, écarts faibles. Une lame s'allonge quand l'autre se raccourcit. La mécanique est quasi statique; aucun frottement, travail de clamp, rayonnement ou passage de phase dans ce premier calcul. Port électrique absent.

Modèle local linéarisé d'énergie libre autour de T0, avec force externe F conjuguée à q :

    ψ(q,θ1,θ2) = k q²/2 − γ q(θ1−θ2) − C(θ1²+θ2²)/(2T0)
    F = kq − γ(θ1−θ2)
    S1−S10 ≈ γq + Cθ1/T0
    S2−S20 ≈ −γq + Cθ2/T0.

k en N/m, γ en N/K = J/(m K), C en J/K, g en W/K. F n'est pas une nouvelle force ; le terme γ est réciproque du terme de chaleur thermoélastique. Le caractère concave de ψ en température vient du modèle choisi, non d'une hypothèse universelle sur toute structure. À la limite où γ=0, les deux équations se découplent.

Le pont passif obéit à la loi constitutive particulière H12=g(T1−T2), g≥0. Port thermique : flux H12, partenaire thermodynamique 1/T2−1/T1, production exacte pour la loi de flux (tant que T_i>0) σ12=H12(1/T2−1/T1)=g(T1−T2)²/(T1T2)≥0. Port mécanique externe : F,qdot, puissance F qdot. Le bilan entropique linéarisé de chaque lame donne

    C θ1dot = −T0 γ qdot − g(θ1−θ2)
    C θ2dot = +T0 γ qdot + g(θ1−θ2).

Il ne faut pas prendre la somme des deux équations linéarisées comme bilan d'énergie complet indépendant de q. La chaleur dissipée apparaît au second ordre; les termes d'ordre deux ne sont pas dans les équations de température. Dans le régime linéarisé, la fonctionnelle d'exergie quadratique relative au bain de référence
    V = kq²/2 + C(θ1²+θ2²)/(2T0)
satisfait exactement, pour ces équations,
    Vdot = F qdot − g(θ1−θ2)²/T0.
Le terme de droite perdu est T0 σ12 au premier ordre non nul. Preuve : multiplier les équations de température par θ_i/T0, sommer puis ajouter kq qdot. Distinguer énergie totale et disponibilité mécanique; le modèle n'autorise pas à conclure une destruction d'énergie. Pour un cycle réel répétitif en système thermiquement isolé, l'échauffement moyen d'ordre supérieur finit par modifier le point de linéarisation; modèle valide pour petites oscillations/durée bornée, ou contrôle thermique lent de la moyenne dont le coût devra être compté.

Architecture : espace de configurations (q,θ1,θ2,g,γ) avec paramètres de support et une description de processus distincte, germes de déformation et gradients de température. La coupe mécanique et la coupe thermique sont différentes : les leviers thermiquement isolants peuvent transmettre F avec g presque nul (limite idéale g=0); un pont thermique flexible peut conduire avec γ presque nul; g et γ n'ont ni les mêmes dimensions ni le même rôle. Une coupe électrique n'est pas nécessaire à ce système. Si le même contact assure transmission de force et chaleur, g=g(p,surface,T) peut dépendre du serrage p, voire du déplacement et de l'histoire. La loi de contact doit alors être déterminée; elle ne se déduit pas de k. Aucun coût de modification de g n'est réputé nul. Cette formulation garde les deux graphes de connexions et la loi de couplage plutôt que de les confondre en une distance ou une grandeur totale.

## 2. Propriétés démontrées et contre-cas

Introduire d=θ1−θ2 et m=(θ1+θ2)/2. Alors mdot=0 au premier ordre et ddot au sens dérivée temporelle de d s'écrit d'=−(2g/C)d−(2T0γ/C)q'. Le mode uniforme est invisible au port F; le mode différentiel est couplé. La température moyenne réelle peut varier hors linéarisation.

Pour un déplacement maintenu q=q0 après une préparation rapide, d(t)=d(0) exp(−λt), λ=2g/C, F(t)=kq0−γd(t). Même réponse isotherme F∞=kq0 pour g>0, mais différentes vitesses de récupération du comportement nominal; une coupe g=0 supprime cette relaxation. À q constant, pas de travail externe mécanique mais dissipation d'exergie thermique. Exemple d'une préparation isotherme suivie d'un petit saut idéal Δq avec transfert négligeable : d(0+) =−2T0γ Δq/C. Pour g=0 la raideur adiabatique est k+ΔK avec ΔK=2T0γ²/C. Un saut de q est une idéalisation limite, pas une commande gratuite ni expérimentation.

Sous sinus q=q0 sin(ωt) en régime périodique établi, le rapport complexe force/déplacement vaut

    K*(ω) = k + ΔK iω/(λ+iω).
    Re K*=k+ΔK ω²/(λ²+ω²)
    Im K*=ΔK ωλ/(λ²+ω²)
    W_cycle=π q0² Im K*.

Démonstration : résoudre le premier ordre différentiel harmonique; intégrer F q' sur la période. Par le bilan de V, le même travail perdu est ∫g d²/T0 dt. À ω>0 fixée et γ≠0, Im K* est maximal exactement pour λ=ω (dérivée de ωλ/(λ²+ω²) proportionnelle à ω²−λ²); tend vers zéro à g→0 et g→∞. Les deux limites ont des raideurs différentes : k+ΔK et k. Augmenter la conductance n'augmente donc pas monotoniquement l'amortissement. Contre-cas γ=0 : toute conductance devient indiscernable mécaniquement et la perte due à ce mécanisme est nulle; si ω=0, il n'y a pas un cycle harmonique dissipatif.

Propriété complémentaire : λ et ω²/λ (λ>0) donnent **exactement le même travail dissipé par cycle à fréquence fixée**, mais si λ≠ω, la partie élastique dynamique diffère. La preuve résulte de la symétrie r/(1+r²) en r et 1/r; la composante réelle distingue les deux valeurs. Une mesure de perte scalaire, même exacte et correctement étalonnée, ne détermine donc pas la vitesse de transfert ni l'architecture. En revanche si k, C et γ connus et γ≠0, mesurer K* complexe à un ω>0 détermine λ : λ=ω Im(K*)/[Re(K*)−k]. Mesurer directement d(t) en relaxation avec d(0)≠0 donne également λ. Cette identifiabilité conditionnelle n'implique pas celle de la géométrie microscopique : plusieurs ponts de même g peuvent conduire le même flux dans cette classe. Ni mesure de disponibilité, ni conductance, ni énergie perdue ne se substituent à la donnée d'ensemble des ports.

Avec T0=300 K, C=15 J/K, γ=0,5 N/K, k=1000 N/m, ω=2 rad/s, q0=.01 m, ΔK=10 N/m, trois conductances synthétiques :

| g (W/K) | λ (s^-1) | Re K* (N/m) | Im K* (N/m) | W_cycle (J) |
|---:|---:|---:|---:|---:|
|3,75|0,5|1009,411765|2,352941|0,0007391982714|
|15|2|1005|5|0,001570796327|
|60|8|1000,588235|2,352941|0,0007391982714|

La vérification indépendante par quadrature au point milieu sur 40 000 pas/période de Fq' et de gd²/T0 concorde à moins de 1,3e−15 J. Script verify.py et résultats JSON exécutés réellement; pas simulation d'un échantillon matériel, paramètres illustratifs non ajustés à un matériau. Les identités analytiques sont indépendantes de la quadrature.

## 3. Fondements 09 effectivement mobilisés

FA01 autorise seulement bilan/constitutives classiques; FA02, FA21 fixent frontière et petites variations, deux descriptions et ports; FA03–06 séparent configurations physiques de leurs étiquettes; FA08–13 typent Is (géométrie et interface), Iint (températures internes), Ipot (domaine externe accessible de serrage/déplacement), Icaus (couplage et flux réellement appliqués), Ieff (force/thermométrie observées), les rôles ne sont pas une partition. FA14–19 suscitent la distinction entre réponse isotherme, processus de relaxation, moyens de changement de contact et horizon. FA20 exige un couplage explicite et non l'addition mécanique de deux forces; FA22, FA32 conduisent au témoin d'indiscernabilité scalaire; FA23 limite l'égalité de trajectoires au modèle complet avec paramètres et entrées identiques; FA25 utilise ici q et températures internes, pas l'état mécanique complet en régime inertiel; FA26 correspond à la possibilité de boucle pression-conductance-température, non supposée active; FA29 livre le bilan conditionnel; FA30–31 imposent de distinguer égalité d'une sortie de substitution physique. FA07, FA15–16, FA24 servent à ne pas attribuer l'action externe au matériau, ni présumer intention : maintien nominal sans disparition de processus. FA27–28 préservés en tant que limites de la recherche, aucune formule de b. Ces fondements orientent le choix des descriptions et des contre-épreuves; ils ne suffisent pas à déduire les équations. D09 (variation g), D20 (conjugués), D21 (géométrie), D25 (inversion) sont effectivement employés; contraste réponse mesurée/chemin et modèle complet/restriction, dans la continuité directe de 08–09.

## 4. Antériorités et décision

Sources primaires vérifiées lors de cette passe, niveau d'accès indiqué :
- M. A. Biot, *Thermoelasticity and Irreversible Thermodynamics*, J. Appl. Phys. 27, 240–253 (1956), [DOI 10.1063/1.1722351](https://doi.org/10.1063/1.1722351). Résumé éditeur consulté : formulation thermoélastique et conduction, énergie libre généralisée, équations de type lagrangien et amortissement thermoélastique. Recouvrement fort du modèle et bilan local; les équations ci-dessus constituent une discrétisation spécialisée, non nouveau principe.
- C. Zener, *Internal Friction in Solids I. Theory of Internal Friction in Reeds*, Phys. Rev. 52,230 (1937), [DOI 10.1103/PhysRev.52.230](https://doi.org/10.1103/PhysRev.52.230) ; II. *General Theory of Thermoelastic Internal Friction*, 53,90 (1938), [DOI 10.1103/PhysRev.53.90](https://doi.org/10.1103/PhysRev.53.90). Résumés APS consultés. Le mécanisme d'amortissement par gradients et transferts irréversibles, sa dépendance fréquentielle et l'équivalence à une relaxation sont classiques. Le témoin à perte égale est une conséquence élémentaire, non originalité.
- C. Zener et collaborateurs, *Internal Friction in Solids III. Experimental Demonstration of Thermoelastic Internal Friction*, 53,100 (1938), [DOI 10.1103/PhysRev.53.100](https://doi.org/10.1103/PhysRev.53.100), résumé APS : mesures de friction interne d'une lamelle de cuivre entre 50 et 4000 Hz, dépendance fréquentielle cohérente avec conduction transversale. Observation réelle externe, pas exécution de notre montage.
- M.G. Cooper, B.B. Mikic, M.M. Yovanovich, *Thermal contact conductance*, Int. J. Heat Mass Transfer 12, 279–300 (1969), [DOI 10.1016/0017-9310(69)90011-8](https://doi.org/10.1016/0017-9310(69)90011-8), résumé éditeur et fac-similé [archive universitaire](https://www.mhtlab.uwaterloo.ca/paperlib/papers/contact/general/tcc.pdf) indexés, texte complet non lu. Résistance de contact de solides en vide, aspérités, déformation, comparaison à données. Justifie distinction constitution/contact et structure mécanique; ne prouve ni indépendance g/γ quelconque ni une loi g universelle.

Verdict : particularisation physique instructive; structures complémentaires (graphe thermique, cinématique mécanique, relation réciproque de couplage, ports, trajectoires) sont effectivement nécessaires à la prédiction; aucune nouvelle structure fondamentale ou loi inédite. Une éventuelle mesure comparative des ponts à réponse statique égale serait testable par excitation faible, thermométrie différentiée et force complexe; vérifier masse/inertie, homogénéité thermique, frottement, pertes parasites et variation du point moyen, et coût réel du clamp. Pas de campagne matérielle engagée. Ne pas enrichir la théorie historique sur la seule base d'un exemple classique. Ce que le monde savait : couplage thermoélastique, pic d'amortissement, conduction de contact. Notre résultat apporte au programme un témoin calculé de séparation des coupes et des observables; sans lui, la science ne perdrait pas une connaissance fondamentale. Conserver comme spécialisation de la cartographie T04, pas revendication d'une contribution internationale.
