# B3 — Première campagne d'observation : préservation et restauration

Direction scientifique : Ir Gilbert BEMWIZ. Date : 28 décembre 2026. Recherche B indépendante de A et de M-SLAB. Référence instrumentale : commit 311769197315f95707b19aca93f4d1350ebf07ba, B3-preservation-restauration/b3.mjs. SHA-256 du script qualifié : `dfa7c208b20d5df14701df8bdc68e1dfcda92ef3a944492415a0a1de7b8ff765`.

## 1. Contrat et exposition à la réfutation

Le réseau abstrait comprend S, T, A, B et cinq arêtes unitaires numérotées : 0=S–A, 1=A–T, 2=S–B, 3=B–T, 4=A–B. L'état se décrit par `p,e,lock,free,stock,allowed,repl`. Les coûts d'opération sont 1 pour connecter/déconnecter et 2 pour installer un relais, avec un pas par opération. Il s'agit d'un effort synthétique, ni énergie ni temps mesuré. La restauration de service (connexion S–T), les quatre fonctions séparées (service, accès port A, accès port B, deux chemins disjoints), la configuration de rôles (p,e), l'identité série proxy (p,e,repl), et l'état complet à sept coordonnées sont distingués. La restauration conjointe de toutes les fonctions présentes initialement est également contrôlée par intersection de leurs prédicats, sans modifier le moteur.

Protocole détaillé : `PROTOCOLE.json`. Aucune sélection par réussite. Sur les 41 masques admissibles de présence et câbles, trois régimes initiaux, 123 témoins intacts et 4 380 perturbations (sectionnement, retrait, interdiction de connecteur, y compris inutilisé ; récupération et supplément de câble croisés), à H=C=4. Le lot de confirmation contient 320 états distinctement générés, 80 par masque de présence, avec horizon 5/6 et budget 3/5/7 ; perturbations composées, masques, stocks, verrous et remplacement proxy variables. Les combinaisons peuvent avoir une même configuration finale : les fréquences sont des lignes d'intervention et non des systèmes statistiquement indépendants. Le premier lot pseudorandom, déséquilibré quant aux masques p par les bits bas du LCG, a été conservé et l'amendement stratifié explicité dans `AMENDEMENT-GENERATEUR.md`. Il n'est pas caché dans la conclusion.

Le programme Node réutilise les fonctions qualifiées sans en modifier une seule ; seul l'appel final de la qualification ancienne est remplacé par l'export en mémoire des fonctions. Un oracle indépendant Python a été construit depuis le contrat (transition par construction de masque, BFS de connexité, résistance à la suppression de chaque arête pour deux chemins disjoints, coûts par profondeur/état, Dijkstra et exploration des trajectoires sans dominance).

## 2. Résultats effectivement calculés

| Mesure | Exploratoire | Confirmation |
|---|---:|---:|
| Lignes d'intervention | 4 503 | 320 |
| Service présent initialement | 2 226 | 75 |
| Service conservé immédiatement | 1 290 | 7 |
| Service perdu immédiatement | 936 | 68 |
| Pertes avec restitution de service dans H,C | 770 | 29 |
| Pertes, restitution hors H,C mais accessible sans borne | 4 | 8 |
| Pertes, service inaccessible dans le modèle fini | 162 | 31 |
| Pertes réparées sans retour à la configuration des rôles dans H,C | 410 | 17 |
| Pertes réparées sans retour à l'identité série proxy dans H,C | 470 | 23 |
| Pertes réparées sans retour à l'état complet dans H,C | 650 | 29 |
| Configuration des rôles réalisable, série proxy non réalisable dans H,C | 406 | 42 |
| Série proxy réalisable, état complet non réalisable dans H,C | 1 932 | 103 |
| Ensemble non vide de fonctions initiales | 3 276 | 134 |
| Ensemble initial conjointement retrouvable dans H,C | 2 628 | 48 |
| Fonctions initiales séparément retrouvables, mais pas conjointement dans H,C | 106 | 3 |
| dont absence conjointe même hors H,C | 98 | 1 |
| dont conjonction accessible uniquement hors H,C | 8 | 2 |
| Cibles fonctionnelles individuelles perdues à H,C identiques avant/après | 1 422 | 278 |
| Cibles fonctionnelles individuelles ouvertes à H,C identiques avant/après | 1 310 | 0 |
| Cas à service maintenu au départ et à l'arrivée de la perturbation | 1 290 | 7 |
| dont une cible devient inaccessible sous maintien continu du service | 26 | 0 |
| dont cible atteignable dans les deux contrats mais coût supérieur sous maintien continu | 0 | 0 |

La table ne confond pas absence d'un service avant perturbation avec perte effective de service. Les 770+29 coûts de restitution après perte sont distribués : exploratoire 640 à coût 1, 88 à coût 2, 12 à coût 3, 30 à coût 4 ; confirmation 9 à coût 1, 2 à coût 2, 18 à coût 4.

Comparaisons appariées à même état et même contrat dans la grille exploratoire :

- Récupérer les câbles retirés (salvage, 2 190 paires) améliore le coût étendu de service (infini inclus) dans 410, dont 330 le rendent faisable; aucune détérioration.
- Ajouter un seul câble libre (2 190 paires) améliore le coût étendu dans 686, dont 534 le rendent faisable; aucune détérioration de service. En revanche l'état complet devient plus difficile à retrouver dans 176 paires car on ne peut pas jeter volontairement un câble, et il inclut la réserve. C'est une propriété du contrat, pas un paradoxe général.
- Déverrouiller exogènement les câbles encore verrouillés, sans toucher aux autres coordonnées au départ (comparateur hors action ordinaire) : 162/1 249 cas exploratoires rendent le service possible ; 0/20 en confirmation. Compléter uniquement le stock des relais manquants : 16/509 en exploratoire et 48/225 en confirmation rendent le service possible. Ces deux variantes ne sont pas gratuites : leur coût réel n'est pas défini, et elles ne constituent pas des opérations autorisées dans le modèle. 2 003 paires brutes enregistrées, aucun effet inverse sur le coût étendu du service.
- Sur les 1 310 ouvertures fonctionnelles, 1 114 accompagnent un apport de câble externe ; 196 sans apport supplémentaire apparaissent dans des cas où l'événement a modifié l'accessibilité des ressources, par exemple grâce au retrait d'une relation verrouillée et à la récupération de son câble disponible. Il n'y a pas de création de matière ni de propriété générale d'ouverture gratuite. Pas d'ouverture dans le lot stratifié de perturbations composées : résultat négatif à conserver.

## 3. Témoins vérifiables et explications alternatives

1. `exploratory:359` : p=11, e=3, réserve libre 1, stock 6, allowed=31. La restriction allowed=30 détruit la liaison S–A ; un câble supplémentaire est apporté mais le câble détruit n'est pas récupéré. Un relais B peut être installé et relié (install:2, connect:2, connect:3), coût 4, trois pas. Service restauré, configuration initiale impossible même sans borne car la liaison 0 est désormais interdite. `holdout:35` (coût 1) confirme que la fonction peut revenir alors que B et le port B demeurent perdus.
2. `exploratory:358` : même perturbation mais **sans** le câble supplémentaire. Service hors budget 4 ; la trajectoire disconnect:1, install:2, connect:2, connect:3 coûte 5 en quatre pas. Distinguer budget et horizon. `exploratory:313` : réseau S–A–T, aucun câble en réserve, câble S–A perdu et non récupéré. Un seul câble demeure ; aucun chemin S–T ne peut être construit, même en levant budget/horizon.
3. `exploratory:89` : retrait de A sans câble installé, remplacement en réserve. install:1 coûte 2 et rend p,e identiques, mais repl diffère et aucun retour à la série proxy n'est possible. Ce témoin concerne l'identité, pas la continuité de service (service initial absent).
4. `exploratory:199` : initial p=11,e=1,lock=1,free=0,stock=6. Sectionnement du câble verrouillé avec récupération, sans apport externe : free devient 1. install:2 puis connect:2 permet désormais port B (coût 3), auparavant inaccessible avec câble immobilisé. L'étiquette ouverture est donc justifiée **à partir du nouveau point avec même horizon et même budget**, non une conséquence d'action interne sans coût dans l'horizon originel.
5. `exploratory:1062` : tous rôles présents, e=3 et free=0 ; arête 0 interdite, retirée, câble non récupéré, apport 1 ; il reste deux câbles au total et allowed=30. Service et port A sont individuellement accessibles pour coût 3, respectivement via S–B–T et S–B–A ; mais un réseau connecté simultanément à T et A exige au moins trois câbles ici. Il n'existe pas de configuration commune même sans borne. `holdout:54` illustre un écart dû au contrat (deux fonctions retrouvables individuellement, pas conjointement au budget actuel). Ce n'est pas une nouvelle théorie de composition.
6. `exploratory:1069` : tous rôles, e=3, deux câbles immobilisés par l'usage mais non verrouillés, allowed passe de 31 à 27 sans supprimer les liaisons présentes. Le service reste assuré. On peut accéder au port B pour coût 2 en enlevant A–T et ajoutant A–B ; mais cette trajectoire interrompt le service. Le contrat continu interdit ce détour. Sur 26 témoins de différence de faisabilité continue, 24 ont effectivement subi une modification d'état ; aucun coût continu strictement plus élevé parmi les cibles accessibles dans les deux contrats.
7. `exploratory:930` : à p=15,e=1,lock=1,free=1,stock=6,allowed=29, le service est inaccessible sous le contrat ; supprimer uniquement lock le rend accessible au coût 3. `exploratory:146` : après retrait d'A, p=9,e=0,free=2,stock=0. Augmenter seulement le stock à 6 rend le service accessible au coût 4. Les deux comparaisons isolent l'effet d'une coordonnée sans prétendre qu'elle peut être modifiée gratuitement sur un dispositif physique.

## 4. Contrôles et limites

- 4 823 confrontations coupe/chemins ; 147 comparaisons DP/DFS sur le profil complet des coûts d'états, 38 de plus avec maintien continu ; 47 813 témoins de trajectoires de coût optimal dans leur contrat rejoués et 30 815 bilans de ressources par transition. Aucune divergence.
- Vérification indépendante `verify.py` : 4 823 perturbations et fonctions, 9 646 relations bornées état→coût (avant/après), 4 823 oracles sans borne, 9 646 contrôles de conjonction, 1 297 oracles continus, encore 147+38 comparaisons par DFS indépendante. Aucun écart. Les noms et compteurs restent distincts : ils ne représentent pas autant d'expériences physiques.
- `resultats.json` contient les 7 familles de cibles et tous les comptes par état de verdict. `observations-B3.jsonl.gz` conserve états, interventions, témoins et coûts, sorties et volumes des solveurs. `comparaisons-appariees.jsonl.gz` garde les comparateurs supplémentaires. `REPRODUCTION.txt` atteste le rejeu à hash égal pour les cinq fichiers de résultat principaux.
- La configuration nominale initiale comprend des cas sans service (contrôles négatifs). Les perturbations et apports sont exogènes ; aucune mesure de fiabilité, d'énergie, de matière physique, de sécurité, d'usure ou de dynamique transitoire n'a été faite. L'horizon est un nombre d'opérations, pas une durée. L'identité série est un bit et non une identité matérielle réelle.
- Le modèle intégralement observé ne permet pas de conclure à une politique causale sous incertitude. B4 relève d'un autre instrument. Aucun résultat A ou M-SLAB utilisé comme preuve.

## 5. Connaissances internationales déjà explicatives

- Liebchen, Lübbecke, Möhring et Stiller (2009), *The Concept of Recoverable Robustness, Linear Programming Recovery, and Railway Applications*, [DOI](https://doi.org/10.1007/978-3-642-05465-5_1), [texte primaire PDF](https://or.rwth-aachen.de/files/research/publications/recoverable-robustness.pdf). Introduction pp. 1–3 consultée : la récupération est relative à des scénarios de perturbation et à un ensemble limité de moyens de recours ; la faisabilité après récupération diffère de la stricte robustesse sans intervention. B3 illustre ce formalisme sur un graphe fini à contraintes matérielles explicites. Aucun déficit théorique de ce cadre n'est établi.
- Reissig, Weber et Rungger (2017), *Feedback Refinement Relations for the Synthesis of Symbolic Controllers*, [DOI](https://doi.org/10.1109/TAC.2016.2593947), [texte primaire](https://arxiv.org/pdf/1503.03715). Introduction p. 4 consultée : abstractions symboliques avec garantie du comportement spécifié sous perturbations. Le maintien « service à toutes les étapes » est une propriété de trajectoire, plus stricte que les fins admissibles. B3 est complètement fini, ne reproduit pas l'abstraction d'un système continu ni la synthèse robuste de contrôleurs sous observation partielle.
- Qi et coll. (2024), *A Fault-Tolerant Approach for Modular Robots through Self-Reconfiguration*, [DOI et texte primaire](https://doi.org/10.1002/aisy.202300774). Sections 3.2 et 4–5 consultées : une reconfiguration peut déplacer un module à joint bloqué et restaurer une pose de tâche ; la méthode comporte planification et deux expériences physiques. Les coûts sont notamment évalués en rotation des joints, et non dans le barème synthétique B3. B3 ne reproduit pas ces expériences matérielles. Cette publication préexiste à notre observation et empêche notamment de revendiquer comme nouveau le simple rétablissement de fonction sans restauration physique initiale.

Aucune revendication de nouveauté. Les antériorités historiques de B3 et la limite Chen–Wei demeurent telles qu'enregistrées à la qualification. Ces observations donnent des cas discriminants pour une future question, pas une preuve que les connaissances internationales ne sauraient les expliquer.

## 6. Verdict

Les distinctions rôle/fonction/série/état complet, moyens récupérés et coût de réparation, séparément/conjointement, terminal/continu sont observées numériquement de façon reproductible. L'écart de conjonction le plus robuste dans ce corpus concerne l'impossibilité de retrouver simultanément des capacités initiales séparément réalisables même à horizon/budget relâchés, mécanisme explicable par contrainte matérielle et topologique. Les contrôles d'ouverture sans supplément rappellent aussi le rôle de la libération d'une ressource immobilisée, mais restent classiques sous le contrat. La confirmation ne retrouve pas toutes les familles : aucune ouverture et aucun coût continu strictement supérieur ; ce sont des résultats négatifs, pas des lacunes à compenser par une variante artificielle.

Ces données permettent de spécifier ultérieurement une question de détermination préalable des possibilités de restauration à partir de structures observables et ressources. Elles ne constituent ni découverte originale, ni qualification sur réseau électrique réel. Ne pas ouvrir de nouvelle conjecture avant arbitrage inter-laboratoires.
