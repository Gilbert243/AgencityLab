# Recherche B — Confrontation indépendante et instruments accessibles
**Direction scientifique : Ir Gilbert BEMWIZ. Date : 28 décembre 2026.**

**Statut :** confrontation préparatoire B1–B4, sans découverte internationale ni expérimentation matérielle. A et M-SLAB restent distincts. Conserver le socle Dot ; ce dossier ajoute des contrôles indépendants, des exemples compréhensibles et des corrections de qualification. Les résultats rapportés de Dot n'ont **pas** été réexécutés ici à partir de ses fichiers exacts (environnement d'exécution sans accès réseau au dépôt) ; les contrôles du présent dossier ont été exécutés localement dans un moteur indépendant.

## Références et comparaison
- [Dot, 6384197](https://github.com/Gilbert243/AgencityLab/blob/6384197e1afeb85299a9d193f75fc2fbd159aa4e/research/systems-hybrids/requalification-phenomenes-fondamentaux/laboratoires/recherche-B/dot/00-RAPPORT-GENERAL.md) : trois moteurs, quatre laboratoires B1 à B4, sources et résultats bruts. B1/B2 rail de contacts ; B3 connexions modulaires ; B4 faisceau à permutation cachée et engagement consommable. Le rapport annonce 23 040 comparaisons d'oracles B1/B2, 177 B3 et 301 B4, zéro divergence sur les contrôles internes spécifiés ; ce sont **ses résultats enregistrés**, pas une preuve physique indépendante.
- **Meta AI** : petit système à quatre configurations, fonction 0 aux configurations 0 et 1, fonction 1 aux configurations 2 et 3, arcs 0→3, 1→2, 2→1, chaque action coûte une ressource. Son contrôle de budget et d'impasse est repris et confirmé indépendamment ; son affirmation d'une restauration fonctionnelle sans configuration initiale n'était **pas effectivement démontrée** par son exemple 1→2→1. Le témoin corrigé est 0→2→1, où la fonction revient mais la configuration 0 non.
- **DeepSeek** : texte de contrats et hypothèses B1–B4 transmis sous `Texte collé(2).txt`, déclaré non exécuté. Il sert de liste de questions critiques ; ses « contrôles négatifs » et propositions d'équivalence ne peuvent être présupposés universels.
- **Gemini** : la contre-expertise collée par la direction traite **Recherche A**, et non B ; ne pas la compter comme qualification B.

## Contre-expertise scientifique des hypothèses et tests de DeepSeek
1. « Aucun moyen consommé ⇒ aucune possibilité future perdue » est faux **à horizon/budget borné**. Sur le rail réversible 0↔1↔2↔3, à un mouvement futur, depuis 1 les états accessibles sont {0,1,2}, depuis 2 ils sont {1,2,3}. Aucune consommation ni rupture ; le répertoire dépend de la position et du contrat de budget.
2. « Toutes les transformations réversibles ⇒ aucune perte de possibilités futures » est également faux à horizon limité ; la perte peut être relative au budget et non structurelle. Distinguer perte d'état, fonction et coût d'accès.
3. « La connectivité des composantes critiques équivaut à la préservation » ou « les relations critiques sont nécessaires et suffisantes pour restaurer » est beaucoup trop fort lorsque les relations peuvent être reconfigurées, les tâches changent et les budgets sont limités. Un seuil de connectivité peut être un test dans une classe définie, pas un critère général accepté sans preuve.
4. « Redondance ⇒ restauration garantie » est faux si les chemins supplémentaires n'offrent pas la capacité requise, si les ressources manquent ou si les composants sont couplés. Aucun générateur ne doit forcer un bénéfice de la redondance.
5. Une observation partielle ne crée pas nécessairement une incapacité de décision. Deux mondes indiscernables peuvent admettre **la même action sûre**, même si une autre paire exige des actions incompatibles. Ce sont des contrôles opposés.
6. Observer tous les nœuds ne révèle pas forcément les réserves, verrous et autres variables latentes : la complétude porte sur l'**état effectivement nécessaire** au contrat, pas seulement la topologie des nœuds.
7. Une différence d'ensemble de fonctions accessibles ne prouve pas à elle seule l'absence de politique causale ; distinguer l'ordre des quantificateurs et les observations après chaque action. Une prédiction par représentant d'une classe d'observation peut engendrer des faux certificats.
8. Ne pas assimiler dégradation hypothétique en graphe à usure matérielle mesurée, ni mesurer la restaurabilité par la **fraction d'états augmentés** lorsque la duplication des niveaux de ressources modifie artificiellement le résultat (défaut méthodologique identifié par Meta AI).
9. Dans B1/B2, une comparaison « horizon H frais avant et après » peut montrer une ouverture après mouvement ; si le budget et le temps **globaux depuis la décision initiale** sont fixés, l'ensemble après une action admissible est inclus dans les choix possibles avant cette action. Les deux questions sont légitimes mais différentes ; ne pas transférer leurs conclusions.
10. Un modèle qui pose des arcs où le retour est impossible **illustre** la non-restaurabilité sous contrat ; il ne découvre pas une loi d'irréversibilité. Utiliser également des graphes sans effet, et explorer toutes les configurations dans une population fixée avant sélection.

## Quatre niveaux accessibles pour chaque famille

| Famille | Niveau 1 — expérience de pensée | Niveau 2 — expérience élémentaire | Niveau 3 — computation | Niveau 4 — spécialisé, si justifié |
|---|---|---|---|---|
| **B1 possibilités futures** | Deux portes qui donnent le même service actuel mais débouchent sur des suites d'options différentes. | Rail tracé sur papier avec cases A,B,A,C,D ; déplacer un marqueur à coût unitaire. | Rail de Dot et recensement indépendant de graphes finis. | Rail de contact réel à basse tension, **non construit** ; mesure des transitions et de la continuité. |
| **B2 moyens de transformation** | Une action utilise le dernier jeton nécessaire aux prochaines actions, ou met un verrou. | Jetons papier consommables, bande adhésive servant de verrou conventionnel ; régénération explicitement autorisée ou interdite. | Dot : cycle, stock, clips, verrou/attente, politique, coincement hypothétique ; notre contrôle distingue budget et impasse. | Pièces mécaniques, fusibles ou joints réels seulement avec lois/usure mesurées, **non réalisés**. |
| **B3 restauration fonctionnelle** | Une route est interrompue, on la rétablit via un autre tracé sans remettre le réseau initial. | Ficelles/cartes pour sommets et connexions, retrait indépendant de composants et de liens, coût de remplacement explicite. | Dot : réseau modulaire exact ; notre témoin 0→2→1 restaure la fonction sans restaurer l'état initial. | Réseau de relais, modularité mécanique, validation de charge/capacité **à entreprendre**. |
| **B4 information et prédiction** | Deux boîtes extérieurement identiques cachent le câblage d'un dispositif ; il faut choisir avant révélation. | Cartes secrètes « monde 0/1 », choix L/R irréversible, puis observation ; contrôle où une même action suffit dans les deux cas. | Dot : jeu exact sur classes d'observation, budgets et abstentions ; notre oracle un-pas montre offline oui/causal non. | Faisceau électrique réel avec test de continuité et étalonnage, **non construit**. |

**Attention :** les expériences de papier sont des instruments de raisonnement et de vérification de contrats, pas des mesures de propriétés de systèmes réels. Les transpositions mécaniques, biologiques, organisationnelles ou économiques sont des **hypothèses de modélisation** tant que leurs mécanismes spécifiques n'ont pas été vérifiés.

## Expériences effectivement réalisées ici

Commande autonome : `python3 experiences_B.py` (Python 3, bibliothèque standard). Les sources ne nécessitent pas d'accès Internet, de matériel ou de dépendance scientifique.

La première implémentation indépendante locale sous Python 3.13.5 a été exécutée puis réexécutée avec sortie identique (empreinte SHA256 de la sortie : `205dc13ba8f78ce08cd0957d4409a373b600d69c87b1222ce2d30513764b226b`). Le fichier versionné expose le **même contrat de calcul** avec noms de fonctions et format JSON réorganisés ; ses propres sorties doivent être vérifiées à l'exécution avant de les qualifier de reproduction byte-identique. Les résultats locaux sont conservés dans `resultats-controles.json`.

Population complète : les **4 096 graphes orientés étiquetés possibles à quatre sommets sans boucles**, soit les 12 arcs dirigés possibles choisis présents ou absents. Coût unitaire par arc, budgets 0 à 3. On n'a pas choisi uniquement les graphes favorables.

- **32 768 comparaisons d'oracles indépendants** : BFS sur état (sommet, ressource restante) et énumération brute de chemins ; aucune divergence.
- **24 576 tests** de monotonie de l'accessibilité lorsque le budget augmente ; tous réussis.
- **4 095 tests** de suppression d'un arc (ne peut ajouter un état accessible sous graphe fixe) ; tous réussis.
- Sous budget 2, les deux états initiaux 0 et 1 ont le même répertoire fonctionnel futur dans **3 328** graphes et des répertoires différents dans **768**.
- Pour une acquisition suivie du retour à la fonction initiale sous budget 3 : **2 640** graphes permettent ce retour depuis les deux départs, **816** depuis exactement l'un des deux, **640** depuis aucun.

Ces fréquences caractérisent une **population mathématique définie artificiellement**, pas la fréquence des phénomènes dans le monde physique. Les deux catégories de réussite et la catégorie d'échec sont présentes : les témoins n'imposent pas universellement un avantage structurel.

Tests additionnels :
- Modèle Meta : depuis 0 et 1, même fonction actuelle et même répertoire {0,1} sous budget 1, mais seule la trajectoire 1→2→1 restaure la fonction après acquisition en budget 2. La voie 0→3 est sans sortie dans le contrat.
- B3 complémentaire : 0→2→1 rétablit la fonction initiale sans retrouver la configuration 0 ; aucun chemin de retour à 0.
- B4 séparé : deux mondes cachés nécessitent respectivement L et R pour satisfaire une demande ; chacun est réalisable avec connaissance du monde, aucune décision commune ne garantit la réussite avant observation. Dans un contrôle opposé où L fonctionne dans les deux mondes, l'information partielle ne gêne pas la garantie.
- Graphe linéaire entièrement réversible : les options accessibles à horizon un diffèrent entre positions adjacentes malgré absence de consommation.

## Statuts scientifiques et prochaine passe de consolidation
- **Dot B1–B4 :** moteurs et résultats bruts enregistrés, exécutions et validations internes documentées. Vérification physique **absente**. Reproduction indépendante exacte du code Dot **non exécutée ici**.
- **Meta AI :** témoins simples confirmés par notre moteur, avec correction d'une revendication non démontrée sur restauration non identique.
- **DeepSeek :** contrats à conserver comme checklists après correction ; ni programme complet ni mesure exécutée dans son rapport.
- **Notre instrument :** contrôles mathématiques finis indépendants effectivement exécutés ; pas modèle de réseau physique, aucun comparateur international complet ni accélération garantie.
- **Chen–Wei :** référence bibliographique vérifiée sur éditeur et PubMed, DOI `10.1016/j.isatra.2026.09.021`, Gang Chen et Peng Wei, *Certified supervisory recovery and scheduling for automated manufacturing systems under diagnosis delay*, 2026. Résumé et introduction consultables en ligne ; texte intégral et couverture exacte de toutes les preuves non vérifiés ici. Cette antériorité couvre déjà une partie décisive de B4 : aucune priorité ou originalité revendiquée.

**Décision :** conserver Dot comme socle B provisoire, ajouter les témoins simples et contrôles exhaustifs de ce dossier comme non-régressions, corriger les hypothèses trop fortes et métriques biaisées. Avant gel définitif : reproduire le code Dot exact sur machine indépendante, ajouter tests de mutation/contre-exemples, corriger toute divergence de contrat, consolider un document directeur B et qualifier explicitement les instruments (mathématique, numérique, matériel). Ne pas partir en campagne originale tant que ces corrections instrumentales ne sont pas tranchées. Ne pas bloquer les laboratoires préparatoires sur une prétendue inexistence de Chen–Wei : sa publication est confirmée.
