# Reproduction autonome
Python 3 standard (3.10+) et Node.js 20+, aucun paquet externe ni connexion requise. Depuis le dossier `laboratoires/recherche-B/dot/` :
```sh
python3 run_all.py
```
La commande exécute les trois moteurs, compare aux résultats bruts enregistrés, puis rejoue l'audit transversal et vérifie sa sortie. Résultats en répertoire temporaire ; aucun écrasement de fichier historique. Différences de métadonnées d'environnement Python seules tolérées ; une différence de données ou de verdict échoue. Exécution réellement réalisée sur Node v24.24.0, Python 3.12.16 Linux x86_64 ; les trois bruts et contrôle transversal sont byte-identiques au résultat versionné. Voir [résultat](../validation/reexecution-native.json).
Commandes séparées :
```sh
python3 B1-possibilites-futures/rail.py > /tmp/rail-B.json
node B3-preservation-restauration/b3.mjs > /tmp/restauration-B.json
node B4-predictibilite-information/b4.mjs > /tmp/prediction-B.json
python3 validation/controle.py /tmp/rail-B.json /tmp/restauration-B.json /tmp/prediction-B.json
```
Les générateurs, hypothèses et paramètres sont dans les sources et bruts. B2 partage le moteur B1. Aucune prétention de temps matériel ou de calibration physique. Le dossier donne les données à confronter aux autres IA : mêmes actions, ressources, fonction-cible, tolérances, observables et quantificateurs, comparer à contrat équivalent.
