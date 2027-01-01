# Relations temporelles mixtes : excursions cinétiques, moments historiques et limites d'une lecture instantanée

Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab. Investigation 05, 1 janvier 2027. Recherche computationnelle, non évaluée par les pairs ; aucune simulation matérielle ni nouvelle loi indépendante revendiquée.

## 1. Interrogation et contrat

Après les 48 composantes SparsePCA, 120 relations de faible variance et 82 expressions symboliques de l'[investigation PCA 04](https://github.com/Gilbert243/AgencityLab/tree/2fd028df4f52986c9f31cd9a6212f12ce900c17d/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-decouverte-pca-04), l'association entre K et b moyen était l'un des indices les plus intéressants mais ne transférait pas uniformément. Ici, au lieu de chercher un nouvel ajustement de coefficients, on demande si une description temporelle mixte caractérise une différence de régime ou d'ordre : (a) une boucle dans le plan (K,b) reflète-t-elle une relation physique ou simplement un déphasage ? (b) à état classique instantané comparable, les variations antérieures de K distinguent-elles b et Θ davantage que les variations ultérieures ? (c) après passage à un repos classique, combien de temps b peut-il demeurer non nul ?

Cette direction mobilise la composition, l'inversion, la construction d'indiscernables, le changement de représentation et l'exploration des limites du [référentiel scientifique historique](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique). On ne suppose pas que b soit une force ou de la puissance mécanique, que l'information observée soit causale, ni que la structure de la trajectoire prouve une autonomie interne. L'agencité est calculée à partir d'un historique : la différence avec un état local ne signifie pas que b apporte une information qui était absente de l'histoire de position. L'orientation Θ est structurelle, **non** l'argument de b.

Entrée exacte : parquet déjà fusionné 194 472×112, SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`. On reprend exactement les 38 trajectoires retenues par le manifeste PCA04 (122 438 lignes natives), pas de nouvelle déduplication après inspection des résultats. Les campagnes sont séparées dans chaque restitution. Le support temporel et les dérivées centrées préexistants sont conservés, aucun recalcul de b ni changement de τ,w,Aref,Pc. On utilise b complexe et |b|, et Θ seulement aux observations où sa direction est définie. β=b/Pc étant proportionnelle, on ne gonfle pas les algorithmes en introduisant un doublon. Les grandeurs auxiliaires X,A,O,M,S,D,J et les observables position, vitesse, U,V,n,E,B ne sont jamais utilisées comme variables des études. La température, les forces, couples, énergies et puissances sont celles archivées, pas des grandeurs artificielles. Les événements proches des bords où l'historique ou le stencil centré est incomplet sont exclus. L'analyse concerne une représentation de mouvements simulés avec un même moteur et ne prétend pas à une validation matérielle indépendante.

## 2. Relation mixte de boucle et décomposition spectrale (exacte dans son domaine)

Pour une excursion de cinétique K(t) fermée (valeur de début égale à valeur de fin) et un flux complexe b(t), définir

```text
A(K,b) = ∮ b dK,       L(K,b)=∮ |b| |dK|
H = A/L lorsque L>0,       |H| ≤ 1.
```

A a l'unité J·W·nat, **pas** celle d'un travail mécanique. L est la variation mixte absolue dans la même unité ; H est sans dimension. L'inégalité est la classique inégalité triangulaire ; elle n'est pas une nouvelle grandeur physique ou une loi de conservation. Si b=f(K) est une fonction continue unique dans les deux branches, alors `∮ f(K)dK=0`, par existence d'une primitive composante par composante. Une aire non nulle révèle une dépendance à la branche de la trajectoire pour les courbes observées/interpolées, mais ne permet pas seule d'inférer une irréversibilité réelle, une causalité, une force cachée ou une dissipation.

Pour un polygone de N sommets (dont fermeture verticale au même K si b initial et final diffèrent), le calcul exact de son intégrale linéaire par trapèzes est aussi

```text
A = (1/2) Σ_j (b_j+b_{j+1})(K_{j+1}−K_j)
  = (1/2) Σ_j b_j(K_{j+1}−K_{j−1}), indices circulaires.
```

Avec la convention `hat(z)_n = Σ_j z_j exp(−2πinj/N)`, l'identité spectrale est

```text
A = i/N Σ_n sin(2πn/N) hat(b)_{−n} hat(K)_n.
```

Preuve : le décalage circulaire K_{j+1}−K_{j−1} correspond au multiplicateur 2i sin(2πn/N); la somme sur les sommets sélectionne les indices conjugués au sens de Fourier, **sans** conjuguer la série complexe b. Elle donne une composition additive des contributions spectrales et aucun coefficient appris. Pour une seule composante réelle b, les fréquences opposées se combinent en la partie imaginaire classique du spectre croisé. Les indices DFT sont des harmoniques des sommets, pas des fréquences physiques exactes lorsque les deux extrémités ont été interpolées et la fermeture ajoutée. En continu périodique, écrire K=K₀+Σ(a_n cos nωt+c_n sin nωt), b=b₀+Σ(B_n cos nωt+C_n sin nωt); pour des séries suffisamment régulières, A=πΣ n(c_n B_n−a_n C_n). C'est une caractérisation de phase, non une nouvelle dynamique fondamentale.

**Contre-exemple de signal aux interprétations naïves.** Pour K=K₀+a cos ωt et un signal générique y=B cos(ωt−φ), A(K,y)=−πaB sinφ. Aucun mécanisme dissipatif n'est nécessaire pour construire deux signaux déphasés. Les deux signes, zéro et une amplitude non nulle sont possibles sans modèle thermodynamique. Ce témoin concerne la logique de l'intégrale et ne prétend pas construire une trajectoire qui donne exactement ce y par l'agencité. Il explique pourquoi la seule aire ne démontre pas une énergie dissipée. Pour l'algorithme polygonal, 20 cas synthétiques (4 nombres de sommets × 5 phases) vérifient la version exacte −N aB sin(2π/N) sinφ/2.

### Qualification sur les archives

Protocole fixé avant le premier calcul : sélectionner les excursions au-dessus de la médiane de K strictement positif d'une trajectoire, interpoler les deux croisements au même seuil, durée ≥5 s, amplitude ≥max(1 J, demi-IQR de K positif). Comparer cadences 0,5, 1 et 2 s. Pas de sélection ultérieure d'un seuil avantageux. À 2 s, les trajectoires trop courtes (moins de 100 échantillons) ne passent pas le contrôle de support ; aucun résultat C001 n'est attribué à cette cadence. Les champs classiques P, chaleur, travail, prélèvement, régénération, pertes et entropie sont réellement enregistrés, les bilans sont des différences des compteurs du simulateur aux extrémités interpolées. Les bilans n'ont pas été reconstitués par intégration d'une autre grandeur.

Sur 2 493 excursions, le maximum d'écart entre calcul spectral et intégrale polygonale vaut **2,2244×10⁻¹³ J·W·nat**, erreur relative rapportée à max(1,|A|) **1,317×10⁻¹⁴**. Le contrôle du polygone `∮ K dK=0` est vérifié à 8,42×10⁻¹³ J² ; |H| reste ≤1 (max 0,996069). Ces vérifications sont mathématiques et computationnelles, pas une preuve matérielle.

Le contrôle de décalage circulaire déplace conjointement Re b, Im b, |b| sur chaque trajectoire entière de 12 distances aléatoires fixées, conservant la composition complexe et l'ordre circulaire des observations. Cela rompt l'alignement avec K sans permuter indépendamment des points. **29 916 excursions de contrôle**, mais pas de p-value (les séries sont non stationnaires et les points corrélés). Les médianes sont calculées au niveau trajectoire puis regroupées par campagne :

| Campagne / cadence (s) | Trajectoires / excursions | médiane \|H\| observée | médiane contrôle |
|---|---:|---:|---:|
| 001 / 0,5 | 4 / 24 | 0,4357 | 0,7241 |
| 001 / 1 | 4 / 24 | 0,5661 | 0,5137 |
| 002 / 0,5 | 10 / 866 | 0,4181 | 0,6210 |
| 002 / 1 | 10 / 845 | 0,5279 | 0,5972 |
| 002 / 2 | 10 / 734 | 0,4854 | 0,5366 |

La sélection à médiane ne donne de cycles utilisables que dans 4/28 trajectoires de C001. On ne généralise pas à cette campagne entière. Re H médian négatif dans 12/14 trajectoires utilisables à 0,5 s et l'intégrale de |b| dK médiane positive dans 12/14. Mais la concordance du signe de Re H sur les 578 cycles C002 appariés entre 0,5 et 2 s n'est que 63,49 %. L'association avec la production entropique (rang de Spearman par trajectoire, au moins cinq excursions) est fragile : en C002, médiane +0,216 à 0,5 s → −0,006 à 1 s → −0,137 à 2 s. En C001, +0,698 → +0,071, quatre trajectoires seulement. L'association avec la fraction de travail mécanique signé change aussi de signe en C001. La boucle ne fournit pas une nouvelle mesure entropique robuste.

**Verdict :** relation spectrale exacte et utile pour distinguer une structure temporelle d'une équation instantanée, mais échec du diagnostic d'hystérésis physique substantielle : les contrôles donnent souvent des aires supérieures alors qu'ils n'ont aucun alignement physique. Ne pas utiliser H comme nouvelle variable constitutive ou mesure dissipative sans expérience indépendante. Ne pas interpréter les changements de cadence comme changement de paramètres théoriques : il s'agit du sous-échantillonnage des résultats archivés, pas d'un nouveau calcul d'agencité.

![Boucle et contrôle](resultats/cycle_hysteresis.png)

## 3. Relation conditionnelle à l'histoire cinétique : appariements d'états classiques

Au temps t, état classique de comparaison à 12 composantes : K translationnelle, K rotationnelle, force moteur, couple, P électrique, P mécanique, P Joule, P de traînée, flux thermique, température, tension moteur, courant. Aucun état dérivé d'agencité dans le critère d'appariement. Par trajectoire et par colonne on normalise les écarts par P95−P5 (amplitude totale si ce percentile est nul, sinon unité pour une colonne constante). Deux instants sont admissibles si la plus grande différence normalisée ≤0,15 ou ≤0,35, et s'ils sont séparés d'au moins 15 s. Ces tolérances ne constituent **pas** des erreurs physiques d'instrument et ne permettent pas de déclarer les états exactement identiques.

Deux variations de même dimension et horizon h : `Δpast K = K(t)−K(t−h)`, `Δfuture K = K(t+h)−K(t)`. On oppose les instants à variation ≥κ et ≤−κ, avec κ=max(0,1 J, 0,1×IQR(K)), h=2,5 ou 5 s. Dans chaque trajectoire et strate, on construit un appariement glouton sans réemploi, par distance physique croissante. Les témoins de même branche sont formés selon le même seuil de distance et la même durée de séparation ; l'ajustement complémentaire par bandes de distance physique compare des niveaux de proximité similaires, sans prétendre à un contrôle exhaustif des variables cachées. Les valeurs futures sont un **comparateur descriptif**, pas une entrée prédictive. Pas de fuite train/test car aucun modèle ajusté ni prédiction effectuée. Les fenêtres b sont celles des calculs centrés archivés, donc toute lecture causale stricte serait inadmissible.

Les 38 trajectoires sont traitées avec pas des décisions 5 s et à titre de stress 1 s, sans additionner ces épreuves comme des données indépendantes. 13 386 paires dont 3 327 opposées à 5 s ; 75 589 paires dont 19 020 opposées à 1 s. La séquence 1 s recouvre plus fortement les supports CRM ; elle n'augmente pas le nombre de systèmes. Les résultats reportent les médianes par trajectoire, en exigeant au moins trois paires opposées pour une comparaison ; les trajectoires non admissibles ne sont pas déclarées conformes.

| h=2,5 s | Tolérance | Décisions | Médiane complexe \|Δb\| opposé passé / futur (W·nat) | Trajectoires passé / futur |
|---|---:|---:|---:|---:|
| C002 | 0,15 | 5 s | 1,367 / 0,360 | 10 / 10 |
| C002 | 0,35 | 5 s | 1,296 / 0,464 | 10 / 10 |
| C002 | 0,15 | 1 s | 1,221 / 0,364 | 10 / 10 |
| C002 | 0,35 | 1 s | 1,271 / 0,444 | 10 / 10 |
| C001 | 0,35 | 1 s | 1,815 / 0,302 | 8 / 12 |

Au sens structurel Θ, l'écart angulaire circulaire est `|atan2(sin(Θ1−Θ2),cos(Θ1−Θ2))|`, uniquement sur les deux orientations définies. À 2,5 s, tolérance 0,35, pas 1 s, médiane par trajectoire passé/futur : C002 **1,409 / 0,353 rad** (10/10 groupes) ; C001 **1,447 / 0,195 rad** (6/11 groupes). À 5 s dans C002, cette différence d'amplitude se réduit ; à tolérance stricte 0,15, décisions 5 s, |Δb| médian passé/futur = 0,699/0,204 W·nat. Le résultat n'est pas un simple changement du seul module : la nature complexe et l'orientation structurale présentent des contrastes distincts.

À 2,5 s, tolérance 0,15, 5 s en C002, la différence médiane de distance de b normalisée entre paires opposées et témoins de même branche de même bande de distance est positive pour passé et futur (0,456 / 0,248) ; à 1 s, 0,315/0,215. Le contrôle n'annule donc pas tous les écarts dus à une dynamique non décrite. Les différences signées spécifiques de Re/Im b sont faibles en C002 et changent de grandeur ou de signe en C001. Il n'y a pas une fonction universelle du signe de ΔK donnant la phase de b ou son amplitude.

**Verdict :** les observables agencitiques distinguent davantage les trajets à variation cinétique passée opposée que ceux dont seule la variation future s'oppose, dans les appariements disponibles. L'association apparaît dans deux campagnes à tolérance large, mais la campagne 001 manque de recouvrement à 0,15. Elle reste conditionnelle et computationnelle. Le résultat est compatible avec le support fini de l'indice et les dépendances de dynamique du simulateur. Il ne prouve ni causalité autonome ni avantage de b sur la totalité des observables classiques passées ; une indépendance conditionnelle exhaustive exigerait des campagnes matériellement distinctes, un recouvrement suffisant des états, l'histoire classique complète ou des interventions. On ne prétend pas que l'histoire du travail puisse être remplacée par b.

![Appariements](resultats/matching.png)

## 4. Frontière de validité au repos : une relation temporelle plutôt qu'une identité instantanée

Diagnostic indépendant à la cadence native des campagnes. Définir « repos classique instantané » par la conjonction de neuf quantités à valeur absolue ≤10⁻¹² dans leurs unités archivées : les cinétiques translationnelle, rotationnelle et des roues, force moteur, couple, puissances électrique, mécanique, Joule et traînée. La température et le flux de refroidissement ne font pas partie de cette condition ; l'état thermique peut évoluer. On marque le premier échantillon de chaque intervalle contigu qui suit un état non-repos, puis mesure le dernier instant où |b|>10⁻⁹ W·nat. Aucun calcul de position ou vitesse n'est effectué dans les tests.

| Campagne | Arrêts après non-repos | Flux non nul au moins une fois | maximum \|b\| W·nat | dernier instant non nul après premier repos |
|---|---:|---:|---:|---:|
| 001 | 45 | 41 | 2,322 | 2,3 s |
| 002 | 180 | 175 | 3,058 | 1,5 s |
| Total | 225 | 216 | 3,058 | 2,3 s |

Dans 38 trajectoires et 225 transitions, **aucune valeur non nulle de b après w + un pas natif** (w=2,5 s). Le test utilise exactement 10 premières secondes de chaque intervalle pour les échantillons bruts archivés, mais le bilan par intervalle complet couvre tous les instants admissibles. 148 intervalles durent au moins w. Ceci **réfute dans ces données** la proposition « repos classique instantané ⇒ b=0 ». Au contraire, la persistance temporaire est compatible avec une condition **historique** : pour une mécanique ordinaire idéale de masse strictement positive, un K translationnel nul sur un intervalle entier implique une position constante ; lorsque le bloc récent complet est constant, la corrélation normalisée et le CRM adoptent la convention de direction non définie, b=0. Ce dernier énoncé n'est pas présenté comme découverte indépendante ; c'est une conséquence de la construction, utile pour différencier une propriété d'une estimation à mémoire de l'agencité de la dynamique actuelle du système. Les seuils sont diagnostiques, pas des tolérances instrumentales.

La fenêtre de mesure et la discrétisation gouvernent cette extinction. L'effet n'est ni démontré pour tout capteur ni indépendant des variables physiques d'origine. Ne pas confondre une mémoire numérique de la représentation et une persistance intrinsèque de la dynamique informationnelle réelle. Les notions d'information causale/effective et de structuration continuent de nécessiter des observables propres, non calculés ici.

## 5. Qualification internationale et décision

Les identités de ligne intégrale et de Fourier sont classiques. Le déphasage et les polygones d'hystérésis sont connus dans les systèmes dynamiques ; Goldsztein, Broner et Strogatz, *Dynamical hysteresis without static hysteresis: scaling laws and asymptotic expansions*, SIAM J. Appl. Math. 57 (1997), [manuscrit](https://crei.cat/wp-content/uploads/2016/07/dynamic-.pdf), étudient des boucles dynamiques et leur comportement sous changement de fréquence. Un lien avec l'énergie dissipée dépend des variables physiques conjuguées et du modèle : K et b ne forment pas ici une paire travail-force. Notre formule spectrale transpose une propriété mathématique classique à un observable mixte ; aucune priorité scientifique établie.

Les contrôles circulaires s'inscrivent dans les principes de séries de substitution de Schreiber & Schmitz, *Constrained randomization of time series for hypothesis testing*, [arXiv:chao-dyn/9805013](https://arxiv.org/abs/chao-dyn/9805013). Nous n'utilisons pas une méthode complète de test de stationnarité et n'annonçons pas de significativité pour les décalages. La question de la validité des décalages temporels en séries stationnaires est étudiée, notamment, dans [A rigorous and versatile statistical test for correlations between stationary time series](https://doi.org/10.1371/journal.pbio.3002758). Les présentes séries sont non stationnaires et les cycles sélectionnés : un contrôle descriptif positif ou négatif ne constitue pas une preuve statistique générale.

**Ce que le monde connaissait avant :** les observations de même état peuvent différer à cause de l'histoire, les intégrales de cycle capturent des différences de phase et la mémoire d'un estimateur n'est pas une preuve de mémoire causale d'un système.

**Ce qui est établi ici :**
- une forme géométrique et spectrale exacte pour la relation mixte, avec qualification computationnelle sur 2 493 excursions ;
- une association temporelle conditionnelle h≈2,5 s entre les agencités complexes, les orientations structurelles et l'ordre de variations cinétiques, même sous une proximité multivariée classique ; la généralisation stricte reste non qualifiée ;
- 216 contre-exemples computationnels de flux transitoirement non nul au repos classique instantané, puis extinction dans la durée de fenêtre attendue.

**Ce que le monde perdrait en ignorant ces résultats :** des critères de cohérence et des tests discriminants pour ne pas attribuer à un coefficient ou à une boucle l'existence d'une nouvelle loi matérielle. Il ne perdrait pas une loi inconnue de la nature. Conserver la forme temporelle/spectrale comme relation établie sous hypothèses, l'appariement comme candidat conditionnel, et le repos comme vérification de frontière. Abandonner la prétention à une mesure entropique universelle par l'aire mixte (contre-exemples et contrôles) et à une équivalence instantanée classique. Une étude future n'est justifiée que si un changement contrôlé d'observation ou de dynamique permet de séparer la mémoire propre du système de la mémoire de la construction agencitique, avec comparaison aux historiques classiques et coût égal.

## 6. Reproduction et préservation

Le manifeste de groupes de PCA04 et le parquet original de SHA256 indiqué sont les entrées. Depuis ce dossier :

```bash
export SOURCE=/chemin/observations_fusionnees.parquet
export PRIOR=/chemin/analyse-decouverte-pca-04/resultats/manifest.json
export MPLCONFIGDIR=/chemin/temporaire/mpl
python temporal_cycles.py --source "$SOURCE" --manifest "$PRIOR"
python matched_history.py --source "$SOURCE" --manifest "$PRIOR"
python matched_history.py --source "$SOURCE" --manifest "$PRIOR" --stride 1 --out stress_1s
python rest_transitions.py --source "$SOURCE" --manifest "$PRIOR"
python spectral_cycle.py --source "$SOURCE" --manifest "$PRIOR"
python package.py --source "$SOURCE"
python angle_analysis.py
```

Les fichiers de cycles et témoins contiennent toutes les 2 493 et 29 916 lignes dérivées ; les fichiers d'appariements contiennent toutes les 13 386 et 75 589 paires et leurs grandeurs temporelles/agencitiques. Pour éviter de recopier les mêmes valeurs physiques dizaines de fois, les colonnes de l'état classique source sont omises de l'archive finale ; elles sont récupérables **à l'identique**, vérification NumPy exacte effectuée pour toutes les paires sur le parquet original, avec clé campagne/expérience/robot/t_s arrondie au demi-seconde. Les 23 parties Parquet et leurs SHA256 sont détaillées dans `PACKAGING.json`, égalité exacte des DataFrames avant/après découpage vérifiée. Les versions CSV intégrales produites par les scripts ne sont pas dupliquées dans le dépôt. Les traces de calcul et les figures sont conservées, ainsi que les résumés par trajectoire et campagne. Aucun artefact historique n'est remplacé.
