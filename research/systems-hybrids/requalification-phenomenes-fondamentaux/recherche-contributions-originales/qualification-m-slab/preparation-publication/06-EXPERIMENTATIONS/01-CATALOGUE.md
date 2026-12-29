# Dossier expérimental et reproductibilité
Références immuables : 33847a6 reproductibilite/ ; b91c2dd laboratoires/ ; 09c3ba2 campagnes/observation-001/. Les données et scripts historiques ne sont pas répétés en masse. Voir leurs SHA256SUMS et manifestes. La preuve analytique est principale.

| Question | Instrument et source | Résultat / utilité | Limite |
|---|---|---|---|
| Faisabilité et séparation | Qualification 02, reproductibilite/controle-agent-A.mjs et contrôle historique | 510 histoires, 3586 suffixes, 7172 témoins, 1 552 592 points grille, 11 709 264 tests individuels et autant suffixe, zéro divergence historique | Énumération finie, pas preuve générale continue |
| Frontières relaxation | reproductibilite/seuil-tolerance.mjs, seuil-grille.mjs et JSON | Seuils vérifiés; théorie dans 04 | Famille et paramètres précis |
| Distinctions informationnelles | laboratoires/L1/l1.py et contrat; qualification et contre-expertise | Instrument exact et qualification | Petits univers, coût croissant |
| Stratégies, horizon et archives | laboratoires/L2/l2.mjs, benchmark, traces et audits | Instruments contrôlés | Modèle computationnel seulement |
| Observation 001, L1 | L1-execution.txt et L1-observations.json.gz | 1508 partitions exactes, 28 sans résultat, 1210 résumé courant suffisant, 203 augmentations, 286 diminutions dont 61 à même nombre de cellules admissibles | Les diminutions disparaissent à histoires/promesses communes ; aucune conclusion causale générale |
| Diagnostic apparié L2 | L2-scenarios.json, L2 traces, audit-live/diagnostic-audit.json | Sur groupes non bornés, 48 cas H=δ : paramètres 24, approximatif 36, full et archive 48 ; H=δ−1 : 0/48 pour les stratégies. Audit historique 136250 contrôles | Pas preuve d'insuffisance informationnelle dans toute défaillance : horizon/planificateur, et coût mémoire externe/lectures distincts |
| L3 | laboratoires/L3/PROTOCOLE_CALIBRATION.md | Protocole matériel prévu | Aucun résultat matériel |

Nouvelle contre-vérification limitée réalisée en JS par l'expertise C6 : T=1..16, 5984 évaluations sélectionnées, 5984 points critiques rationnels sur toutes contraintes, 272 contrôles grille dont 136 signes opposés F=-3, 96 étapes et 48 contrôles d'horizon appariés, zéro divergence. Pas de nouvelle campagne. Le fichier L1-execution et le diagnostic-audit ont été récupérés à 09c3ba2, SHA Git exacts vérifiés, et les chiffres de la figure ont été réagrégés par le générateur. Les anciens audits volumineux ont été consultés, pas tous réexécutés.

## Reproduction
Récupérer la version immuable 33847a6 et exécuter les scripts dans reproductibilite/ selon son README. L1/L2 : suivre contrats et qualification correspondants au commit b91c2dd. Observation 001 : protocole préenregistré, codes observe_l1.py, observe_l2.mjs, diagnostic.mjs et scripts d'audit audit/ et audit-live/ à 09c3ba2 ; contrôler les manifestes avant reproduction. Ne pas multiplier les campagnes. Figures : `python 08-FIGURES-ET-TABLEAUX/render_figures.py 08-FIGURES-ET-TABLEAUX/sources 08-FIGURES-ET-TABLEAUX/figures`.

Contrôle local complémentaire reproductible (verify_small.py et JSON) : 5712 contrôles témoins, 5984 contrôles rationnels des seuils, 272 contrôles signe opposé, zéro divergence (T≤16). Séries distinctes, non sommées à celles de l’agent.
