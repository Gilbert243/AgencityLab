# Reproduction
Exécuter depuis ce dossier avec Node.js (BigInt natif). Les trois scripts d'origine/coordination ne requièrent aucune dépendance. 
- `node ../../calculs/slabs.mjs` : exécuté dans V8 directement à partir du fichier historique, sortie comparative identique. Source conservée dans [calculs/slabs.mjs](../../calculs/slabs.mjs), [ancien résultat](../../calculs/slabs.json).
- `node seuil-tolerance.mjs` : vérifications rationnelles entières du seuil continu à T≤64, sorties dans seuil-tolerance.json.
- `node seuil-grille.mjs` : vérifications exactes du témoin commun et des bornes du suffixe au seuil de grille à T≤64. Sortie dans seuil-grille.json.
Les tests ont effectivement été exécutés par le coordinateur dans le moteur JS V8 hébergé, sans Node local, version détaillée non accessible. Ces commandes Node reproduisent les mêmes opérations, sans prétendre qu'elles ont été exécutées avec Node. Les contrôles analytiques prouvent le résultat général. Aucun temps de CPU, consommation matérielle ou mesure physique allégués. 

- `node controle-portee.mjs` : reproduction coordinateur des vérifications D et B (signes, relaxation de grille et une violation tolérée), résultats dans controle-portee.json.

- `node controle-agent-A.mjs` : code original transmis par A, réexécuté par le coordinateur (coins, témoins, séparation hors boîte, relaxation). Sortie exacte jointe.
