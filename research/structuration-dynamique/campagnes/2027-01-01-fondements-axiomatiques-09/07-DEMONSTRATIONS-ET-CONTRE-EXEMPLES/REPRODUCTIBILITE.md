# Vérifications effectuées et modalités de reproduction

Les preuves analytiques sont dans chacun des carnets de construction. Les scripts vérifient des identités et contre-modèles synthétiques, non des données expérimentales.

Rejeu de la coordination depuis le présent dossier de campagne (Python 3, SymPy pour identités/rangs ; Node.js pour le témoin M09) :

| Script | Résultat réellement constaté |
|---|---|
| `node 07-DEMONSTRATIONS-ET-CONTRE-EXEMPLES/verify_mecanique.js` | 1 000 contrôles, 0 écarts >1e-12, erreur max 3,16e-16 ; 1,25 m/1,41 m. |
| `python 06-CONSTRUCTIONS-ISSUES-DES-FONDEMENTS/verify_02_thermodynamique.py` | 27 648 cas de coupe (5288 faisables), 768 cas de flux signés (352 faisables), 61 témoins rationnels ; JSON identique à la remise indépendante. |
| `python 06-CONSTRUCTIONS-ISSUES-DES-FONDEMENTS/verify_em09.py` | 4 identités symboliques, 808 contrôles rationnels, chaleur 3/4 et 15/16 ; JSON identique. |
| `python 06-CONSTRUCTIONS-ISSUES-DES-FONDEMENTS/04-05-verify.py` | 8 couples α/T, quadratures 20 000/40 000 ; écart max 1,699e-8 ; JSON identique. |
| `python 06-CONSTRUCTIONS-ISSUES-DES-FONDEMENTS/07-preuves/verify.py` | 4096 graphes; 460 énergétiquement compatibles et 1905 entropiquement compatibles (comptages séparés) ; JSON identique. |
| `python 07-DEMONSTRATIONS-ET-CONTRE-EXEMPLES/verify_transversale.py` | 2048 + 512 contrôles exacts ; JSON identique. |
| `python 07-DEMONSTRATIONS-ET-CONTRE-EXEMPLES/verify_root.py` | 729 cartes observation/transformation et 729 paires de familles ; 127 matrices d'incidence, 63 identifiables et 64 ambiguës ; toutes assertions satisfaites. |
| `python 08-CONFRONTATIONS/verify_04_thermo_ressources.py` | Fraction exacte et 1001 points illustratifs, JSON identique. |
| `python 07-DEMONSTRATIONS-ET-CONTRE-EXEMPLES/verify_confrontation_03.py` | 4608 couples/relation, 816 couples inaccessibles de même composante faible, 3456 atteignables ; total 3/2 sous contrainte. |

Les fichiers dans replays/ enregistrent le second calcul de la coordination, conservés séparément des résultats remis par les agents. Les preuves et contre-exemples de confrontation 01, 02, 05 et 06 sont analytiques ; quelques contrôles chiffrés ont été exécutés par les agents et décrits dans les rapports, sans affirmer un second rejeu complet pour les scripts non fournis. Les multiples vérifications ne doivent pas être additionnées comme des expériences scientifiques indépendantes.
