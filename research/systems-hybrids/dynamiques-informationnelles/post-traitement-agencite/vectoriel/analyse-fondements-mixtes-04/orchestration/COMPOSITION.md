# Composition et changement de frontière : quand l'agencité collective peut-elle être calculée à partir de grandeurs locales ?

Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab. Étude expérimentale computationnelle dans le référentiel du 1 janvier 2027.

## Interrogation et maturation

Soupçons S09 (capacités collectives), S15/S29 (frontière et échelle) et stratégies ST03/ST04/ST06/ST07/ST12 du programme [structuration dynamique](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique). Revenir à la notion de composition : si deux dynamiques sont observées séparément, peut-on reconstruire la grandeur collective sans revoir leur histoire ? Le volume avancé §§3.2.1, 12.1.4 définit une somme extensive de flux scalarisés, et §18 réaffirme que la fonctionnelle n'est pas additive sous addition des observables. La convention CRM vectoriel des campagnes, elle, utilise le produit scalaire des coordonnées concaténées. Deux objets distincts, même si leurs noms sont proches. Il faut éviter de confondre addition de flux définis pour des sous-systèmes indépendants et application de la fonctionnelle à une observation jointe. Ne pas corriger la théorie pour faire disparaître cette distinction.

## Résultat exact : composition mixte sous un contrat commun

Considérons un espace de configuration comme somme orthogonale de sous-espaces, mêmes τ, w, Aref, cadence et masse de référence m par coordonnée ; chacun possède βᵢ, Θᵢ, un indicateur de direction définie, son énergie cinétique centrée Kᵢ et sa puissance résultante Pᵢ selon les opérateurs discrets archivés. Pour la composante i, désignons les normes au carré des blocs centrés de position récente, position antérieure et vitesse antérieure par Fᵢ, Gᵢ, Hᵢ (acquises avec une même normalisation à travers toutes les composantes). La lecture P comme différence d´énergies des intervalles exige un instant intérieur. L’identité de composition algébrique vaut aussi aux bords pour les opérateurs communs linéaires ; le rejeu comprend des points obtenus par la convention de différence unilatérale archivée (premier historique et dernier point). Dans ces cas P=m v_c·a_c, non une différence d’énergies d’intervalles inexistants. Les moments non normalisés du code utilisent les entiers et un facteur d’échelle décimale commun aux composantes ; les facteurs s’annulent dans les corrélations. Aucun résultat de métrologie aux bords n’est revendiqué.

L'étude 03 établit que, lorsque l'orientation est définie,
```text
dᵢ² = 2τ²Kᵢ/(m Aref²) + (τ³Pᵢ/(m Aref²))²
jᵢ = Re[βᵢ exp(-iΘᵢ)]
sᵢ = (e+dᵢ) exp(-jᵢ) - e
```
Pour une orientation non définie, sᵢ=0 (il ne faut pas inférer ce cas de β=0 seul). Les deux corrélations du CRM sont sᵢ cosΘᵢ et sᵢ sinΘᵢ. Par orthogonalité du produit scalaire dans la somme directe, 
```text
F=ΣFᵢ, G=ΣGᵢ, H=ΣHᵢ
C₁=Σ sqrt(FᵢGᵢ) sᵢ cosΘᵢ
C₂=Σ sqrt(FᵢHᵢ) sᵢ sinΘᵢ
K=ΣKᵢ, P=ΣPᵢ
M=C₁/sqrt(FG), O=C₂/sqrt(FH)
d² = 2τ²K/(m Aref²) + (τ³P/(m Aref²))²
s=sqrt(M²+O²)
β_joint = log[(e+d)/(e+s)] (M+iO)/s
b_joint = Pc β_joint
```
Denominateurs nuls : convention zéro du CRM, et direction absente si s=0. Le résultat montre une **loi conditionnelle de composition** entre grandeurs finales et cinq informations classiques par composante K,P,F,G,H. La statistique intermédiaire de sept scalaires (K,P,F,G,H,C₁,C₂) s'additionne de manière associative et commutative, d'où une reconstruction hiérarchique du CRM joint à un instant sans retransférer toutes les positions historiques. On peut la calculer plus directement à partir de moments classiques, sans passer par β/Θ : c'est important pour ne pas attribuer à ces derniers une information nouvelle ou un avantage non mesuré. La relation est exacte en arithmétique réelle, dépend de la convention d'observation et ne vaut pas pour une projection non orthogonale telle que centre de masse seul, ni pour des références incompatibles ; la masse égale et le choix de Pc ont été maintenus. Elle ne définit pas une nouvelle grandeur collective universelle.

## Expérience discriminante et qualification

Si βᵢ, Θᵢ, Kᵢ, Pᵢ suffisaient à composer, deux expériences ayant les mêmes valeurs locales devraient avoir le même b_joint. Nous avons fixé une suite de deux coordonnées mécaniques, toutes deux non nulles ; les blocs adjacents ont des zéros à l'interface qui permettent de multiplier seulement le bloc antérieur de la première coordonnée sans modifier ses corrélations normalisées locales ni ses dérivées à l'instant étudié. Coefficients 1,2,5,10,25,100 ; pas 0,25 s ; observation à 4,75 s. Modèle cinématique construit, compatible avec des forces externes prescrivant les trajectoires, non expérience de contacts réels ; l'histoire énergétique n'est pas prétendue identique. Voir [positions brutes](resultats/contre_exemple_trajectoires.csv) et [résultats](resultats/contre_exemple.csv).

Les flux individuels restent 0,543419−0,604380i et 0,070231+1,531138i W·nat, les Θ restent 2,303133 et −1,616632 rad, les K restent 0,000096 et 0,000864 J, P=0 pour les deux. Pourtant, b_joint passe de 0,326183+0,432626i à 0,386880−0,419634i W·nat (écart 0,854418 W·nat). C'est la différence de pondération par les dispersions anciennes, pas une création spontanée d'énergie. Ni la somme extensive ni sa normalisation à puissance totale identique ne reconstruisent la convention jointe en général. Une moyenne des flux ne suffit donc pas.

Rejeu de **36 paires virtuelles** formées à partir des 72 trajectoires des campagnes 001/002, 95 712 instants de fenêtres, mêmes références. Reconstruction à partir des descripteurs locaux comparée à l'appel direct du CRM sur les deux vecteurs concaténés : écart maximal 1,236×10⁻¹⁴ W·nat. Les deux contrats (sum et joint) donnent des écarts allant jusqu'à 12,0626 W·nat ; à puissance égale, comparaison du joint à la moyenne des deux flux d'écart maximal 9,5925 W·nat. La juxtaposition est virtuelle : ce test ne démontre aucune interaction réelle entre robots ni gain d'énergie. Les chiffres par paire, les paramètres, la source et son SHA256 sont conservés. Ce n'est pas une nouvelle mesure matérielle, mais une vérification de l'équation de composition et du contre-exemple.

![Composition](resultats/composition.png)

## Originalité, finalité, limites

Les moments et covariances composables existaient : Philippe Pébay, *Formulas for robust, one-pass parallel computation of covariances and arbitrary-order statistical moments* (2008), [source Sandia](https://www.sandia.gov/research/publications/details/formulas-for-robust-one-pass-parallel-computation-of-covariances-and-arbitr-2008-09-01/), et Tony F. Chan, Gene H. Golub, Randall J. LeVeque, 1983, [DOI](https://doi.org/10.1080/00031305.1983.10483115). La formule ici ne prétend pas découvrir le calcul parallèle des moments. Elle exprime précisément l'information classique manquante à une composition de grandeurs finales dans le CRM vectoriel des campagnes, et réconcilie deux notions de composition. Elle peut servir à des systèmes distribués et à vérifier la cohérence d'une mesure agrégée ; il reste à démontrer que cette méthode apporte un avantage par rapport à l'envoi direct des moments classiques, à coût et précision égaux. Une loi physique indépendante n'est pas démontrée, et l'originalité internationale de cette application particulière n'est pas établie.

Avant : les deux définitions et la composition des moments étaient connues. Après : relation mixte conditionnelle exacte et obstruction explicite à une fermeture par β/Θ et K/P locaux. Sans ce résultat : risque d'interpréter une différence entre agrégations comme émergence physique alors qu'elle peut provenir du changement de représentation. Conserver comme résultat de fondation, non comme une découverte physique majeure ; une expérience de groupe matériel est conditionnée à un besoin scientifique réel, avec observables et frontières propriétaires explicitement fixées.

Code [composition_vectorielle.py](composition_vectorielle.py), [manifest](resultats/manifest_composition.json), [vérifications](resultats/verification_paires.csv), [journal](execution_composition.log). Reproduction : python composition_vectorielle.py --source /chemin/observations_fusionnees.parquet --stable /chemin/stabilisation/calcul_stable.py --out reproduction.
