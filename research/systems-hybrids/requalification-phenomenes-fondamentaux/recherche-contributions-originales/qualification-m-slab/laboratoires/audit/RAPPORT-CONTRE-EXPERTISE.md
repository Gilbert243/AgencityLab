# Contre-expertise indépendante L1 / L2 — qualification des instruments

Direction scientifique : Ir Gilbert BEMWIZ. 28 décembre 2026.
Les agents d'implémentation L1 et L2 sont distincts de cet audit. Le code exécuté a été chargé directement, et les scénarios réservés et comparateurs ont été écrits indépendamment. Aucune manipulation de données réelles, mesure physique, loi générale ni revendication d'originalité. L3 n'est pas couvert par cette contre-expertise numérique ; le protocole physique éventuel relève d'un autre lot.

## Périmètre et corrections

- A1/A2/A3/A4 : `INVENTAIRE-REUTILISATION.md`, 10 sources et leurs SHA exacts, compatibilité et limites. L1 réimporte A1 clip et A4 path packing aux SHA vérifiés ; ils servent de comparateurs sur leurs sous-contrats. A3 mouvement local adapté et explicité dans L2 ; pas de réinterprétation du gradient résistif comme modèle d'allocation/calibration. Conservation de Recherche A.
- L1 : signalement de l'acceptation d'un départ invalide dans le solveur causal initial, corrigée par rejet (vérifié) ; clarification de la largeur de code globale distincte de mémoire auxiliaire conditionnelle au disponible. Ajout d'un oracle conditionnel sur observation libre, contrôlé indépendamment. Timeout actif de partition = UNKNOWN, non NO. Le plafond DP n'est pas une borne de toutes opérations. Domaine affine : compact fermé, coefficients rationnels, dimension 1–3 ; représentation rationnelle explicite, non généralisation à une précision arbitraire gratuite.
- L2 : signalement de la copie intégrale de l'archive alors que seuls quelques enregistrements étaient comptés comme lectures ; correction : append, coût de lecture des enregistrements et métadonnées, écriture facturée. Le planner instrumente aussi lectures des bits, contrôles matériels, tris. La taille d'espace de travail est désormais une estimation d'encodage logique, non mémoire réelle ni preuve de borne de heap. Séparation restauration depuis départ invalide et perte temporaire avec restauration. Ressources fictives (ticks/quantités), pas de joule ni d'observation d'entreprise. Les budgets locaux avec archive externe sont des régimes distincts, non un avantage comparatif à ressources identiques.

## Exécutions réellement réalisées (Python stdlib et Node)

**L1 source SHA256** `ef7b93ceeb4434d17d3c89066f21107c2f386e2ffd0683f848fce478f0424d8b`.

- 72 scénarios réservés : 8 exemplaires structurés + 64 tirages à inclusions indépendantes (graine 2026122809). Référence indépendante par énumération intégrale de 4 578 partitions; 37 cas à 1 classe, 27 à 2, 8 à 3. Les counts ne sont pas des observations de fréquence dans le monde. Tous les optimums L1 et témoins de groupes confrontés aux sorties indépendantes. Contrôle distinct de l'absence de toute histoire éligible (zéro classe, pas fausse impossibilité physique).
- 72 cas conditionnels supplémentaires : observation déclarée libre à deux classes, optimum max des partitions indépendantes de chacune. Observation publique n'est pas "aucun état". 
- 6 faisabilités affines rationnelles (singleton, contradiction proche, boîte dégénérée, segment oblique, point 3D, normale nulle) : statuts et témoins corrects. 4 partitions rationnelles avec cas triangulaire pairwise, suffixes conditionnels et domaine entièrement infaisable. Plafonds de calcul testés à zéro et UNKNOWN correct.
- 3 contrats causaux sur graphes discrets, démarrage invalide rejeté. Ce sont des tests simples, pas validation d'une politique causale générale à mémoire réactualisée bornée.
- 5 mutations réellement appliquées au **code source** chargé en mémoire : troncature collective à deux membres, inclusion inconditionnelle de branches impossibles, nombre de classes compté comme bits, cutoff DP étiqueté exact et cutoff géométrique étiqueté NO. 5 détectées. Le jeu réservé distingue notamment la compatibilité deux à deux de l'existence de sortie commune.

**L2 source SHA256** `95bedb8a09ad5c66501bce086eb86c9fc39dc39b76000be73313138ecfd6a565`.

- 33 scénarios réservés (9 structurés + 24 tirages non filtrés, graine 2026122817), 10 stratégies, deux contrats de maintien et deux régimes de budget (sans plafond ou 48 bits locaux). 4 680 traces, 9 360 évaluations d'oracles indépendantes (terminal/continu), 161 484 assertions, zéro divergence.
- Oracle indépendant énumère les points admissibles et ferme les ensembles atteignables pas par pas sur la grille par distance Manhattan ; pas d'appel à oracle ou independentOracle de L2. États oracle : YES 1952, NO 3952, INVALID_MATERIAL_START 1280, INVALID_RETAINED_START 2176, comptés sur évaluations répétées, **non scénarios indépendants**. NO signifie ici absence de chemin sous la transition et horizon donnés, pas impossibilité de toute adaptation. 
- Vérifications exactes des tailles persistantes pour toutes stratégies, lecture et écriture externes incluant métadonnées, budget, continuité des états, transitions, témoins, anciennes/nouvelles exigences, violations quantitatives, acquis, récupération et restauration. Aucun accès externe non déclaré dans les traces. L'audit ne certifie pas le coût physique des machines ni le temps, la mémoire JS, le nombre d'instructions binaires de chaque opération BigInt.
- 4 paires d'histoires cachées différentes au même état visible et à la même nouvelle exigence : policy params a exactement la même décision et le même coût, et l'évaluation de conservation ancienne diffère. Une mutation injectant l'historique complet dans la politique params est détectée par ces paires, même lorsque l'évaluateur et les oracles restent mathématiquement exacts.
- 6 mutations réellement injectées dans le code source isolé : union à la place de l'intersection, effacement du contrôle d'anciennes exigences, omission des bits du paramètre, saut de deux unités, sous-comptage des lectures d'archive, fuite de l'histoire. 6 détectées. Les nombres d'assertions échouées d'un mutant ne sont pas un taux de couverture de toutes erreurs.

## Verdict

**L1 qualifié sous conditions** pour les domaines discrets terminaux et affines compacts rationnels définis, les codes fixes, et le sous-contrat causal explicité. Les classes optimales globales ne donnent pas le minimum de bits transitoires, ni le coût d'un algorithme de streaming de construction du code. Les résultats causaux ne valent pas caractérisation générale de mémoire à horizon multiple. Les seuils et références M-SLAB sont des témoins de calibration, pas toute la distribution.

**L2 qualifié sous conditions** pour les grilles bornées synthétiques, exigences affines entières, transitions atomiques locales, coûts d'encodage et accès déclarés, et horizon fixé. Les ressources matérielles modélisées et les contraintes physiques réelles sont distinctes. Pas de continuité interpolée physique, pas de chronométrage matériel, pas de conclusion générale d'optimalité d'une stratégie ni de borne de mémoire. L2 conserve ensemble des demandes historiques et mesure séparément capacités réellement acquises, ce qui sert à distinguer l'échec antérieur et l'oubli ; toute interprétation future doit respecter ce dénominateur. Le fait qu'une stratégie échoue ne prouve pas insuffisance d'information ; seule la confrontation avec L1 et les oracles appropriés permet d'isoler les causes.

Ces contrôles sont suffisants pour préparer une future étude dans ces contrats limités. Les scénarios réservés ici ont maintenant servi à **qualifier** les instruments ; ils ne doivent pas être appelés holdout d'une campagne scientifique future. Une nouvelle graine/corpus pré-enregistrés, résultats positifs/négatifs/neutres, régimes séparés et vérification de la loi d'échantillonnage sont requis avant conclusions scientifiques originales.

## Reproductibilité

Depuis `laboratoires/audit/` (dossiers frères L1 et L2):
```sh
python3 -B heldout_oracle.py
python3 -B audit_l1.py
python3 -B audit_l2.py
```
Les fichiers JSON sont les résultats publics de qualification des modèles synthétiques, pas des observations réelles. La trace JSONL est compressée sans perte de façon déterministe (gzip mtime=0), 4 680 lignes, 8 503 055 octets avant compression. SHA256 brut `ba70a9fa16cac618ebc763f7bae6292df496223f015a4e6a27a6dd0bda6b43b1`, gzip `f33f1548410b071403de732dbc09cddddabbdc68f75bf7ddfd16f7efa40d3d0b`. Les sources mutées ne sont jamais commitées ni substituées aux instruments originaux. Les erreurs de la première attente analytique (2 au lieu de 3 classes dans heldout-query-common-only-for-two) et la première cible de mutation devenue obsolète après correction L2 sont documentées; la version finale les corrige avant clôture, sans effacer les scénarios ni changer les critères scientifiques.


Réexécution de clôture sur les versions finales (SHA source L1/L2 ci-dessus) : mêmes nombres d'essais et de divergences, mêmes mutations détectées ; la trace L2 compressée et la trace brute restent identiques bit à bit. Les enveloppes de rapport contiennent le nouveau SHA source.
