# SD-P02 — Contre-expertise : mutualisation, chronologie et information disponible avant l'action

**Direction scientifique : Ir Gilbert BEMWIZ.** 30 décembre 2026. Référence [942bd36](https://github.com/Gilbert243/AgencityLab/commit/942bd36d0bc478ffc1d5950fb3e4be81603e5295), programme [9deb34d](https://github.com/Gilbert243/AgencityLab/commit/9deb34d35a9b941f5031aed053b2b1cf87dace5d). Continuation indépendante de [RAPPORT-COMPOSITION-CHRONOLOGIE-20261230.md](RAPPORT-COMPOSITION-CHRONOLOGIE-20261230.md), sans retraitement de l'archive UCI, sans simulation ou instrumentation nouvelle. Les résultats suivants sont des conséquences analytiques exactes d'un contrat idéal, non une découverte internationale. Préservation des recherches historiques et de la lettre réservée à l'agencité.

## 1. Comparateurs primaires et antériorités

| Source | Niveau de consultation du document primaire | Pertinence précise |
|---|---|---|
| Jason Mair, Kiti Suomalainen, David M. Eyers, Michael W. Jack, *Sizing domestic batteries for load smoothing and peak shaving based on real-world demand data*, Energy and Buildings 247, 111109, 15 septembre 2021, [DOI](https://doi.org/10.1016/j.enbuild.2021.111109), [aperçu éditeur](https://www.sciencedirect.com/science/article/abs/pii/S0378778821003935) | Résumé, introduction et extraits de la section lissage indexés par l'éditeur, métadonnées vérifiées aussi dans la [liste des travaux du laboratoire des auteurs](https://epg.otago.ac.nz/publications/). Ouverture directe de l'article indisponible à cette passe ; pas de lecture intégrale ou de réanalyse. | **Comparateur le plus proche de notre phénomène électrique** : séries de consommation de foyers, résolution minute, capacité en kWh indépendante des paramètres d'une batterie particulière, calcul pour foyers individuels et agrégat de 20 foyers, deux objectifs distincts (lissage autour d'une moyenne mobile ou écrêtage). Cette antériorité absorbe substantiellement le recours à des mesures réelles et le gain de capacité lié à la composition. Contrats de source, seuils et horizon de lissage différents de la source constante journalière UCI ; aucun rapport d'économies comparé numériquement ici. |
| Sofiane Kichou, Tom Markvart, Petr Wolf, Santiago Silvestre, Aissa Chouder, *A simple and effective methodology for sizing electrical energy storage (EES) systems based on energy balance*, Journal of Energy Storage 49, 104085 (mai 2022), [DOI](https://doi.org/10.1016/j.est.2022.104085), [résumé, introduction et extraits de sections éditeur](https://www.sciencedirect.com/science/article/abs/pii/S2352152X22001220) | Texte primaire accessible en aperçu, trace des deux études de cas et résumés des méthodes ; pas de texte complet ni données reproduites. [Notice institutionnelle UPC](https://upcommons.upc.edu/entities/publication/0f0dcbdf-10f1-45f9-a0ec-117f2bf5cbca) consultée. | Dimensionnement par bilan d'énergie en période déterminée avec séries observées ou simulées ; validation rapportée sur données de bâtiment et d'usine dotés de dispositifs physiques, écarts capacité estimée/installée inférieurs à 5 % dans ces cas. Ce n'est pas une validation universelle ni une preuve de minimum empirique absolu. Montre ce qui manque au banc UCI : une réserve et les flux réellement mesurés. |
| S. Pineda et J. M. Morales, *Chronological Time-Period Clustering for Optimal Capacity Expansion Planning With Storage*, IEEE Transactions on Power Systems 33(6), 7162–7170 (2018), [DOI](https://doi.org/10.1109/TPWRS.2018.2842093), [manuscrit auteur](https://www.researchgate.net/profile/Salvador-Pineda-3/publication/325459549_Chronological_Time-Period_Clustering_for_Optimal_Capacity_Expansion_Planning_With_Storage/links/5c911477299bf14e7e867489/Chronological-Time-Period-Clustering-for-Optimal-Capacity-Expansion-Planning-With-Storage.pdf) | Première page du manuscrit auteur (résumé, introduction et nomenclature) et métadonnées institutionnelles ; pas le cas numérique complet. | Identifie explicitement la perte des contraintes temporelles lorsque la série est réduite à une courbe de durée et propose de conserver la succession des périodes. Antériorité au-delà de Kotzur et al. déjà recensé ; un multiensemble complet de valeurs ne restitue pas les opérations dépendantes de l'ordre. |
| Zeng et al., *Derivation of operation rules for reservoirs in parallel with joint water demand*, Water Resources Research (2015), [DOI et texte éditeur](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2015WR017250) | Texte primaire, hypothèses du §2, fonctions d'équilibrage du §3.2 et description du cas des réservoirs de Dalian §4 effectivement examinés. Pas de reproduction du modèle ou des données. | Dans un autre domaine de conservation, la demande commune s'alimente par la somme des débits sous hypothèses de transport et de perte. Les contraintes de stock et de débit individuels peuvent rendre irréalisable la répartition suggérée par le réservoir équivalent ; les règles d'exploitation et les corrections de répartition comptent. C'est une antériorité interdisciplinaire de la distinction composition agrégée / faisabilité locale / politique de répartition. |
| Sizing of storage under uncertain demand and generation, Applied Energy [PII S0306261918305002](https://www.sciencedirect.com/science/article/pii/S0306261918305002) (2018) ; *Safe Operation Conditions of Electrical Power System Considering Power Balanceability among Power Generators, Loads, and Storage Devices* [Energies 14, 4460](https://doi.org/10.3390/en14154460) (2021) | Résumés ou extraits indexés seulement ; ouverture directe indisponible. Ne pas les utiliser seuls pour une preuve d'équivalence. | Antériorités de dimensionnement sous scénarios d'incertitude et contraintes de stockage/conditions initiales. Les formules exactes ci-dessous ont une portée plus étroite et sont dérivées de la conservation sans optimisation complexe. La littérature de robustesse préexiste ; pas de revendication de priorité de l'extension. |

Une piste très proche publiée en avance de volume a été repérée : D. Hawkins, M. van den Broek, K. Bruninx, *State of charge guided time series aggregation to capture long duration energy storage behaviour in energy system models*, [DOI](https://doi.org/10.1016/j.apenergy.2026.129646). L'éditeur montre un volume daté du 19 mars 2027, postérieur à la date du mandat, bien que son contenu soit déjà indexé. La date de première mise en ligne n'a pas été confirmée ; elle **n'est pas utilisée pour établir une antériorité au 30 décembre 2026**. Les autres sources 2015–2022 suffisent pour le verdict. Aucun achat ni accès payant.

## 2. Rectification du contrat informationnel

Le rapport source a établi pour une seule trace quotidienne le besoin idéal R = M − m, avec M le maximum et m le minimum de la somme cumulative C(t) des demandes moins l'apport constant ; un stock initial q0 = M satisfait exactement le contrat. La provenance de ce q0 et de l'apport moyen est rétrospective. Le gain de 19,802 % médian observé dans le banc UCI concerne cette comparaison à stock initial choisi après connaissance des traces, pas un dispositif opérant sans connaître l'avenir. Les permutations minute et heure sont des perturbations mathématiques du corpus, non des cycles effectivement réalisables par le foyer.

Nous ajoutons **une contrainte opérationnelle**, sans prétendre qu'elle révèle à elle seule l'agencité : le stock initial doit être préparé avant que la chronologie se manifeste. Distinguer trois choses :

1. Prévoir un profil ou recevoir une information avant l'action : rend possible de choisir une préparation compatible avec les chronologies encore possibles.
2. Rendre deux réserves physiquement communes : change les échanges possibles, sous réserve de débit, distance, connectivité et droits d'utilisation ; ne change pas obligatoirement les demandes.
3. Réorganiser les actions des unités : change véritablement les trajectoires accessibles, leur succession ou leur couplage. La connaissance, la topologie de stockage et la reprogrammation dynamique ne sont pas substituables sans contrat additionnel.

Le scénario analysé reste sans perte, sans limitation de puissance, matière/énergie en unités conservables, demandes intégralement servies, pas d'apport supplémentaire ou de rejet et horizon cyclique. On fixe la **même source** et la même énergie totale pour toute chronologie admissible. C'est vrai par construction pour les permutations conjointes d'un même multiensemble. On n'étend pas ce contrat aux 86 jours UCI avec des totaux journaliers différents : une source commune fixée avant connaissance du jour ne peut, en général, fermer les cycles si les totaux diffèrent. Une telle extension doit expliciter le stockage inter-journées, l'ajustement de l'apport ou les déficits autorisés.

## 3. Capacité robuste lorsque le stock doit être préparé avant l'information

Soit un ensemble fini non vide S de chronologies possibles, toutes de même bilan total (C_s(0)=C_s(T)=0). Pour chacune, M_s=max_t C_s(t), m_s=min_t C_s(t). On a M_s≥0 et m_s≤0. Pour une capacité K commune, la faisabilité de l'état initial est exactement :

```
0 ≤ q_s(t)=q0−C_s(t) ≤ K, pour tous t et s
⇔ M_s ≤ q0 ≤ K+m_s, pour tout s.
```

Posons M*=max_s M_s et m*=min_s m_s. Donc un stock initial commun existe si et seulement si M*≤K+m*. La capacité robuste minimale et un état initial qui la réalise sont

```
K_rob = M* − m*,     q0*=M*.
```

Si le stock initial q0 est fixé séparément et vaut moins que M*, augmenter seulement K ne suffit jamais : la réserve manque d'énergie au mauvais moment. Si q0≥M*, il faut K≥q0−m*. Si la trace est connue avant la préparation, mais la capacité installée choisie auparavant, l'exigence descend à

```
K_oracle = max_s (M_s − m_s).
```

La préparation peut alors être différente selon le scénario. Ainsi K_oracle≤K_rob≤2 K_oracle ; la deuxième inégalité résulte de M*≤K_oracle et −m*≤K_oracle, puisqu'à chaque instant de départ C_s(0)=0. L'écart compare **deux budgets informationnels et deux règles de préparation** ; il n'est pas un rendement, une conversion information-énergie, ni une économie dans un système réel.

Témoin exact : deux chronologies possibles d'incréments +1, −1 Wh et −1, +1 Wh, issue de demandes 2, 0 Wh ou 0, 2 Wh avec apport constant 1 Wh. Elles ont le même multiensemble et même bilan. Dans la première, M=1, m=0 ; dans la seconde, M=0, m=−1. Avec connaissance de l'ordre, K=1 Wh et q0 respectivement 1 ou 0. Sans information permettant de distinguer ces possibilités **avant** préparation, aucun q0 commun ne convient à K=1 ; K=2, q0=1 satisfait les deux. Une information parfaite à deux valeurs permettant de choisir entre ces deux états initiaux suffit dans ce contrat, sans modification de la trajectoire ni réduction d'énergie demandée. Le facteur deux est atteint. L'exemple se calcule exactement sans ordinateur.

Pour un signal partiel reçu avant préparation, qui partitionne S en classes S_j, la capacité fixe requise est le maximum des oscillations étendues par classe :

```
K_signal = max_j [max_{s∈S_j} M_s − min_{s∈S_j} m_s].
```

Preuve : même intersection d'intervalles dans chacune des classes, mais q0 peut changer entre classes. Le raffinement d'une partition ne peut augmenter ce maximum, si l'on n'impute aucun coût ou délai au signal/prechargement. Dans un système réel, ces coûts peuvent annuler l'avantage. Ce résultat est une caractérisation de faisabilité par intersection, classique dans sa structure, sans revendication d'originalité. 

## 4. Mutualisation robuste si l'ordre des vecteurs est réellement indéterminé

Le contrôle est utile parce que le rapport UCI dispose d'un modèle de **permutation conjointe** : les triplets instantanés (d_1,…,d_n) sont conservés, seul leur ordre change. Écrivons e_i(t)=d_i(t)−g_i, et e(t)=Σ_i e_i(t), avec Σ_t e_i(t)=0. Soit x_+=max(x,0),

```
P_i = Σ_t (e_i(t))_+ ,  P = Σ_t (Σ_i e_i(t))_+ .
```

Pour toute permutation conjointe, M≤P et m≥−P. Mettre tous les incréments agrégés positifs en premier atteint M=P, et les négatifs en premier atteint m=−P. Chaque séquence respecte le même multiensemble vectoriel. Cette famille donne donc exactement K_rob=2P (stock initial commun P), et K_oracle=P (pire nécessité sur une trace connue). Pour réserves séparées, un état initial préparé pour tous les ordres de chaque circuit requiert K_rob,i=2P_i. Même si leur pire ordre individuel diffère, une architecture qui exige que **toutes** les réserves fonctionnent sur toute permutation doit satisfaire cette condition pour chaque i. 

Notons pour chaque vecteur t les surplus a(t)=Σ_i (e_i(t))_+ et déficits c(t)=Σ_i (−e_i(t))_+, en utilisant ici le signe e_i comme demande nette positive : ce sont des masses de demande nette positive et négative, et non deux flux indépendamment réalisables de charge de batterie. Alors

```
Σ_i P_i − P = Σ_t [a(t) − (a(t)−c(t))_+] 
            = Σ_t min(a(t),c(t)).
```

L'économie robuste de capacité dans le contrat des permutations conjointes libres est exactement 2 Σ_t min(a(t),c(t)). Elle est strictement positive si et seulement si au moins un vecteur instantané contient à la fois une demande nette positive d'une unité et une demande nette négative d'une autre. Cette condition portant sur la compensation **instantanée** ne contredit pas la condition du rapport source portant sur les extrema **cumulés** : elle répond à une autre question, une garantie uniforme quand l'ordre est inconnu et la réserve initiale doit être commune. Dans une chronologie donnée, le gain et les conditions sont ceux de l'oscillation cumulée ; la compensation instantanée possible n'en détermine pas toute la valeur.

La famille des permutations libres est une enveloppe mathématique généralement irréalisable pour des appareils et organismes. Les maxima sont donc exacts seulement pour l'ensemble hypothétique considéré, pas des prévisions du comportement réel. Même pour une réserve physiquement commune réalisable, l'état initial agrégé P peut être inférieur à Σ_i P_i : une comparaison qui impose au contraire le **même** stock initial total ou une procédure de préparation spécifique doit le déclarer et vérifier q0 dans l'intersection correspondante. L'énergie pour précharger, les limites de puissance, les pertes et l'autorisation effective d'utiliser une énergie d'une autre unité ne sont pas incluses.

## 5. Condition d'une réorganisation réellement démontrée

Le banc UCI ne permet pas de distinguer si un ordonnancement particulier est possible par l'action coordonnée des appareils, ou si l'observateur a seulement déplacé les points sur son ordinateur. Pour une expérimentation future, une relation discriminante devrait comparer, à source, règles de préparation, calendrier d'information et service constants :

- une architecture A où les unités gardent leur dynamique conditionnée par les actions d'origine ;
- une architecture B dont le mécanisme de composition autorise réellement certaines transitions nouvelles ou interdit certains cumuls de déficit, sous mêmes ressources et obligations.

Chaque architecture induit un ensemble de traces réalisables (au lieu d'un multiensemble arbitrairement mélangé). Une preuve de diminution stricte de M*−m* sous une **contrainte de service identique**, ou une comparaison d'ensembles de traces avec événement auparavant infaisable devenu faisable, donne une conséquence mesurable de ce mécanisme. La modification de l'ensemble doit être étayée par les contraintes et les interventions, pas déduite du calcul d'une permutation. Un simple rétrécissement des possibilités peut résulter d'une perte de fonctions ou du refus d'une demande plutôt que d'une capacité accrue ; expliciter le service non sacrifié. Si l'avantage dépend de préconnaissance ou d'énergie additionnelle, le rapport doit l'attribuer à cette ressource. Si la modification affecte les mécanismes eux-mêmes ou la possibilité de modifications futures, observer séparément ce changement, ne pas l'inférer de la baisse du stockage.

Le résultat analytique n'impose aucune expérimentation. Un corpus à mesures conjointes flux individuels / apport / réserve / interventions reste requis avant d'affirmer une structuration collective effective. Les travaux électriques et hydrauliques antérieurs donnent des comparateurs et des méthodes de commande, non une raison pour écarter d'avance une contribution spécialisée dans un système biologique, chimique ou mécanique.

## 6. Verdict

**Avant** : bilan cumulé, mutualisation de réserves, importance de la chronologie et robustesse/analyse de scénarios sont connus. **Après** : le contrat P02 sépare explicitement capacité de trace, garantie avec initialisation commune et disponibilité d'information avant préparation ; un facteur 2 est possible entre les deux contrats les plus simples, et le partage robuste sous permutations possède une décomposition en compensations instantanées. **Sans** : aucune nouvelle connaissance mondiale attestée ne serait perdue, mais le cadre éviterait moins bien de présenter le résultat UCI comme une économie obtenue par réorganisation matérielle.

**Décision : conserver ces conditions exactes avec le banc classique, suspendre la revendication de contribution générale.** Ne pas relancer des permutations ni engager des ressources sur un stockage idéal supplémentaire. Réouverture conditionnelle sur un corpus ou une intervention mesurant flux, contraintes, préparation, trajectoires et modification effective de mécanisme, avec comparaison aux modèles de mutualisation/commande existants. Aucun résultat de laboratoire ou d'optimisation réelle nouveau, aucune simulation et aucune revendication de preprint. 
