# Exécution, preuves et conditions de reproduction

Sept programmes exécutés par leurs auteurs, puis **rejoués indépendamment par le coordinateur** le 1er janvier 2027 sur l'environnement de calcul. Les sorties du rejeu sont identiques octet par octet aux sept résultats JSON fournis. Les trois contre-expertises ont examiné analytiquement les hypothèses, preuves et témoins ; elles ne sont pas de nouvelles expériences matérielles.

| Dossier | Commande (depuis le dossier) | Périmètre |
|---|---|---|
| lot1 | python verify.py | 455 lois rationnelles, 169 marges, témoin thermique |
| lot2 | python verify.py | 686 contrôles rationnels, témoin dimensionné |
| lot3 | python verify.py | 36 paires de permutations, exemples symboliques et gardes |
| lot4 | python verify.py /chemin/observations_fusionnees.parquet | 194 472 lignes, 146 620 sélectionnées ; résidus, branches et conditionnement |
| lot5 | python verify.py | 1 200 vérifications spectrales exactes, trajectoire et bilan symboliques |
| lot6 | python verify.py | 511 graphes, 2 044 critères, 17 839 forêts, 17 mixtures, 2 canaux |
| root | python verification.py | 455 cas linéaires, rangs, supports, coûts, discrimination et contre-exemples |

Sur la même version des bibliothèques et du jeu de données, rediriger stdout vers un fichier temporaire, puis le comparer au JSON du dossier (resultats.json, sauf lot5/results.json). Versions du rejeu : NumPy 2.3.5, pandas 2.2.3, PyArrow 25.0.1, SymPy 1.14.0. Les calculs rationnels/symboliques et les échantillons informatiques ne sont ni autant d'expériences indépendantes ni des tests matériels. Les cas prospectifs des autres territoires sont particularisés dans les rapports, non présentés comme des mesures.

## Provenance des données historiques

Le jeu d'entrée est conservé dans le patrimoine existant, non dupliqué : archive analyse_conjointe_campagnes_001_002.zip, membre resultats/observations_fusionnees.parquet, SHA256 6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2. Voir la section « Reproduction » du [rapport 02](https://github.com/Gilbert243/AgencityLab/blob/f08096e29bbcd81ae3e41d33fa20b18cb631e557/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-compositions-physiques-02/RAPPORT.md) qui documente les archives, leurs empreintes et le pipeline. Les équations historiques de 11 sont référencées au volume avancé et au programme vectoriel canonique. Les 420 lignes quasi singulières n'ont pas été supprimées des données ; le code retourne leur nombre et les conditions d'abstention numérique. Aucun changement des données sources ou de l'historique théorique.

Les empreintes SHA256 couvrent tous les fichiers de la campagne hors manifeste lui-même. Les données sont lues uniquement ; aucun nouvel enregistrement sensible ni ressource de production n'est utilisé.
