# Axe E — Géométrie des histoires et bilans transversaux : sept territoires physiques

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab — campagne 17, 2 janvier 2027.**

Base [27b2ba5](https://github.com/Gilbert243/AgencityLab/commit/27b2ba5e64b60d583aea484d6d1e26303a10c4c7). Rapports 14–16 relus, particularisations T01–T07 de 10 consultées, référentiel méthodologique et socle. Les fermetures opératorielles et ordres thermiques de 15, formes terminales et obstructions spectrales de 16 restent acquis. Cette tranche construit une géométrie physique de l'histoire et établit une obstruction à une magnitude conjointe déduite des seules magnitudes marginales. Pas de mesure matérielle, pas de redéfinition de la grandeur historique.

## 1. Construction amont et contrat

Le niveau structural S contient masse, raideur, inerties, capacité, interfaces, ressources et contraintes. Dans A les configurations internes, potentielles et causales déterminent des actes admissibles ; une commande prescrite n'est ici qu'un exemple de mécanisme disponible, pas une définition de l'agencité. E est l'histoire résultant des lois. Le mécanisme et sa référence doivent être disponibles dans le même contrat (temps, environnement, préparation, frontière, sources). Les commandes de cet exercice sont construites en avant, sans ajustement sur données effectives, ni hypothèse d'origine interne autonome. La lettre b reste réservée à l'agencité; aucune somme des trois manifestations.

Une classe de modèles de stockage/interconnexion linéaires autour d'un point de fonctionnement possède

    dx/dt = (J − R) H x + B u,
    y = B^T H x,
    H = H^T > 0, J = −J^T, R = R^T ≥ 0.

Ici x est une configuration matérielle, éventuellement réduite, H le Hessien d'un stockage physiquement justifié; les entrées u et sorties y sont conjuguées par port : u^T y a dimension W. Cette classe inclut systèmes linéaires mécaniques/électriques et certaines linéarisations exergétiques thermiques stables. Elle n'est pas une description générale de Maxwell, des milieux dispersifs ni de la thermodynamique hors équilibre. Sous changement de représentation linéaire inversible x=A z, transporter H'=A^T H A, J'=A^{-1} J A^{-T}, R'=A^{-1} R A^{-T}, B'=A^{-1}B : les bilans sont préservés. La structure dépend du modèle matériel, non du choix de coordonnées. Sous reparamétrage non linéaire, transporter la fonction de stockage et les champs, non les seules matrices.

## 2. Résultat E17.1 : bilan incrémental et géométrie temporelle dégénérée

Pour deux réalisations du même modèle (H,J,R,B fixes), mêmes conditions initiales, mêmes contraintes actives, deux actes d'entrée u_1 et u_0 autorisés, soit z=x_1−x_0, d=u_1−u_0 et e=y_1−y_0. La différence obéit à la même équation linéaire. Posons K(z)=z^T H z/2.

    dK/dt = (Hz)^T J Hz −(Hz)^T R Hz + (Hz)^T B d
          = −(Hz)^T R Hz + d^T e.
    W_delta(T) = ∫_0^T d^T e dt = K(z(T)) + ∫_0^T (Hz)^T R Hz dt.

Preuve par antisymétrie de J et z(0)=0. C'est un bilan quadratique des différences, non le travail réellement dépensé ni la différence des travaux W_1−W_0. Chaque terme a dimension J; les ports thermiques s'interprètent en exergie locale.

**Corollaire nécessaire et suffisant.** Dans ce contrat, W_delta=0 si et seulement si z(T)=0 et R H z(t)=0 presque partout. Positivité de H et R : chaque terme non négatif doit s'annuler; la racine carrée de R donne la condition. Ce noyau diffère du noyau de lecture terminale et du noyau de toute l'histoire. Un mouvement terminalement nul peut dissiper positivement. Dans un système conservatif R=0, une boucle complète non triviale peut avoir W_delta=0. Même R singulière n'entraîne pas systématiquement cette dégénérescence sur les histoires réalisables : pour une masse-ressort amortie à force imposée, R dissipe la vitesse, donc RHz=0 implique v=0 presque partout puis q=0 (même état initial, q'=v). L'injectivité sur les actes exige encore l'injectivité de d→z dans le contrat; si B possède un noyau, deux mécanismes distincts peuvent engendrer la même histoire.

**Prolongement de 16.** Sur un espace fini de paramètres a des actes accessibles, la réaction z_a(t)=M(t)a induit

    G_tem = M(T)^T H M(T) + 2∫_0^T M(t)^T H R H M(t) dt.

Cette forme semi-définie positive donne W_delta=a^T G_tem a/2. Le premier terme est le stockage terminal, le second est physiquement pondéré par la dissipation, non une mesure temporelle choisie arbitrairement. Sous a=Aã : G_tem'=A^T G_tem A. Elle ne résout pas l'orientation car a et −a ont même valeur, ni la boucle conservative. Une norme de trajectoire supplémentaire pourrait distinguer des boucles conservatives, mais n'est pas imposée automatiquement par le bilan de travail; ∫K dt a dimension J·s, non énergie ou puissance.

**Composition.** L'intégrale de dissipation s'additionne sur les intervalles de la même trajectoire globale; le stockage de raccord se télescope. Cela n'autorise pas d'additionner les bilans de deux actes réinitialisés au repos : la deuxième condition initiale diffère en général. Si un mécanisme modifie H,J,R,B, d'autres termes et ports d'actualisation deviennent requis, et l'identité n'est plus directement applicable. La structure opératorielle gardée de 14–15 demeure nécessaire.

## 3. Réalisation explicite dans les sept territoires

Modèle concentré illustratif à modes mécanique, magnétique et thermique. Les restrictions aux sept territoires s'obtiennent en désactivant les variables et couplages hors territoire, non en additionnant des b. Variables : q [m], p [kg·m/s], v=p/m; λ [Wb], i=λ/L pour inductance résistive; h=Cθ [J], θ=T_actual−T0 [K], corps homogène à volume et matière fixes, bain T0>0.

    K = k q²/2 + p²/(2m) + λ²/(2L) + h²/(2 C T0).

La dernière contribution est l'ordre 2 de l'exergie exacte h−C T0 log(1+h/(C T0)), pas l'énergie interne. Effectives : (q,v), (U0+h,V,n) à V,n constants, tension/flux pour EM concentré (non tout E,B, pas d'équivalence revendiquée avec une distribution spatiale).

Pour force F, voltage V_el et flux de chaleur Q en W :

    q' = v
    p' = −kq − d_v v + κ i + γ θ + F
    λ' = −R_e i − κ v − s θ/T0 + V_el
    h' = −g θ − γ T0 v − s i + Q.

La paire κ i et −κ v est l'interconnexion électromécanique réciproque (κ N/A=V·s/m); γθ et −γT0v le couplage thermoélastique linéarisé (γ N/K). Ces termes s'annulent dans le bilan d'exergie quadratique. s [V] représente un bloc dissipatif linéaire réciproque dans les coordonnées conjuguées i et θ/T0; une réalisation thermoélectrique exige convention de signes et frontière compatibles avec les forces conjuguées. s n'est pas un coefficient Seebeck universel. d_v [N·s/m], R_e [Ω], g [W/K] >0 et R_e g T0≥s² assurent la positivité du bloc. Bien que les entrées aient des dimensions différentes, les efforts conjugués rendent chaque produit défini en W. Le bilan devient

    K' = F v + V_el i + Q θ/T0 − [d_v v² + R_e i² + g θ²/T0 + 2 s i θ/T0].

Chaleurs de Joule/frottements réelles d'ordre 2 doivent avoir une destination physique (corps, bain); l'équation de h est linéarisée autour du repos, pas un bilan global exact en énergie interne à amplitude finie. Leurs corrections dans K_th' sont d'ordre supérieur au modèle quadratique. Coûts des sources de Q, commande, capteurs, pertes hors frontière non comptés. Qualification matérielle exige constitutions complètes, température positive, contraintes des sources et cohérence thermodynamique.

| Territoire | Particularisation | Obstruction |
|---|---|---|
| M | q,p ; Fv ; damping | boucle conservative peut annuler le bilan |
| T | h ; Qθ/T0 ; conductance | exergie locale ≠ énergie interne; signe perdu |
| EM | λ ; V_el i ; résistance | flux terminal nul ≠ absence d'exercice |
| M–T | γ interconnexion réciproque | stockage et échanges de port distincts |
| M–EM | κ interconnexion réciproque | travail par port distinct malgré même stockage terminal |
| T–EM | s bloc dissipatif réciproque | orientations relatives modifient dissipation |
| M–T–EM | les trois ports et couplages | obstruction T–EM persiste; pas de somme universelle |

### Boucles contrôlées

Sur τ=t/(1 s)∈[0,1], q=(1 mm)τ²(1−τ)², p=mq', λ=(0,01 Wb)τ²(1−τ), h=(1 J)τ(1−τ). Pour chaque territoire, variables et couplages absents nuls. Entrées F,V_el,Q construites par substitution dans les lois, admissibles **si** les sources signées idéalisées correspondantes sont disponibles. Proche de l'équilibre (écart thermique maximal≈0,036 K). Paramètres : m=2 kg, k=3 N/m, d_v=4 N·s/m, L=5 H, R_e=6 Ω, C=7 J/K, T0=300 K, g=8 W/K, κ=2 N/A, γ=0,1 N/K, s=3 V. Bloc positif strict (R_e g T0−s²=14391). Pas de qualification des moyens réels ni coût de refroidissement. q,p,λ,h nuls au départ et à la fin; mettre les entrées à zéro après le raccord impose l'état nominal futur; des tensions non nulles sont possibles avant le raccord.

Le programme [controles-physiques.js](controles-physiques.js), arithmétique polynomiale rationnelle exacte, calcule les entrées, vérifie coefficient par coefficient le bilan différentiel, conditions initiales/finales, non-nullité dissipation, égalité intégrale, orientation opposée et produit croisé. Exécution JS réelle : **50 assertions exactes réussies** ; [résultats](resultats-physiques.json). Aucune intégration numérique, aucune donnée expérimentale revendiquée. W_delta du modèle quadratique sur 1 s, non b :

| Territoire | W_delta exact (J) |
|---|---:|
| M | 1/13125000 |
| T | 1/55125 |
| EM | 1/4375000 |
| M–T | 5021/275625000 |
| M–EM | 1/3281250 |
| T–EM | 20357/1102500000 |
| M–T–EM | 20441/1102500000 |

Stockages terminaux nuls, histoires non triviales, dissipation positive. M–EM a W_F=1/10500000 J et W_V=11/52500000 J : le partage résulte des échanges de port, non des contrastes terminaux. La qualification des coûts réels reste ouverte.

**Contre-exemple conservatif** : masse libre sans frottement, même q polynomial, p=mq', force p'. Travail net exact ∫Fv=0 mais ∫K_kin dt=1/52500000 J·s>0, retour exact q=p=0. Réalisation idéale réversible, travail potentiellement récupérable. Absence de travail net ou stockage terminal n'implique pas absence d'exercice. Cela ne transforme pas K en agencité.

## 4. Résultat E17.2 : même l'histoire des magnitudes marginales perd l'orientation relative

Pour un bloc couplé R_12 dans la dissipation, renverser le signe de la deuxième direction, avec entrées nécessaires reconstruite, en gardant la première a :

    dissipation(a,c) − dissipation(a,−c) = 4 a^T R_12 c.

Les stockages quadratiques marginaux a^T H_1 a et c^T H_2 c gardent exactement les mêmes valeurs à tout instant (ici a,c sont des efforts et les H_1,H_2 dénotent les formes de stockage transportées sur ces efforts). Différence intégrée non nulle si le produit croisé intégré l'est. Invariance relative sur un ensemble d'histoires accessibles ⇔ produit croisé intégré nul pour toutes paires accessibles, par soustraction. R_12=0 est suffisant, pas nécessaire si accessibilité exclut certaines directions ou intégrales se compensent; pour invariance ponctuelle de toutes paires libres, R_12=0 nécessaire aussi (vecteurs de base). Même l'histoire complète des magnitudes marginales ne détermine donc généralement pas le coût conjoint. Le stockage peut être additif ici, la dissipation ne l'est pas. Pas de postulat d'agrégation b.

**Témoin exact T–EM et triple** : garder q,p,h et renverser uniquement λ,i; reconstruire F,V_el,Q par mêmes lois. Même constitution, mêmes conditions initiales/finales, mêmes histoires des trois contributions de K à tous les temps. Différence conjointe 4s∫iθ/T0 dt=1/5250000 J ≈1,90476×10^-7 J, exactement, dans les deux territoires. T–EM : W_plus=20357/1102500000 J et W_moins=20147/1102500000 J; triple : 20441/1102500000 J contre 20231/1102500000 J. Les deux budgets restent positifs. Contrôle pointwise après inversion et reconstruction des entrées, pas une substitution non physique dans une formule finale.

Ce résultat prolonge les pertes de signe de 16 : **mêmes histoires marginales de magnitudes**, même horizon, même stockage et mêmes extrémités, mais différence conjointe. La géométrie conjointe doit conserver des données orientées (produit croisé ou structure de port), pas seulement triplet de magnitudes même exactes. Conséquence classique des formes couplées et de la thermodynamique linéaire réciproque, non effet physique inédit.

## 5. Maintien actif et limite d'une histoire physique complète

Comparer une masse q=q*,v=0 sous charge extérieure constante, tenue soit par verrou idéal disponible, soit par actionneur de maintien idéal du même appareil. Les deux routes peuvent fournir la même force opposée à la charge et Fv=0 dans le contrat réduit; leur mobilisation en A diffère. Si les énergies des sources, frottements, microdéformations et températures locales ne sont pas inclus, cette projection ne peut identifier le rôle actif. Une réalisation précise pourrait distinguer ces coûts; pas d'identité postulée des histoires microscopiques.

Formellement, pour deux ports redondants B=(B_1,B_1), choisir d=(f,−f) dans ker B. Par unicité du problème linéaire z(t)=0 pour toute l'histoire et W_delta=0. Deux efforts peuvent se compenser et une force peut être mobilisée sans déplacement; ce sont des actes distincts dans le conteneur idéalisé. Ce noyau interdit d'inférer l'absence de toute structuration de l'état et du budget seuls. Ce n'est pas un critère positif de b, ni preuve d'une différence d'agencité historique. Les perturbations admissibles, mécanismes, frontières et témoins de contenance restent nécessaires.

## 6. Antériorités et qualification

- J.C. Willems, [Dissipative dynamical systems II, linear systems with quadratic supply rates](https://doi.org/10.1007/BF00276494), 1972. Antériorité directe de la passivité linéaire, stockage et supply rate quadratique.
- A. van der Schaft, [Port-controlled Hamiltonian systems](https://www.jstage.jst.go.jp/article/sicejl1962/39/2/39_2_91/_article/-char/en), 2000; [Port-Hamiltonian Systems Theory and Monotonicity](https://doi.org/10.1137/22M1503749), 2023 : interconnexions, passivité incrémentale/différentielle.
- L. Onsager, [Reciprocal Relations in Irreversible Processes I](https://doi.org/10.1103/PhysRev.37.405), [II](https://doi.org/10.1103/PhysRev.38.2265), 1931: loi de transport linéaire réciproque et dissipations croisées. Le bloc normalisé ne dispense pas de vérifier les forces conjuguées d'un matériau réel.
- Exergie, Hessien et pertes terminales repris de 16.

Recherche ciblée des sources primaires, résumés/extraits disponibles consultés; aucune revue exhaustive internationale, revendication de priorité, ni avantage prédictif indépendant. Exactitude mathématique E17.1/E17.2 démontrée sous prémisses. 50 contrôles polynomiaux rationnels exécutés, aucune erreur d'intégration pour ces polynômes. Qualification physique : modèles concentrés, exergétiques locaux thermoélastiques/thermoélectriques; aucune mesure réelle. Démarches Hamilton (générateurs et stockage), Gibbs/Onsager (forces conjuguées et dissipation), Maxwell (ports), Noether (transport covariant, non conservation arbitraire), Feynman/Poincaré (contre-exemples de boucles, inversion relative). Preuves et limites relatives aux seules structures testées.

**Avant** : formes terminales et pertes signe/ordre de 16; sciences possèdent bilans incrémentaux et ports. **Après** : géométrie particulière de coût temporel dans un contrat physique, noyau identifié exactement; témoin conjoint où même l'histoire entière des magnitudes marginales est insuffisante. **Apport au programme** : exigence testable de retenir orientations/ports/contraintes dans A; obstruction aux agrégations, sans nouvelle loi physique revendiquée.

**Décision.** Conserver opérateurs et directions signées, formes locales et coût temporel comme niveaux complémentaires. Ne pas identifier G_tem ni W_delta aux trois b, ni universaliser les port-Hamiltonian. Non-linéarité, configurations changeantes, variables latentes, sources externes, systèmes sans disponibilité quadratique et géométrie des actes demandent d'autres structures. Garder les boucles conservatrices et noyaux d'entrée et les changements de coût à magnitudes marginales identiques comme critères discriminants de toute grandeur future.
