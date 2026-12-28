# B1 — Invisibilité des pertes de possibilités, inspection et coût du diagnostic

Direction scientifique : Ir Gilbert BEMWIZ. Seconde campagne B, distincte de A et M-SLAB. Résultats computationnels exclusivement.

## Modèle et hypothèses

Reprise sans modification de `rail.py`, blob qualifié c8f86423bc06411119a730641a7944f497946e1b et données B1–B2 campagne 01. Réexécution des 3 312 lignes historiques : 3 042 conservent la sortie fonctionnelle après intervention, dont 873 perdent néanmoins au moins une possibilité par rapport à l'état immédiatement précédent, sous le même contrat frais. Il ne s'agit pas d'une observation matérielle.

Nouveau corpus : deux graines 282612211/282612212 et 48 états initiaux chacune (générateur confirmation stratifié sur neuf masques topologiques, exploration sur 16). Les modèles et états sont tirés avant leur évaluation, politiques et ressources variées; aucun filtrage d'après le résultat. Pour chaque état initial connu, le modèle est connu; un épisode caché de zéro à deux actions réalisables peut se produire. Les mondes candidats sont les états qui en résultent, dédupliqués et dont la sortie présente égale celle de départ. Le mécanisme est déterministe, sans blocage stochastique, et l'ensemble de mondes est exhaustif **dans cet épisode borné**. Trois contrats frais H/C : 1/1, 2/3, 4/6. Aucun retard d'observation ni bruit simulé ici; pas de probabilité de panne supposée.

Soit F(s;H,C) l'ensemble des sorties accessibles au contrat frais. L'étiquette à déterminer est la perte **pré-inspection** L(t)=F(s_initial;H,C)\F(t;H,C), et non la cause exacte ni le nombre d'actions cachées. Une observation passive o(t) permet de déterminer L pour tout t de sa classe si et seulement si L y est constante. Nécessité : deux étiquettes distinctes associées à une même observation rendent n'importe quelle réponse unique fausse dans au moins un monde. Suffisance : la valeur commune est la réponse. C'est un critère élémentaire d'identifiabilité, non un résultat inédit. Une observation de toute la configuration suffit dans notre modèle connu et déterministe, mais n'est pas une garantie sous incertitude des lois physiques.

## Observations passives

Nouveaux corpus : 288 contextes initiaux × contrat, 2 787 mondes-contracts (répétitions entre contrats; pas une taille d'échantillon matériel).

| Observation disponible en plus de la sortie | Mondes appartenant à des classes à étiquettes contradictoires, exploration (1 407) | Confirmation (1 380) |
|---|---:|---:|
| aucune |1 029|965|
| position |1 026|953|
| connexions locales |911|825|
| position + masque connecté global |908|825|
| position + masque + état du verrou et temporisateur |105|125|
| stock + cycles restants |876|774|
| état entier |0|0|

Des pertes existent dans 627/613 mondes, tandis que 91/88 contextes seulement sont ambigus sur l'étiquette entière à partir de la sortie. Ne pas confondre un monde avec perte et une classe ambiguë. Le recouvrement des positions 0 et 2 (sortie A) est une source d'ambiguïté, mais la position seule ne résout presque rien dans ces corpus. Pour le témoin exploration id1, H2/C3, les états `(1,9,0,4,0,0)` et `(1,9,1,2,0,0)` ont même sortie B, même position, masque et verrou. Le premier a perdu A; le second non. La branche matérielle manquante nécessite un clip et un stock disponible. Un nombre de cycles élevé ne compense pas cette absence de stock. Cette perte n'est donc pas toujours une signature de la géométrie actuelle.

## Diagnostic actif avec coût et préservation

Contrats artificiels explicites : chaque opération coûte un pas; tentative de mouvement gauche/droite ou attente coûte 1, peut modifier l'état ou être refusée (ACK exact, aucun effet si refus sauf coût de diagnostic); lectures parfaites de position, verrou, connexions locales coûtent 1, de masque entier ou stock/cycles 2. Les lectures n'altèrent pas les ressources matérielles mais consomment le budget temps/effort. Hypothèses fortes introduites dans cette campagne et non propriétés mesurées. Pas de nouvelle action réelle dans rail.py : le diagnostic est une surcouche. Comparer séparément mouvements seuls, capteurs seuls et combinaison; budgets égaux D≤2, B≤3, inclus dans le contrat global H/C.

Recherche exhaustive des politiques conditionnelles à l'observation sur ensemble de mondes. Une politique est correcte quand toutes ses feuilles ont une seule étiquette pré-inspection. En version sûre, à chaque feuille de profondeur d/coût c, imposer aussi pour chaque monde que toutes les possibilités post-intervention pré-inspection demeurent accessibles depuis son état post-probe sous H−d,C−c. Cela compare à la référence post-intervention et n'exige pas de restaurer les possibilités déjà perdues. C'est une garantie sur les ensembles de possibilités individuelles, pas une unique politique future réalisant chaque fonction pour tous les mondes, ni une garantie de maintenir la sortie à chaque instant de la mesure. Un diagnostic qui consomme le contrat peut perdre une option même s'il ne modifie pas l'état : la disponibilité au contrat résiduel est distincte de la disponibilité physique sous nouveau contrat frais.

| D/B | Modes | Exact sans obligation de préservation (expl./conf.) | Exact avec préservation (expl./conf.) |
|---|---|---|---|
|1/1 | mouvements |18/14|0/0|
|1/1 | capteurs |31/21|6/4|
|1/1 | combinés |43/30|6/4|
|2/2 | mouvements |14/14|3/2|
|2/2 | capteurs |39/35|6/4|
|2/2 | combinés |41/41|9/7|
|2/3 | mouvements |14/14|3/2|
|2/3 | capteurs |60/55|6/4|
|2/3 | combinés |63/59|9/7|

Dénominateur des lignes 1/1 : 91/88 contextes ambigus. D≥2 ou B≥2 restreignent aux H≥2,C≥3 : 68/66 contextes. À D/B=2/3, 122 solutions exactes combinées sur 134, mais 16 seulement préservant uniformément toutes les possibilités post-intervention. La recherche sûre réexamine les alternatives, non seulement les politiques non contraintes échouant au test. À D/B=2/3, pour les politiques non contraintes retournées, 286/227 mondes perdent des possibilités supplémentaires au contrat résiduel, 44/35 au contrat frais (perturbation de l'état). Ces décomptes caractérisent les politiques effectivement retournées, arbitraires parmi les politiques réalisables, pas le minimum de dommage de chaque problème.

**Témoin de diagnostic destructeur.** Exploration id6, H2/C3, sortie A, baseline A,B. États possibles comportant slot0, masque9, stock0, un seul cycle et verrou libre/hold temporisé/seal. Essayer wait puis right distingue les étiquettes : une sortie B implique que B n'était pas perdu; sinon B perdu selon la temporisation/état admissibles. Dans les mondes libres ou hold1, la mesure réussit en B, consomme l'unique cycle, et perd A même sous contrat frais. Le diagnostic révèle donc une possibilité en consommant la possibilité de retour. Aucun mouvement sûr résolvant toutes les hypothèses dans 2 pas, coût 2 (oracle). Ce n'est pas une impossibilité indépendante du choix de capteurs.

**Contre-exemple à la destructivité nécessaire du diagnostic.** Exploration id0, H4/C6, sortie D, baseline C,D. Wait accepté révèle un verrou temporaire compatible avec restauration de C; si refusé, lecture du verrou distingue libre et scellé. Sur les huit mondes, préservation de toutes les possibilités post-intervention au budget résiduel, coût maximum 2 et 2 pas. La redondance du contrat et l'objet mesuré rendent la distinction sûre ici. Une dégradation n'est pas toujours inobservable ou irréparable.

## Restaurabilité

Pour chacun des 1 240 mondes-contracts réellement déficitaires, supposer son état entièrement connu, accorder un **nouveau contrat de réparation de 2 pas, coût 3**, puis demander qu'un état terminal retrouve l'ensemble baseline sous le contrat de service frais initial. 241/627 et 214/613 (455 au total) sont restaurables par cette définition; les autres ne le sont pas sous ce budget. Ce résultat est une borne supérieure à l'existence d'une politique de restauration commune à une classe non identifiée. Il ne valide ni une garantie causale de réparation, ni une restauration de l'état matériel complet. Un diagnostic peut précisément retirer les cycles ou le temps dont profiterait une telle réparation.

## Vérifications et qualification

- Moteur qualifié historique non modifié, 3 312 anciens résultats reproduits.
- Nouveaux 96 états de départ, 288 contextes, 2 787 mondes-contracts, 3 486 questions de décision diagnostic, 7 088 traces de politique : oracle indépendant `verify.py` utilisant tuples, transitions réécrites, exploration explicite (état,temps,coût) et un arbre sans cache. Toutes décisions concordent, étiquettes uniques vérifiées par rejeu des branches, 1 240 possibilités de restauration contrôlées. Aucune divergence. Le vérificateur ne constitue pas un second échantillon ni une observation physique.
- Les contrôles portent sur les contrats spécifiés, non sur un minimum global de nombre de capteurs, la précision réelle des mesures, les défaillances des capteurs, les probabilités de monde, une latence matérielle ou un coût énergétique. Le nombre de croyances et d'actions contrôlées est enregistré pour chaque requête. Pour un modèle plus vaste, les politiques de diagnostic peuvent avoir un coût combinatoire significatif.

## Antériorités déterminantes

1. M. Sampath, R. Sengupta, S. Lafortune, K. Sinnamohideen, D. Teneketzis, *Diagnosability of discrete-event systems*, IEEE TAC 40(9), 1555–1575, 1995, [DOI](https://doi.org/10.1109/9.412626), [résumé éditeur](https://ieeexplore.ieee.org/document/412626/). Conditions de diagnostic de fautes cachées et estimateurs construits sur le langage observable. L'invariance de l'étiquette dans la classe d'observation est un cas élémentaire de diagnostic; le présent modèle étiquette par perte de possibilités sous contrat plutôt que par une catégorie de faute.
2. M. Sampath, S. Lafortune, D. Teneketzis, *Active Diagnosis of Discrete Event Systems*, IEEE TAC 43(7), 1998, [PDF primaire](https://web.eecs.umich.edu/~teneket/pubs/ActiveDiagnosisOfDES-1998.pdf), passages de l'introduction et définitions consultés. Distinction explicite du diagnostic passif et du contrôle visant à rendre les fautes détectables, par labels sur estimations d'état et cycles indéterminés. La conception de trajectoires pour atteindre une région diagnostiquable est donc déjà classique.
3. *Monitoring and Active Diagnosis for Discrete-Event Systems*, IFAC Proceedings 42(8), 1545–1550, 2009, [DOI](https://doi.org/10.3182/20090630-4-ES-2003.00252), résumé éditeur consulté. Plan conditionnel d'actions admissibles pour raffiner le diagnostic sans radicalement modifier la mission. Recouvrement fort avec le problème de contrôle de diagnostic, sans affirmation d'équivalence mathématique exacte.
4. *Safe diagnosability for fault-tolerant supervision of discrete-event systems*, 2005, [source éditeur et résumé](https://www.sciencedirect.com/science/article/pii/S0005109805001111). Détection de fautes et possibilité de reconfiguration avant comportement critique. Recouvrement conceptuel avec la contrainte de préservation spécifique de B1.
5. Gang Chen, Peng Wei, 2026, ISA Transactions 178, 487–505, [DOI](https://doi.org/10.1016/j.isatra.2026.09.021), résumé et introduction partielle déjà examinés dans campagne 01. Actions sous diagnostic retardé et hypothèses compatibles préservant récupération; texte intégral inaccessible. Qualification exacte non établie, recouvrement important.

Le monde connaissait l'observabilité, les classes d'indistinguabilité et le diagnostic actif sûr. Ce travail isole, dans un rail discret réutilisable, deux sources distinctes de coût informationnel (consommation de contrat même sans modifier le support, modification matérielle via interrogation) et fournit des témoins pour comparer une mesure, une action de diagnostic et une réparation. Aucun principe scientifique nouveau n'est revendiqué. Poursuivre éventuellement sur une classe physique où erreurs de mesure, temps, coût de réserve et diagnostic non invasif sont calibrables ensemble, et confronter aux meilleurs formalismes de diagnostic actif/robuste. Abandonner une revendication reposant seulement sur la perte non visible ou l'indistinguabilité.

## Reproduction

`python experiment.py /chemin/rail.py /chemin/observations-B1-B2.json > execution.txt`, puis `python verify.py > verification.json`. Les données complètes (horizons, mondes, classes agrégées, politiques et traces) figurent dans `raw.json.gz`, à décompresser d'abord si on ne relance que l'oracle. Les graines et contrats sont aussi présents dans le JSON. Bibliothèque standard uniquement.
