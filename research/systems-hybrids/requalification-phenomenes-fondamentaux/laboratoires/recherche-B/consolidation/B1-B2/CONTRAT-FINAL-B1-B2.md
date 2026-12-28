# B1/B2 — Consolidation et qualification instrumentale
Direction scientifique Ir Gilbert BEMWIZ. Recherche B, aucune campagne originale.

## Sources et domaine

Code historique vérifié commit 6384197e1afeb85299a9d193f75fc2fbd159aa4e, blob c8f86423bc06411119a730641a7944f497946e1b (rail.py conservé ici comme ../../dot/B1-possibilites-futures/rail.py). Résultat historique de même commit, blob 30d46f0ac36adc52b01b7dc7ff5ea61995f8b5d2. Confrontation indépendante 72f73339440837a18a524661f2a843a8520100f4, qualification ciblée 34cc10da99059ce4549661e7a1f9cb4215514816. Les sources historiques ne sont pas écrasées. DeepSeek et Meta AI : critiques rapportées dans confrontation indépendante; les assertions universelles sont contre-exemples/testées dans un cadre fini, pas acceptées comme lois. Le census séparé de 4 096 graphes est repris indépendamment par le coordinateur, pas compté ici en plus comme nouvelle exécution du présent lot.

L'instrument est un modèle discret d'un curseur sur rail passif idéalisé; positions 0–4, pads (A,B,A,C,D), bits de connexion 0–3, stock entier de pièces, compteur de slides permis, verrou (libre, temporaire avec deux attentes, permanent dans le modèle). Unité de coût = action conventionnelle; horizon = nombre d'actions, différent du coût. Un slide, scellage, hold ou attente coûte 1; clip et renew coûtent 2. Stock, cycles, temps et coût séparés. Le rail n'est pas un circuit électrique validé, ni une loi de fatigue ou de vieillissement. Probabilité de coincement après un slide hypothétique conditionnelle, jamais mesurée.

## Contrat B1

(F(s)) est le seul pad occupé. (S_{H,C}(s)) est l'ensemble des états atteints par au plus H actions, de coût total au plus C, incluant s. (R_{H,C}(s)=\{F(u):u\in S_{H,C}(s)\}). Les coûts minimaux associent à chaque état et fonction le moins de coût parmi trajectoires admissibles. Ce sont alternatives, pas fonctions simultanément réalisées. Ex. plusieurs pads accessibles au choix, un seul alimenté dans chaque état. Une tâche simultanée A et B est incompatible avec ce mécanisme (un seul curseur), sans implication universelle pour d'autres supports.

Après une action admissible a de coût c aboutissant à u (branche de probabilité positive s'il y a lieu), distinguer :
- **nouvelle décision / horizon frais** : comparer (R_{H,C}(s)) et (R_{H,C}(u)).
- **contrat global non renouvelé** : comparer (R_{H,C}(s)) et (R_{H-1,C-c}(u)). La seconde est incluse dans la première. La preuve est la concaténation du préfixe a et d'une continuation; elle vaut sous une dynamique inchangée, avec l'état suffisamment complet et sans réinitialiser les ressources. Les coûts avant ne dépassent pas c + coût restant. L'inclusion concerne l'atteignabilité existentielle par branche, pas une garantie uniforme sur les issues stochastiques.

Le témoin historique rail réversible position 2→3, H=C=1 : avant A/B/C; après frais A/C/D; fermeture B et ouverture D, alors que contrat global restant (0,0) = C, aucune ouverture. Pas de consommation ni rupture et le retour au point de départ coûte 1. Même fonction actuelle peut cacher des positions et futurs différents. Inversement, fonction différente peut coexister avec mêmes options à horizon long. L'instrument ne privilégie aucun sens de l'effet; population de contrôle complète définie ci-dessous.

## Contrat B2

Les moyens de transformation appartiennent à l'état et au contrat. Les rails sont reconfigurables uniquement si une pièce est disponible et la position est adjacente au segment. Clip bascule un bit et consomme un stock dans les deux sens. Renew consomme un stock et recharge jusqu'au cap; le nombre de cycles autorisés n'est pas un taux de vieillissement. Seal rend toutes transitions indisponibles **dans ce mécanisme**, sans prétendre irréversibilité thermodynamique ou indestructibilité. Hold impose deux waits, réversible au sens exact dans ce contrat. Politique extérieure interdit des actions sans altérer l'état matériel; sa levée change le contrat, non le coût de retour interne. L'ajout de stock à partir de l'extérieur est une comparaison de contrat et non une transition de l'ancien contrat. Aucun bénéfice n'est postulé.

| Catégorie | Contrôle positif | Contrôle opposé / nuance |
|---|---|---|
| Structurelle au modèle | Seal sans transition de sortie, invariant démontrable | Ne pas extrapoler à un verrou réel; hold n'est pas un seal |
| Sous budget/horizon | cycles à 0 et stock 1, renew + slide exige coût 3 et deux actions | coût 1 ne suffit pas; à coût 3 accès à A; financement reste distinct |
| Temporaire | hold → wait → wait ramène l'état exact à coût 2 | horizon 1 insuffisant; pas une impossibilité structurelle |
| Perte matérielle modélisée | clip ferme arête et consomme dernier stock; rails invariants ensuite (stock nul) | nouvelle pièce extérieure + clip permet réviser le contrat, non restauration gratuite |
| Consommation / remplacement | renew dépense une pièce, recharge le compteur; stock décroît toujours | sans action, stock conservé; si déjà au cap, renew interdit |
| Restriction politique | interdire right retire C à horizon un depuis 2 | lever interdiction restaure possibilités sans changement matériel |
| Dégradation probabiliste hypothétique | atteindre C depuis 0 en trois slides, q=1/3 → probabilité optimale 4/9 | q=0 : garantie 1 ; q=1 : C impossible ; succès existentiel ≠ garanti |
| Neutralité | identité, mêmes fonctions et coûts | distinction compte d'états / fonctions; retirer segment reliant A alias peut modifier positions mais pas fonctions |

Impossibilité finie prouvée lorsque les oracles énumèrent tout le domaine déclaré. Absence de retour à horizon court = inaccessible dans ce contrat, pas nécessairement structurel. Aucun solveur incomplet, timeout ou échec d'exécution n'est identifié comme impossibilité. Une limite arbitraire de calcul non prouvée rend le résultat inconnu. Dans le cas du seal et du stock nul, l'invariant fournit un argument indépendant de l'horizon dans le modèle; aucune preuve de nature matérielle réelle.

## Niveau 1 — expérience de pensée

Deux appareils rendent le même service A, mais le curseur est à 0 ou 2. Une seule action future : à 0, seule B peut être atteinte en plus de A; à 2, B et C. À horizon étendu toutes les fonctions redeviennent accessibles dans le rail libre. Le modèle peut faire apparaître une fermeture et une ouverture à horizon frais sans changement des moyens. La fonction actuelle seule ne prédit pas les futures alternatives; le résultat change si la tâche est satisfaite immédiatement, si les demandes sont alternatives ou simultanées, et si le budget global est dépensé.

## Niveau 2 — expérience papier (protocole indépendant, non exécuté matériellement)

Matériel : feuille, cinq cases 0–4 marquées A B A C D, quatre fiches segment (présent/absent), un pion, des jetons stock, un compteur de cycles et deux piles de jetons horizon/coût. Tout est conventionnel, aucune alimentation énergétique. Avant de commencer, recopier la table d'actions historique et fixer h,c, état initial, demande; noter en colonnes état, action, coûts/h restant, état suivant. Chaque action doit respecter l'adjacence, présence du segment, stock et verrou; retirer un jeton horizon et le nombre de jetons coût indiqué. Marquer les états successifs et **inclure l'état de départ**, puis regrouper par fonction et coût minimal. Faire deux passages indépendants par énumération des chemins et par liste de frontiers (en prenant le coût minimal par état à chaque profondeur). Ne pas mélanger la pile fraîche avec la pile globale.

Témoins à rejouer :
1. B1 rail libre, position 2, stock 0, cycles non limités, H=C=1. Écrire {A,B,C}, effectuer right, refaire une énumération avec H=C=1 frais: {A,C,D}; avec budget global restant zéro: {C}. Revenir left avec nouvelle unité de coût, pas avec l'ancienne épuisée.
2. B1 position 0 vs 2, même fonction A, H=C=1, comparer les ensembles; position 0 vs 1, H=C=5, mêmes alternatives malgré fonction différente. L'état courant n'est pas l'ensemble des options.
3. B2 position 1, rail ouvert, stock 0, cycles 3; poser hold, puis une attente (timer=1), puis une deuxième (libre). Comparer horizon 1 et 2 pour restauration. Poser seal sur une fiche réinitialisée : aucune transition autorisée, à distinguer d'un coût insuffisant.
4. B2 position 1, stock 1, cycle 0 : budget 1, impossible de renouveler; budget 3, renew (enlever un jeton stock, compteur=3), puis right. Consigner le stock consommé. Clip bascule un segment et consomme une pièce : renouveler de l'extérieur seulement sur une **nouvelle fiche de contrat**, jamais sans trace.
5. B2 politique right interdite depuis 2 : matériel identique et pas de C à un pas; carte d'autorisation rétablie dans une nouvelle question. Ne pas assimiler à un fil coupé.
6. Contrôle de biais : identité, puis suppression du segment entre B et A (position 1). La fonction A reste accessible par l'autre côté. Comparer les positions pour détecter le défaut malgré égalité des fonctions.
7. Coincement hypothétique : tirer parmi trois cartes équiprobables (2 libre, 1 scellé) après chaque slide. Réinsérer et mélanger chaque tirage si l'on simule q=1/3. La probabilité calculée de C en trois actions est 4/9 (scellage à l'arrivée sans effet sur la réussite). Les quelques tirages papier ne mesurent aucune fréquence matérielle. Contrôles q=0 et 1.

Le papier n'a pas été physiquement manipulé dans cet environnement; les séquences ont été vérifiées numériquement. Pour exécution indépendante future, consigner toutes les fiches, même sans ouverture/perte, comparer deux listes valides, photographier si pertinent. Niveau 2 est protocole prêt, pas « mesure réalisée ».

## Niveau 3 — réexécutions réellement effectuées

Python 3.12.16, bibliothèque standard. Historique : sortie comparée à résultat historique hors champs plateforme/version; égalité totale des autres valeurs. 23 040 comparaisons exactes, 76 800 transitions, 7 968 ressources, 640 monotonicité horizon/budget, 80 causalité, zéro divergence. Les deux oracles du rail sont algorithmiquement distincts (frontières min-coût et DFS avec transition indépendante); ils partagent le modèle déclaré. Ils ne testent pas la conformité physique du modèle.

Contrôles nouveaux : population préfixes fixée avant exécution, produit cartésien complet 5×16×2×4×4 = 2 560 états, trois contrats (nominal, politique left interdite, jam 1/3 sans maintenance), trois paires H,C (1,1),(2,2),(3,4); inclure tout préfixe admissible et toutes issues positives; aucun filtrage par effet. 22 400 contrôles d'inclusion globale d'états/fonctions et coûts, tous comparés par BFS/DFS, zéro ouverture globale. Frais : 13 134 identités d'ensembles, 6 950 pertes seules, 2 240 ouvertures seules, 76 mixtes. Le nombre 2 316 d'ouvertures fraîches n'est PAS une fréquence physique ou un gain absolu; c'est un compte de préfixes et issues, pas d'états uniques. Pas de calibration empirique : les paramètres sont conventions et la qualification est une population définie; la future campagne devra s'appuyer sur un domaine et paramètres indépendamment fixés. 

Probabilités : 3 840 comparaisons supplémentaires entre Bellman exact (Fraction) et arbre de politiques explicite avec transitions indépendantes, couvrant 5 positions, 4 masques, 4 compteurs, 3 q, 4 tâches, H=0…3, coût=H. Zéro divergence. 12 témoins de catégories, y compris neutralité, simultanéité impossible dans le rail et probabilités extrêmes. 5 mutants différenciés : oubli des cycles, politique, attente, renouvellement erroné de budget global, segment absent. Détection fonctionnelle conditionnelle, pas couverture universelle. L'alias d'A à deux positions montre un mutant qui modifie états mais non fonctions : contrôle négatif indispensable. Historique du défaut de test : premier témoin de segment absent à position 1 ne modifiait pas les fonctions; l'assertion « toute mutation détectée par fonction » échouait. On n'a ni supprimé la difficulté ni changé le mécanisme; conservation du témoin neutre (détecté par positions), ajout du témoin discriminant position 2. Réexécutions finales bit à bit égales, SHA-256 e83184f5b014347a80d18fc67548f83cb482b3b64128062a027b8e71dedcc9e1. Les comptes du programme sont des vérifications de contrats, pas des résultats d'un programme de recherche originale.

## Niveau 4 — substrat spécialisé, non réalisé

Le rail de contacts de laboratoire à très basse tension, dispositif civil passif, peut illustrer état mécanique du curseur et service électrique discret via voyants ou résistance de continuité. À établir indépendamment : géométrie et possibilités de déplacement, connectivité réelle, contact simultané/transitoire, résistance de contact, temps, courant et sécurité, effort et usure sous cycles, température, incertitudes de mesure, source de réinitialisation et coût de restauration. Ne pas importer le compteur hypothétique de 3 cycles comme loi du matériau. Le réel peut donner chevauchement de contacts (alors F n'est plus singleton), mauvais contacts, rebond, résistance et dégradation non modélisés; ce seraient des falsifications du modèle, et non écarts à masquer. Alternative mécanique civile : rail avec loquet et pièces de rechange, définir déplacement, effort, énergie, délai de libération et usure avec instruments adaptés. Aucun équipement acquis ni assemblage/mesure réalisé. Les autres analogies biologiques/organisationnelles ne sont pas des preuves multidisciplinaires. Niveau 4 explicitement non qualifié; ne pas lancer.

## Antériorités / limites

Chen & Wei, 2026, DOI 10.1016/j.isatra.2026.09.021, « Certified supervisory recovery and scheduling for automated manufacturing systems under diagnosis delay » : résumé et introduction qualifiés au commit 34cc10d, texte intégral non vérifié. Préservation des options de récupération sous diagnostic différé est déjà traitée. Lange & Middendorf 2005, DOI 10.1016/j.jpdc.2005.01.003 : hypercontextes et possibilités de reconfiguration. Atteignabilité, jeux sous information partielle, contrôles de viabilité, robustesse récupérable et abstraction de commande encadrent la conception; voir registre ciblé cité. La concaténation des chemins est classique. Aucun énoncé de priorité scientifique, aucune nouvelle loi. Limites : famille de rail petite, paramètres discrets, observation des états complète pour B1/B2, aucune unité physique validée, aucune conséquence universelle pour d'autres systèmes; hypothèses et générateurs des futures recherches doivent être indépendants et comporter contrôles neutres, positifs et négatifs.

## Reproduction et verdict

Dans ce répertoire :
```sh
python3 ../../dot/B1-possibilites-futures/rail.py > rerun_rail.json
python3 controle_consolidation.py > rerun_consolidation.json
python3 - <<'PY'
import json
S=json.load(open('../../dot/B1-possibilites-futures/resultat-brut.json'))
T=json.load(open('rerun_rail.json'))
assert {k:v for k,v in S.items() if k not in ('platform','python')}=={k:v for k,v in T.items() if k not in ('platform','python')}
S=json.load(open('consolidation-brut.json')); T=json.load(open('rerun_consolidation.json'))
assert {k:v for k,v in S.items() if k not in ('platform','python')}=={k:v for k,v in T.items() if k not in ('platform','python')}
PY
```

B1 et B2 : **qualifiés analytiquement et numériquement dans leur contrat mathématique fini**, non qualifiés physique. Le niveau papier est défini, non exécuté avec matériel. Les témoins montrent explicitement que des hypothèses peuvent être fausses : même état de fonction et destinations différentes, impossibilité sous budget sans irréversibilité structurelle, ressource consommée ou possibilité conservée sans effet, faux gain issu du renouvellement. Ces instruments peuvent engager une future recherche **objective sous contrats préfixés et des populations non choisies par résultat**, sans garantir découverte ni portée universelle. Il reste nécessaire de formuler les questions futures et leurs systèmes révélateurs indépendamment des témoins de qualification. 
