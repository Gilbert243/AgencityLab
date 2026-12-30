# SD-P04 — Réanalyse de la substituabilité spectrale/temporelle d'un réservoir magnonique
Direction scientifique : Ir Gilbert BEMWIZ. 30 décembre 2026. Référence historique `ec2a93d8a84eba778932d3a33bee0b9f8e00d8c5` et portefeuille après C02 `45e375bf8e70cbd8ed96d4d68313f47fe4b6be7a`.

## Résultat en une phrase

Une dimension d'observation identique et des capacités agrégées STM/PC proches ne certifient pas l'interchangeabilité de deux façons de lire **le même système matériel** pour un service temporel spécifié. Dans une trajectoire expérimentale réelle de magnons, le choix de la lecture spectrale ou temporelle change les scores à des retards précis, même lorsque les totaux varient relativement peu. La relation qualitative est connue dans la théorie des capacités et la littérature de mémoire dépendante de la tâche ; cette réanalyse est un test empirique spécialisé et une clarification de protocole, non une découverte internationale qualifiée.

## Place dans la recherche

Le travail P04 précédent cherchait si une mesure collective de relaxation détermine la couverture minimale d'injection dans le réseau d'oscillateurs colloïdaux actifs de Heuthe et al. Il établissait un contre-exemple linéaire abstrait, sans reproduire les données colloïdales. Cette piste demeure conditionnelle. La version publiée [Heuthe et al., DOI 10.1038/s44488-026-00001-3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13446078/) a été consultée : le temps de relaxation global, la mémoire, la non-linéarité et la couverture d'excitation dépendent différemment de l'espacement et de l'amortissement ; les figures ne constituent pas le croisement nécessaire pour la comparaison à relaxation appariée. Les fichiers Zenodo [17913226](https://zenodo.org/records/17913226) et [18174968](https://zenodo.org/records/18174968) restent inaccessibles dans le travail préalable (HTTP 403). Pas de contournement ni de téléchargement volumineux.

Le corpus alternatif permet d'étudier une autre réalisation, motivée par la même question de substitution entre organisation des réponses et modalités temporelles d'exploitation. Il ne remplace pas l'expérience colloïdale : la couverture d'injection et la représentation de sortie ne sont pas les mêmes ressources. Il éclaire la dépendance du service à la manière dont la dynamique matérielle est observée.

## Phénomène, source et frontière

Heins C., Kim J.-V., Körber L., Fassbender J., Schultheiss H. et K., *Benchmarking a magnon-scattering reservoir with modal and temporal multiplexing*, Phys. Rev. Applied 23, 054087 (29 mai 2025), [DOI](https://doi.org/10.1103/PhysRevApplied.23.054087), [version auteurs v2, 6 mai](https://arxiv.org/html/2502.02271v2). Métadonnées et résumé publiés vérifiés via [APS, vol. 23 no. 5](https://journals.aps.org/prapplied/issues/23/5). Prépublication v2 lue en détail. Le PDF final officiel [link.aps.org](https://link.aps.org/pdf/10.1103/PhysRevApplied.23.054087) a retourné HTTP 403 ; l'équation exacte de la version finale n'est donc pas attestée ici. Ne pas lui attribuer une erreur de publication.

Dans un disque magnétique à vortex, deux modes radiaux sont excités par des impulsions RF ; au-dessus du seuil de diffusion non-linéaire, des modes secondaires apparaissent, se stimulent mutuellement et portent l'histoire des impulsions. Le choix de 14 ns permet que les transitoires n'aient pas atteint leur régime stationnaire (prépublication §II.3). Le signal de sonde est mesuré en fréquence et en temps par diffusion Brillouin stroboscopique ; agrégation spatiale sur douze positions (prépublication §II.4). Le réservoir et le signal d'entrée restent les mêmes pour les deux lectures analytiques :
- F : moyenne dans une fenêtre temporelle d'impulsion puis découpage du spectre en canaux fréquentiels ;
- T : sélection de bandes autour de modes, puis regroupement des échantillons temporels de l'impulsion.
La variation réalisée ici porte sur **l'exploitation de la dynamique**, pas sur un changement du disque ni sur la mesure d'un nouveau seuil de puissance.

Le contrat comprend le disque, les impulsions RF, l'appareillage de synchronisation, laser, spectromètre, acquisition stroboscopique et readout. La dimension de sortie D est un nombre de caractéristiques numériques consommées par le readout, non un débit en bits/s, une énergie, un nombre d'instruments ou un coût complet. Les données permettent de comparer des compressions analytiques d'une même acquisition : aucune acquisition réellement réduite, aucune économie énergétique mesurée. La résolution physique des pics et la durée d'acquisition peuvent ne pas être substituables avec une simple réduction de D.

## Corpus effectivement récupéré

Données des auteurs : [RODARE 10.14278/rodare.3558](https://rodare.hzdr.de/record/3558), publiées 3 février 2025, licence CC BY 4.0, fichier `data_STM_PC.zip` 12,8 MB, téléchargement direct [institutionnel](https://rodare.hzdr.de/record/3558/files/data_STM_PC.zip?download=1).
MD5 officiel et recalculé : `ce72242c3b15279f7f887030bc32ba4f`.
SHA256 recalculé : `fbc6ad67c61fcda0d5e0efeb901375dff3de65ccdcd2e773b4377478defa80e1`.
Archive téléchargée entièrement, CRC implicite des fichiers lus par zipfile ; aucun réhébergement de l'archive dans AgencityLab. Les résultats dérivés et le code sont conservés ici.

Fichiers réellement lus :
- `Fig4/readme.md`, scripts de comparaison et tableaux capacity/correlation_memory/correlation_parity : 7 séries, 46 configurations (30 spectral, 12 temporal principales, 4 temporal supplémentaires non utilisées dans les paires).
- `Fig2/all_positions_integrated/full_range/data.dat` (267 083 000 octets décompressés), axes fréquence/temps, script de moyenne par impulsion : 28 114 temps × 380 bandes = 10 683 320 valeurs mesurées agrégées.
- `input_sequency.txt` : 2 000 caractères A/B (1006/994), convertis en 1/0.

## Contrôle des conventions archivées

La prépublication v2 Eq.(8) définit le total C comme somme des r² aux retards 1..10 (retard zéro exclu). Les 92 capacités STM et PC écrites dans les tableaux de Fig4 sont **exactement** la somme aux retards 1..19 (max |écart| = 0 en double précision pour chaque série). Avec 1..10, le plus grand écart absolu est 0,046352473. Le README de Fig4 indique 1 450 impulsions d'entraînement et 500 de test, alors que §III de v2 indique 1 550 et 400 ; tous deux ignorent les dix premières impulsions. Le texte v2 mentionne dix modes pour la lecture temporelle, tandis que le fichier principal et le script de calcul de dimension de Fig4 indiquent onze centres.
Ces écarts documentaires motivent un recalcul harmonisé **à partir de données publiques**. Ils ne prouvent ni fabrication de données, ni erreur dans la version finale non consultée, ni invalidité des conclusions générales. Les fichiers sont datés antérieurement à v2. Les résultats archivés et la réanalyse restent distingués.

## Première réanalyse : service et agrégats

Un profil est la collection des 20 scores r², pour STM et PC, retards 1..10. Pour chacun des 46 profils, recalculer les deux sommes sur 1..10. Pour les paires croisées entre 30 configurations F et 12 T principales, garder celles dont les deux sommes diffèrent au plus d'une tolérance relative, mesurée par |C_F−C_T| / max(C_F,C_T). Examiner le plus grand écart absolu sur les dix coordonnées des deux tâches, retards 1..5. Les tolérances 2,5%, 5%, 10% et écarts 0,05/0,10 sont des seuils **exploratoires choisis a posteriori**, non des tests préenregistrés.

| Tolérance des deux totaux | Paires retenues | Écart de profil > 0,05 | Écart > 0,10 |
|---:|---:|---:|---:|
| 2,5 % | 1 | 1 | 0 |
| 5 % | 10 | 10 | 7 |
| 10 % | 38 | 38 | 25 |

Exemple à tolérance 5% : F, bande 1,9–10 GHz et bins 675 MHz, totaux STM=1,90134/PC=1,25958 ; T, onze modes et bins 14 ns, STM=1,98467/PC=1,30882 ; au retard 2 STM, r²=0,440805 (F) contre 0,604459 (T), écart 0,163654. Ce sont des observations de l'archive, pas des paires indépendantes ni un échantillon probabiliste. Les dimensions de ces deux configurations ne sont pas exactement égales ; d'où la seconde réanalyse.

## Seconde réanalyse : mesure brute, lectures à dimension exactement égale

Le programme `p04_readouts.py` reconstruit les fenêtres de 14 échantillons à partir du décalage 70 ns fixé dans le script auteurs, sans optimiser l'alignement. Le contrôle sur l'entraînement donne corr(u, intensité de bande 8,9 GHz)=0,9640, et corr(u, intensité de bande 7,4 GHz)=−0,9395. Le pas de l'axe est environ 1,0000356 ns et bande 37,5 MHz ; le découpage est donc une approximation d'échantillonnage explicite, pas une nouvelle mesure physique.

T : 11 centres donnés par les noms de fichiers archivés ; moyenne des bandes ±150 MHz, découpage temporel 2, 7 ou 14 échantillons, conduisant à 77, 22 ou 11 caractéristiques. F : même fenêtre d'impulsion, moyenne temporelle, répartition contiguë en **exactement D=77,22,11 groupes** de la bande 1,9–10 GHz ; groupes quasi égaux en nombre d'échantillons. Pas de sélection par score de test. Ce n'est pas un clone bit-à-bit des frontières des auteurs : leur dimension nominale calculée par largeur/bin n'est pas toujours entière.

Readout affine par moindres carrés, standardisation entraînement seulement, cibles binaires STM et parité cumulative, retards 1..10. Deux splits explicitement distincts (archive README 1450/500 et article v2 1550/400, après dix impulsions initiales). Les 40 dernières impulsions ne sont pas évaluées dans ces splits ; pas de choix ex post de split favorable. 12 ajustements au total (2 lectures × 3 dimensions × 2 splits). Test chronologique, même fenêtres pour F et T, aucun test sur un autre dispositif.

| D | Train/test | F STM | T STM | F PC | T PC |
|---:|---:|---:|---:|---:|---:|
|11|1450/500|1,76005|2,10071|1,39433|1,46137|
|11|1550/400|1,79800|2,13235|1,41070|1,45484|
|22|1450/500|2,31565|2,40159|1,79705|1,89970|
|22|1550/400|2,33557|2,42610|1,80627|1,95268|
|77|1450/500|2,58929|2,50904|2,07937|2,11627|
|77|1550/400|2,62627|2,56606|2,09295|2,14239|

À D=77, les totaux STM et PC sont proches (2–3% selon split). Pourtant la différence T−F de r² STM à retard 3 vaut −0,08663 / −0,07599 et à retard 4 +0,07821 / +0,10794, selon les deux splits. Illustrativement, un seuil a posteriori de r²≥0,25 au retard 4 rend T admissible et F non admissible parmi les deux lectures D=77, dans les deux splits ; au retard 3, un seuil de 0,49 produit l'inversion. Le seuil choisi après observation ne constitue pas une exigence indépendante fixée ni une généralisation.

### Contrôle de dépendance temporelle et incertitude

Bootstrap circulaire par blocs (10/20/40 observations contiguës, 500 réplications par condition, graine 20261230), apparié sur les mêmes cibles et prédictions test des deux lectures ; aucune reformation du readout. Intervalles percentile pointwise 95%, exploratoires, sans correction pour comparaisons multiples ; ils décrivent une incertitude liée à une seule trajectoire conditionnellement aux readouts ajustés, ne constituent pas une preuve de significativité générale ni une réplication physique.

Pour D=77 split 1550/400 au retard 4 STM, intervalles T−F : [0,02026 ;0,19724] (bloc 10), [0,01904 ;0,20319] (20), [0,00647 ;0,20695] (40). Au retard 3, intervalles traversent zéro pour blocs 10,40 ; split 1450/500, contraste retard 4 traverse zéro pour les 3 tailles. Il serait abusif de conclure une inversion statistiquement certaine sur les deux splits ou d'extrapoler à des acquisitions indépendantes. Les signes observés sont stables sur les deux splits mais les supports sont partiellement communs.

## Interprétation scientifique et contre-expertise

Le résultat est une condition nécessaire méthodologique : pour un service qui fixe un ensemble de retards et cibles, comparer les composantes pertinentes du profil et non seulement sa somme. Pour des services linéairement agrégés à poids non négatifs, la domination pour tous les poids équivaut à la domination coordonnée (choisir chaque vecteur unité) ; une somme totale fixe ne déduit donc pas cette domination. Ce raisonnement mathématique élémentaire n'est pas une découverte ; tout vecteur admissible n'est pas nécessairement réalisable par un substrat physique. La réanalyse démontre que l'objection à l'agrégat ne se limite pas à des vecteurs abstraits.

La capacité informationnelle de Dambre et al. [Scientific Reports 2, 514 (2012), DOI](https://doi.org/10.1038/srep00514) distingue explicitement les capacités par fonctions cibles et leur total. Iacob & Dambre [Biomimetics 9, 355 (2024), DOI](https://doi.org/10.3390/biomimetics9060355) étudient déjà des profils de mémoire accordés aux exigences temporelles des tâches au moyen de délais inter-nœuds. Lee et al. [Nature Materials 23,79–87 (2024), DOI](https://doi.org/10.1038/s41563-023-01698-8) montrent la variation des capacités/performance avec des phases magnétiques différentes, y compris des combinaisons mémoire/non-linéarité ; leur source indique données/code sur demande, non récupérés. Heins et al. sont eux-mêmes une antériorité directe de la substitution spectrale/temporelle à dimension suffisante. Cette étude ne conteste pas la suffisance agrégée annoncée, ne reproduit pas les figures exactes et ne peut pas revendiquer une nouvelle loi de mémoire ou une impossibilité universelle. La limite plus stricte de substitution pour un service dépendant des retards est connue conceptuellement ; sa quantification sur ce corpus et le contrôle de cohérence d'horizon sont les apports effectifs de cette réanalyse indépendante.

**Monde avant :** capacités par fonction et mémoire dépendante de la tâche connues ; possibilités de multiplexage dans le réservoir magnonique publiées.
**Monde après cette réanalyse :** écart documentaire concret 1..10/1..19, profil comparatif calculé à partir d'un corpus réel, exemple reproductible où deux compressions d'une même réponse avec même D et totaux proches ne donnent pas le même service temporel. Aucune nouvelle grandeur ni bilan énergétique.
**Sans :** le principe est déjà connu. On perd le contrôle reproductible de ce corpus et l'illustration de la limite d'une qualification par capacité globale, mais pas une connaissance fondamentale unique.

## Décision P04

Conserver comme résultat empirique spécialisé et qualification négative de la suffisance des agrégats. Ne pas poursuivre vers une formule générale de b ni prétendre une contribution originale internationale sur cette base. Pour approfondir P04, rechercher une classe où une relation prédit effectivement le **passage** entre un coût de matérialisation et un coût temporel/informationnel à service fixé, avec mesure des coûts effectifs (fréquence et nombre de lectures, durée/latence, instrumentation, énergie fournie et coût de reconfiguration). Le corpus magnonique ne mesure pas ces coûts distincts et ne varie pas la dynamique physique dans cette réanalyse ; il ne peut donc certifier la relation de ressources recherchée. La question colloïdale relaxation/couverture reste indépendante et conditionnelle à l'accès aux données croisées. Ne pas lancer de simulation lourde ni d'expérience matérielle pour compenser ce manque d'identifiabilité.

## Reproductibilité

Python 3.12.16, NumPy 2.3.5, OPENBLAS_NUM_THREADS=1 ; exécution locale CPU réelle. Télécharger l'archive ouverte et vérifier son MD5/SHA256, puis exécuter :
`OPENBLAS_NUM_THREADS=1 python p04_readouts.py data_STM_PC.zip > results.json`
Contrôle source et résultats : fichier `results.json`, SHA256 `28cb2279b1573a8a1176d755c9fdbb59c0203f0b17a52a182813c1f2d9a758ad`. Les données originales restent chez leurs auteurs, sous CC BY 4.0. Les résultats dérivés sont attribués au jeu Heins et al., RODARE DOI 10.14278/rodare.3558. Aucun contact externe effectué.
