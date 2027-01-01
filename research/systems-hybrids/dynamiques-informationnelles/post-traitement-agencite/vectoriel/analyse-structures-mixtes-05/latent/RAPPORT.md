# Relation latente entre forme agencitique et allocation énergétique — investigation 05

**Direction scientifique : Ir Gilbert BEMWIZ.** 1 janvier 2027. Étude indépendante computationnelle ; pas de mesure matérielle ni de revendication d'une nouvelle loi physique.

## Problématique et hypothèse

L'investigation 04 (commit 2fd028df4f52986c9f31cd9a6212f12ce900c17d) a identifié des quasi-relations entre K, b complexe, tension/courant et pertes. Ces coefficients ne sont pas des constantes. Notre hypothèse directrice est différente : **le profil de compensation des contributions complexes de b dans une fenêtre est-il associé à la façon dont l'énergie circule et se dissipe, indépendamment du stock cinétique moyen et de l'intensité globale des échanges?** C'est une composition inter-domaines, pas une présupposition que b est une énergie ou une force. Elle exploite les démarches de composition, recherche de contraintes conjointes, indiscernabilité, changement de représentation et de régime du référentiel [structuration dynamique](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique).

Une relation de faible variance de l'investigation 04 peut résulter uniquement de l'identité de puissance du moteur, du mélange des régimes ou de corrélations classiques. Il faut donc qualifier **une relation entre deux blocs multivariés** et examiner si elle subsiste après prise en compte des variables classiques déjà disponibles, et face à la conservation de la structure temporelle marginale. Ne pas chercher systématiquement à prédire b.

## Données et représentations physiques

Entrée exacte SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`, 194 472 observations ; 38 trajectoires distinctes selon la liste dédupliquée archivée de l'investigation04. Fenêtres contiguës non chevauchantes par échelle 10/30/60 s à partir de 10 s, calculées sur les pas originaux. Seules fenêtres à historique CRM complet et dérivées centrées sont utilisées. Les intégrales de b sont calculées par trapèzes, les quantités de travail/chaleur des différences de compteurs archivés. Les échelles et fenêtres recoupent les mêmes trajectoires ; ne pas compter les observations comme indépendantes.

Bloc agencitique : 
- `shape_re` et `shape_im` = Re et Im de ∫b dt / ∫|b| dt ; le rayon est dans [0,1] par inégalité triangulaire, non une découverte. Le quotient décrit la cohérence et compensation complexes au cours du seul intervalle, non une énergie.
- moyennes de cos Θ et sin Θ sur les instants où l'orientation structurelle est définie (moyenne arithmétique ; cadence uniforme de chaque fenêtre). Ni arg(b) ni β redondant (ici b=Pcβ). Les grandeurs d'orientation n'ont pas été assimilées à celles du flux.

Bloc classique (travaux/quantités en J) : Wm = variation du compteur de travail moteur, WJ = pertes Joule, WL = roulement, Q = chaleur exportée, G = énergie prélevée, R = énergie récupérée. Les rapports dimensionnels sont :
- m = Wm / (WJ+|Wm|) ∈[-1,1] (net travail moteur orienté vis-à-vis des pertes Joule, **pas** rendement physique).
- r = R/(G+R) ∈[0,1] (part de récupération dans le flux électrique bidirectionnel).
- l = WL/(WL+WJ) ∈[0,1] (répartition relative de deux pertes seulement, ne prétend pas bilan total).
- q = Q/(Q+WJ) ∈[0,1] (comparaison dissipation Joule et chaleur exportée ; les contributions peuvent être successives, ce n'est **pas** un partitionnement conservatif ou rendement).

Les dénominateurs doivent être positifs, aucun epsilon ajouté aux rapports (seulement exclusion des quasi-zéros au seuil numérique 1e−9 dans les unités originales, puis stress des seuils). L'intégrale du module doit être non nulle et Θ défini au moins sur un point. 6004 fenêtres initiales, 5767 admissibles pour l'analyse conjointe. Voir [effectifs](resultats/counts.csv), [bornes empiriques](resultats/ratio_bounds.csv), [observations](resultats/windows.csv.gz). Les cas inactifs ou sans dénominateur ne sont pas décrétés « zéro » ; cette analyse ne couvre pas ces régimes. Un masque insuffisamment défini est une limite : 4,76 % au minimum d'instants orientés dans une fenêtre, médiane 100 %. La condition n'est pas universelle.

Variables de contrôle classiques : moyenne K translationnelle et Kr rotationnelle, turnover (WJ+|Wm|)/T, température moyenne. On emploie log(1+K/(Pcτ)), log(1+Kr/(Pcτ)), log(1+turnover/Pc) avec Pc=6 et τ=1 s constants **du corpus**, ni constantes physiques universelles ni ajustements ; ce sont des représentations numériques des amplitudes physiques. L'association est contrôlée parmi ces observables seulement, non parmi toute l'histoire mécanique. Exclusions : X,A,O,M,S,D,J, position, vitesse, champs/états du substrat, variables fictives.

## Protocole

1. Corrélation canonique (CCA) régularisée : direction commune de deux blocs en coordonnées standardisées, choisie à partir des seuls groupes d'entraînement. Maximisation symétrique `corr(a·x,p·y)` ; covariance blanchie via ridge fixe 0,05, pas de recherche de ce coefficient. C'est une relation implicite de cohérence entre projections, et non une équation exacte ni une mesure de causalité.
2. Retirer les dépendances prévisibles des deux blocs à partir des quatre contrôles classiques avec ridge sur base quadratique (alpha fixe 0,1). Standardisation et base ajustées uniquement à l'apprentissage. CCA de leurs résidus. Les résidus de test sont calculés sans ajustement sur le test. Chaque trajectoire reçoit un poids unitaire total, quelles que soient sa durée et son nombre de lignes.
3. Contrôle par permutations : 99 translations circulaires **indépendamment tirées par groupe** avec graine fixée, déplaçant le vecteur de score agencitique entier au sein de sa propre trajectoire et conservant les marginales, l'ordre cyclique et les dépendances entre ses coordonnées. On ne mélange jamais robots ou campagnes. C'est un comparateur descriptif : la composante n'est pas réentraînée pour chaque décalage, les points restent dépendants, les tirages de décalage peuvent se répéter et les lacunes d'éligibilité ne sont pas des intervalles continus. Le corpus n'établit ni stationnarité ni échangeabilité. La fraction empirique n'est donc pas un p-value causal/indépendant.
4. Vérifier le transfert croisé entier 001→002 et inverse, leave-one-robot-family-out, quatre partitions groupées par trajectoire. Vérifier l'erreur moyenne relative RMSE de la prédiction de **tout le bloc de résidus physiques** par le bloc agencitique, face au contrôle classique seul (prédiction résiduelle nulle), sans cible choisie parmi les quatre.
5. Barre de décision fixée avant exécution : corrélation conditionnelle de test >0,5, supérieure au q95 de sa référence décalée, médiane des corrélations au sein de groupes >0,3, réduction de l'erreur moyenne des quatre coordonnées ≥5 %, dans les **deux sens** aux trois échelles. Corrélations internes calculées seulement pour au moins cinq fenêtres par groupe (évite corrélations nécessairement ±1 pour deux points). Les résultats ne prouvent pas de non-association universelle si cette barre n'est pas franchie.
6. Stress postérieur transparent : seuils de support de 1 % et 5 % de Pc·T sur tous les quatre budgets et de Pc sur l'amplitude moyenne agencitique, sans interpréter ces seuils comme constantes naturelles. Extension non linéaire : termes de degré ≤2 de chaque bloc résiduel, CCA régularisée sur ces deux représentations, évaluation sur les **quatre coordonnées résiduelles physiques originelles**, non uniquement les termes quadratiques lui convenant. Même paramètres, aucun réglage par les campagnes test. Échelle 60 s dans campagne 001 : seulement 2 fenêtres par trajectoire (parfois 1 sous seuil 5 %) ; corrélation intra-trajectoire non qualifiable. Réduire les seuils de support ne crée pas de nouvelles répliques.

## Résultats

66 ajustements initiaux, 6534 décalages ; aucun transfert inter-campagne satisfait la barre. Des corrélations d'apprentissage élevées sont parfois inversées en test. Médiane de corrélations **au sein** des trajectoires est distincte des corrélations groupées.

| Transfert | Fenêtre | corr entraînement | corr test | médiane intra | variation erreur mixte/classique |
|---|---:|---:|---:|---:|---:|
|001→002|10|0,365|0,377|0,377|+1,65 %|
|002→001|10|0,242|0,199|0,089|+0,89 %|
|001→002|30|0,596|−0,538|−0,529|+16,76 %|
|002→001|30|0,429|0,036|0,528|+3,38 %|
|001→002|60|0,678|−0,575|−0,598|+16,27 %|
|002→001|60|0,446|0,046|non accessible|+5,19 %|

La relation de signe inverse est une réfutation de la **stabilité de la direction canonique ajustée**, pas preuve que la loi physique change de signe. Une CCA maximise la corrélation d'entraînement, non une loi. Quatre partitions exploratoires à 60 s satisfont ponctuellement les critères numériques, mais seulement 2–3 groupes tests ont ≥5 fenêtres : aucune validation indépendante inter-campagne. Les deux campagnes possèdent le même modèle physique, donc encore moins d'indépendance matérielle.

La version sans conditionnement a des corrélations d'entraînement jusqu'à 0,745 dans ces transferts et une médiocre généralisation : le bloc classique contient des dépendances structurelles et des effets de régime. La qualification sur un espace latent n'est donc pas synonyme de connaissance scientifique nouvelle.

![Diagnostic de transfert](resultats/diagnostic.png)

### Candidate non linéaire conservée, puis stress

Sur 002→001, 10 s, l'extension quadratique augmente la corrélation conditionnelle de test jusqu'à 0,669, avec domination des termes `shape_re²`, `shape_re*shape_im` et `shape_im*mean_cosTheta` d'une part, et `rolling_share²`, `rolling_share`, `regen_share` de l'autre. Le terme radial quadratique indique une **possible association de la cohérence du flux complexe avec la répartition relative du roulement et de l'échauffement Joule**, et non une égalité de quantités ou un effet de b. Corrélations test aux seuils 0/1/5 % : 0,669/0,677/0,616. L'erreur résiduelle propre à la part de roulement diminue de 10,76/10,99/11,85 %, mais l'erreur de l'ensemble ne diminue que de 1,59/1,58/2,82 %. L'autre sens présente une augmentation d'erreur de +142 à +261 %, et d'autres échelles échouent. À 60 s, 001→002, corr entraînement 0,943 et test −0,545 ; l'erreur résiduelle moyenne augmente de 826 % (instabilité du modèle levant le degré lorsque les groupes sont courts). Les coefficients canoniques dépendent des standardisations et résidus de l'entraînement ; ils ne doivent pas être présentés comme des constantes.

Le soupçon radial a été confronté directement **après sélection** : Cb = |∫b dt|/∫|b|dt et CΘ = |moyenne exp(iΘ)|. Même contrôle classique/conditionnement quadratique, régression d'un seul ou des deux descripteurs, 6 transferts et 12 partitions groupées ; aucune formule ajustée déclarée loi. 10 s, Cb seul : corrélation de rang résiduelle +0,505 et RMSE −7,21 % (001→002), mais −0,227 et RMSE +6,67 % (002→001). À 30 et 60 s, la reconstruction se détériore jusqu'à +95 % ou plus. Les étapes post hoc servent à qualifier une nouvelle question, pas à produire une preuve indépendante. Voir [stress complet](resultats/stress.csv), [support](resultats/stress_support.csv), [cohérence radiale](resultats/coherence_rolling.csv).

### Le modèle classique explique déjà plusieurs composants

Reproduction directe sur 194 472 lignes : max |Pe − Pm − Pj| = 1,066×10⁻¹³ W. Max |Pe − 2 U_motor I| = 0 exact, alors que la médiane de |Pe − U_motor I| = 1,501 W. Deux moteurs identiques sont explicitement modélisés dans le [moteur de campagne 002](https://github.com/Gilbert243/AgencityLab/blob/f08096e29bbcd81ae3e41d33fa20b18cb631e557/research/systems-hybrids/dynamiques-informationnelles/campagne-002/moteur.py), qui utilise Pe=2UI, Pj=2RI², Pm=F·mid ; le contrôle tension-courant est de ce fait une identité électrique **sans** b. U_motor désigne la tension et non l'énergie interne, V le volume exclu ; aucune grandeur du substrat non mesurée ne sert d'entrée. Le facteur 2 est propre au modèle à deux moteurs, non une constante de la nature. Une relation de faible variance mélangeant ces puissances avec b doit d'abord être confrontée à ce bilan classique. La condition `|∫b|/∫|b| ≤ 1` est simplement l'inégalité triangulaire (maximum observé 1 exact). Il n'y a aucune découverte indépendante dans ces identités.

## Antériorités, finalité et décision

La CCA est une méthode classique : H. Hotelling, *Relations Between Two Sets of Variates*, Biometrika 28 (1936), [DOI](https://doi.org/10.1093/biomet/28.3-4.321), article primaire. Les tests par données de substitution sont une famille de méthodes connue (J. Theiler et al., *Testing for nonlinearity in time series: the method of surrogate data*, Physica D 58 (1992), [DOI](https://doi.org/10.1016/0167-2789(92)90102-S), article primaire). Nous n'avons pas reproduit le null de Fourier de cet article ; les décalages circulaires ci-dessus sont un test descriptif de localisation temporelle, non un test formel d'indépendance. Aucune originalité de la CCA ou du test n'est revendiquée.

Avant : la corrélation et la réduction de dimension classiques, les identités du moteur et la dissipation sont connues ; b extrait des informations de l'historique positionnel. Après : la cohérence de b et une part normalisée de dissipation fournissent une piste motivée pour examiner les phases de conduite et l'organisation des échanges, mais un test de transfert sévère réfute la stabilité du candidat linéaire et montre un avantage limité, asymétrique et fragile du candidat non linéaire. **Statut : candidat conditionnel insuffisamment qualifié et relation générale non établie**, non preuve d'une loi. Ce que le monde perdrait sans cette étude : essentiellement des résultats discriminants et contre-exemples à une généralisation naïve de la composition latente ; pas un principe physique fondamental nouveau.

Décision : conserver l'hypothèse de cohérence radiale/part de pertes comme question exploratoire sous contrat sur un régime et des données matériellement indépendantes. Suspendre la recherche d'une équation de l'allocation générale fondée sur ces seuls b/Θ. Toute réouverture exige une expérience où l'organisation des phases peut être variée séparément de la température/charge/conducteur et où la part de dissipation est mesurée. Ne pas utiliser ces résultats pour inférer une force, une entropie, une énergie ou un effet causal agencitique ; ce ne sont pas ces objets scientifiques.

## Reproductibilité

```bash
python latent.py --source /chemin/observations_fusionnees.parquet --prior /chemin/analyse-decouverte-pca-04/resultats/manifest.json --out resultats
python latent_stress.py --windows resultats/windows.csv --out resultats
python coherence.py --windows resultats/windows.csv --out resultats
```

Les résultats publiés compressent la table fenêtres avec gzip sans perte ; `windows.csv.gz` peut aussi être lu directement par les deux derniers scripts. Le manifest source est fourni dans l'investigation 04. Journaux et empreintes SHA256 conservés. La première exécution a été réitérée pour exclure explicitement les corrélations intra-groupes avec moins de cinq lignes ; aucune sélection de coefficients ou réajustement sur test. Les logs mentionnent les avertissements de polices de la figure, non erreurs de calcul.
