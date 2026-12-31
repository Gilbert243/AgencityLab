# Relations mixtes entre grandeurs classiques et agencitiques — investigation 03

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** 1 janvier 2027. Rapport de recherche computationnelle, non évalué par les pairs. Aucun changement des équations de la théorie.

## Verdict

Trois résultats, de nature distincte :

1. **Contrainte mixte bidirectionnelle démontrée**, dans le contrat mécanique discret déjà utilisé : la connaissance conjointe de β, Θ, d'un état cinétique et d'une puissance résultante compatible contraint une corrélation classique entre historiques de position et de vitesse. Dans l'autre sens, cette corrélation et les grandeurs agencitiques bornent les états cinétiques et les puissances possibles. Vérification sur 146 182 observations admissibles. C'est une conséquence géométrique exacte des définitions, pas une loi physique indépendante ni une découverte de la positivité des matrices de Gram. Son intérêt éventuel est la réduction explicite de descriptions et le contrôle de cohérence.
2. **Impossibilité conditionnelle d'une compensation affine** : les historiques énergétiques scalaires identiques de l'expérience précédente ne permettent pas, en général, de compenser simultanément les trois bilans agencitiques intégrés par une même fonction de ces historiques. Rang numérique 3 dans 12 configurations sur 13. Cela ne réfute pas les invariants mixtes non linéaires, ni l'existence d'une autre loi sous d'autres hypothèses.
3. **Échec de la qualification prédictive forte** : ajouter β et Θ à un état physique ne produit aucun avantage robuste répondant aux critères fixés face aux représentations temporelles classiques de même dimension. 38 trajectoires distinctes, 2 040 840 prédictions hors groupes d'entraînement ; 0 des 12 évaluations agrégées satisfait les critères. Ne pas présenter un faible gain isolé comme une contribution fondamentale.

Aucune nouvelle loi universelle, aucune conservation générale de l'agencité, aucune originalité internationale substantielle établie. La première piste mérite une confrontation métrologique ; conserver la deuxième comme résultat négatif ; suspendre la troisième dans les conditions actuelles.

## 1. Continuité, données et méthode

Référence immuable : [f08096e](https://github.com/Gilbert243/AgencityLab/commit/f08096e29bbcd81ae3e41d33fa20b18cb631e557). Relire le [rapport précédent](../analyse-compositions-physiques-02/RAPPORT.md), les [calculs stabilisés](../stabilisation/calcul_stable.py), les campagnes 001/002 et les deux volumes de la théorie (30 avril 2026), en particulier le volume avancé (§§3.4, 4.1, 5, 11.3, 12.1–12.2). Le passage au CRM vectoriel est la convention opérationnelle des campagnes, non une prescription universelle du livre. Paramètres inchangés : Pc=6 W, τ=1 s, fenêtre w=2,5 s, Aref=1 m. Masse lue dans les données. Le flux complexe est b=Pcβ. Θ est l'orientation structurelle, distincte de arg(b) quand le contraste est négatif.

Entrée fusionnée 194 472×112, SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`, reconstruite antérieurement à partir des archives des deux campagnes ; ne pas confondre les 72 trajectoires brutes et les 38 trajectoires distinctes. Le fichier de déduplication archivé (SHA256 `b480c41b8139e57292bbddd019fb6136298b020213e2b327cc6cf669c8f2ffef`) reste le référentiel. Le script stable a le SHA256 `193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688`. Les 65 trajectoires de l'expérience contrôlée précédente sont réutilisées, non simulées de nouveau.

Questions discriminantes : une relation exacte impose-t-elle des états autrement admissibles à être exclus ? Les historiques scalaires peuvent-ils compenser les bilans complexes ? La représentation agencitique améliore-t-elle concrètement la description prospective à budget de caractéristiques égal ? Les relations doivent être dimensionnellement cohérentes, non circulaires quant à leur prétention, réutilisables hors des partitions de découverte. Pression, volume, quantité de matière, champs locaux et exergie complète ne sont pas mesurés dans le corpus : aucun chiffre inventé. Les cibles électriques et thermiques réellement présentes sont exploitées. Les résultats sont computationnels, sans expérience matérielle nouvelle.

## 2. Une région admissible mixte (démonstration)

Soient x, y, z les vecteurs aplatis des blocs centrés respectivement de position récente, position antérieure et vitesse antérieure, tous non nuls, avec produit scalaire du CRM vectoriel archivé. Notons ρ=corr(y,z), M=corr(x,y), O=corr(x,z), S=√(M²+O²)>0 ; M=S cos Θ, O=S sin Θ. Ces auxiliaires servent uniquement à la démonstration. La matrice de Gram des trois vecteurs normalisés est positive semi-définie ; son déterminant donne

```text
1 − ρ² − S²(1 − ρ sin(2Θ)) ≥ 0.
```

Les deux correlations individuelles appartiennent à [−1,1]. Pour |ρ|<1 et S>0,

```text
s_square = 1 / max(|cos Θ|, |sin Θ|)
s_max = min(s_square, sqrt((1−ρ²)/(1−ρ sin(2Θ)))).
```

Aux rangs dégénérés, utiliser directement le déterminant et les contraintes individuelles ; le programme utilise une borne carrée conservatrice pour 231 diagnostics proches du rang dégénéré, sans appliquer cette tolérance à la théorie. La condition de phase Im(β exp(−iΘ))=0 et le contraste signé j=Re(β exp(−iΘ))=Re((b/Pc)exp(−iΘ)) résultent de la définition, non d'une découverte.

Soient Kc l'énergie cinétique de translation de la vitesse centrée et PΔ la variation de l'énergie cinétique des deux intervalles adjacents divisée par leur durée. Pour les mêmes positions et différences discrètes, m étant la masse,

```text
d = sqrt(2 τ² Kc/(m Aref²) + (τ³ PΔ/(m Aref²))²)
s* = (e+d) exp(−j) − e
0 < s* ≤ s_max
L = max(0,e(exp(j)−1))
U = (e+s_max)exp(j)−e
L ≤ d ≤ U.
```

d est sans dimension, les coefficients de Kc et PΔ ont respectivement les dimensions inverses d'un joule et d'un watt. L'égalité s* provient du contraste logarithmique stabilisé. L'ensemble admissible est une couronne tronquée dans les coordonnées normalisées √Kc et PΔ ; notamment, lorsque U≥0 et la région est réalisable,

```text
|PΔ| ≤ m Aref²/τ³ × sqrt(U² − 2τ²Kc/(m Aref²)).
```

La borne inférieure est analogue avec L et un radicand tronqué à zéro. Cette puissance résultante n'est pas la puissance du moteur, ni la puissance électrique. Une quantité du simulateur portant un nom similaire n'est pas automatiquement la même observable.

**Sens inverse**, sans observer le bloc classique y,z intégralement : si d, β, Θ sont connus et cohérents, poser c=s*² sin(2Θ)/2, R=√(1−s*²+c²). En complétant le carré du déterminant, on obtient

```text
ρ ∈ [c−R,c+R] ∩ [−1,1].
```

Sous les contraintes individuelles, cette condition est nécessaire et suffisante pour la réalisation par trois vecteurs abstraits (Gram PSD), mais **pas** pour l'existence d'une trajectoire dérivable physiquement admissible. Exemple abstrait exclu : Θ=π/4, S=1, j=0,2, ρ=−0,8, déterminant −1,44 ; les bornes individuelles passeraient. Voir [contre-exemple](resultats/contre_exemple_abstrait.json).

### Vérification effective et intérêt

- Rejeu de b sur 72 trajectoires : écart maximal 0. 191 352 points à histoire intérieure ; 146 182 points aux trois blocs non nuls et direction définie, 145 951 rangs réguliers.
- Identité discrète d : écart 1,73×10⁻¹⁸ ; inverse de S : 1,08×10⁻¹⁸. Déterminant minimal −1,19×10⁻¹⁸ (arrondi). Écart de contrainte normalisée de puissance au carré 1,39×10⁻¹⁷. La racine carrée près de zéro amplifie l'arrondi à 1,73×10⁻⁸ W ; le premier seuil absolu de 10⁻⁸ W a été corrigé en vérification de la contrainte au carré, pas en modification des équations.
- Largeur médiane de d : 1,453858 avec contraste signé seul ; 1,302665 en ajoutant Θ ; 1,302663 avec Θ et ρ. Réduction médiane relative 11,07 %, principalement due à la phase ; l'ajout de ρ à Θ est marginal en médiane (0,0051 %). Enveloppe médiane avec module seul, sans signe : 1,857314 (ce n'est pas nécessairement un intervalle entièrement admissible). Borne supérieure moyenne de |PΔ| : 4,692 W contre 11,060 W avec contraste seul et cap √2, soit −57,6 %.
- Dans le sens inverse, la largeur médiane de l'intervalle de ρ est **0,026367** contre 2 sans information ; 126 710 points ont une largeur <0,5, 84 371 <0,1. P90 1,041593. Milieu de l'intervalle : MAE 0,089709 contre 0,718986 pour la prédiction constante zéro. Il s'agit d'une reconstruction contemporaine conditionnelle, non d'une prévision indépendante.
- 54 568 contrastes négatifs : substituer arg(b) à Θ produit 11 300 fausses incompatibilités. La distinction est nécessaire.

[Statistiques](resultats/synthese.csv) · [contrôles par trajectoire](resultats/verification_trajectoires.csv) · [inverse](resultats/inverse_classique.csv) · [manifeste](resultats/manifest_contraintes.json).

![Contraintes mixtes](resultats/01_contrainte_mixte.png)

### Stress et limites

Des perturbations indépendantes uniformément bornées de d, j et Θ, 3 répétitions chacune à ε=10⁻⁶, 10⁻³, 10⁻², 5×10⁻², ont été exécutées. Les contraintes prises au point deviennent incompatibles en moyenne pour 36 024, 44 681, 59 755 et 67 937 observations respectivement. Une enveloppe conservative (monotonie de l'inverse S, bornes de sin/cos, produits et rayon maximal) conserve la vraie corrélation dans les 12 répétitions, mais sa largeur médiane passe de 0,026367 à 0,026676, 0,170855, 0,528674 et 1,161298. Ce n'est pas une calibration instrumentale ; les erreurs sont illustratives.

Remplacer Kc/PΔ exacts par l'énergie cinétique translationnelle instantanée du simulateur et sa dérivée numérique donne 59 421/146 182 incompatibilités, dont 18 031 hors domaine. Ce résultat négatif interdit de prétendre à une loi entre n'importe quelles mesures classiques et b. Une qualification physique exige des mesures synchronisées, le même opérateur temporel et des incertitudes mesurées. Ne pas privilégier la forme agencitique si une représentation de Gram classique a coût et interprétabilité équivalents.

![Stress numérique](resultats/03_robustesse.png)

## 3. Compensation, invariance : une impossibilité affine

Les cinq orientations de chaque configuration de l'expérience contrôlée précédente ont les mêmes historiques scalaires échantillonnés d'énergie, puissance, travail, chaleur, dissipation et entropie (vérification exacte des données archivées). Appelons H cet historique déclaré, et I=(Re ∫b dt, Im ∫b dt, ∫|b| dt)/(Pc T). Une compensation affine de la forme

```text
C = c1 I1 + c2 I2 + c3 I3 + F(H)
```

avec coefficients non tous nuls (même s'ils sont choisis selon H, donc constants à l'intérieur d'un groupe) ne peut être invariante entre les cinq trajectoires si la matrice A de leurs quatre différences à une référence a rang 3. Pour ||c||₂=1, ||Ac||₂≥σ_min(A), donc au moins une des quatre différences a amplitude ≥σ_min(A)/2. Ce raisonnement est exact ; les rangs des exemples sont qualifiés **numériquement**, non démontrés analytiquement.

Résultats : 12/13 groupes ont rang 3 à tolérance 10⁻¹⁰, plus petite σ3 non nulle 0,00945356. À dt=0,0125 s : σ=(0,399684 ; 0,088883 ; 0,042974), donc une différence d'au moins 0,0214868 normalisée, soit **2,5784 J·nat** pour une combinaison unitaire des intégrales originales. La plus petite valeur singulière se maintient sur quatre résolutions (0,0469 → 0,04297) ; la période de 5 s possède un rang 2, et non 3. Le constat exclut la classe affine universelle considérée pour ces historiques, pas d'autres ensembles d'observables, les compensations non linéaires ni une conservation dans un régime spécialisé. Il prolonge sans répéter l'expérience de 65 trajectoires.

[Valeurs singulières](resultats/rang_compensation.csv) · [déterminants](resultats/determinants_compensation.csv) · [manifeste](resultats/manifest_compensation.json).

![Rangs de compensation](resultats/02_compensation.png)

## 4. Substitution et prévision de phénomènes physiques : confrontation à la réduction classique

Question : b/β/Θ apportent-ils une compression utile de l'histoire pour prévoir un phénomène physique, et non pour prédire b ? Pour H historique complet et P état classique, la détermination de Z=(β,Θ) depuis H implique I(Y;H,Z|P)=I(Y;H|P). Aucun supplément d'information par définition ; seul un avantage de représentation à budget limité serait possible.

38 trajectoires dédupliquées, pas commun 0,5 s ; 12 positions de t−5,5 à t suffisent au calcul causal de β à t−0,5. 114 vérifications locales : écart β=0 ; invariance translations/rotations-réflexions orthogonales à 8,57×10⁻²⁰. 8 094 instants espacés de 5 s ; 16 188 lignes pour horizons 5/10 s. Les cibles sont postérieures à t : énergie électrique nette, variation d'énergie interne thermique, récupération >1 J, contact (campagne 002 seulement). Les fenêtres de cible à 10 s se chevauchent mais aucune trajectoire n'est partagée entre apprentissage et test ; les points d'une trajectoire ne sont pas des répétitions indépendantes.

Socle P : 22 variables physiques instantanées, 12 différences de stocks/flux antérieurs. Comparateurs sur le même support temporel : quatre caractéristiques classiques (longueur, déplacement, RMS accélération, cosinus virage), ACP de dimension 4 d'une matrice de Gram à 78 coordonnées (ajustée exclusivement sur l'entraînement), 12 descripteurs tensoriels, 36 coordonnées brutes relatives, Gram complet, Gram+agencité. Les quatre caractéristiques agencitiques sont Re β, Im β, cos Θ, sin Θ ; b/Pc est exactement β, ne pas le dupliquer. Apprentissage Ridge/logistique et gradient boosting histogramme réglages fixes. 10 partitions par groupes à horizon 5 s (5 principales, 5 transferts campagne/robot) ; 4 principales à 10 s, modèle non linéaire ; contact exploratoire sur deux graines seulement. MAE pour les quantités continues, score de Brier pour événements. Aucun réglage sur les groupes tests.

Critère fort fixé : gain médian ≥10 % face aux deux représentations compactes classiques, gain simultané dans au moins 75 % des partitions principales (≥4 partitions), aucune perte >5 % face aux deux et au Gram complet. Ce critère n'est pas une loi universelle mais une barre de décision utile.

| Cible, 5 s, non linéaire, groupes principaux | Gain contre 4 classiques | Gain contre ACP4 | Gain contre Gram complet |
|---|---:|---:|---:|
| Énergie nette | −1,58 % | −3,42 % | −2,38 % |
| Énergie thermique | −2,68 % | −1,87 % | −0,20 % |
| Récupération | −0,83 % | −1,62 % | −0,98 % |
| Contact (exploratoire) | +0,64 % | −0,22 % | −1,46 % |

Gains médians relatifs par partition, positif = erreur inférieure. Transfert robot/campagne non linéaire à 5 s : dégradations face à l'ACP4 sur énergie nette −3,73 %, thermique −3,12 %, récupération −9,03 %. À 10 s l'énergie gagne +2,66 % face à ACP4, mais −0,44 % face aux quatre classiques ; aucun résultat robuste. Ajouter les quatre caractéristiques agencitiques au Gram complet améliore modestement la cible thermique sur les cinq partitions principales (+1,30 % médian), mais pas en transfert (−1,29 %). Aucun avantage substantiel n'est établi.

[780 métriques](resultats/metriques.csv) · [comparaisons](resultats/comparaison_embeddings.csv) · [synthèse](resultats/synthese_embeddings.csv) · [critère explicite](resultats/critere_utilite.csv) · [support causal](resultats/verification_support.csv). 2 040 840 prédictions brutes conservées, vérification indépendante du réagrégateur MAE/Brier (écart maximal 9,09×10⁻¹³) : 0/12 évaluations franchissent le critère fort.

![Comparaisons prédictives](resultats/04_utilite_prediction.png)

![Comparaisons au socle physique](resultats/05_comparaison_classique.png)

## 5. Antériorités, utilité, décisions

- Le résultat 1 combine le CRM existant, une identité cinétique discrète et la théorie classique des matrices de corrélation. Antériorités de méthode : P. J. Rousseeuw & G. Molenberghs (1993), *Transformation of non positive semidefinite correlation matrices*, [DOI](https://doi.org/10.1080/03610928308831068) ; H. Joe (2006), *Generating random correlation matrices based on partial correlations*, [DOI](https://doi.org/10.1016/J.JMVA.2005.05.010). La région admissible écrite directement avec β, Θ, Kc et PΔ est une conséquence spécifique à la convention étudiée ; aucune priorité internationale affirmée. Avant : on savait borner les corrélations et calculer b ; après : une région explicite permet une vérification croisée de cohérence et un encadrement inverse. Sans elle, on perd cette formulation commode, pas une loi physique fondamentale.
- Le résultat 2 est un test d'identifiabilité par familles d'observations et algèbre linéaire classique. Sa valeur est de préciser une impossibilité pour le corpus et la classe affine annoncée, au-delà du précédent contre-exemple univarié. Sans lui, on garderait une hypothèse affine infalsifiée plus générale que les contre-exemples antérieurs ; aucune impossibilité non linéaire démontrée.
- Le résultat 3 est comparé à la compression ACP (H. Hotelling, *Analysis of a complex of statistical variables into principal components*, [DOI](https://doi.org/10.1037/h0071325)), aux reconstructions temporelles (T. Sauer, J. A. Yorke, M. Casdagli, *Embedology*, [article](https://math.gmu.edu/~tsauer/pre/embedology.pdf)), à l'identification modale (P. J. Schmid, *Dynamic mode decomposition of numerical and experimental data*, [DOI](https://doi.org/10.1017/S0022112010001217), DMD non exécutée ici), et au traitement de l'information (Y. Polyanskiy & Y. Wu, *Information Theory: From Coding to Learning*, [texte des auteurs](https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf)). Les théorèmes de plongement génériques ne garantissent pas la reconstruction d'un système particulier ; la comparaison à des méthodes d'identification plus larges n'est pas close. Sans le résultat négatif, on risquerait de confondre une représentation calculable avec une amélioration prédictive démontrée.

Décisions : **conserver** la contrainte mixte et son inverse comme identité/borne conditionnelle ; **poursuivre uniquement** si une expérience discriminante avec observables réellement indépendantes du calcul de β, et un objectif de diagnostic précis, démontre un avantage face à Gram ou l'identification classique (aucune expérience matérielle commandée). **Conserver comme résultat négatif** l'exclusion affine sur les 12 configurations ; ne pas chercher des milliers de compensations sans motivation. **Suspendre** la prédiction supplémentaire sur ces campagnes (les critères échouent). Ni conservation universelle, ni substitution générale, ni seuil de transition original établis. Lois d'échelle sous d'autres masses, matériaux, régimes, température et champs restent ouvertes faute de mesures ou d'expérience discriminante suffisante ; pas d'affirmation de généralisation. La nouvelle investigation n'a pas changé τ, w, Aref, Pc, ni introduit certains états physiques absents.

## 6. Reproductibilité et patrimoine

Les scripts versionnés sont ceux exécutés. [Notebook de lecture et reproduction](analyse_relations_mixtes.ipynb) ; [versions Python](requirements-execution.txt). Depuis ce dossier, avec le parquet fusionné de SHA256 vérifié (voir source de construction et archives au rapport précédent) :

```bash
export SOURCE=/chemin/observations_fusionnees.parquet
export MPLCONFIGDIR=/tmp/agencity-mpl
python contraintes_mixtes.py --source "$SOURCE" --out reproduction
python compensation_affine.py --out reproduction
python prediction_physique.py --source "$SOURCE" --out reproduction
python stress_contraintes.py --source "$SOURCE" --out reproduction
python empaqueter.py --out reproduction --backup reproduction_unsplit
python verifier.py --out reproduction
python figures_prediction.py --out reproduction
```

Les tables Parquet sont découpées uniquement pour le transport GitHub ; 12 originaux, 43 parties, 1 326 557 lignes concernées, égalité exacte des DataFrames avant/après découpage. [Index et SHA256 des parties](resultats/packaging_parts.json). Lire les fichiers d'un même préfixe par ordre lexicographique sans ajouter les originaux non découpés. La vérification finale lit 146 182 lignes de contraintes et 16 188 lignes de caractéristiques, contrôle les contraintes et réagrège toutes les prédictions. [Vérification finale](resultats/verification_finale.json) · [SHA256 du patrimoine](MANIFEST.sha256). Résultats bruts, programmes, figures, échecs et journaux d'exécution sont conservés ; aucune donnée ou théorie historique modifiée et aucune revendication expérimentale matérielle. Les valeurs simulées restent des valeurs simulées.
