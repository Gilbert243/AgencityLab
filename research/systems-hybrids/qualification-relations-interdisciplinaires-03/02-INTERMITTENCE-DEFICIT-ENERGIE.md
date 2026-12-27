# F15/F21/F25 — Intermittence, énergie, disponibilité et échéance

Direction scientifique : Ir Gilbert BEMWIZ. Contrôle négatif hors P1. Le mécanisme est déjà connu. Aucune revendication de nouvelle loi.

## Antériorités

Passages ciblés lus par l'investigation indépendante avant le test : USACE ECB 2023-12 [annexe A, §A-2(4–5)](https://nibs-s3-wbdg3-production.s3.us-east-1.amazonaws.com/FFC/ARMYCOE/COEECB/ecb_2023_12.pdf#page=15) : sequent-peak et déficit cumulé maximal, réduction exacte sans fuite ; Miao et al. 2021 [DOI](https://doi.org/10.1155/2021/5580631) §4, figure 3 et théorème 2 : énergie totale égale, indisponibilité locale liée à l'ordre et batterie initiale ; [Frontiers 2023](https://doi.org/10.3389/fenvs.2023.1076830), méthode autour éq. 5/fig. 6 : pertes de recharge/décharge et rétention. Ces passages, non une lecture exhaustive de chaque article, suffisent à réfuter la nouveauté du mécanisme et de son pouvoir prédictif. Le cas pondéré ci-dessous suit directement le bilan avec rétention.

## Contrat

Pas discret, stockage initial plein C (J), rétention λ∈(0,1] par pas, h_t et d_t en J désignent énergie disponible et demande imposée durant le pas ; w_t=h_t−d_t. Pas de plafond de puissance, excédent perdu, faisabilité si toutes les énergies de fin de pas restent non négatives. Pas de planification flexible des tâches. E_0=C, E_t=min(C,λE_(t−1)+w_t).

## Frontière exacte

C*=max(0,max_(1≤i≤j≤N)[−Σ_(t=i)^j w_t λ^(−(t−i+1))]).

Preuve : en déroulant les minimums par induction,
E_j=min(C,min_(i≤j)[λ^(j−i+1) C+Σ_(t=i)^j λ^(j−t)w_t]).
Chacun des termes est non négatif si et seulement si C dépasse la borne correspondante, d'où la formule. À λ=1 elle redevient le déficit cumulé maximal classique. Lorsque λ dépend du pas, le modèle et la pondération doivent être adaptés ; pas de prétention applicable à tous les dispositifs.

Exemple : mêmes énergies nettes en J et bilan global nul, [1,−1,1,−1] et [1,1,−1,−1]. C* vaut respectivement 1 et 2 J sans fuite ; 1,9259259259 et 3,1111111111 J pour λ=.75 ; 10 et 18 J pour λ=.5. À rendement et ressources totales égaux dans ce contrat, l'ordre change la capacité nécessaire. C'est un effet classique d'accumulation des déficits.

## Épreuve et limites

Le programme energy-deficit-verification.js énumère 19 530 traces de longueur 1 à 6 avec w∈{−2,−1,0,1,2}, trois valeurs de λ (.5,.75,1) et dix capacités candidates dont le seuil et ses voisines. 585 900 comparaisons entre simulation séquentielle et borne, aucune divergence, tolérance numérique 1e−9 (double précision). Vérification initiale par l'investigation indépendante puis reproduite par le coordinateur en V8. Résultats bruts joints. Aucun test physique, mesure énergétique, gain de matériel, ni résolution d'ordonnancement flexible. Le modèle omet limites instantanées et pertes dépendant du débit, suppose départ plein et service imposé. La comparaison de services sous échéances flexibles relève d'autres travaux ; aucune généralisation n'est proposée ici.

## Décision

Le monde avant savait déjà déterminer des déficits cumulatifs, des capacités de stockage et des limitations dues à la rétention. Le monde après possède une instanciation et une vérification interne exactes sous notre contrat. Le monde sans ce dossier ne perd aucune prédiction substantielle non accessible aux méthodes existantes. Clôturer comme relation classique utile, sans seconde contribution originale.
