# A3e — Acquisition sous robustesse et couplage payant

## Question et périmètre

La deuxième campagne A (e443a8c) a montré des barrières de descente dans A3, des incertitudes de réglage dans A1 et des transitions couplées dans A2. Leur interaction change-t-elle la faisabilité et les coûts d'acquisition d'une nouvelle capacité, si l'on conserve les écritures élémentaires et que le couplage et la préparation ne sont pas supposés gratuits ?

Réutilisation du corpus A3 de 3 916 lignes : les 63 cas de défaillance historique des trois gloutons, puis les 12 premières lignes accessibles à B monotone et les 12 premières inaccessibles, dans chaque sous-corpus (exploration/confirmation). Au total **111** configurations antérieures, non indépendantes et volontairement enrichies en cas difficiles. Les fréquences ne sont pas des probabilités physiques. Six contrats appariés donnent 666 lignes. Pas de nouvelle observation matérielle.

## Contrats et calculs exacts

Étoile résistive idéale A3 : conductances commandées positives entières `x,y≤K`, troisième branche fixe `f>0`; fonctions sans dimension A=x/(x+y+f), B=y/(x+y+f). A reste à ±1/10 de sa valeur nominale de départ pendant toute l'action, B doit parvenir à ±1/30 de la cible terminale. Comme dans A3, écriture croissante seulement. Le plafond K est un plafond de consigne, non une valeur physique de sécurité.

Une commande sérielle ajoute 1 à une seule coordonnée; une commande couplée ajoute 1 à chacune. Chaque incrément compte **une écriture**, soit deux écritures pour une paire. Le dispositif hybride peut aussi utiliser des commandes sérielles, donc il n'est pas moins capable dans le modèle sans coûts fixes d'installation. Aucun coût énergie n'est déduit des écritures.

Une écriture prend 2 ticks abstraits. La paire prend 2+c ticks, c est le temps supplémentaire de coordination. Écart de réglage absolu indépendant u,v∈[-δ,δ] sur les conductances instantanées, ne s'accumulant pas entre commandes (modèle de consignes, et non dérive cumulative). La paire parcourt des progressions α,β dans [0,1] telles que |α−β|≤s, incluant les deux extrémités. La commande sérielle parcourt une seule coordonnée continûment; aucune exclusion arbitraire d'un mauvais ordre. Un couplage intégrant des contraintes physiques supplémentaires n'est pas simulé.

Pour toute grandeur A ou B, le rapport linéaire-fractionnaire sur chaque polytope a un dénominateur strictement positif. Une combinaison convexe de sommets fournit un rapport compris entre leurs rapports (pondération par les dénominateurs positifs). Il suffit donc de contrôler les sommets du corridor (0,0),(s,0),(1,1−s),(1,1),(1−s,1),(0,s) et les quatre sommets de la boîte d'erreur, et les deux extrémités du trajet sériel. C'est un contrôle de tous les états instantanés permis, non un test de quelques instants échantillonnés.

Le graphe des consignes est acyclique (x+y croît). Pour chaque état, le nombre d'écritures depuis le départ est indépendant du chemin, et le plus petit temps y est calculé par programmation dynamique topologique. Toutes les destinations terminales robustes sont préénumérées (préparation facturée en évaluations). On conserve ensuite le front exact (écritures, ticks), et un témoin. Le comparateur sériel est lui aussi global et optimal, jamais un glouton.

## Résultats effectivement obtenus

| δ | s | c | strictement meilleur front hybride | réalisables série | réalisables hybride | seulement hybride | même nombre d'écritures, temps plus court (parmi les deux réalisables) |
|---|---|---:|---:|---:|---:|---:|---:|
|0|0|0|63|87|87|0|63|
|0|1|0|46|87|87|0|46|
|1/20|1/4|1|44|49|56|7|37|
|1/20|1/4|2|7|49|56|7|0|
|1/20|1/4|3|7|49|56|7|0|
|1/10|1|3|0|29|29|0|0|

Chaque amélioration est une nouvelle paire budget écritures/temps réalisable au moins au même budget que le candidat hybride; le comparateur sériel ne possède aucun vecteur dominant. À δ=1/20,s=1/4,c=1, 11/33 extensions (exploration/confirmation historique), dont 2/5 uniquement hybrides. Dans les 37 cas de temps réduit parmi les deux réalisables, l'écart est un tick pour 27 et deux ticks pour 10. Aucun des six contrats n'améliore, entre les cas réalisables dans les deux méthodes, le nombre minimal d'écritures.

**Contre-exemple au gain naïf.** K=3,f=1,départ (1,1), B=2/5 : à synchronie parfaite et sans erreur, deux écritures, 4 ticks sériels contre 2 ticks couplés. À s=1 sans erreur, l'action couplée autorise les deux extrêmes de désynchronisation, dont un viole A; l'hybride revient donc au chemin sériel, 4 ticks. À erreur 1/20, s=1/4, c=2, le temps égalise (4 ticks). À c=3, exécuter obligatoirement la paire serait plus lent (5 ticks); le dispositif hybride choisit série. Sa capacité d'opter pour la série ne doit pas être confondue avec la supériorité d'un couplage obligatoire.

**Gain restant sous couplage plus cher.** K=4,f=1,départ (2,1), B=3/10. A=1/2 et bande [2/5,3/5]. À δ=1/20, la première écriture x seule peut porter A à 61/100 ; y seule peut l'abaisser à 39/100. Aucune première commande sérielle ne garantit A. La première paire avec s=1/4 maintient A dans [39/85,46/85] ; puis x seul depuis (3,2) maintient A dans [59/120,81/140]. En (4,2), B∈[39/140,41/140], sous la tolérance terminale. La route est deux commandes, **trois écritures**, et 5, 6 ou 7 ticks selon le coût de coordination. Même à c=3 (paire plus lente que deux écritures sérielles), l'hybride réussit et la série échoue sous n'importe quel horizon, pour ce contrat. Le résultat n'est donc pas une simple économie de tours : la robustesse exclut les deux premières transitions sérielles. Une politique de rétroaction qui dispose d'une commande fractionnaire, des réglages réversibles ou de marges plus larges doit être comparée avant de généraliser.

## Préparation, calcul et énergie : limites du gain

La comparaison charge une même grille de destinations aux deux méthodes (2 331 états de préparation par contrat agrégé). Pour δ=1/20,s=1/4,c=1, l'implémentation série évalue 30 536 ratios (préparation + transition), l'hybride 48 248, explore 903/1 012 états et contrôle 1 486/2 334 arêtes. Les **44** fronts améliorés exigent davantage d'évaluations dans cette implémentation. Avec un budget identique de 300, 500, 1000 évaluations *par scénario*, certifier les deux fronts est possible dans 39/65/109 cas, avec 8/18/42 améliorations strictes parmi ces cas. La série seule termine sous ce budget dans 26/36/2 cas ; aucun calcul hybride seul ne termine. Un budget dépassé est un verdict **non qualifié dans ce calcul**, pas une impossibilité physique. Ces comptes ne prétendent pas borner la meilleure implémentation possible, ni égaliser les coûts de gestion de mémoire. Le script `analyse.py` conserve ces décomptes.

Pour agréger temps de préparation et temps exécuté il faudrait calibrer τ, durée d'une évaluation; si l'ancien chemin et le nouveau chemin ont le même nombre d'écritures et la préparation respective N_S,N_H, l'écart de durée total vaut ΔT = T_S−T_H−τ(N_H−N_S) dans ce modèle simplifié. Pour le premier témoin à c=1 : 4→3 ticks, 128→200 évaluations; même coût temporel total si τ=1/72 tick, bénéfice seulement si τ<1/72 (les autres opérations sont ignorées). Le coût complet réel devra inclure temps de préparation, mémoire, capteurs, modèle obtenu, commandes, amortissement et coordination. Le nombre d'évaluations compté comprend précisément les ratios, pas le coût matériel du processeur; ni Joules ni latences réelles n'ont été mesurés. Trois écritures identiques ne garantissent pas trois coûts énergétiques égaux : pour un couple, ajouter travail de coordination et dépendance énergétique au trajet, ainsi que maintien, collisions et préparation. Aucun chiffre de consommation n'est revendiqué.

## Contre-vérification

- Premier calcul exact rationnel : 666 scénarios-contrats, 1 332 fronts. Parcours exhaustif des chemins pour un sous-ensemble préfixé et des témoins stricts, 38 405 préfixes comparés sans divergence; il partage néanmoins la fonction de vérification des arêtes.
- **Vérificateur distinct** `verify.py` ne calcule pas les rapports ni n'importe l'algorithme primaire. Il transforme les bornes de ratio en deux inégalités affines, en prenant leurs fonctions support de la boîte et du corridor, puis parcourt explicitement le graphe (état, temps) et reconstruit les fronts. 18 144 nœuds, 35 464 arêtes, 1 332 fronts identiques, 721 certificats et 2 285 arcs de certificats vérifiés. Aucune divergence.
- Le modèle suppose des erreurs non cumulatives et un corridor connu; si l'on autorise une dérive cumulative, si la finalité inclut l'énergie, si le synchronisme est défini en temps réel plutôt que via l'écart de progression, ou si A dépend de l'histoire, ces certificats ne s'appliquent pas.

## Antériorités et décision

- F. Blanchini, *Set invariance in control*, Automatica 35(11), 1747–1767, 1999, [DOI](https://doi.org/10.1016/S0005-1098(99)00113-2), résumé primaire consulté. Les ensembles positivement invariants et le contrôle contraint sont un cadre déjà établi pour comprendre la conservation sous perturbation. Ici, l'ensemble sûr est une bande fonctionnelle, les actions sont finies et l'atteignabilité se calcule dans le sous-graphe robuste. Il ne s'agit pas d'une nouvelle théorie de l'invariance ou de la viabilité.
- A. Ben-Tal, A. Nemirovski, *Robust convex optimization*, 1998, [article primaire en PDF](https://www2.isye.gatech.edu/~nemirovs/MOR_RCO_1998.pdf), sections de développement accessibles ; leur cadre exige que les contraintes soient respectées pour toutes réalisations d'une incertitude spécifiée. Leur article *Robust solutions of uncertain linear programs*, 1999, [DOI](https://doi.org/10.1016/S0167-6377(99)00016-4), résumé éditeur également vérifié. Ici le robust counterpart de chaque action découle de la fonction support d'un polytope; aucune nouvelle méthode d'optimisation robuste revendiquée.
- A. Charnes, W.W. Cooper, *Programming with linear fractional functionals*, 1962, [DOI](https://doi.org/10.1002/nav.3800090303), notice bibliographique primaire consultée (texte intégral non consulté). La méthode par linéarisation de contraintes de ratio sur un domaine positif appartient à une famille classique. Le raisonnement de sommets ci-dessus est explicite.
- Les chemins multicritères et l'acquisition avec maintien sont déjà rapprochés de Martins (1984) et Stern–Pinson–Murugan (2020) dans la campagne 02. Ce résultat n'établit pas une correspondance entre l'étoile résistive synthétique et un réseau physique apprenant.

Le gain résiduel dans les sept témoins robustes constitue une **manifestation déterminée d'une différence entre ensembles de transitions**, et non une contribution scientifique générale. Le monde savait résoudre une atteignabilité robuste sur modèles contrôlés ; ces cas permettent surtout de sélectionner les conditions où il vaut la peine de mesurer la précision et les contraintes de synchronisation d'un matériel. Sans ce document, aucune connaissance fondamentale ne disparaît, mais le programme perd deux contre-exemples précis (effet temporel éliminé par coordination et gain de réalisabilité persistant). Poursuivre sur classe plus riche seulement si la géométrie des tâches, l'incertitude réellement mesurée, et les coûts physiques contrôlés rendent les comparateurs classiques insuffisants. Déclasser toute affirmation de supériorité universelle, de réduction énergétique, ou de gain indépendant de la synchronisation.

## Reproduction

Exécuter `python experiment.py CHEMIN_A3-barrieres.json > execution.txt`, `python verify.py > verification.json`, `python analyse.py > analysis.json`. Le hachage de la source A3 (JSON décompressé) est conservé dans raw.json. Le fichier raw.json contient toutes les trajectoires, budgets et coûts d'évaluation. La durée d'exécution en secondes est un diagnostic machine, pas une mesure expérimentale. Pas de modification des campagnes A historiques, B, M-SLAB ou main.
