# SD-P03 — Contre-expertise : ce qu'identifie effectivement le travail d'une lecture matérielle

Direction scientifique : Ir Gilbert BEMWIZ. 30 décembre 2026. Référence programme : [12c6a05](https://github.com/Gilbert243/AgencityLab/commit/12c6a05f0ab768416d76b763dc068c5cfacc7e61) ; maturation [9650ba5](https://github.com/Gilbert243/AgencityLab/commit/9650ba509683e5b3acac21f0734f34c61697d22d), réanalyse [e30fdd1](https://github.com/Gilbert243/AgencityLab/commit/e30fdd1e4968eb13f166dec96f76cb784df624fb). Contre-expertise documentaire et analytique, indépendante des autres axes ; aucune réexécution de leur corpus, aucune campagne de simulation, aucun essai matériel, aucun coût. Les résultats ci-dessous sont des déductions élémentaires et des témoins conceptuels, non des résultats expérimentaux ni une priorité internationale.

## 1. Objection à expliciter

Une courbe de chargement peut identifier une réponse mécanique observable. Elle ne mesure pas en elle-même la dissipation, la préservation de la configuration ni la modification des mécanismes qui détermineront la réponse suivante. Même une courbe charge/décharge fermée dans les coordonnées de mesure ne garantit pas la fermeture de toutes les variables internes. Cette objection est plus précise que « la dissipation et l'organisation ne sont pas égales » : elle concerne l'identifiabilité d'un terme énergétique à partir de données incomplètes.

Le rapport e30fdd1 est prudent : Hu et al. offrent des chargements directionnels ; Chen et al. des boucles de deux configurations persistantes et programmation magnétique. Les tableaux ne sont pas conjoints, et aucune propriété expérimentale commune nouvelle ne doit être déduite de leur juxtaposition. L'état macroscopique observé (déplacement, étiquette de bit) est distinct d'un état thermodynamique complet. Une lecture qui conserve le bit peut malgré tout changer une autre variable matérielle — défaut, contrainte résiduelle, température, relaxation ou seuil futur — et inversement une lecture dissipative n'efface pas nécessairement le bit.

## 2. Antériorités primaires vérifiées et niveau de lecture

| Source | Niveau effectivement atteint | Conséquence pour SD-P03 |
|---|---|---|
| D. Shohat et Y. Lahini, *Dissipation Indicates Memory Formation in Driven Disordered Systems*, PRL 130, 048202 (2023), [DOI](https://doi.org/10.1103/PhysRevLett.130.048202), [texte auteur arXiv v2, 19 février 2023](https://arxiv.org/html/2209.00572) | Texte intégral, équations (1)–(3), légendes Figs.1–4, méthodes décrites et conclusion consultés. Pas d'accès confirmé à toutes les trajectoires brutes, pas de calcul des données. | Déjà une étude qui associe cycles successifs, mémoire d'amplitude et mesures indépendantes de géométrie/émission sonore. Huit essais sur feuilles, protocole de deux cycles par amplitude croissante, précision de lecture 2 mm rapportée ; six essais laine d'acier. Les auteurs utilisent la différence des aires mécaniques des deux cycles comme indicateur d'excès de dissipation, et l'intégrale de différence de signaux acoustiques au carré, en unités arbitraires, comme corroboration. Corrélation Pearson rapportée 0,65 entre les deux signaux. En dessous de l'amplitude d'entraînement, la feuille revient géométriquement à son état de référence ; la laine d'acier peut encore présenter un signal non nul. C'est une preuve expérimentale du **contrat de mémoire particulier**, pas de toute transformation. Absence d'une mesure indépendante de la variation complète d'énergie libre ou d'une calibration absolue de l'énergie acoustique dans le texte examiné : les deux aires seuls ne séparent pas rigoureusement dissipation intrinsèque et modification du stockage énergétique pendant le premier transitoire. Ce dernier point précise la portée de l'indicateur, sans invalider les observations de la mémoire. |
| D. Shohat, D. Hexner, Y. Lahini, *Memory from coupled instabilities in unfolded crumpled sheets*, PNAS 119(29), e2200028119 (2022), [PMID 35867743](https://pubmed.ncbi.nlm.nih.gov/35867743/), [DOI corrigé](https://doi.org/10.1073/pnas.2200028119) | Métadonnées et résumé primaire consultés ; texte PMC/direct non ouvert lors de cette passe. DOI confirmé par PMID et référence 13 de l'article 2023. | Imagerie 3D et courbes cycliques reliant les instabilités géométriques et la mémoire sont des antériorités directes. Le DOI 10.1073/pnas.2208743119 indiqué dans les deux rapports précédents est erroné pour cet article ; conserver leurs versions, utiliser désormais le DOI ci-dessus. |
| A. Benaarbia, A. Chrysochoos, G. Robert, *Kinetics of stored and dissipated energies associated with cyclic loadings of dry polyamide 6.6 specimens*, Polymer Testing 34, 155–167 (2014), [DOI](https://doi.org/10.1016/j.polymertesting.2014.01.009), [résumé, introduction et extraits de sections éditeur](https://www.sciencedirect.com/science/article/abs/pii/S0142941814000312) | Aperçu officiel (pas l'intégralité ni données). | Thermographie quantitative et corrélation d'images numériques synchronisées pour estimer l'énergie mécanique, dissipée et stockée. Au début des cycles de fatigue, déformation et état thermodynamique évoluent ; dissipation estimée inférieure à l'aire mécanique, différence associée aux changements microstructuraux. Cette étude antériorise expressément la distinction aire de boucle/variation énergétique interne. |
| A. Chrysochoos, O. Arnould, *Thermal and energy analysis of DMTA tests*, Journal of Theoretical, Computational and Applied Mechanics (2023), [DOI](https://doi.org/10.46298/jtcam.9726), [article ouvert](https://jtcam.episciences.org/11087/pdf), [données associées](https://doi.org/10.5281/zenodo.7257481) | Article : résumé, introduction, étalonnage et méthodes thermomécaniques, §3.3.2/Page12, discussion finale/Page17 consultés. Notice du jeu de données indexée, accès direct Zenodo indisponible dans cette passe ; fichiers non téléchargés ni réanalysés. | Mesures dynamiques sur PS et PA6.6, correction de déphasage du dispositif avec témoin acier, déplacement réel corrigé de la souplesse de machine, thermographie synchronisée avec témoin non chargé. Séparent viscosité intrinsèque et couplage thermoélastique, effets thermiques parfois dominants malgré faibles variations de température. C'est une antériorité supplémentaire précisément sur la difficulté d'inférer un mécanisme dissipatif à partir d'un canal mécanique. Les données annoncées décrivent modules et température, non une mémoire bistable reconfigurable multidirectionnelle vérifiée avant/après. |
| B. Halphen, Q.S. Nguyen, *Sur les matériaux standard généralisés*, Journal de Mécanique 14(1), 39–63 (1975), [HAL hal-03600755](https://hal.science/hal-03600755) ; W.S. Farren, G.I. Taylor, *The heat developed during plastic extension of metals* (1925) [DOI](https://doi.org/10.1098/rspa.1925.0034) ; G.I. Taylor, H. Quinney, *The latent energy remaining in a metal after cold working* (1934) [DOI](https://doi.org/10.1098/rspa.1934.0004) | Métadonnées et références par l'article primaire 2014/2023 ; accès direct HAL et DOI historique indisponible, pas de lecture intégrale. Citations bibliographiques de contexte, non preuve d'exhaustivité. | La séparation énergie libre, variables internes et dissipation a un socle constitutif ancien ; les études calorimétriques historiques ont posé explicitement le partage chaleur/énergie stockée. Aucun résultat de SD-P03 ne doit être annoncé comme première formulation générale de ce partage. |

Les articles Hu et Chen déjà lus au cycle e30fdd1 ne sont pas relus/recalculés ici. Aucun emprunt de données entre dispositifs. Le benchmark documentaire a identifié une antériorité plus proche que le simple parallèle entre les deux matériaux : le lien structure mesurée / contraste de travail était déjà exploré en 2023, et la séparation thermique/énergétique en 2014 et 2023. Aucune notoriété ou portée mondiale n'est revendiquée.

## 3. Impossibilité stricte sous chargement seul

Considérons une famille unidimensionnelle, quasi-statique, isotherme, passive, sans autre canal de travail, (x∈[0,A]), vitesse (v=ẋ), raideurs (k>0), (0≤ a≤ k/2), toutes deux en N/m. On pose

```
F_a(x,v) = (k-a)x + a x sign(v)        v ≠ 0
Ψ_a(x)   = (k-a)x²/2
Ḋ_a      = a x |v| ≥ 0
F_a v    = Ψ̇_a + Ḋ_a.
```

Au point d'arrêt, la force peut être comprise entre les deux branches, sans puissance mécanique. C'est un élément élastique associé à un frottement idéal dépendant de la position, non une description de Hu ou Chen. Sur tout chargement monotone croissant, pour tout (a) et toute vitesse positive, (F_a=kx). L'intégrale d'entrée vaut (W_L=kA^2/2), mais (D_L=aA^2/2) et (ΔΨ_L=(k-a)A^2/2). La force, le déplacement et même la durée ou plusieurs vitesses positives ne distinguent pas cette famille : (a=0) est conservatif et (a=k/4) dissipe déjà un quart du travail de chargement. Le contre-exemple n'a besoin ni de bruit, ni d'une identification numérique mal posée.

Lors du retour, (F_a=(k-2a)x) ; une boucle appariée dont l'état complet revient effectivement à sa référence distingue ces cas : (W_{cycle}=D_{cycle}=aA^2). Exemple (k=4) N/m, (A=0,1) m, (a=0) ou (1) N/m : même force terminale 0,4 N et même travail d'entrée 0,02 J ; (D_L=0) ou 0,005 J, et (D_{cycle}=0) ou 0,01 J. Vérification analytique directe par intégration, aucun simulateur. Cela établit une **non-identifiabilité** à partir de la charge seule dans une classe passive, pas une impossibilité de toute estimation à partir d'un modèle identifié par ailleurs. Les neuf séries monotones du corpus Hu ne peuvent, sans hypothèse de matériau ou mesure indépendante, devenir neuf mesures de dissipation.

## 4. Une boucle visible fermée reste insuffisante si l'état change

Second témoin, toujours isotherme, sans autre travail, sur un domaine fini afin d'éviter toute hypothèse de stockage illimité. (r>0) est une force constante en N ; (z) est une coordonnée interne de longueur qui mesure une transformation cumulative, et (0≤γ≤1) indique la fraction du travail non élastique conservée en énergie libre. Posons

```
F = kx + r sign(v),     ż = |v|,      z(0)=0
Ψ = kx²/2 + γ r z
Ḋ = (1−γ) r|v| ≥ 0.
```

Alors (Fv=\dotΨ+Ḋ) exactement. La trajectoire mesurée (F,x), et même l'aire du cycle pour un aller-retour de 0 à A, sont identiques pour toute valeur de (γ) : (W=2rA). Mais (ΔΨ=2γ rA) et (D=2(1-γ)rA). Pour (γ=0), le supplément de travail est dissipatif ; pour (γ>0), une partie est conservée dans la variable interne. Ce modèle phénoménologique représente une partition idéale sur une capacité finie ; il n'atteste pas la réalisation physique d'un accumulateur parfait ou une loi générale de structuration. La passivité est démontrée par le bilan, pas par l'invocation d'une mécanique réelle non construite.

Il suffit ici que l'observation de retour soit (x=0) et que la force sous la même vitesse soit retrouvée : la fermeture projetée ne détermine pas la fermeture interne. Une mesure géométrique du bit stable ne rend pas toutes les variables (z) observables. La réanalyse Chen évitait déjà de proclamer les petites boucles exactes ; ce témoin précise pourquoi **même si** les extrémités avaient exactement coïncidé, le problème subsisterait sans contrôle complémentaire.

## 5. Condition discriminante pour une comparaison, et ses limites

Sous un contrat isotherme de système fermé (au sens matière), même température de bain T, début/fin à énergie cinétique égale, travail total non thermique mesuré (W), bilan (W=ΔΨ+D), (D≥0) (énergie (TΣ) irréversiblement dégradée dans le contrat retenu), la variation de Helmholtz est comptée **y compris** l'état interne. Pour deux essais A et B :

```
D_A − D_B = (W_A − W_B) − (ΔΨ_A − ΔΨ_B).
```

Si l'on sait par mesures indépendantes, avec hypothèses déclarées, que (ΔΨ_A∈[L_A,U_A]), (ΔΨ_B∈[L_B,U_B]) et (W_i∈[W_i^-,W_i^+]), alors

```
D_i ∈ [ max(0, W_i^- − U_i), W_i^+ − L_i ].
```

Un intervalle impossible (borne supérieure négative ou inférieure > supérieure) réfute le bilan et/ou les mesures au lieu de produire une énergie négative fictive. Le signe (D_A>D_B) est établi si la borne inférieure de (D_A) dépasse la borne supérieure de (D_B) ; symétriquement pour l'ordre inverse. Une condition suffisante plus simple, si ( |ΔΨ_A-ΔΨ_B|≤ C) et l'erreur absolue de contraste ( |δ W_{mes}-δ W|≤ e), est

```
δW_mes > C + e    ⇒    D_A > D_B .
```

Pour conclure à une dissipation égale, des intervalles étroits et un seuil de différence pertinent sont nécessaires ; l'absence de contraste significatif n'est pas preuve d'égalité exacte. Si le contraste ne dépasse pas (C+e), on s'abstient de cette conclusion, sauf autre connaissance indépendante resserrant les bornes. La condition est une conséquence directe du bilan classique, non une nouvelle loi.

Le protocole de deux cycles de Shohat et Lahini mesure (δ W) et valide un seuil de mémoire via géométrie/acoustique. Il demeure possible que l'essai transitoire ait une variation d'énergie libre distincte du second cycle, parce que le matériau se transforme ; un signal robuste de mémoire n'est pas automatiquement une mesure quantitative de (D_A-D_B). Pour illustrer logiquement : deux cycles de travail 4 J et 2 J, variations d'énergie libre respectives 3,5 J et 0 J, donnent (D_A=0,5) J, (D_B=2) J ; avec variations nulles, (D_A=4) J et (D_B=2) J. Les deux bilans satisfont (D_i≥0), mais le signe de contraste dissipatif est inversé. Ce ne sont pas les valeurs de l'article ; cela montre l'obstacle à une généralisation sans borne indépendante de stockage.

Si le matériau et son environnement sont non isothermes, traversés de matière, ou si le montage injecte de l'énergie électrique/magnétique, il faut un bilan thermodynamique élargi et préciser les flux thermiques, entropiques, mécaniques et autres, ou n'annoncer que le travail d'un canal. En particulier la dissipation **intrinsèque** mécanique n'est pas nécessairement toute la dégradation liée aux couplages et transferts thermiques ; l'article DMTA de 2023 documente ce problème. Une caméra IR seule ne donne pas la dissipation sans modèle de diffusion, couplage et étalonnage. Le courant de programmation seul ne donne pas le travail électrique sans tension et frontière définie. Aucun coût complet de lecture ou d'écriture n'est déduit ici.

## 6. Valeur et décision

**Avant** : partage énergie stockée/dissipée, mémoire mécanique par seuil et couplages thermomécaniques sont antérieurs. **Après** : contrôle d'identifiabilité explicite (même charge pour différentes pertes ; même boucle projetée pour différents états internes ; intervalle et seuil de signe conditionnels) pour ne pas attribuer au travail mesuré une grandeur qu'il ne détermine pas ; lien documentaire direct des protocoles conjoints à leurs limites réelles. **Sans** : aucune connaissance universelle nouvelle ne disparaît ; notre programme aurait moins d'exigences pour comparer deux configurations ou directions à ressources comparables, et risquerait de faire porter à un canal mécanique les coûts d'un changement de mécanisme.

**Verdict : réserve active, pas candidat de priorité ou preprint.** Le contrôle est classique et utile. La poursuite substantielle doit porter sur un système unique où l'on peut mesurer ou borner indépendamment l'état et les variations énergétiques, une direction de lecture, une direction de transformation et les flux manquants, avec répétitions indépendantes, incertitudes, mêmes frontières et référence de lecture non destructrice. L'antériorité Shohat couvre déjà le rapprochement mémoire/structure/dissipation excédentaire ; les études thermomécaniques couvrent déjà le bilan. Il faut démontrer que leur composition sur le **même** dispositif améliore effectivement prédiction ou discrimination d'une frontière de changement de mécanisme, au-delà d'un bon bilan d'énergie. Aucun des corpus effectivement travaillés n'établit ici cette amélioration. Ne pas lancer de nouvelle campagne lourde ni imposer une grandeur. Lettre réservée à l'agencité préservée.
