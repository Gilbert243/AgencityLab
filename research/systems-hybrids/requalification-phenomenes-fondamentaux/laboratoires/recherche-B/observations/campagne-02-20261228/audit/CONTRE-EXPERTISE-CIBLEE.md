# Contre-expertise indépendante ciblée — B02, B2/B3/interactions

Contrôles réalisés sur les résultats enregistrés, sans import des moteurs ou vérificateurs des auteurs et sans réexécution intégrale. Script `check_decisive.py`, sortie `decisive_results.json`, journal `execution.txt`. Aucun appareil ni mesure physique. Les contrôles sont indépendants mais ciblés : ils ne constituent pas une nouvelle validation bibliographique exhaustive ou une reproduction de toutes les fréquences.

## B2 — Formule de rail

468 cellules état-budget sur 12 contextes, toutes les familles d'interdictions du protocole (aucune, renew, left, right, clip1, clip2+renew), les cinq plafonds 1–5, H=2,3,8 et stocks 0,1,4. Énumération directe des trajectoires avec coût, autorisation et stock; comparaison de la faisabilité et du coût minimal par pad, zéro divergence.

Justification : sur une ligne, chaque arête de l'intervalle entre les deux positions doit être franchie dans le bon sens. Il faut au minimum d slides, m activations des arêtes manquantes, et r recharges de capacité M pour fournir ces slides au-delà des cycles initiaux. Chaque activation ou recharge prélève une pièce, coûte 2 et prend une action. L'itinéraire monotone local, avec recharge seulement à compteur vide, atteint les trois bornes simultanément et ne nécessite aucune action interdite autre que celles testées. Le verrou initial est libre; hold/seal/wait n'améliorent aucune de ces bornes dans le contrat. Pour la fonction A le meilleur des deux pads est nécessaire.

Conditions essentielles : renouvellement disponible en tout point, coût homogène, basculement local accessible, ressources non renouvelées de l'extérieur, pas de panne, aucune contrainte intermédiaire ou demande successive. La vérification numérique n'a pas valeur de preuve pour d'autres topologies ou actions. Les fréquences de complémentarité/substitution ne démontrent ni une énergie optimale ni une loi physique. Verdict : caractérisation exacte pour ce rail, pas de nouveauté internationale autonome démontrée.

## B3 — Deux témoins, conventions non interchangeables

Une seconde énumération indépendante des opérations autorisées (stock typé, fils, arêtes, verrous, installation) explore toutes les trajectoires de restauration et leurs suites. La connectivité des cibles a été recalculée à partir des arêtes et des nœuds, sans moteur d'origine. Pour dev352 la demande est **conjointe** S–T et S–A, et non S–A isolément. Pour holdout125, la demande contrôlée est S–A.

- **development:352** : aucune trajectoire passant par la restauration exacte des rôles ne réalise la demande conjointe dans le contrat cumulatif Htot=5/Ctot=4, ni dans la fenêtre neuve H=2/C=2. La voie alternative restaure le service avec la demande conjointe déjà valide, en 3 actions/coût3. Elle abandonne S–B et ne peut pas satisfaire la totalité des anciennes fonctions. Ce n'est pas une dominance des stratégies.
- **holdout:125** : la voie exacte rôles coûte 4 à la restauration, puis 3 pour S–A ; la préparation alternative coûte 6 puis 1. Même coût symbolique total 7 ; la première voie dépasse la nouvelle fenêtre de coût2, la seconde la respecte. L'alternative installe et consomme une pièce A supplémentaire avant la bascule. Elle ne diminue ni le coût total attesté ni la consommation totale de cette pièce pour la tâche S–A, mais change le moment de consommation, y compris si la tâche future n'arrive jamais.

Ne pas assimiler « fenêtre neuve plus favorable » à « coût total moindre ». Les demandes terminales ne sont pas successives ; l'état intermédiaire peut perdre le service ; exacte configuration des rôles, série (proxy) et état complet sont trois cibles diverses. Les prix, durées et capacités du modèle ne sont pas des mesures du matériel. Le résultat ne constitue pas une garantie causale générale avant révélation de toute suite de demandes. Le holdout ne reproduit pas l'avantage strict cumulatif de dev352.

## Interactions — Diagnostic obligatoire

Empreinte SHA256 des observations recomputée et identique à celle enregistrée dans `interactions/verification.json`. Deux témoins décisifs vérifiés par jeu causal indépendant à horizon/coût décroissants, séparation par observation passive :

- ligne 4, demande révélée après remise en service parmi A/B : aucune politique robuste sans lecture, une politique existe si lecture complète initiale obligatoire (coût2, un pas).
- ligne 100, demandes A/C/D : sans lecture, right depuis C rétablit D, puis vers A : left, clip2, left. Total quatre pas/coût5; le diagnostic obligatoire ramène l'horizon physique à trois, insuffisant. L'information disponible augmente mais le contrat matériel effectif est amputé.

L'ajout d'une action d'observation facultative ne peut supprimer une politique préexistante si son installation, maintien et disponibilité n'ont aucun coût imposé. Les quatre pertes sous obligation ne contredisent pas cette monotonie ; elles qualifient un contrat différent. Le chiffre agrégé 33 gains et quatre pertes a été consulté dans la vérification existante (pas recompté dans cette contre-expertise). Hypothèses sensibles : observation gratuite du pad après chaque action, capteur exact, croyance initiale connue, coûts conventionnels, une demande future universellement quantifiée, une lecture maximum. La détermination du coût des capteurs, de l'information préalable et de la continuité physique est exclue.

## Verdict

Les trois conclusions discriminantes résistent aux contrôles ciblés. La restriction de ressources/permissions et l'anticipation de consommation expliquent les effets observés sans exiger de grandeur supplémentaire. Le corpus n'établit pas une loi fondamentale originale ni une supériorité générale de la restauration partielle, du diagnostic ou de la préparation. Aucune généralisation hors de ces contrats n'est défendable sur ces données seules.
