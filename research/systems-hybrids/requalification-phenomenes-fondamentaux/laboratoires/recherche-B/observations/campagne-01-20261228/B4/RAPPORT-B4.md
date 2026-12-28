# B4 — Première campagne d'observations : prédictibilité et coût de détermination
Direction scientifique : Ir Gilbert BEMWIZ. Recherche B, indépendante de A et M-SLAB. Instrument qualifié au commit 311769197315f95707b19aca93f4d1350ebf07ba ; aucune modification du moteur historique.

## Contrat et réalisation

Le protocole fixé avant exécution contient 24 supports monde-demande distincts : 8 d'exploration, 8 de confirmation structurelle et 8 supplémentaires de confirmation tirés sans rejet par la graine 20261228. Il ne s'agit pas d'un échantillon de systèmes physiques. Tous les cas du croisement sont conservés : 5 budgets de clés, effort et horizon, connaissance préalable de la demande ou révélation tardive, irréversibilité ou bascule autorisée, attente autorisée ou non, 7 configurations d'observation (dont quatre largeurs de quantification), 4 budgets d'observation. On examine les trois demandes booléennes X, Y, X+Y, séparément du service de base.

Le moteur JavaScript qualifié est chargé exactement, en omettant uniquement son appel de sortie historique ; son empreinte SHA-256 figure dans le registre. Un oracle Python écrit indépendamment utilise les ensembles explicites de prises, les transitions sous contraintes et une recherche récursive des affectations causales par scénarios. Il contrôle l'accessibilité hors ligne, les résultats des politiques et l'ensemble des certificats (coûts maximaux, respect des ressources), ainsi que toutes les décisions de prédiction pour toutes les actions initiales admissibles. La prédiction est celle du laboratoire : chaque demande dans chaque monde compatible est réalisable après l'action par une recourse qui peut connaître ce monde. Elle n'est pas en soi une garantie causale exploitable.

## Résultats effectifs

| Mesure | Exploration | Confirmation |
|---|---:|---:|
| Contrats intégralement conservés | 8 960 | 17 920 |
| Observation inadmissible | 3 520 | 7 040 |
| Observation admissible | 5 440 | 10 880 |
| Garantie causale | 2 232 | 2 447 |
| Pas de garantie | 3 208 | 8 433 |
| Hors ligne uniforme, garantie causale absente | 760 | 545 |
| Hors ligne impossible dans au moins un scénario | 2 448 | 7 888 |
| Même choix initial possible dans chaque cellule, recourse clairvoyante par monde, mais politique causale absente | 360 | 230 |
| Certificats de politique rejoués indépendamment | 2 232 | 2 447 |
| Scénarios des certificats rejoués | 6 384 | 5 394 |
| Coupures du travail de calcul retournant UNKNOWN | 5 440 | 10 880 |
| Cellules de prédiction certifiées YES ou NO | 55 688 | 117 428 |
| Cellules de prédiction indéterminées (abstention) | 19 480 | 44 044 |

**26 880 contrats, zéro divergence entre les deux solveurs.** Tous les 4 679 certificats causaux ont été rejoués sur 11 778 scénarios, aucun refus masqué par une coupure. Les 16 320 contrôles de limite de travail retournent UNKNOWN et non NO. Les 63 524 abstentions sont exactement les cellules où le représentant naïf arbitraire de la classe produit une réponse non uniforme : ce n'est pas un taux d'erreur terrain. La prédiction est répétée dans des contrats où seuls le budget d'observation déjà suffisant ou la date de révélation changent. Après déduplication dans chaque cohorte des groupes (support monde, ressources, réversibilité/attente, capteur), il reste 980 + 2 240 groupes de paramètres, 42 592 cellules certifiées et 11 348 abstentions. Les nombres ne sont pas des réalisations indépendantes et ne mesurent ni vitesse ni énergie.

### 1. Information pertinente versus information disponible

Témoin confirmation c2 (lignes 11202, 11210, 11222) : deux mondes (permutation 0, santé X seule) et (permutation 1, santé X+Y), demande X, une clé, un seul pas. Sans observation, aucun choix initial commun ne garantit X. Mesurer la santé suffit à choisir l'orientation, même si le capteur ne mesure pas directement la permutation. En effet, sur ce support précis, la santé distingue les mondes et renseigne donc indirectement la permutation. L'observation fine de continuité suffit aussi. Dans les supports exploratoires symétriques où chaque santé autorise les deux permutations, la santé apportait 0 amélioration sur 640 comparaisons admissibles ; dans la confirmation, elle en apporte 80 sur 1 280. Ce n'est pas une contradiction ni une propriété intrinsèque du capteur : la valeur dépend de la classe des mondes possibles et du choix à effectuer.

Lignes 28 et 11228 : même avec l'attente et une solution clairvoyante par monde après l'action initiale, les mondes peuvent rester indistinguables après attente (sortie nulle). La demande est révélée, mais les deux orientations à ajouter sont incompatibles entre les mondes. Chacun possède sa solution, aucune règle causale commune. Les 590 cas de séparation forte confirment que la seule prédictibilité ponctuelle des possibilités ne certifie pas leur réalisation par un contrôleur limité à son information.

### 2. Effets et substituabilité des moyens (comparaisons à paramètres égaux)

| Changement unique | Améliore exploration / confirmation | Paires comparables exploration / confirmation |
|---|---:|---:|
| Demande connue au lieu de tardive | 40 / 85 | 2 720 / 5 440 |
| Réversibilité autorisée | 152 / 109 | 2 720 / 5 440 |
| Attente autorisée | 40 / 85 | 2 720 / 5 440 |
| Continuité fine au lieu de nulle | 150 / 120 | 640 / 1 280 |
| Santé au lieu de nulle | 0 / 80 | 640 / 1 280 |
| Observation globale au lieu de nulle | 75 / 60 | 320 / 640 |
| Seconde clé, H=C=2 | 288 / 245 | 1 088 / 2 176 |
| Effort 1→2, K=H=2 | 440 / 354 | 1 088 / 2 176 |
| Effort et horizon 2→3, K=2 | 0 / 0 | 1 088 / 2 176 |

Aucun changement élargissant le choix autorisé et maintenant les autres contraintes n'a dégradé la garantie. L'effort/horizon supplémentaires au-delà de 2 n'ouvrent rien dans le contrat à deux prises et une seule recourse ; ce résultat négatif n'est pas une loi générale de saturation.

Cinq paires de facteurs ont été croisées, quatre configurations par quartet (ni l'un ni l'autre, premier seul, second seul, les deux). Par exemple, connaissance préalable et possibilité d'attendre sont substituables dans 125 quartets (40+85) : aucune sans ces moyens, chacun suffit. La seconde clé et la bascule sont substituables dans 261 quartets (152+109) à H=C=2 ; dans 136, seule la seconde clé rend la garantie possible ; dans 952, même les deux ne suffisent pas. 283 garantissaient déjà. Information globale et réversibilité sont substituables dans 27 quartets à O=3, l'information seule suffit dans 54, la réversibilité seule dans 2, 308 restent sans solution et 89 étaient déjà garantis. Les cinq couples n'ont donné **aucun cas où les deux moyens étaient nécessaires ensemble alors que chacun isolé échouait** (pattern 0001). Ce résultat de corpus ne démontre pas une impossibilité universelle de complémentarité. Toutes les tables, y compris cas neutres et impossibles, sont conservées.

### 3. Le budget de mesure ne remplace pas le coût matériel

Dans l'instrument, continuité idéale prend 1 ou 3 unités de quart. La division entière par largeur 2 ou 3 distingue exactement ces deux valeurs ; les partitions sont donc identiques. La largeur 3 est pourtant tarifée 1, la largeur 2 tarifée 2 par la convention du moteur. Les 1 920 comparaisons où les deux sont autorisées donnent exactement les mêmes décisions ; à O=1, la largeur 3 débloque 342 contrats garantis auparavant inadmissibles pour largeur 2. Sur les 960 combinaisons (support, demande, moyens, chronologie), le minimum d'observation est 0 dans 207 ; 1 dans 135 ; aucun des 7 capteurs ne donne de garantie dans 618. Retirer la largeur 3 déplace les 135 budgets minimaux de 1 à 2. C'est **un effet explicable entièrement par les partitions et le barème synthétique**, pas une meilleure métrologie ou économie matérielle démontrée. Toute extrapolation doit observer le bruit, la vraie résolution et le coût de la mesure, ainsi que ses effets possibles sur le système.

## Antériorités et limites

Chen & Wei, *Certified supervisory recovery and scheduling for automated manufacturing systems under diagnosis delay*, 2026, [DOI](https://doi.org/10.1016/j.isatra.2026.09.021), [notice PubMed](https://pubmed.ncbi.nlm.nih.gov/42805869/). Le résumé primaire et les extraits éditeur indexés confirment le recouvrement : hypothèses de défaut compatibles avec l'observation, commandes avant diagnostic préservant les récupérations admissibles, compatibilité après composition et ordonnancement certifié. Le texte intégral reste inaccessible dans cette vérification (ouverture éditeur échouée). B4 ne prétend pas dépasser ce modèle de systèmes à événements discrets. Le filtre de priorité mondiale reste incomplet.

Haddad, Lefaucheux et Schwoon, *Active Diagnosis with Costs and Rewards*, CONCUR 2026, [DOI](https://doi.org/10.4230/LIPIcs.CONCUR.2026.37), [texte primaire](https://drops.dagstuhl.de/storage/00lipics/lipics-vol391-concur2026/html/LIPIcs.CONCUR.2026.37/LIPIcs.CONCUR.2026.37.html). Introduction, définitions et section 4.3 consultées : contrôleur sous information partielle, poids accumulés sur les exécutions fautives, problèmes de décision et bornes de taille du contrôleur. Le problème de diagnostic n'est pas exactement celui de B4 (garantie de réalisation et coûts d'action séparés du coût de mesure), mais les jeux de croyance et budgets ne constituent pas un territoire scientifique vierge. La valeur d'une observation selon le support des hypothèses, la différence entre politiques causales et solutions clairvoyantes et l'abstention en cas d'indistinguabilité sont des mécanismes classiques, ici reproduits et mesurés dans un instrument synthétique. Aucun nouveau théorème ni gain compétitif démontré.

## Verdict

Observations robustes dans le domaine fini : valeur de l'information conditionnée par la structure du support, insuffisance de la possibilité ponctuelle pour réaliser causalement une transformation, substitution entre moyens informationnels ou matériels selon le contrat. Le manque de complémentarité dans les quartets examinés est un résultat négatif local intéressant, pas une conjecture validée au-delà. Aucun résultat ne doit être qualifié de découverte originale à ce stade. Les conditions expérimentales ne couvrent ni bruit, ni dommage causé par la mesure, ni changement latent du monde durant la transformation, ni coûts matériels, ni politiques multi-étages générales. Une suite substantielle devrait déterminer si le contrôle des moyens de reconfiguration et le coût réel d'acquisition d'information modifient un contrat matériel précis, et comparer les garanties à Chen–Wei sous un contrat équivalent avant revendication. Le faisceau symbolique est un objet civil minimal, aucun essai physique effectué.

## Reproductibilité

Depuis le dossier B4, avec Node 24.24.0 et Python 3.12 :
- node observe.mjs /chemin/vers/le/b4.mjs-qualifié > execution-node.txt
- python oracle.py > execution-oracle.txt
- python analyse.py > execution-analysis.txt

Le fichier raw.jsonl.gz conserve toutes les lignes brutes, incluant certificats et cellules de prédiction, et se décompresse en raw.jsonl pour l'oracle. SOURCE/PROTOCOLE : empreintes dans protocol-sha256.txt et SHA256SUMS.txt. summary.json, interactions.json et witnesses.json donnent les agrégats, les contrastes et les identifiants des exemples. L'oracle contrôlé échoue explicitement à toute divergence.
