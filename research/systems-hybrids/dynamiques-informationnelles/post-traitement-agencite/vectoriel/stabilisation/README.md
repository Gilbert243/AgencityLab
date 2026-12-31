# Stabilisation numérique — campagnes 001 et 002
Direction scientifique : Ir Gilbert BEMWIZ — 31 décembre 2026.

Le registre par axes et le précédent registre vectoriel restent intacts. Aucune modification des définitions, des paramètres, de l'échantillonnage ou du choix de la position vectorielle. La CRM vectorielle précédemment documentée reste une convention opérationnelle ; aucune qualification théorique supplémentaire n'est revendiquée.

## Calcul
Les décimales des coordonnées des CSV sont importées comme chaînes puis représentées exactement par des entiers sur une grille décimale commune à chaque trajectoire. L'origine est soustraite exactement pour les différences, sans modifier les coordonnées enregistrées. Les numérateurs des mêmes stencils de X et A et le centrage des mêmes blocs CRM (n*x - somme(x), facteur n annulé dans la corrélation) sont calculés avec des entiers Python de précision arbitraire. Les produits scalaires, normes, divisions et logarithmes sont évalués en numpy.longdouble. J emploie log1p((D-S)/(e+S)), algébriquement identique à ln((e+D)/(e+S)). Aref=L0=1 m, tau=1 s, mu=12 kg, E0=0,5 J/kg, Pc=6 W, w=2,5 s. Aucun seuil ajouté à M, O, S ou U ; aucune mesure n'est filtrée ou lissée. Les grandeurs dérivées sont sérialisées en float64 après le calcul ; les coordonnées sont conservées sous forme des chaînes originales.

## Vérification de sensibilité
- Translation exacte de l'entrée décimale de +100 m et +10^9 m sur les trois axes : les positions relatives exactes sont vérifiées sur toutes les trajectoires, le pipeline complet sur chaque Short.
- Translation +100 m réalisée en float64 puis réencodée en décimal : perturbation des données distincte du simple changement de repère.
- Arrondi contrôlé des entrées à 10^-10 m (au plus proche, égalité vers le pair) : perte volontaire d'information, uniquement pour le diagnostic.
- Comparaison au précédent calcul vectoriel ; les anciens b par axes sont également conservés. Les écarts sont des modules de différences complexes, pas des différences de modules.

Les 72 trajectoires représentent 194472 instants, dont 191424 à historique CRM complet. Les moyennes pondérées et maximums des écarts sont dans manifest.json, la ventilation par trajectoire dans comparaison.csv. La fenêtre et les paramètres sont inchangés. La sensibilité à un arrondi véritable ne peut pas être supprimée sans hypothèses supplémentaires sur les données. Lorsque S est très faible, U=(M+iO)/S peut être sensible à de petites perturbations. Exemple vérifié indépendamment : B01 Safe, t=65,7 s, M=-1,7977895646060024e-17 et O=-3,688571448819545e-19 obtenus par covariance entière exacte puis division décimale à 65 chiffres ; b a un module d'environ 1,95749 W·nat. Le précédent calcul donne zéro à cet instant. Les petites quantités issues des décimales archivées ne constituent pas une mesure physique de même précision. Ne pas conclure à une relation physique sur cette base.

## Reproduction
Python 3.10+, numpy, pandas, matplotlib. La précision effective de longdouble dépend de la plateforme ; elle est déclarée dans le manifeste.
```sh
python calcul_stable.py --c001 campagne001_complete.zip --c002 campagne002_complete.zip --previous agencite_vectorielle_resultats.zip --out resultats_stables
```
Le notebook reprend les mêmes fonctions et a été contrôlé syntaxiquement. Il n'a pas été exécuté sous un noyau Jupyter ; le script est l'exécution de référence. Les résultats CSV, une trajectoire par fichier, incluent les valeurs précédentes et les écarts pour les trois diagnostics. Les tests synthétiques et les empreintes SHA256 sont enregistrés.
