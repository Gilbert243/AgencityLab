# Contre-vérification instrumentale du coordinateur
Les trois moteurs ont été téléchargés par Git blob et SHA source recalculés, transférés dans un environnement vierge de projet. Node et Python natifs. Les trois résultats bruts ont été comparés exactement; ils correspondent à leurs SHA Git. Les tests indépendants internes des agents sont ainsi reproduits, mais les moteurs ne sont pas pour autant des mesures indépendantes du monde réel.
En supplément, [controle.py](controle.py) vérifie 1 005 relations de cohérence : sets avant/après, fonction présente coût nul, perte/ouverture et variations de coût, restauration exacte implique restauration fonctionnelle, même fonction et futures différentes, coût borné, distinctions probabilistes, coûts minimaux et implication budget, 301 statuts causaux vs enum, observation admissible, garantie→offline, prédictions par groupes (YES/NO/UNKNOWN) et union pré-engagement. Un premier passage du vérificateur a rencontré un champ prédiction nul pour observation inadmissible : le contrôleur a été corrigé pour traiter explicitement l'absence de prédiction, pas pour éliminer un résultat adverse. Le second a contrôlé 1 005 assertions, zéro divergence. Cette correction concerne l'instrument de contrôle, pas le moteur B4 ni sa sortie.
B2 a dû corriger l'horizon du contrôle « temporaire » de 3 à 4 (deux attentes+deux déplacements) puis réexécuter tout. Cette erreur est consignée, pas dissimulée. Les instruments permettent de détecter de tels défauts de contrat. 
Aucune mesure réelle, aucune revendication de découverte. Les comparaisons d'oracles partagent le contrat de fonction, et un accord sur sorties de modèle ne démontre pas qu'elles décrivent la réalité. Les tableaux ci-dessous illustrent le coût de garder un domaine de possibilités, sans déduire une statistique empirique.
 
| Témoin préétabli | Observation |
|---|---|
| B1 position A0 → autre A2 | même service présent, 2 vs 3 fonctions à horizon 1 |
| B2 verrou permanent | conserve B mais A,C,D perdues à horizon 3 |
| B3 perte A, autre voie | service restauré à coût abstrait 4 sans config initiale |
| B4 demande connue et mesure coarse vs fine | sans observation fine pas garantie ; fine garantie réalisable à coût d'observation 2 |
| B4 demande inconnue, clé unique | chaque monde/demande faisable hors ligne, aucune politique causale commune même information globale |
