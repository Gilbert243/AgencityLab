# Analyse macroscopique de b et des bilans physiques
Direction scientifique : Ir Gilbert BEMWIZ — 31 décembre 2026.

## Contrat
Post-traitement du dataset fusionné (194 472 observations), calcul vectoriel stabilisé à position seule, sans changer les formules ni les paramètres. 55 trajectoires retenues (Long et F01 répétition exclus). Pour les fenêtres, début à t=10 s, historique complet, dernière dérivée non centrée exclue ; 6 395 fenêtres non chevauchantes *par échelle* (10, 30, 60 s), mais les échelles se recouvrent. Les valeurs intégrées du flux sont des descripteurs d'analyse, pas des grandeurs nouvelles postulées. B=∫b dt, B_abs=∫|b|dt, Re(B), Im(B), |B| en J·nat. Intégration trapézoïdale aux pas enregistrés ; aucune modification de b. Les bilans physiques utilisent les différences de compteurs cumulatifs de simulation et les variations des stocks ; les moyennes d'états et puissances sont trapézoïdales. L'énergie cinétique inclut translation, rotation et inerties des roues. Le travail moteur est signé. Ne pas additionner pertes Joule et chaleur évacuée (double comptage potentiel). Les écarts de bilan source et travail sont inférieurs à 1,4e-8 J ; |B|≤B_abs sur toutes les fenêtres.

Sensibilité : ∫|b-b_perturbé|dt fournit une borne supérieure de la perturbation de B et de B_abs pour chacune des deux perturbations testées (translation float64 et arrondi 1e-10 m). Fenêtre dite stable au test si les deux bornes sont ≤10% de B_abs. Cet arbitrage numérique ne prouve pas une précision physique. Les fenêtres actives sont celles avec prélèvement brut >1 J (seuil d'analyse, pas limite physique). 10 s : 316 et 1950 fenêtres actives stables ; 30 s : 86 et 533 ; 60 s : 42 et 289. Correlations de Spearman séparées par trajectoire (au moins cinq fenêtres) puis médiane ; les réalisations ne sont pas indépendantes, notamment certaines stratégies ont des comportements identiques. Aucune inférence causale.

## Résultat 1 : composante réelle et énergie cinétique
Corrélation médiane Re(B)/énergie cinétique moyenne, fenêtres actives stables :
- 001, 10 s : +0,771 [Q25 0,661, Q75 0,833], 35 trajectoires.
- 002, 10 s : +0,862 [0,788, 0,875], 10 trajectoires.
- 002, 30 s : +0,802 [0,750, 0,841], 10 trajectoires.
- 002, 60 s : +0,832 [0,812, 0,842], 8 trajectoires.
Comparaison avec B_abs : -0,317 / +0,473 à 10 s, +0,559 et +0,520 en 002 aux deux autres échelles. En 001 les deux grandes échelles manquent de trajectoires admissibles (1 à 30 s, 0 à 60 s). Cette association peut résulter de la dépendance aux trajectoires et de la construction du flux : pas de proportionnalité, loi ou causalité démontrée.

## Résultat 2 : travail, énergie, dissipation, entropie
002, fenêtres actives stables, 30 s (10 trajectoires), corrélations médianes :
| Grandeur | B_abs | Re(B) | Im(B) | Module de B |
|---|---:|---:|---:|---:|
| Prélèvement brut | 0,260 | -0,122 | 0,206 | 0,181 |
| Travail moteur | -0,010 | 0,119 | -0,075 | 0,115 |
| Pertes Joule | 0,322 | -0,122 | 0,245 | 0,180 |
| Production d'entropie | 0,306 | -0,134 | 0,247 | 0,191 |
| Chaleur transférée | -0,035 | -0,035 | 0,077 | -0,084 |
| Énergie cinétique moyenne | 0,559 | 0,802 | 0,385 | 0,886 |
La corrélation B_abs/énergie prélevée en 002 diminue avec l'échelle (0,386, 0,260, 0,147 à 10,30,60 s), et B_abs/travail moteur reste proche de zéro (0,003,-0,010,0,035). Ces associations conditionnelles ne démontrent pas une indépendance générale. Pour 001, 10 s, B_abs/prélèvement +0,333, B_abs/travail +0,224.

## Résultat 3 : distinguer des bilans énergétiques partiellement similaires
Comparaisons de paires de robots différents à même campagne, expérience, début et durée, prélèvement >1 J. Écart relatif = différence absolue / plus grande valeur absolue. 936 paires ont un prélèvement brut à ≤5% ; 399 de ces paires ont deux fenêtres stables, 64 ont une borne conservatrice de différence de B_abs >20% sous les perturbations testées. Si on exige également énergie nette, travail moteur et pertes Joule à ≤5%, 277 paires stables subsistent, une seule conserve un écart de B_abs >20%.
Exemple exactement identifié : 002, graine 901, 2770–2780 s, Explorer vs JERPAT-9 : prélèvements 217,498 / 220,702 J, énergie nette 216,561 / 218,833 J, travail moteur 34,892 / 33,933 J, pertes Joule 181,669 / 184,900 J, production d'entropie 0,767 / 0,762 J/K, énergie cinétique moyenne 22,862 / 23,493 J, B_abs 15,933 / 10,496 J·nat. Écart relatif B_abs 34,124%, borne conservatrice 34,122%. Mais chaleur transférée 279,355 / 196,124 J : pas d'équivalence des bilans thermiques. Si on impose aussi chaleur et entropie à ≤5%, 250 paires stables subsistent, une seule conserve >10% de différence. Si on ajoute l'énergie cinétique, potentielle et interne moyennes à ≤5%, 247 paires subsistent (205 en 001, 42 en 002), aucune ne garantit >10% sous les perturbations (maximum de la borne inférieure 2,28%). Ce résultat négatif interdit une affirmation d'indépendance macroscopique sur cette base ; appariement descriptif, non expérimentation causale, paires dépendantes et parfois identiques. La borne n'est qu'une garantie sous les deux perturbations et non une borne sur toutes les erreurs possibles.

## Résultat 4 : compensation complexe
Médiane de |B|/B_abs sur fenêtres actives (non filtrées par robustesse, ratio défini si B_abs>0) : 001 = 0,687, 0,417, 0,284 ; 002 = 0,632, 0,437, 0,364, pour 10/30/60 s. L'intégration des orientations peut annuler une partie du module cumulé ; changement de composition des fenêtres avec l'échelle. Ne pas interpréter comme loi universelle de décroissance.

## Décision
Priorité à Re(B) et |B| confrontés aux bilans énergétiques et à la question de la compensation. Aucune nouvelle loi physique ou économie d'énergie établie. La relation cinétique est pour l'instant une association propre au calcul basé sur la position. Aucun nouvel observable ou modification de formule ne sont proposés ici.

Reproduction : python macros.py --source observations_fusionnees.parquet --out macro_resultats. Le Parquet d'entrée appartient à l'archive analyse_conjointe_campagnes_001_002.zip. Exécution du calcul principal et du complément d'appariement étendu réalisée. Notebook syntaxiquement contrôlé, non exécuté séparément sous Jupyter.
