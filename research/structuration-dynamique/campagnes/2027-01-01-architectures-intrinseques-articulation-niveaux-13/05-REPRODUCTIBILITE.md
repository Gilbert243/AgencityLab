# Reproduction des constructions et contre-expertises

Sept investigations (six agents indépendants et coordinateur), quatre confrontations indépendantes et une déduction supplémentaire du coordinateur. Aucun matériel, mesure extérieure, donnée réelle ou modification de la théorie historique. Tous les programmes scientifiques ont été exécutés, puis **rejoués par le coordinateur** sur les fichiers consolidés. Les sorties A1/A2/A3/C/D/root et E4 sont identiques octet par octet. La contre-expertise A2 écrit le JSON structuré et imprime un littéral Python ; la comparaison structurelle et le JSON écrit sont identiques. Le rejeu G a donné le même objet JSON valeur par valeur (seule différence de présentation entre nombres 0 et 0.0).

| Dossier | Commande dans le dossier | Périmètre |
|---|---|---|
| A1 | python verify.py | module thermique, 496 tableaux de mémoire |
| A2 | python verify.py | 2 560 checks sur 512 familles de sections/couvertures et témoins physiques |
| A2 | python contre_expertise.py | rangs de non-anticipation et Grams par bloc |
| A3 | python verify.py | 19 683 configurations exactes, 17 points de compensation |
| C | python verify.py | 19 683 calculs de rang, 8 signes constitutifs |
| D | python verify.py | 243 matrices, 1 393 paires même Gram, 1 001 points Möbius |
| root | python verify.py | 100 similitudes exactes, 81 cas de rang, témoins analytiques |
| root | python verify_quotient.py | 512 relations finies et 81 cas linéaires |
| G | python verify.py --stable /chemin/calcul_stable.py | 15 réponses exactes, 18 formes complexes, 144 contrôles de bruit et erreur de modèle |

G respecte le [calcul vectoriel historique exact](https://github.com/Gilbert243/AgencityLab/blob/243e749bd65348aef2463f1a20d203769e44af6d/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py), blob 108d2ee997ed101ca6555f606bbc18e597a66100, SHA256 193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688, vérifié au rejeu. Paramètres historiques W=2,5 s, τ=1 s, Aref=1 m, Pc=6 conservés ; les nouvelles trajectoires harmoniques synthétiques utilisent un protocole de période explicite. Pas de prétention à une relecture intégrale indépendante de tous les volumes par chaque intervenant ni à un nouveau calcul des 194 472 observations historiques. Sources historiques et résultats de 11/12 réutilisés. NumPy 2.3.5, Pandas 2.2.3, SymPy 1.14.0 dans l'environnement de rejeu ; arithmétique rationnelle standard dans les autres scripts.

Les rapports décrivent les quantités effectivement vérifiées. Le nombre de cas n'est pas un nombre d'expériences matérielles indépendantes. Les sept territoires sont particularisés sous leurs contrats, sans extrapolation d'une expérience mécanique aux champs et à la thermodynamique. L'antériorité exacte des résultats intermédiaires est documentée ; les constructions connues utiles restent conservées. Les empreintes couvrent tous les fichiers hors manifeste lui-même.
