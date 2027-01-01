# Investigation 05 — Propriétés structurelles des relations entre agencité et grandeurs scientifiques classiques

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** 1 janvier 2027. Démonstrations analytiques et qualifications computationnelles ; aucune nouvelle expérience matérielle, aucune publication évaluée par les pairs.

## Résultat général

La recherche n'a pas tenté de confirmer les 82 expressions proposées par l'exploration ACP. Elle a produit trois avancées complémentaires dans la manière de rechercher de telles relations.

1. **Une structure exacte d'équivalence et une impossibilité analytique.** Une famille de transformations de réalisation électromécanique et thermique conserve les grandeurs agencitiques mais modifie les grandeurs physiques absolues. Trois rapports classiques offrent un quotient complet des tuples sous le groupe considéré. Plus fort : une région ouverte des coordonnées mixtes indépendantes est réalisable dans une classe contrôlée de systèmes ; aucune égalité analytique universelle non triviale dans ces seules coordonnées n'y est imposée. Les inégalités, relations conditionnelles et relations historiques ne sont pas exclues.
2. **Une relation d'ordre conditionnelle, non universelle.** Le signe et l'ordre d'une projection signée des grandeurs finales sont très fortement raccordés à l'énergie cinétique en régime de quasi-constance de cette dernière dans les campagnes, sans ajuster un coefficient affine. La relation d'ordre n'est pas exacte : contre-exemples à K identique, erreurs résiduelles et exposants non transférables. Le phénomène motive une recherche de régime, pas une nouvelle loi d'énergie.
3. **Histoire et réaction : limites de la substitution et indices de structuration.** Deux systèmes ayant le même comportement effectif observé, les mêmes bilans mécaniques passés et le même b peuvent réagir différemment à une intervention identique. Des relations d'ordre fortes survivent dans quelques classes de rétroaction, puis échouent sous stress. L'orientation temporelle des observations et leur histoire expliquent plusieurs associations qui semblaient être des relations de forces ou d'énergie. Les structures latentes normalisées ne passent pas les tests de transférabilité.

Ces résultats ne démontrent pas que l'agencité est une force, ni une grandeur indépendante de son observable, ni qu'elle remplace les lois classiques. Ils indiquent précisément quelles structures et conditions méritent une recherche plus poussée. Aucun résultat n'est proclamé découverte fondamentale originale sans qualification internationale.

## 1. Continuité et bases de la recherche

- [Exploration PCA 04, 2fd028d](https://github.com/Gilbert243/AgencityLab/tree/2fd028df4f52986c9f31cd9a6212f12ce900c17d/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-decouverte-pca-04), dont 48 composantes parcimonieuses, 120 relations de faible variance, 82 expressions symboliques. Les 250 lignes sont des résultats d'exploration, non des hypothèses indépendantes.
- [Investigation mixte 03](../analyse-relations-mixtes-03/RAPPORT.md), [fondements mixtes 04](../analyse-fondements-mixtes-04/RAPPORT.md), [compositions 02](../analyse-compositions-physiques-02/RAPPORT.md), le code [stabilisé](../stabilisation/calcul_stable.py), les campagnes 001 et 002, et les deux volumes de la théorie. L'investigation des fondements 04 et l'exploration PCA 04 sont deux dossiers historiques distincts ; ils ne sont pas réécrits.
- Données originales fusionnées 194 472 observations et 112 colonnes, SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`. 72 trajectoires, 38 après déduplication d'histoires selon critères explicités dans les analyses. Le SHA du calcul stable est `193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688`. Les fichiers d'origine sont conservés ; aucune réécriture de β, Θ, b, aucune optimisation de τ, w, Pc ou Aref.

Sources théoriques : volume I §§12.2–12.6 et 14.2–14.6 et volume II pour les conventions avancées. I_s désigne la configuration structurelle dans le domaine étudié ; I_int les configurations internes organisée (programme, mémoire, états) ; I_pot la configuration potentielle environnementale accessible ; I_caus la configuration causale actualisée qui produit un effet ; I_eff la configuration effective observable. La boucle est P=(I_s,I_int,I_pot)→I_caus→I_eff→P_suivant. Les observables ne décrivent pas nécessairement toutes ces configurations.

Dans la campagne mécanique, b est calculé à partir de la manifestation mécanique choisie de I_eff. L'identifier à une force causale ou prétendre en reconstruire tout I_int ou I_pot serait une erreur de catégorie. Cette limite est distincte du fait qu'une représentation réduite peut être utile. L'utilisation de b par la boucle de rétroaction exigerait qu'elle soit effectivement incorporée au système, et non simplement calculée après observation. Cette lecture de théorie est une règle de qualification, pas une modification de ses axiomes. Le référentiel de méthodologie [structuration dynamique](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique) est appliqué : 26 démarches, 31 soupçons, 18 stratégies, 38 phénomènes, espaces de découverte et de qualification. Les rapports de chaque axe indiquent les combinaisons effectivement mobilisées.

### Organisation indépendante

| Axe réalisé | Démarche | Preuve |
|---|---|---|
| Audit candidats ACP | Buckingham/similarité, comportements limites, réutilisation des résultats, contre-exemples | [audit](audit/RAPPORT.md) |
| Ordre, seuils et régimes | Recherche des bornes, contre-exemples, conditions et groupes indépendants plutôt que coefficients | [bounds](bounds/RAPPORT.md) |
| Réalisabilité et classes de similarité | Unification, abstraction, invariances, construction et déduction | [structure](structure/RAPPORT.md) |
| Relations latentes | Variables normalisées justifiées, corrélations canoniques conditionnelles, transferts, contrôles temporels | [latent](latent/RAPPORT.md) |
| Histoire et cycles | Ordre temporel, boucles, appariements et contrôles par décalage | [temporal](temporal/RAPPORT.md) |
| Boucle informationnelle, coordination | Intervention analytique, rétroaction, distinction comportement observé et capacité de réponse | [loop](loop/RAPPORT.md) |

Cinq agents ont travaillé réellement en parallèle ; le coordinateur a réalisé une construction indépendante et confronte les conclusions. Les effets apparentés de similarité électrique sont consolidés et non comptés deux fois. Les effectifs sur mêmes séries ne sont jamais additionnés comme observations indépendantes.

**Contrat des variables :** β, Θ, b complexe, |b| et compositions explicites de ces sorties. Les colonnes X, A, O, M, S, D, J, position, vitesse, accélération et U,V,n,E,B des substrats ne sont ni entrées explicatives ni cibles des relations recherchées. Les variables interdites peuvent intervenir dans la preuve d'une construction analytique ou dans l'algorithme archivé nécessaire au calcul prescrit de b, jamais dans un tableau de prédicteurs. β=b/Pc n'est pas une variable indépendante de b. La projection signée Re(βe^(−iΘ)) est une composition **des seules sorties finales**, qui retrouve par définition le contraste historique ; elle n'est pas revendiquée comme grandeur nouvelle, ni utilisée comme donnée intermédiaire prélevée sur le corpus. Θ n'est pas arg(b). Les grandeurs classiques effectivement enregistrées (énergies, forces, couples, températures, puissances, pertes, tension moteur et courant, etc.) sont distinguées des quantités reconstruites dans des modèles nouveaux. Pression et champs absents du corpus ne sont pas fabriqués.

## 2. Une classe d'équivalence physique qui détruit les fausses constantes

### 2.1 Similitude électrique : relation démontrée et vérifiée dans le simulateur archivé

Pour un moteur réciproque à résistance R, coefficient k et limite de tension Vmax, choisir physiquement des paramètres distincts tels que, pour λ>0 :
```text
R' = λ² R, k' = λk, Vmax' = λ Vmax,
I' = I/λ, V_motor' = λ V_motor, fcem' = λ fcem.
```
Ce changement préserve le couple/force, le produit tension-courant, la puissance Joule, les autres bilans énergétiques et le mouvement dans la classe étudiée (même observation et normalisation) ; β, Θ et b restent les mêmes. Ce n'est **pas** un changement d'unités. Les nouvelles résistances et tensions représentent des réalisations différentes, et non une simple renotation du coefficient d'une régression.

30 exécutions réelles du simulateur C002 (3 robots × 2 graines × 5 facteurs de .25 à 4), 90 s, 5 430 observations : égalité exacte des grandeurs invariantes et des transformations attendues. Le candidat historique tension-courant-b, reproduit sans refaire son apprentissage à RMS 0,286471, devient 1,386811 (λ=.5), 1,802465 (λ=2), **4,599631** (λ=4). 23 quasi-relations liées à la tension/courant sont soumises à ce stress. Les paramètres du moteur sont transformés, pas ceux de l'agencité. Une seconde construction à six résistances, 2 400 pas du moteur archivé, confirme que des cinétiques et grandeurs agencitiques identiques n'impliquent pas la même puissance électrique : K=24 J, b=1,429098 réel, Θ=0, P_m=6 W, P_Joule de 0,416667 à 13,3333 W (×32), avec autres bilans ajustés par le modèle. L'observable n'est pas une mesure de la dissipation et ne doit pas en être le substitut sans conditions.

La forme adimensionnelle (V_{motor}/\sqrt{R P_c}), (I\sqrt{R/P_c}), contre-FEM/(\sqrt{R P_c}) est préservée sur cette famille. Toute relation linéaire en V et I avec des coefficients fixés par des grandeurs invariantes sur l'orbite doit, après multiplication par λ, être un polynôme en λ : si elle vaut pour tout λ>0, les coefficients s'annulent. Cela exclut la forme affine non covariante, pas une autre relation conditionnelle. L'analyse ne fabrique pas une nouvelle constante de l'agencité.

[Audit détaillé, 30 simulations, candidats et preuve](audit/RAPPORT.md).

### 2.2 Similarité matérielle et quotient complet

Une classe d'actionneurs idéalement réciproques avec charge visqueuse et compartiment thermique de résistance accepte trois changements physiques positifs μ, α, ξ. On obtient, à mouvement manifesté identique :

```text
β' = β ; Θ' = Θ ; b' = b (Pc fixé par le contrat)
K' = μK ; P_el', P_J', P_m', Q̇' = μ fois leur valeur
I' = α I ; V_motor' = (μ/α) V_motor ; T' = ξT.
```

Dans cette classe avec P_el>0, les trois compositions
```text
r₁ = K/(w P_el),     r₂ = P_J/P_el,      r₃ = Q̇/P_el
```
sont exactement invariantes sous l'action du groupe. Réciproquement, l'égalité de ces trois rapports est nécessaire et suffisante pour que **les tuples physiques déclarés** positifs soient reliés par cette action (pas pour l'équivalence complète de leurs trajectoires, matériels ou informations internes). Il s'agit d'une équivalence exacte, et non d'une équation statistique. Le flux thermique sortant peut être signé. Le rapport de puissance mécanique est déjà imposé par le bilan classique du moteur idéalisé. La température ne possède pas de rapport invariant sans une référence de bain ajoutée ; ne pas inventer celle-ci dans les archives.

Les campagnes ont toutes la même masse mesurée (12 kg) et la même résistance (1,2 Ω). Un transfert entre deux campagnes n'est pas une qualification au changement de ces paramètres. Sans changer la statistique b, un stress *algébrique* de similarité μ=.5 ou 2 rend l'erreur médiane par trajectoire de la formule K à fenêtres 10 s (campagne 002) **1,472 → 6,230 / 12,336 J**. Ceci est un stress de coordonnées physiquement motivé, pas une réexécution du robot pour ce changement de masse. La réexécution indépendante de l'axe audit porte explicitement sur le changement électrique.

[Preuve du quotient, paramètres et stress](structure/RAPPORT.md).

### 2.3 Une impossibilité de forme analytique, plus générale qu'un contre-exemple isolé

La construction indépendante d'un actionneur ouvert (force mécanique, courant, tension, dissipation et échange thermique régis par les lois usuelles) réalise un ouvert non vide dans les coordonnées indépendantes
```text
(Re β, Im β, K, I, V_motor, P_J, T, Q̇).
```
Deux paramètres d'une histoire admissible donnent localement une image ouverte de β et les paramètres physiques règlent les six autres coordonnées dans une boîte strictement réalisable. La même conclusion s'applique à l'espace quotient de cinq coordonnées (Re β, Im β,r_1,r_2,r_3). On retire les dépendances définitionnelles b=Pcβ, module et phase sur la branche étudiée et les identités électriques classiques, avant tout argument de dimension pleine.

**Corollaire mathématique :** une égalité réelle analytique universelle F=0 dans ces seules coordonnées sur un domaine analytique connexe contenant cet ouvert doit être identiquement satisfaite sur ce domaine. Donc aucune relation analytique universelle non triviale supplémentaire n'est *imposée* par cette classe riche. Une égalité par morceaux, une inégalité ou une relation valable sur un régime matériel plus étroit, aux conditions causales fixées, ou sur des histoires complètes, ne sont pas réfutées. Le résultat ne suppose pas qu'il faille abandonner toute recherche physique. Il établit pourquoi il faut spécifier le système, les paramètres et la boucle avant de rechercher une loi universelle dans des observables réduites.

512 réalisations indépendantes de six cibles classiques sur 8 familles de trajectoires, intégration à tension commandée DOP853, max erreur cible 7,94×10⁻⁹ dans unités SI correspondantes, mouvement 2,59×10⁻¹² m, b 7,21×10⁻¹⁰ W·nat, bilan 1,42×10⁻¹⁴ W ; 27 orbites de similarité vérifiées. Quatre Jacobiennes jointes ont rang 8/8, plus petite valeur singulière 0,00625–0,00684 dans leurs coordonnées choisies ; le rang ne remplace pas la preuve analytique d’ouverture. Une classe de modèles physique idéalisée ne qualifie pas toutes les machines réelles. Le résultat analytique ne dépend pas d'un seuil de PCA ou d'un coefficient ajusté.

**Ce que le monde connaissait avant :** Buckingham (1914), [On Physically Similar Systems](https://doi.org/10.1103/PhysRev.4.345), le modèle réciproque des moteurs et la description de systèmes ouverts (Willems). Après : des équivalences et une restriction d'identifiabilité explicites dans la coexistence des grandeurs agencitiques et physiques, et une procédure concrète pour falsifier des expressions qui ne respectent pas les transformations du matériel. Sans cette restriction, on peut prendre la paramétrisation d'un instrument pour une loi fondamentale. Ce n'est pas une revendication de priorité des équations classiques.

## 3. Relation d'ordre conditionnelle entre les sorties agencitiques et la cinétique

Les candidats 04 K≈9,87974 +11,02579 moyenne Re b +8,09289 moyenne Im b ont été traités comme indice d'une organisation de l'espace et non comme constante physique. À 10 s, la projection affine historique possède un Kendall τ médian 0,644/0,807 (001/002). Le module seul donne −0,378/0,339, la projection instantanée .148/.569. L'agrégation et la phase comptent ; le module ne suffit pas à un ordre général.

**Propriété candidate sans coefficients ajustés :** dénommons q le produit réel final Re(βe^(−iΘ)) (dimension intrinsèque, contraste signé retrouvé par définition, pas un nouvel auxiliaire lu en entrée). Pour deux instants d'une même trajectoire dans le support **quasi stationnaire en cinétique** (amplitude passée de K sur 5 s ≤ .06 J, K≥.6 J, et ratio K_high/K_low≥1.5), comparer q_high et q_low.
- C001 : 31 475 paires de 15 trajectoires admissibles, 100 % dans le sens q_high>q_low.
- C002 : 158 600 paires, **215 violations**, 99,8644 % dans ce sens ; pire trajectoire 99,4137 %, médiane 99,988 %. L'ordre de |b| seul est de 0 % en 001 et 56,38 % en 002 sous cette définition du domaine. Ce sont des paires dépendantes, non des essais iid ; la validation tient compte des groupes et de l'échantillonnage.
- L'exposant sécant (Delta q/Delta\ln(K)) (plus exactement (Delta\ln(K/K_0)), indépendant du choix d'une référence positive K0) est une piste d'échelle : médianes par groupe, 001 .131051 (plage .05629–.131054), 002 .14656 (.14059–.18936). Plages disjointes ; aucun exposant universel qualifié.

Un seuil de classification du signe ajusté *seulement* sur 001, K=9,16409 J, donne .4801 % d'erreurs en 002 dans le domaine quasi stationnaire ; ajustement inverse 9,05665 J, zéro erreur sur 001. Ce seuil n'est pas une constante fondamentale et 001 ne couvre pas certains régimes de K. Les données historiques contiennent **106 paires** de mêmes K à signes contraires en régime quasi stationnaire, dont 105 exactement égales en K comme représenté ; exemple Explorer, graine 901, K=4,860000 J : q=+.182813 contre −.102125, même puissance de roulement 2,592 W mais moteur/température différents. Cela réfute toute détermination universelle du signe par K seul. Avec K≥12 J en C002, 32 observations à orientation définie échouent au signe positif (sur 24 383), et 001 n'a pas ce support. On ne recalcule pas l'agencité à partir de K.

### Effet de contexte : rotations et transitions

Le module de b est positivement associé à l'énergie rotative dans les 38 groupes distincts (médianes τ .277/.186). Toutefois, les rotations importantes (Kr≥.01 J) se déroulent ici lorsque K=0, surtout dans les virages. Sur les instants K=0, AUC médiane de |b| pour distinguer rotation .982/.880 ; après appariement par âge de l'arrêt, elle tombe à .527/.592. Le couple mesuré reste à 1.000/.915 et la puissance mécanique à 1.000/.835. 62/3 029 observations rotatives ont b exactement nul, jusqu'à Kr=.6123 J. Cette relation apparente est majoritairement due à l'histoire de transition dans le simulateur, et non une omission d'une loi d'énergie rotative dans la physique. L'interprétation est limitée au corpus et à ses mesures.

[Ordre, stress des seuils, données et contre-exemples](bounds/RAPPORT.md).

**Décision :** conserver la tendance d'ordre comme indice valable dans une tranche de régime, malgré échec de l'universalité et de l'exposant. Ne pas faire de la projection signée déduite une grandeur indépendante : sa parenté définitionnelle est explicite. Justifier physiquement ou réfuter la condition de quasi-constance dans des systèmes et masses réellement différents avant d'établir une relation d'ordre à caractère physique. Une telle expérience est plus pertinente qu'un nouveau réglage des coefficients PCA.

## 4. Histoire, composition temporelle et structures latentes

### 4.1 Boucles et appariements, au-delà de la corrélation

On considère le rapport complexifié le long d'une excursion fermée en énergie cinétique K,
```text
H = ∮ b dK / ∮ |b| |dK| , si le dénominateur > 0.
```
Il est sans dimension, |H|≤1 par inégalité triangulaire ; H=0 si b est une fonction continue monovaluée de K sur le cycle fermé. L'inverse ne suit pas. C'est un test mathématique d'histoire/ordre, pas une preuve de dissipation. Pour un polygone de N sommets, avec la DFT non normalisée hat(z)_n=Σ_j z_j exp(−2πinj/N), l’intégrale polygonale exacte est A=∮b dK=(i/N) Σ_n sin(2πn/N) hat(b)_{−n} hat(K)_n, sans conjuguer la série complexe b. La décomposition spectrale, vérifiée sur 2 493 excursions et 20 exemples génériques (résidu maximum 2,22×10⁻¹³ J·W·nat), explicite une relation de phase classique, non une nouvelle grandeur dissipative. Les cycles sont fermés par construction selon le seuil retenu, non des cycles thermodynamiques démontrés. 2 493 excursions, 29 916 contrôles de décalage circulaire, 1 420 couples comparés à cadences différentes : médiane |H| au pas .5 s ≈.42–.44, médians des contrôles décalés ≈.62–.72. Ainsi H non nul seul n'établit pas un mécanisme de couplage physique ni une hystérésis nouvelle. Les signes et associations aux flux récupérés/entropiques changent sous stress de cadence et sélection.

À état classique instantané apparié sur douze grandeurs mesurées (pas les observables de construction), les paires dont les passés cinétiques ont des tendances opposées présentent des différences de b plus grandes que les paires distinguées par leur futur : C002 à 2,5 s, tolérance .15, médianes de trajectoires 1,367 contre .360 W·nat. Le stress d'échantillonnage 1 s et tolérance .35 donne 1,271 contre .444 en C002 et 1,815 contre .302 en C001 ; support insuffisant au serrage .15 sur C001. La même comparaison sur Θ, à stride 1 s, h=2,5 s et tolérance .35, donne 1,409 contre .353 rad en C002 et 1,447 contre .195 en C001, avec recouvrement incomplet : les populations admissibles diffèrent (6/11 trajectoires C001). Cela correspond au caractère historique de b et n'apporte pas de preuve d'information future indépendante. Les groupes, contrôles et conditions sont explicités ; 13 386 paires à stride 5 s, 75 589 à 1 s ne sont pas indépendantes.

Autre phénomène de régime : 225 transitions vers repos classique exact (neuf observables cinétiques/force/puissance nulles dans la tolérance spécifiée), 216 conservent un b non nul immédiatement après la transition (max 3,0575 W·nat), persistance maximale 2,3 s C001, 1,5 s C002, aucune après w+pas. L'arrêt instantané et l'effacement de l'historique sont des conditions distinctes. Cette observation s'explique par l'opérateur historique, pas par une énergie mécanique supplémentaire.

[Rapport temporalité, données et qualification](temporal/RAPPORT.md).

### 4.2 Hypothèse de structures mixtes latentes : échec robuste de transfert

6 004 fenêtres, 5 767 admissibles, 38 groupes, 66 ajustements CCA régularisés et 6 534 contrôles de décalages internes aux trajectoires. Les ratios physiques d'allocation sont bornés par construction, non des rendements universels ; dénominateur nul = manque d'information, pas division artificiellement sauvée. Une régression quadratique de conditionnement sur K, Kr, température et turnover précède la recherche de relations résiduelles. Aucun réglage ne met à profit le test. Les identités électriques classiques (P_el=2VI, P_el−P_m−P_J≈0 à 1,07×10⁻¹³ W) sont des contrôles et ne sont pas promues en relations mixtes.

- **0/6** couples direction de transfert × échelle 10/30/60 s ne satisfont le critère fort de stabilité. En 001→002, 30/60 s, corrélations canoniques conditionnelles d'apprentissage +.596/+ .678, puis −.538/−.575 en transfert et erreurs résiduelles +16,76/+16,27 %.
- Une piste non linéaire 002→001 à 10 s reliant forme complexe de b et carré de part relative du roulement : corrélation .669/.677/.616 selon seuils de support 0/1/5%, amélioration sur la seule part de roulement −10,76/−10,99/−11,85 % d'erreur ; mais amélioration du bloc physique complet seulement 1,59–2,82 %. En sens inverse, dégradation des erreurs de +142 à +261 %. À 60 s, corrélation train .943, test −.545. Ni loi équivalente ni composante physique stable.
- Une cohérence radiale des intégrales, |∫b|/∫|b|, montre une piste d'ordre vis-à-vis du résidu de roulement dans un sens (Spearman +.505, −7.21 % RMSE), pas dans l'autre (−.227, +6.67 % RMSE). Ne pas retenir le sens favorable seulement.

[Rapport des 66 ajustements, ratios et tests](latent/RAPPORT.md).

### 4.3 Témoin analytique de boucle : même I_eff, pouvoirs de réaction distincts

Construction newtonienne : une même masse suit une référence périodique (même trajectoire manifestée), via deux programmes dont les gains de rétroaction diffèrent passivement tant que l'erreur est nulle. Même passé mécanique et même b, mais intervention mécanique impulsionnelle identique fait apparaître des réponses différentes du propriétaire I_int. Les termes causaux et les bilans sont calculés par les lois classiques ; on ne désigne pas le flux agencitique comme source causale. Le modèle règle pas à pas la réponse d'un actionneur idéal ; aucune manipulation matérielle ni application réelle.

768 scénarios, 48 familles et deux pas numériques, **115 200** comparaisons du flux pré-intervention sans écart (aucune lecture future). Dans les familles, dispersion maximale des moyennes K après intervention 1,37951 J, de l'intégrale du module b 7,84652 J·nat. Le même passé ne fixe pas une réponse à une nouvelle situation. La non-reconstruction du volume I et l'identifiabilité classique sont les fondements de ce résultat ; le témoin qualifie concrètement son implication pour b.

Par ailleurs, à masse, raideur, référence et impulsion fixées, l'intégrale de déviation du flux complexe par rapport à la référence (B_{dev}=\int|b-b_{ref}|dt) décroît avec le gain d'amortissement dans **1 152/1 152 paires** initiales, 1 104 paires montrant aussi une hausse de l'extraction d'énergie relative de la rétroaction. Cette relation d'ordre ne suppose aucun coefficient numérique d'une loi de b. Mais **462/480** paires seulement passent le stress élargi, 18 contre-exemples : la monotonie ne peut devenir universelle. Variation de masse, fréquence, amplitude, gain et impulsion, calcul analytique mécanique et quadrature indépendante (résidu de bilan ≤6,82×10⁻¹⁴ J) plutôt qu'une nouvelle intégration empirique. Le terme d'extraction relatif n'est pas une chaleur mesurée ; la rétroaction active peut avoir d'autres coûts. Voir [rapport, preuve, contre-exemples](loop/RAPPORT.md).

Ce résultat ouvre une question spécialisée : une mesure de déviation historique de structuration relativement à une référence donnée, avec préqualification du régime, serait-elle utile pour diagnostiquer la stabilité ? Il faut la comparer au suivi classique à budget et précision égaux. Aucun avantage n'est actuellement établi.

## 5. Statut et décisions scientifiques

| Relation | Statut défendable | Décision |
|---|---|---|
| Similarité électrique du modèle, préservation exacte des grandeurs finales | Démontrée et vérifiée numériquement dans le simulateur archivé, domaine explicite | Conserver ; falsifier systématiquement les candidats non invariants par variations matérielles |
| Quotient (K/(w P_el), P_J/P_el, Q̇/P_el) | Équivalence nécessaire et suffisante des tuples sous la famille de similarité | Conserver ; pas équivalence des systèmes complets |
| Ouvert réalisable et impossible F analytique non identique | Démontré mathématiquement, simulations de qualification indépendantes | Conserver comme limite des recherches universelles dans les coordonnées choisies ; ne pas étendre à toute forme de relation |
| Ordre signé phase-aligné–K en quasi stationnarité | Observation conditionnelle très forte, réfutée comme loi exacte | Approfondir sur des systèmes dont les paramètres structurels diffèrent, sans recaler d'abord un exposant |
| K≈affine en Re/Im b | Approximation du corpus ; échec physique sous similarité et repos | Conserver dans patrimoine, suspendre généralisation |
| Régression symbolique tension/courant/b | Réfutée sous transformation moteur, partiellement classique | Suspendre forme absolue ; chercher relations invariantes conditionnelles |
| Rotation et |b| | Observation confondue par l'âge de l'arrêt, contre-exemples | Ne pas présenter comme loi |
| H complexe et énergie sur excursion | Borne mathématique et condition nécessaire; données ne qualifient pas mécanisme de couplage | Conserver diagnostic, rejeter interprétation automatique d'hystérésis physique |
| CCA et composantes latentes multivariées | Six transferts insuffisants, inversions de signe | Suspendre la variante testée, préserver les candidats non qualifiés |
| B_dev en réponse à une perturbation et gain | Candidat d'ordre fortement conditionnel ; 18 échecs au stress | Conserver comme candidat de diagnostic, comparer aux méthodes classiques avant nouvelle expérience |

Les valeurs expérimentales de ce document sont **résultats computationnels**. Les seules démonstrations sont les propositions qui découlent explicitement des hypothèses de modèle, de l'analyse mathématique ou des définitions. Les observations de campagnes et les résultats statistiques n'ont ni la force d'une loi ni celle d'une causalité établie.

**Priorité recommandée** : si une recherche ultérieure est engagée, fixer les conditions de possibilité et le système de référence (structure, interne, environnement, causal et observable) avant le choix de la relation à chercher. Chercher d'abord des régions réellement admissibles, des ordres ou bornes stables sous transformations de matière et de matériel, à horizon déclaré, puis comparer à des données issues d'un moteur ou d'une instrumentation indépendante. Ne pas perfectionner les coefficients du simulateur en les supposant physiques. Le programme peut retenir une relation conditionnelle, mais le seul fait d'écrire une grandeur classique avec β ne constitue pas un gain de connaissance. L'originalité de la méthode de qualification est potentielle et la nouveauté scientifique mondiale n'est pas établie.

## 6. Patrimoine et reproductibilité

Le fichier source fusionné et le code stabilisé sont identifiés par leurs SHA ; les archives utilisateur restent la source des observations fusionnées. Les scripts, journaux d'exécution, données dérivées, figures, partitions et manifestes des sous-dossiers sont les artefacts de cette investigation. Les commandes de reproduction sont dans chaque rapport. Les gros fichiers sont conservés lossless, ou reconstruisibles explicitement depuis les indices et la source immuable ; voir manifestes respectifs. Les logs peuvent avoir leurs chemins d'environnement anonymisés sans retirer d'erreurs ou modifier les résultats. Le notebook de lecture permet de vérifier les synthèses et parcourir les figures. Les simulations et calculs synthétiques sont distingués des données d'origine.

Les principales références internationales sont liées dans chacun des six rapports, dont Buckingham (similarité dimensionnelle), Kalman et Willems (observation et description de systèmes ouverts), et les travaux sur la corrélation canonique et l'analyse temporelle cités dans les études correspondantes. Aucune publication externe n'a été soumise, aucune théorie ni branche historique écrasée.
