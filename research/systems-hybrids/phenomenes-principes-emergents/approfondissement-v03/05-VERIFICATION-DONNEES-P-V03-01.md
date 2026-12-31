# P-V03-01 — Vérification indépendante des données publiées et resserrement de la problématique

Direction scientifique : Ir Gilbert BEMWIZ. 31 décembre 2026. Complément au [rapport v0.3](RAPPORT-CONSOLIDE.md). Réanalyse de données existantes uniquement, aucune expérimentation nouvelle, aucune revendication d'originalité.

## 1. Sources et périmètre

[Shepertycky, Liu et Li, PLOS ONE 2023](https://doi.org/10.1371/journal.pone.0289811), expérience de marche à vitesse fixée, douze participants, cinq conditions. Les deux archives de l'éditeur ont été effectivement téléchargées, HTTP 200, contrôlées et lues :
- [S1](https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0289811.s004&type=supplementary), 28 903 octets, un XLSX de synthèse statistique ; SHA-256 `8da83c18be6d9f7ec28d6b7343bbb54e0b1c6b2a20857457c11aac3789db06e9`.
- [S2](https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0289811.s005&type=supplementary), 116 383 octets, un XLSX à 28 feuilles de variables dérivées ; SHA-256 `353a6d2864fae83e5eb885b8ec4dc12209d840c6e5c3e8bd8e3a8668e83a43bb`.

Les identifiants de participant 1–12 et les conditions permettent l'appariement des tableaux examinés (métabolisme net, puissance mécanique extraite, puissance électrique aux bornes de la charge, rendement, EMG par phase, COH et TCOH). Aucun identifiant privé ni donnée individuelle n'est republié. Les archives fournissent des agrégats par participant et condition, non les signaux temporels bruts synchronisés, mesures thermiques ou bilans énergétiques de tous les composants. Le script ne reconstruit pas de caractéristiques individuelles non présentes.

## 2. Reproduction effective

[Script indépendant](reproduction-p-v03-01/reproduce.py) et [résultats agrégés](reproduction-p-v03-01/results.json) exécutés sous Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, openpyxl 3.1.5. Il vérifie les deux empreintes et l'appariement, calcule les moyennes, erreurs standard, ANOVA à mesures répétées sans correction de sphéricité pour les quatre résultats ciblés et tests t appariés avec correction de Šidák par famille (10 comparaisons pour cinq conditions, trois pour trois). Les IC indiqués dans le JSON sont non ajustés. Les chiffres ci-dessous sont des reproductions de résultats publiés à partir des valeurs de S2.

| Grandeur | Faible | Modérée | Forte |
|---|---:|---:|---:|
| Puissance mécanique extraite, W | 1,145 | 2,084 | 2,961 |
| Puissance électrique à la charge, W | 0,231 | 0,289 | 0,298 |
| Rendement moyen individuel, % | 20,567 | 15,052 | 10,573 |
| Variation métabolique vs marche ordinaire, % | −0,325 | −3,389 | +5,669 |
| Variation métabolique vs port inactif, % | −1,512 | −4,541 | +4,407 |
| COH (valeurs fournies par S2) | −14,985 | −44,159 | +35,201 |
| TCOH (valeurs fournies par S2) | +5,080 | −30,269 | +48,091 |

Reproductions des F publiés : métabolisme 14,032383, électricité 11,720936, mécanique 84,770787, ischio-jambiers cycle complet 7,580022 ; concordance à l'arrondi de 0,001. La réduction d'activité des ischio-jambiers en condition modérée vaut −8,928 ± 2,270 % (SEM), conforme à la publication. Les trois rendements par participant sont arithmétiquement cohérents avec les puissances, à moins de 10⁻¹⁰ points de pourcentage.

Contrastes appariés : modérée − normale = −0,10408 W/kg (p ajusté 0,04470) ; forte − normale = +0,17733 W/kg (p ajusté 0,00701) ; forte − modérée = +0,28142 W/kg (p ajusté 0,00325). L'augmentation d'électricité forte − modérée n'est que +0,00886 W (IC95% non ajusté −0,01720 à +0,03492 W, p ajusté 0,85115), tandis que le prélèvement mécanique augmente de +0,87681 W (p ajusté 0,0000221). **L'absence de différence statistique de puissance électrique n'est pas une preuve d'équivalence.** Différence mécanique moins électricité moyenne : 0,913, 1,795 puis 2,663 W ; il s'agit d'un résidu entre deux mesures, pas d'une mesure calorimétrique directe identifiant toutes les pertes.

La transition n'est pas uniforme : 9 des 12 participants ont simultanément une dépense modérée inférieure et une dépense forte supérieure à la marche ordinaire ; 11/12 ont une hausse métabolique forte par rapport à modérée. Une moyenne de groupe ne certifie donc pas le signe individuel ni un seuil personnel.

**Contrôle secondaire non exactement reproduit :** pour l'activité des quadriceps à 75–100 % du cycle, le contraste fort − modéré demeure positif et significatif dans notre calcul (p ajusté 0,03902 ; article et S1 : 0,030), et notre ANOVA sans correction donne F ≈ 8,008 contre 8,226. L'écart n'est pas résolu, ne doit pas être attribué arbitrairement à l'arrondi et n'invalide pas les quatre concordances chiffrées ci-dessus. L'EMG n'est de toute façon pas une mesure complète du travail musculaire ou du bilan métabolique causal.

## 3. Les deux frontières de coût existent déjà

Les auteurs définissent COH relativement au port du même dispositif inactif, et TCOH relativement à la marche ordinaire, tous deux rapportés à l'électricité produite. Les deux baselines ont des significations différentes : un gain pendant la production électrique n'est pas nécessairement un gain après prise en compte du port du dispositif. Nous avons recalculé les moyennes et erreurs standard à partir des valeurs COH/TCOH publiées dans S2, vérifié les 36/36 concordances de signe pour chaque baseline et contrôlé la cohérence croisée par annulation de la masse dans le rapport des deux différences métaboliques. Le résidu maximal de ce contrôle est 0,05482 (produit des valeurs COH/TCOH par la différence métabolique normalisée). Les valeurs de métabolisme sont publiées en W/kg et arrondies ; la masse individuelle nécessaire au recalcul absolu de ces rapports à partir des puissances ne figure pas dans les champs examinés. Nous ne prétendons donc pas reproduire intégralement les rapports à partir de leur acquisition brute.

La forte assistance a un coût métabolique moyen supérieur au port inactif ; p ajusté 0,1563, non significatif selon cette comparaison, bien que sa différence à la marche ordinaire soit significative. Les mesures à la charge ne constituent pas l'électricité nette de l'appareil après commande, stockage et embarquement. Le phénomène est réel mais ne permet pas une comptabilité énergétique intégrale.

## 4. Antériorité mécaniste et question encore ouverte

[Jackson, Dembia, Delp et Collins (2017), J Exp Biol](https://doi.org/10.1242/jeb.150011), avec [données Dryad](https://doi.org/10.5061/dryad.b640d), expliquent déjà comment une assistance à la cheville peut réduire le recul élastique d'un tendon tout en augmentant le travail positif des fibres du soléaire. Leur simulation musculosquelettique pilotée par EMG fournit une explication couplée et les variations métaboliques simulées sont fortement corrélées aux variations métaboliques mesurées dans ce cadre (R² rapporté : 0,9). Il s'agit d'une cheville et d'une assistance différente du freinage au genou ici : ne pas fusionner les valeurs ni traiter cette corrélation comme validation externe. L'article primaire a été consulté ; les données Dryad n'ont pas été analysées.

**Conséquence pour notre recherche :** ni le coût déplacé, ni la séparation des deux baselines, ni la compensation par le muscle face à un tendon différemment sollicité ne peuvent être revendiqués comme une découverte originale. La difficulté à examiner devient beaucoup plus précise : identifier à partir d'observables accessibles avant l'action la variation de contributions biologiques et de pertes du dispositif lorsque changent le sujet, la cadence, la charge, le terrain ou l'interface, et vérifier si un modèle mécaniste existant la prédit à coût d'instrumentation comparable. L'étude publiée établit la transition dans ses conditions, pas une impossibilité des descriptions existantes. La base de douze personnes dans un seul régime de vitesse/terrain ne permet pas de certifier une généralisation inter-régimes ou de séparer causalement toutes les contributions. Les variables après résultat ne doivent pas servir à prétendre prédire ce résultat à l'avance. Une gamme de conditions indépendante serait nécessaire avant de réclamer un bénéfice prédictif. Il n'est donc pas justifié d'introduire une nouvelle équation ou de lancer une campagne artificielle sur ce corpus.

## Reproduction locale

Télécharger S1 et S2 à partir des liens éditeur et enregistrer respectivement sous `s004.zip`, `s005.zip` dans un répertoire local. Exécuter `python reproduction-p-v03-01/reproduce.py <répertoire> > reproduction.json` avec les versions précédentes. Les archives originales restent chez leur éditeur ; le dépôt contient uniquement le code et les agrégats.
