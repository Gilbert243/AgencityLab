# B2 — Interaction des moyens de transformation : stock, cycles, délai et politique

Direction scientifique Ir Gilbert BEMWIZ. Deuxième campagne B, indépendante de A et M-SLAB. La première campagne avait trouvé trois contrats complémentaires, dont deux systèmes distincts. La question est de savoir si complémentarité, substituabilité et saturation se retrouvent sous d'autres topologies et politiques, et d'où viennent ces effets.

## Contrat et protocole

Rail qualifié du commit 3117691, blob Git SHA1 c8f86423bc06411119a730641a7944f497946e1b vérifié (aucun changement au moteur). Cinq positions ABACD, segments adjacents binaires, stock entier k, cycles permis e compris entre zéro et le plafond M>0. Etat initial libre, connaissance complète, pas de coincement. Clip et renew dépensent chacun une pièce et deux unités de coût conventionnel ; le clip bascule localement un segment, renew recharge à M. Un slide consomme un cycle, coûte un, et chaque action prend une unité d'horizon. Les actions hold, wait et seal restent admises selon le modèle mais ne peuvent aider à atteindre un pad unique depuis un état initial libre. Pas de diagnostic, la topologie et la politique sont connues exactement. Les politiques restent inchangées pendant une trajectoire; une interdiction n'est pas une fracture matérielle.

Avant le calcul, `protocol.py` a fixé 80 contextes d'exploration couvrant intégralement les positions/masques à M=4 sans interdiction et 60 contextes de confirmation (graine 2026122902, M=1,2,3,5, interdictions de direction, renew et clips fixées indépendamment du succès). Tous les stocks 0–4, cycles 0–M, sept couples (H,C) de (1,2) à (10,20), quatre fonctions; les observations n'ont pas été filtrées selon leur effet. Il s'agit de contextes synthétiques, parfois répétés ou apparentés, pas de 140 machines indépendantes. `PROTOCOLE.json` et son SHA fixés préalablement.

## Caractérisation exacte du contrat ponctuel

Pour une position cible q depuis p, soit d=|q−p| le nombre de slides du chemin simple, m le nombre de segments absents sur cet intervalle, et r=max(0,ceil((d−e)/M)) le nombre minimal de renouvellements. Poser n=m+r. Le pad est accessible si et seulement si ni la direction requise ni un clip manquant ne sont interdits, si renew est autorisé lorsque r>0 et si

- n ≤ k (pièces disponibles),
- d+n ≤ H (nombre d'actions),
- d+2n ≤ C (coût conventionnel).

Nécessité : toute trajectoire doit franchir chaque segment de l'intervalle, au moins une fois; chaque segment absent exige au moins un clip. Au moins d slides et r renews sont nécessaires, car chaque recharge restaure au plus M cycles. Toute excursion ne peut diminuer ces bornes. Suffisance : suivre le segment simple, clipper chaque arête absente au moment du franchissement, renouveler lorsque le compteur atteint zéro avant le prochain slide; toutes les permissions et ressources sont respectées et les trois minima atteints. Pour A, considérer les deux positions qui la réalisent; on choisit le coût minimal parmi les chemins admissibles. Pour les autres fonctions une seule position suffit. Il n'est pas nécessaire de balayer l'arbre d'actions pour déterminer la faisabilité et le coût dans ce rail sans panne. Les trois minima simultanés valent pour une position cible déterminée, non nécessairement pour toute autre fonction ou demandes successives. La formule n'est pas une loi universelle; sur un graphe avec choix de chemins, coûts variables, ressource réservée ou recharge localisée, la réduction ne s'applique pas directement.

L'augmentation de stock ou de cycles ne dégrade jamais la faisabilité ni le coût optimal dans ce contrat : n est non croissant avec e et indépendant de k; le renouvellement sur compteur saturé étant désactivé ne crée aucun obstacle à une route optimale. Cela exclut une « interférence » négative entre ressources disponibles, mais pas la compétition de leur consommation : une pièce consacrée à renew n'est plus disponible pour clip. Un transfert externe k→k+1 n'est pas réalisable gratuitement dans l'ancien contrat.

## Calculs et observations

Le vecteur (v00,v10,v01,v11) indique la destination accessible avec ressources initiales, stock+1, cycles+1, puis les deux. Les 55 552 quartets (35 840 exploration, 19 712 confirmation) sont tous monotones.

| Classe | Exploration | Confirmation |
|---|---:|---:|
| 0001 complémentarité stricte | 714 | 403 |
| 0111 substitution de faisabilité | 1 037 | 392 |
| 0101 stock seul efficace | 2 135 | 826 |
| 0011 cycles seuls efficaces | 718 | 956 |
| 0000 aucun des incréments suffit | 8 472 | 7 094 |
| 1111 fonction déjà réalisable | 22 764 | 10 041 |

Le contrôle brut porte sur 22 260 états-budget; les quartets recouvrent des états et cibles, non des événements indépendants. 98 415 comparaisons de coûts pour les fonctions déjà réalisables confirment la monotonie. Les complémentarités concernent 71/80 contextes exploratoires et 44/60 confirmatoires; les substitutions 80/80 et 38/60. Ces fréquences sont propres au plan, jamais des taux physiques.

### Témoins

1. p=0, aucun segment présent, M=4, B en position1, k=e=0, H=2,C=4 : stock seul ne permet pas à la fois clip et renew; cycles seuls ne réparent pas le segment. Ensemble, clip0 puis right coûte 3, 2 actions, 1 pièce. Complémentarité.
2. Même rail, k=1,e=0,H=3,C=5 : stock additionnel permet clip et renew (5 unités, 3 actions, 2 pièces); cycle additionnel évite renew (3 unités, 2 actions, 1 pièce). Substitution de **faisabilité**, non équivalence de coût ni ressource restante. Si renew est interdit, stock seul ne suffit plus; si clip0 est interdit, aucune des augmentations ne suffit. Une politique agit sur l'accessibilité, sans changer le matériel.
3. Confirmation p=3, rails=8, M=5, k=e=0,H=2,C=4 : vers A à position2, réparation et slide imposent une complémentarité. Vers D à position4, le segment étant présent, une pièce pour renew ou un cycle fournit deux manières de réaliser la fonction : coût 3 contre 1. Les deux effets coexistent sur la même machine et les mêmes ressources, selon la tâche.
4. Les deux témoins de campagne 01 sont retrouvés : p4, masque3, k=e=1 (renew et right interdits), A par position2, 2 clips+2 slides; p0, masque3,k1,e3, D, 2 clips+4 slides. Les deux ressources augmentées sont nécessaires pour les contrats (4,6),(6,8) respectivement.

### Horizon, coût et saturation

Pour le témoin 2, l'augmentation du stock ne permet pas d'atteindre B si H=2 même lorsque C=5, ni si C=4 même lorsque H=3; il faut H≥3 et C≥5. L'ajout de cycle permet H≥2, C≥3. Les deux contraintes sont séparées dans la formule. En pratique, le renouvellement substitue un stock à des cycles seulement si délai et coût permettent l'opération.

| H,C | Complémentarités E/C | Substitutions E/C |
|---|---:|---:|
| 1,2 | 0 / 0 | 0 / 0 |
| 2,4 | 52 / 38 | 60 / 24 |
| 3,5 | 84 / 50 | 128 / 53 |
| 4,6 | 118 / 67 | 166 / 64 |
| 6,8 | 146 / 76 | 205 / 77 |
| 8,12 | 157 / 86 | 239 / 87 |
| 10,20 | 157 / 86 | 239 / 87 |

Saturation exacte : d≤4, n≤4 pour tout chemin admissible dans les stocks examinés, donc H≥8 et C≥12 couvrent tous les chemins simples réalisables sous ressources. 0000 et 1111 ne signifient pas tous deux « saturation physique » : l'un peut encore être débloqué sous ressources ou politique différentes, l'autre garantit seulement que les deux petites additions ne changent pas l'indicateur binaire. Les coûts peuvent encore évoluer à destination inchangée. La grille de comparaison présente 305 transitions de 0011 à 0111 quand H,C augmentent ensemble, parmi d'autres transitions enregistrées. Elle ne mesure pas une causalité indépendante des deux budgets.

## Contrôles et limites

360 comparaisons au moteur qualifié (boucles conservées; lorsque M=1, certains états sont répétés), mêmes coûts et ensembles. 24 vérifications indépendantes sur six quartets témoins, 1 465 états temps/coût explorés par un Dijkstra séparé sans import du solveur ni du rail. Cinq contrôles supplémentaires indépendants isolent H=2/C=5, H=3/C=4, H=3/C=5, puis les interdictions renew et clip0 dans le contrat adéquat. Aucun écart. Les traces brutes identifient le pad, coût, temps, pièces, clips et renews. Les contrôles ne mesurent ni énergie ni usure matérielle; l'état libre et la prévisibilité complète sont des hypothèses fortes. Le coût d'obtention du modèle, d'inventaire, de diagnostic des pièces/segments/restes de cycles, d'installation et de maintenance n'est pas compté; si ces opérations sont nécessaires, elles doivent être ajoutées au contrat avec coût, ressources et horizon, puis l'atteignabilité réévaluée. Le prix de fourniture du stock et de capacité du compteur (au-delà de sa consommation) n'est pas assimilé à des actions. Aucun coût de diagnostic n'a été évalué : le modèle pleinement observé ne le justifie pas. B4 traite séparément l'information imparfaite. Aucune mesure en Joules, aucun appareil physique.

## Antériorités et verdict

Le problème général d'un plus court chemin avec contraintes de ressources est établi : S. Irnich et G. Desaulniers, *Shortest Path Problems with Resource Constraints*, 2005, pp. 33–65, [DOI](https://doi.org/10.1007/0-387-25486-2_2), résumé primaire GERAD/Polytechnique consulté [rapport](https://www.gerad.ca/en/papers/G-2004-11). La recharge est un mécanisme déjà traité dans les problèmes de trajet avec réapprovisionnement : S. Khuller, A. Malekian, J. Mestre, *To Fill or not to Fill: The Gas Station Problem*, [texte des auteurs](https://www.cs.umd.edu/users/samir/grant/gas-j.pdf), passages page 1,2,8 accessibles; le problème est plus général avec ravitaillements localisés et prix variables, contrairement à notre remise à niveau homogène. Ce ne sont pas des preuves de priorité exacte pour la formule ferroviaire; sa démonstration élémentaire par unique trajet ne prétend pas développer une nouvelle méthode internationale. La caractérisation est un raccourci de vérification exact pour le contrat du laboratoire, et les observations montrent que complémentarité et substitution sont conditionnées par la tâche, les moyens de transformation et les budgets. Le monde disposait déjà des cadres explicatifs et de décision génériques; sans cette étude, aucune loi scientifique nouvelle ne manquerait, mais le programme perdrait ses comparaisons confirmatoires, son contrôle indépendant et le calcul direct qui remplace ici la recherche exhaustive. Approfondir avec mécanismes véritablement matériels, recharge localisée, coût et disponibilité des pièces mesurés, si ces mesures révèlent des contraintes mal expliquées. Ne pas étendre artificiellement le modèle simple, ni revendiquer un coefficient d'agencité ou d'efficacité énergétique.

## Reproduction

`python protocol.py` (protocole déterministe); `python study.py CHEMIN_VERS_RAIL_HISTORIQUE.py > execution.txt`; `python audit.py > audit-execution.txt`. Bibliothèque standard Python, aucun équipement externe. `raw.jsonl.gz` est une compression sans pertes ; le contenu décompressé a son empreinte séparée. Les sources et la première campagne sont intactes.
