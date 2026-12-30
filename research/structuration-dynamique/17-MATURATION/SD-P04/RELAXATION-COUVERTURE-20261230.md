# SD-P04 — Relaxation globale et couverture minimale d'entrée

**Statut :** contre-exemple analytique/computationnel spécialisé; comparaison documentaire; aucune mesure colloïdale reproduite et aucune revendication de nouveauté internationale. Base : `b761d4b1f838ceebd7ed82b0c88c6d5d95d193ef` (programme), portefeuille `45e375bf8e70cbd8ed96d4d68313f47fe4b6be7a`. Cette note ne remplace ni les travaux P01 sur la description entrée-sortie ni les autres maturation P04.

## Question discriminante

Heuthe, Seemann, Tovey et Bechinger, *Reservoir computing from collective dynamics of active colloidal oscillators*, Communications AI & Computing 1:6, publié le 23 juillet 2026, [DOI](https://doi.org/10.1038/s44488-026-00001-3), [prépublication v1](https://arxiv.org/html/2601.05767v1). La question P04 n'est pas de redémontrer que des interactions hydrodynamiques peuvent permettre d'injecter le signal dans moins de particules. Elle est de savoir si deux configurations de mécanismes différents (espacement L, amortissement Γ), ayant le même temps de relaxation mesuré, donnent la même couverture minimale d'injection pour un service de prévision fixé et une histoire externe comparable.

La figure 2e mesure un temps de relaxation à partir d'une sollicitation des cibles et de l'ajustement exponentiel de la variance glissante de la vitesse moyenne. Cette mesure dépend du protocole de perturbation et de l'observable; elle n'est pas une mesure générale de l'ensemble des mémoires ou de la distribution des temps caractéristiques. Les figures 2f–g présentent MC et NL de simulations en fonction de L et Γ. La figure 3g de la prépublication croise L et fraction entraînée, pour N=10 états temporels d'entrée; elle associe des interactions fortes à une moindre couverture (environ 20 %). La figure S3a comporte un essai expérimental de couverture. Le manuscrit v1 juxtapose une expression de prévision à un pas dans le texte et dix pas en légende; les protocoles et horizons exacts doivent être confirmés dans les fichiers d'évaluation avant toute réanalyse. Les extraits éditeur consultés ne suffisent pas à résoudre cette discordance. Je n'ai pas trouvé dans les figures examinées une comparaison L×Γ×couverture à relaxation appariée.

La fraction représente les oscillateurs dont la **cible est modulée par le signal**; les autres oscillateurs restent actifs et le dispositif met en jeu un suivi et une rétroaction laser externes. Une couverture réduite ne mesure donc pas l'énergie physique, le coût total des actionneurs, le travail, la puissance, ni la capacité interne de structurer sa dynamique seule. Le système étudié comprend à tout le moins le réseau colloïdal, le dispositif de rétroaction et la distribution de l'entrée. L'article transforme les trajectoires en vecteurs de caractéristiques, puis entraîne un readout ridge sur les premiers 80 % et évalue les 20 % restants; il ne faut pas transposer ses scores hors de cette convention.

### Audit des sources

- Article et prépublication : texte et figures pertinents de la prépublication lus via HTML, métadonnées du journal et extraits de la version publiée consultés (pas un téléchargement de toutes les annexes).
- Données auteurs [Zenodo DOI version citée par l'article](https://doi.org/10.5281/zenodo.17913226); [record v2](https://zenodo.org/records/18174968). Métadonnées indexées : readme.txt 2,1 kB, plot_figures.zip 54,4 kB, data_evaluation_python.zip 27,8 kB, simulations.zip 11,0 kB, sim_data.zip 308,2 MB, données expérimentales 1,9 GB. Le GET de l'API et les quatre GET des fichiers README (versions 17913226 et 18174968), plotting et évaluateur Python (v2) ont tous retourné HTTP 403 dans l'environnement utilisé. Aucun contenu interne ni hash recalculé, aucun téléchargement volumineux. Un accès modeste aux petits fichiers serait préférable à un téléchargement en bloc. Le croisement proposé n'est ni confirmé ni réfuté dans le dispositif réel.

## Contre-exemple abstrait : même relaxation collective, service différent

On considère un système de deux états discrets, linéaire, stable. Il ne représente ni les équations hydrodynamiques ni l'expérience colloïdale. Il isole la relation entre mesure d'un régime, géométrie d'injection, distribution d'une information et performance d'une prévision.

Soient ρ=0,8; c∈[0;0,4]; A(c) = [[ρ-c,c],[c,ρ-c]]. Le système en prévision est x_t=A(c)x_{t−1}+m u_t, avec masque m∈{0,1}²; les deux observations sont z_t=x_t+ε_t. Le signal externe u_t=φu_{t−1}+ξ_t, φ=0,8, est gaussien stationnaire, centré, de variance unitaire (innovations indépendantes de variance 1−φ²). ε_t est indépendant du signal, centré et de covariance σ²I, σ=0,8. Tous les paramètres d'observation, la loi de l'histoire de l'entrée, le pas de prévision h=1 et la classe de readout linéaire sur les deux observations restent identiques pour tous les c et m. Chaque nœud entraîné reçoit la même amplitude u_t : la somme des amplitudes injectées diffère selon m; ce n'est pas un bilan d'énergie. Aucun historique direct u_t n'est donné au readout.

**Mesure de relaxation :** en régime de perturbation libre, x_0=(1,1), sans bruit de mesure, la moyenne observée vaut ρ^t quel que soit c, et même les deux états coïncident à tout t. Le temps de relaxation commun est −1/ln ρ≈4,4814 pas; l'autre mode λ_−=ρ−2c varie. Il s'agit d'une mesure idéalisée; le protocole réel Heuthe utilise une variance glissante, pas cette moyenne de deux états. Le résultat vaut également pour le carré de cette moyenne, qui décroît exactement en ρ^(2t) quel que soit c.

**Service défini :** prédire u_(t+h) à partir de z_t par minimisation en population de l'erreur quadratique. Soit C=Cov(z_t), d=Cov(z_t,u_(t+h)). La NRMSE optimale (Var(u)=1) vérifie e²=1−dᵀC⁻¹d. C est strictement définie positive par σ²>0. La couverture minimale f_min(c;ε) est le minimum de ||m||₀/2 parmi les quatre masques tels que e(c,m)≤ε. Quand aucun nœud n'est entraîné, e=1. La symétrie des deux nœuds rend équivalents les deux masques unitaires.

**Calcul fermé :** si w_k=A^k m, alors d=Σ_(k≥0) w_k φ^(h+k) et C=σ² I+Σ_(k,l≥0) w_k w_lᵀ φ^|k−l|. Dans la décomposition orthogonale en modes λ_+=ρ et λ_−=ρ−2c, le noyau de double somme pour deux valeurs propres λ,μ vaut

R(λ,μ) = [1/(1−λφ)+1/(1−μφ)−1]/(1−λμ).

Cette identité découle de la séparation k=l, k>l, k<l. La convergence absolue est assurée puisque |λ|,|μ|≤0,8. Le code calcule indépendamment les séries directes et leurs formes fermées.

### Résultats effectivement calculés

| c | e, une entrée | e, deux entrées | f_min pour e≤0,79 |
|---:|---:|---:|---:|
| 0 | 0,792807 | 0,787008 | 1 |
| 0,1 | 0,753524 | 0,787008 | 0,5 |
| 0,2 | 0,746715 | 0,787008 | 0,5 |
| 0,3 | 0,750091 | 0,787008 | 0,5 |
| 0,4 | 0,756156 | 0,787008 | 0,5 |

15 couples mécanisme/masque non nuls, calculés pour 256 puis 384 termes; écart maximal observé 0 en double précision sur ces valeurs. Vérification par forme fermée indépendante : différence maximale 1,399×10⁻¹⁴. Source exécutable JS et sortie JSON dans ce dossier. Exécuté en JavaScript V8 avec la source enregistrée, pas dans Node.js ni sur des observations physiques.

Le seuil 0,79 a été choisi après inspection des valeurs pour exhiber l'existence d'un seuil discriminant. Ce n'est pas une estimation statistique ni un seuil préenregistré. Tout seuil de [0,78700770; 0,79280689[ produit la séparation c=0 et c=0,2. Les deux entrées excitent seulement le mode commun; une entrée excite aussi le mode différentiel, utile pour une estimation distribuée avec bruit. Ajouter de l'injection n'est pas nécessairement monotone lorsque le masque modifie les caractéristiques selon une nouvelle géométrie. Ce phénomène particulier n'affirme pas la non-monotonie quand l'ancien flux d'observation reste disponible après ajout d'une capacité.

Le résultat montre qu'une mesure collective de relaxation inchangée ne suffit pas **en général** pour déterminer une couverture minimale à erreur fixée. Les deux systèmes ont la même dynamique pour la perturbation de qualification, mais pas pour l'exploitation des informations exogènes. Ce qui change est la structure des réponses, non une nouvelle grandeur universelle.

### Antériorité et portée

Le noyau est l'estimation linéaire quadratique et la décomposition modale, fondements classiques (N. Wiener, 1949, *Extrapolation, Interpolation, and Smoothing of Stationary Time Series*, [notice de l'éditeur MIT Press](https://mitpress.mit.edu/9780262230025/extrapolation-interpolation-and-smoothing-of-stationary-time-series/); notice/présentation consultée, pas l'ouvrage intégral). Le calcul n'établit pas une loi nouvelle. Les travaux historiques P01 expliquent déjà que des spectres ou descriptions réduites ne suffisent pas à fixer un comportement entrée-sortie. Ici, l'objet spécialisé est le lien avec le seuil de couverture sur tâche de prévision, et non une nouvelle preuve générale de P01.

Limites : optimum de population (pas de readout appris sur échantillon fini), filtre linéaire stationnaire, bruit de mesure indépendant fixé, pas de coûts d'acquisition, pas de dynamique active, aucun budget énergétique égalisé. La preuve est un contre-exemple structurel, ne permet pas une prédiction quantitative du réservoir réel, ne dit rien sur l'universalité d'une agencité scalaire.

## Suite motivée et conditionnelle

1. Identifier dans les petits fichiers le plan des acquisitions, les couples L/Γ, les graines, positions/masques, amplitudes, états temporels d'entrée, cibles et horizons. Vérifier si le croisement relaxation×couverture existe réellement. Sinon, déclarer le test externe non identifiable sur données publiées.
2. S'il existe, définir indépendamment un horizon, une NRMSE admissible et une marge d'équivalence de relaxation fondée sur la variabilité de mesure. Appariement par intervalles d'incertitude, mêmes historiques, géométrie/seed et puissance de calcul du readout; les masques d'une condition doivent couvrir les mêmes possibilités de sélection. Comparez la couverture minimale empirique avec intervalles d'incertitude, et non la meilleure réalisation sélectionnée après coup.
3. Un résultat de transfert conditionnel serait utile pour déterminer quand une simple mesure physique peut prédire un besoin informationnel sans requalifier tout le dispositif. Un échec de transfert quantifierait la nécessité de mesures spécifiques à la géométrie d'injection. En aucun cas la couverture ne constitue à elle seule une mesure énergétique. Toute expérience ultérieure exige les coûts de fonctionnement de la rétroaction et des capteurs si l'énergie figure dans l'affirmation.

**Verdict de phase :** relation générale scalaire réfutée dans un contrat abstrait élémentaire; comparaison colloïdale encore bloquée par l'accès aux petits fichiers et l'incertitude sur les données croisées; aucune découverte internationale qualifiée. Ne pas ouvrir de campagne volumineuse pour remédier à cette absence d'identifiabilité.

## Addendum de vérification documentaire — version finale, 30 décembre 2026

La version publiée intégrale est accessible par [PubMed Central, PMC13446078](https://pmc.ncbi.nlm.nih.gov/articles/PMC13446078/). Les légendes finales de Fig. 3d et 3g précisent toutes deux une prévision Mackey–Glass à dix pas (N=10), tandis que Fig. 3c compare les horizons 1 et 10. Le texte final indique Fig. S3c pour la couverture expérimentale et S3a pour la variation du nombre de canaux; la mention S3a de couverture issue de la prépublication doit être lue dans son contexte de version. Fig. 2e porte sur la relaxation après déplacement collectif, extraite de la décroissance de la variance glissante de vitesse scalaire moyenne; Fig. 3g varie L et la fraction, pas un croisement publié complet L×Γ×fraction. Cette lecture complète la qualification documentaire mais ne fournit ni données brutes réanalysées, ni appariement de relaxation, ni bilan d'énergie. L'accès aux scripts et données reste non attesté.
