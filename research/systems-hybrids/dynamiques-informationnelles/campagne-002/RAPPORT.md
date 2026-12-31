# Campagne 002 — Rapport expérimental
Direction scientifique : Ir Gilbert BEMWIZ — 31 décembre 2026.

## Configuration et volume
Une ville de 360 × 360 m (441 intersections, 758 tronçons, 63 feux et 44 routes à fermeture périodique), altitude −0,56 à 12,17 m. 70 véhicules mobiles prescrits, deux réalisations de trafic, six robots par réalisation, une heure physique par robot, 86 412 lignes de 64 colonnes (5 530 368 cellules, pas toutes des grandeurs). 864 000 pas d’intégration au total pour les robots observés. Missions cycliques identiques, atteintes à des instants différents.

## Résultats descriptifs
Total : 54.896 km, 105 destinations, 446 épisodes de contact (témoins inclus). Consommations nettes issues du réservoir, non coût total du système élargi. Moyennes des deux graines :

| Robot | Distance (km) | Destinations | Contacts | Batterie nette (kJ) | Pic thermique (K) |
|---|---:|---:|---:|---:|---:|
| Short | 4.517 | 9.5 | 36.5 | 100.38 | 339.53 |
| Long | 4.517 | 9.5 | 36.5 | 100.38 | 339.53 |
| Safe | 4.135 | 8.0 | 41.0 | 99.52 | 340.19 |
| Erratique | 4.255 | 6.5 | 39.0 | 104.32 | 340.58 |
| Explorer | 4.568 | 8.0 | 37.5 | 115.12 | 343.18 |
| JERPAT-9 | 5.456 | 11.0 | 32.5 | 131.39 | 344.55 |

## Vérifications
Qualification : 13/13. Contrôles sur fichiers : 64/64. Résidu maximal absolu du bilan sur les observations : 2.058e-07 J. Short et Long identiques octet par octet dans chaque réalisation. Les données brutes et événements ne sont pas sélectionnés selon leur intérêt.

## Observations sans conclusion théorique
JERPAT-9 atteint 11 destinations dans chaque réalisation, mais consomme davantage en valeur absolue. Erratique et Explorer varient selon le trafic. Safe n’a pas systématiquement moins de contacts que Short : sa politique d’anticipation ne garantit pas l’évitement dans ce modèle. Ces observations ne sont pas comparaisons à service réalisé égal. Des mouvements réverses et des dépassements de consigne peuvent survenir à la suite des perturbations.

## Réserves
Le trafic est prescrit, sans rétroaction ; les robots suivent un graphe à voies géométriquement confondues, et le contact réduit n’impose pas la non-pénétration. Les épisodes ne sont pas des collisions routières qualifiées. L’énergie transférée par les obstacles a une source externe, comptée au bilan du robot, pas au bilan de la ville. Le moteur CC est quasi-statique, sans modèle physique du calcul. La qualification à court horizon et les deux graines ne justifient aucune conclusion universelle. Voir README.md pour contrat, équations et limitations.

Les deux GIF sont des reconstitutions des CSV/NPZ, l’un de la ville entière et l’autre d’une approche enregistrée autour de t=192,5 s (Short, graine 901). Échantillonnage des images : 240 images de l’heure, zoom à 0,5 s. Le rendu n’est pas une nouvelle simulation.
