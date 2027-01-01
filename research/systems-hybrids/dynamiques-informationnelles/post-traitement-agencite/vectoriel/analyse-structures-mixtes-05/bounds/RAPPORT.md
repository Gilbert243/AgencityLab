# Qualification des relations ordinales, signes et changements de régime — agitation mécanique et cinétique

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab, 1 janvier 2027.

## Verdict

Une tendance robuste **conditionnelle** émerge entre deux valeurs finales de la théorie et une grandeur classique : dans des états de cinétique translationnelle observée presque constante, la projection signée du flux selon son orientation structurelle tend à croître avec l'énergie cinétique lorsqu'on compare des niveaux d'énergie suffisamment distincts. L'ordre est mieux transféré entre les deux campagnes que ne le sont les coefficients d'une équation approchée. Mais les contre-exemples sont réels même à cinétique exactement constante ; aucun signe, exposant de puissance ou ordre universel n'est démontré. Un second résultat négatif est important : une impression de relation entre le module de l'agencité et l'énergie cinétique rotationnelle disparaît en grande partie quand on contrôle le temps depuis l'arrêt de la translation.

L'ambition n'est pas de substituer une corrélation à une loi : les deux résultats configurent les **frontières de validité empiriques** de descriptions possibles.

## Données et contrat

Continuation directe de l'investigation 04 (ACP ordinaire et parcimonieuse, régression symbolique exploratoire). L'ancien candidat approximatif sur 10 s : K≈9,87974+11,02579 Re(b)+8,09289 Im(b), identifié depuis 002, est conservé comme projection ordinale de comparaison, sans réajustement. Son intercept non nul au repos, les changements de coefficients et les erreurs transférées sont déjà documentés : aucune répétition de ces ajustements n'est menée ici.

Source exacte : observations_fusionnees.parquet, SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`. Sélection dédupliquée **identique à l'investigation 04**, depuis son manifeste : 38 trajectoires (28 campagne 001 et 10 campagne 002). Cadence commune 0,5 s, support d'historique complet et dérivée centrée selon les indicateurs archivés : 81 710 observations et 5 358 fenêtres non recouvrantes dans leur échelle de 10/30 s. Le calcul des fenêtres utilise la cadence native avant agrégation. Les campagnes simulent le même matériel ; elles ne sont pas deux validations matérielles indépendantes. Le nombre de paires ci-dessous ne constitue pas un nombre d'observations indépendantes.

Grandeurs classiques **déjà observées dans le simulateur** : énergie cinétique translationnelle K et rotationnelle Kr, force moteur, couple, température, tension moteur, courant, puissances électrique, mécanique, Joule, roulement et flux thermique. Aucun modèle fictif de pression, champs ou données absentes. Ni position, ni vitesse, ni accélération, ni variables de construction X,A,M,O,D,S,J, ni paramètres réajustés, ni dérivation de position. Les informations de mode et temps depuis arrêt servent exclusivement à contrôler les régimes. K est l'énergie du moteur de simulation enregistrée, pas la cinétique centrée reconstruite du rapport 02.

Notons q = Re(β exp(−iΘ)) = Re((b/Pc) exp(−iΘ)), Pc=6 W. C'est une écriture des **grandeurs finales**, sans nouveau mesurande ni recalcul d'agencité ; elle conserve le signe perdu par |b|. Elle n'est définie ici que lorsque l'indicateur de direction structurelle est vrai. 6 906 points sans direction définie contribuent au module archivé mais pas à q. Les moyennes de q aux fenêtres requièrent une direction définie en tous les instants ; la couverture est enregistrée. Les ordres utilisent un support commun q défini, pour éviter de prétendre à une meilleure prédiction en excluant silencieusement les cas difficiles. L'unité de K est le joule ; K0=m Aref²/(2τ²)=6 J est un repère de normalisation aux seuls paramètres m=12 kg, Aref=1 m, τ=1 s inchangés. q et Δln(K/K0) sont sans dimension physique (nat est convention de comptage). 

Méthodologie historique : [structuration-dynamique 9791de6](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique) : D03 Planck (anomalies), D04 Einstein (interroger la suffisance de la description), D05 Bohr (séparer descriptions et domaines), D08 Prigogine (transitoire/état établi), D10 Poincaré (ordre et régimes), D11 Noether (chercher invariants), S01/S03/S06/S11, stratégies ST06/ST07/ST08/ST11/ST13/ST18. Le raisonnement consiste à remplacer la recherche d'une égalité globale par une interrogation sur **l'ordre, la perte d'information et le régime** ; les chiffres sont ensuite confrontés à des échantillons et contrôles définis, sans prétendre que les seuils choisis sont des lois.

## 1. Ordre cinétique robuste mais non universel

Définir un état proche de la cinétique stationnaire uniquement par un observable classique :
 
```text
max_{s∈[t−5s,t]} K(s) − min_{s∈[t−5s,t]} K(s) ≤ 0,06 J
K(t) ≥ 0,6 J.
```

Le gradient de position n'est pas utilisé ; ce filtre ne garantit ni accélération nulle ni trajectoire droite. Il retient 23 936 points, 2 066 en 001 et 21 870 en 002. Le seuil de 0,06 J (1% du repère K0), la durée 5 s, le minimum 0,6 J et les rapports de séparation sont des **conditions empiriques**, non déduites de la théorie et non extrapolées à d'autres masses. Lors d'une comparaison intra-trajectoire, avec les deux états admissibles, exiger K_high/K_low≥1,5. Cette séparation évite de confondre la monotonie robuste de niveaux distincts avec les fluctuations de sortie à K quasi égal. Au plus 250 points régulièrement distribués par groupe ; trois phases déterministes de sous-échantillonnage ; aucune sélection de robot sur le signe.

| Campagne (phase 0) | Trajectoires ayant ≥10 paires admissibles | Paires | Ordre strict q_high>q_low | Pire fraction de groupe |
|---|---:|---:|---:|---:|
| 001 | 15/28 | 31 475 | 100 % | 100 % |
| 002 | 10/10 | 158 600 | 99,864 % (215 violations) | 99,414 % |

Les 13 trajectoires 001 sans diversité suffisante de plateaux ne constituent pas des succès. Les groupes 002 ont une médiane de concordance 99,988 %. Les trois phases de sélection 002 donnent respectivement 215/158600, 254/155947 et 371/158267 inversions ou égalités non conformes — résultats supérieurs à 99,76 % mais pas un ordre strict universel. Les résultats 001 restent 31 475/31 475. À rapport minimal 1,10, 002 a 1 735–2 396 violations ; à rapport 2, 1–99 ; à rapport 3, 0–42 selon phase. Resserrer la variation cinétique à 0,006 J ou la relâcher à 0,6 J conserve une tendance forte, pas une loi : à rapport 1,5 et phase 0, 001 a 0/18628 et 43/45487 violations, 002 216/147536 et 273/160808.

Le **module seul** n'a pas cet ordre : 0 % des 31 475 paires 001 donnent |b|_high>|b|_low, et 56,38 % en 002. La composante réelle et la projection fixe du candidat 04 se comportent toutefois presque aussi bien que q (projection04 : 100 % et 99,813 %). Il ne serait donc pas exact de revendiquer un gain exclusif de Θ. Pour 001, les niveaux cinétiques sont étroitement associés à quelques plateaux de conduite ; pour 002, ils couvrent davantage de niveaux. La tendance retrouvée peut découler des régimes programmés et des dépendances de construction du flux. Elle est néanmoins plus informative que déclarer une équivalence linéaire universelle.

**Échelle** : tester une éventuelle loi exp(q)∝(K/K0)^α par le quotient direct α=Δq/Δln(K/K0), sans ajustement de fonction ni coefficients appris. Médianes des trajectoires qualifiées, rapport≥1,5, phase 0 :

- 001 : médiane 0,131051, intervalle des médianes 0,056291–0,131054.
- 002 : médiane 0,146560, intervalle 0,140593–0,189363.

Les plages de médianes sont disjointes. Un exposant unique **ne se transfère pas** dans ce contrat. Les seuils changent aussi les distributions de pentes. Conserver une information ordinale, non un nombre physique universel.

![Ordre et pentes conditionnelles](ordre_echelle.png)

[Scalings par groupe](steady_scaling_by_group.csv) · [Trois phases et seuils](steady_scaling_summary.csv) · [Toutes inversions du test principal q](steady_scaling_counterexamples.csv).

## 2. Frontière de signe : transfert, réfutation à K identique et repos

Question distincte : le signe de q suffit-il à distinguer un niveau de cinétique observée ? Aucune régression de grandeur n'est ajustée. Sur les points de cinétique presque stationnaire, on cherche une coupure K sur la campagne d'apprentissage exclusivement, par erreur de signe moyenne à poids égaux de trajectoire. Si deux classes sont séparées, on retient le milieu du fossé.

| Apprentissage | Coupure K | Erreur apprentissage équilibrée | Erreur autre campagne équilibrée | Erreur autre campagne, points | Pire groupe transfert |
|---|---:|---:|---:|---:|---:|
| 001 | 9,164086 J | 0 % | 0,4704 % | 0,4801 % | 0,9017 % |
| 002 | 9,056651 J | 0,4615 % | 0 % | 0 % | 0 % |

001 présente un véritable fossé d'échantillonnage entre la plus grande cinétique négative 6,615 J et plus petite positive 11,713 J : sa coupure ne prouve pas l'absence de valeur possible entre ces limites. Le seuil descriptif fixe 9 J donne 0/2066 violations 001 et 103/21870 en 002 (0,471 %). **Ce seuil n'est pas une constante de la théorie.** Quand on inclut tous les régimes, la faiblesse ressort : 001 avec K≤6 J, 295/2259 directions définies présentent un signe autre que négatif ; 002 2254/22165. À K≥12 J, 32/24383 états définis 002 ne sont pas positifs (1/3782 même dans le régime quasi stationnaire). La campagne 001 ne comporte aucun support à K≥12 J. Ne pas utiliser K observé comme substitut automatique de K centré des relations analytiques précédentes. Les tableaux des contraintes unilatérales apprises à erreur moyenne 1 % montrent également l'asymétrie des couvertures, l'absence de règle parfois et les échecs de transfert (par exemple seuil négatif 001 au point quasi stationnaire mal transférable : 34,1% d'erreurs).

**Réfutation déterminante de la loi de signe seule :** 106 paires intra-trajectoire, réparties dans les dix trajectoires 002, avec deux états admissibles, |q|>.01, valeurs opposées et écart K≤10⁻⁵ J ; **105 égalités exactes des valeurs K enregistrées** (lecture CSV round-trip). Ce ne sont pas 105 observations indépendantes : certaines utilisent un état de référence commun. Exemple Explorer, graine 901, même K=4,860000 J et même P_roulement=2,592 W : t=1145 s, q=−0,102125 ; t=2498,5 s, q=+0,182813. Les deux K sont presque constants sur le passé de 5 s. Leur température, courant et puissance moteur diffèrent ; aucun énoncé ne peut assimiler cet exemple à une égalité de *tous* les états physiques. Il suffit toutefois à réfuter une détermination générale du signe par K seul, même stationnaire au sens choisi. Les 106 témoins avec grandeurs classiques et instants sont conservés, sans inventer de phénomène de position absent de l'analyse.

Enfin, dans 5 174 états après 5 s de K≈0, la direction q est indéfinie pour 5 169 ; elle est définie dans cinq cas de 002. Les valeurs non nulles ne reçoivent pas d'explication spéculative ; absence de cinétique enregistrée ne constitue pas une preuve d'une position rigoureusement constante dans le modèle de simulation. Absence de direction n'est ni q=0 ni capacité nulle.

![Signes et ordre au niveau temporel](ordre_et_signes.png)

[Signes et classes K](sign_bins.csv) · [Échecs par trajectoire](sign_trajectory.csv) · [Calibrations unilatérales](transfer_thresholds.csv) · [Seuil appris depuis l'autre campagne](steady_cut_transfer.csv) · [106 témoins](same_K_opposite_sign.csv) · [Contre-exemples aux seuils de référence](sign_counterexamples.csv.gz).

## 3. Au-delà de K : relation apparente avec rotation, moteur et thermie

Dans l'ensemble des 38 trajectoires, les corrélations de rang intratrajectoire à support commun montrent une amélioration de la projection du candidat 04 quand on moyenne temporellement. À 10 s, τ de Kendall médian entre K moyen et projection04=0,644 (13 groupes évaluables 001) /0,807 (10 groupes 002) ; au point 0,148 (28 groupes)/0,569 (10 groupes). Pour le module 10 s : −0,378 / +0,339. Pour le comparateur classique P_roul, 0,788/0,445 aux 10 s et 0,955/0,642 au point. Aucune domination universelle du descripteur agencitique n'est établie ; au point, P_roul est un meilleur comparateur ordinal dans le modèle. La moyenne 30 s a peu de fenêtres évaluables par groupe 001 et ne constitue pas une validation homogène.

Les autres cibles classiques : rotation Kr, norme de couple moteur, norme de puissance électrique/mécanique, pertes Joule, température et chaleur, évaluées au point et aux fenêtres, en globale et par régime. Les résultats sont conservés intégralement. Le plus intéressant, en apparence, est le classement de l'énergie rotationnelle par |b| : au point, τ positif dans les 38 trajectoires (médianes 0,277 /0,186). Les autres associations avec flux électriques ou thermiques sont faibles et/ou hétérogènes ; aucun ordre général n'émerge. Exemple τ de |b| sur pertes Joule au point : 0,051 / −0,0004 ; à 10 s 0,289 /0,280, sans preuve causale ni supériorité sur grandeurs classiques. Il s'agit de classements, pas de reconstruction d'une quantité énergétique.

Cette relation apparente avec rotation mérite une confrontation physique : dans **les données présentes**, tous les 3 029 états Kr≥0,01 J se trouvent lorsque la cinétique translationnelle K=0, mode turn. Il s'agit donc notamment d'oppositions entre une rotation qui suit fréquemment un arrêt et une longue attente. Contrôler le temps écoulé depuis l'entrée dans un segment contigu de K≤10⁻⁸ J (calcul depuis la cadence native de K, non depuis position). Pour chaque trajectoire, ne comparer que les états K≈0 ; AUC = proportion de paires où la grandeur comparatrice est plus grande à Kr≥0,01 J, demi-poids aux égalités. Puis comparer séparément dans les tranches d'âge 0–0,5 s, 0,5–1, 1–1,5, 1,5–2, 2–2,5, 2,5–3, 3–4, 4–5, 5–7,5, 7,5–10, >10 s. Agrégation égale des strates éligibles dans chaque groupe, puis médiane des groupes. Aucun test de significativité ne suppose les paires indépendantes.

| Grandeur | 001 (28 groupes) | 002 (10 groupes) |
|---|---:|---:|
| |b|, K=0, sans contrôle âge | 0,982 | 0,880 |
| |b|, K=0, âge conditionné | 0,527 | 0,592 |
| |couple moteur|, âge conditionné | 1,000 | 0,915 |
| |puissance mécanique|, âge conditionné | 1,000 | 0,835 |

Le gain brut disparaît largement en confrontant les âges comparables. Les mesures classiques de rotation demeurent plus informatives. **62 états réellement rotatifs ont b=0** (10 en 001, 52 en 002), jusqu'à Kr=0,612300 J, ce qui exclut une borne universelle |b|>0 induite par Kr>0 pour l'agencité mécanique calculée à partir de position. La valeur nulle n'autorise aucune conclusion sur un autre substrat ou une agencité rotationnelle qui n'est pas calculée. Le résultat confirme l'importance du régime et des observables, pas la réfutation d'une théorie multisubstrat.

![Confusion d'âge depuis l'arrêt](rotation_confondue.png)

[Indicateurs ordonnés par trajectoire](ordinal_by_group.csv.gz) · [Synthèse](ordinal_summary.csv) · [Âge depuis arrêt](rest_age.csv) · [Comparaison AUC](rest_conditional_auc_summary.csv) · [62 cas rotation avec flux nul](zero_b_rotating.csv) · [Données des 10 750 points à K≈0](rest_points.csv.gz).

## 4. Originalité, utilité et suite

Les outils sont classiques : M. G. Kendall, [A new measure of rank correlation (1938)](https://doi.org/10.1093/biomet/30.1-2.81) ; H. B. Mann et D. R. Whitney, [On a test of whether one of two random variables is stochastically larger than the other (1947)](https://doi.org/10.1214/aoms/1177730491) ; E. H. Simpson, [The interpretation of interaction in contingency tables (1951)](https://doi.org/10.1111/j.2517-6161.1951.tb00088.x). Le contrôle de stratification n'est donc pas une nouvelle loi. Les sources internationales justifient les méthodes ; elles ne qualifient pas une priorité de l'application agencitique. Le précédent calcul analytique avec cinétique centrée et puissance résultante ne s'applique pas directement à la cinétique mesurée du moteur de simulation.

- **Avant** : les campagnes suggéraient des quasi-équivalences cinétiques à coefficients variables selon le corpus. La théorie et ses dépendances rendaient le signe et le module potentiellement distincts.
- **Après** : l'ordre conditionnel entre niveaux cinétiques suffisamment éloignés reste fortement transférable, contrairement à la constante d'échelle ; la détermination universelle du signe est réfutée par des états identiques en K. La relation apparente entre module et rotation est largement attribuable à la chronologie du protocole.
- **Sans le résultat** : il resterait facile de choisir arbitrairement une équation rapprochée, d'interpréter son signe comme un régime physique obligatoire et de prendre la mémoire d'un arrêt pour une mesure de rotation. La relation ordinale peut servir de contrôle de cohérence pour simulations de même matériel/régime, non remplacer une mesure.

Décision : retenir l'ordre comme piste empirique spécialisée, rejeter l'exposant universel et la loi de signe absolue, écarter le module comme proxy fiable de rotation dans ce protocole. Ne pas universaliser les seuils de 5 s, 0,06 J, 0,6 J, 1,5 et 9 J. Pour continuer, il faut un plan prospectif de régimes contrôlés, varier indépendamment masse, lois de conduite, puissance de maintien, orientation et temps d'arrêt, sans modifier les paramètres afin de favoriser un résultat ; comparer à des observables classiques de même coût. Aucune mesure matérielle nouvelle ni priorité internationale n'est revendiquée. 

## 5. Reproduction, conservation

Scripts exécutés : `ordinal_bounds.py`, `conditional_turn.py`, `steady_sign_witnesses.py`, `steady_scaling.py`, `figures.py`. Les lignes brutes de la sélection commune sont conservées dans 13 parties binaires de taille maximale 800 000 octets, à reconstituer **par concaténation ordonnée** en un fichier gzip, SHA256 `108fa441194179fd3e69383415a0c213d6e6883358ab4c44b95515fc848503c9`. La concaténation exacte a été vérifiée avant suppression de la copie redondante. `ordinal_by_group.csv.gz` est simplement la version gzip sans perte du tableau de 17 058 métriques. Voir [packaging.json](packaging.json) et [manifest.json](manifest.json). Les autres fichiers sont directement lisibles.

```bash
python ordinal_bounds.py --source /chemin/observations_fusionnees.parquet --prior /chemin/investigation04 --out reproduction
python conditional_turn.py --source /chemin/observations_fusionnees.parquet --prior /chemin/investigation04 --out reproduction
python steady_sign_witnesses.py --out reproduction
python steady_scaling.py --out reproduction
```

Pour relire les données existantes sans relancer les calculs, concaténer `cat points_selected.csv.gz.part* > points_selected.csv.gz` dans une copie de travail, décompresser le tableur ordonné si nécessaire. Les figures ont été construites à partir des tables réellement calculées. Les journaux conservent des avertissements de médiane de groupes sans orientation définie ; ceux-ci signifient absence de support (NaN), pas un résultat zéro. Les programmes n'ont ni recalculé l'agencité, ni modifié les archives. 
