# Rapport expérimental — campagne 001
Direction scientifique : Ir Gilbert BEMWIZ

Exécution effective : qualification puis pilote A–F, 10 configurations × 6 robots. Les 15 tests ont réussi et les 60 CSV ont passé les vérifications de finitude, bornes de la source, temps et bilan énergétique. 108 060 lignes, 49 colonnes par fichier (voir dictionnaire pour le nombre exact). La répétition E01/F01 est exacte octet à octet pour chaque robot. Short et Long sont identiques dans chacune des dix configurations.

## Série E01 : ville dynamique (horizon 180 s)

|Robot|Arrivée (s)|Distance (m)|Énergie nette prélevée (J)|Température maximale (K)|
|---|---:|---:|---:|---:|
|Short|110.70|108.324|2942.37|303.92|
|Long|110.70|108.324|2942.37|303.92|
|Safe|121.88|108.327|2887.99|303.93|
|Erratique|Non atteinte|143.097|6814.54|314.52|
|Explorer|110.70|108.324|2942.37|303.92|
|JERPAT-9|95.70|108.416|2820.74|303.15|

À l’horizon de 180 s, 57 trajectoires sur 60 ont atteint le but (répétitions incluses, donc non statistiquement indépendantes). Les trois non-arrivées sont conservées. Dans E01, Explorer et Short suivent exactement la même trajectoire malgré leurs règles différentes. La consommation nette ne mesure pas l’énergie du calcul. Les différences sont des observations conditionnelles à cette architecture et non des lois générales ni des comparaisons de qualité des algorithmes.

## Qualification
Le résidu énergétique maximal toutes séries est de 5,5123e-8 J. Le test de convergence sur un témoin compare des pas de 0,02 et 0,01 s sur 100 s (voir qualification.json pour valeurs finales). L’audit n’établit pas l’exactitude physique d’un vrai robot. Les arrêts aux intersections, le modèle de traction approché, la source idéale et l’absence de transitoires inductifs sont les principales limitations. La série F est un pilote reproductible, pas une validation statistique générale.

## Décision
Conserver toutes les données et différer les ajustements statistiques, les hypothèses et les relations entre grandeurs. Aucun modèle d’information énergétique ni nouvelle grandeur n’a été introduit. Aucun dépôt GitHub n’est modifié dans cette exécution.