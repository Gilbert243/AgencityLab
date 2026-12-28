# B4 — Prédictibilité, information et coût de détermination

**Direction scientifique : Ir Gilbert BEMWIZ. Qualification instrumentale, 28 décembre 2026.** Référence Porte I-R/III-R, et contrôle historique DP causal (864 000 contrats) conservé sans répétition. Ce laboratoire porte sur un nouveau support minimal d'expérience de pensée avec transitions définies, pas une nouvelle théorie.

## Contrat scientifique (23 rubriques)

1. **Phénomène.** Deux récepteurs présentent même fonction de base mais différentes sorties possibles sous reconfiguration ; une décision préalable peut consommer les moyens de satisfaire une demande ultérieure.
2. **Question.** Quelle observation avant engagement permet de certifier les options préservées et une politique causale sous ressources, horizon et révélation de demandes ?
3. **Composants.** Un connecteur bus avec service de base indépendant, deux orientations de prise 0/1, deux ports fonctionnels X/Y, un ou deux jetons de sertissage (keys). Modèle abstrait de câblage civil.
4. **Organisation.** Permutation interne cachée perm∈{0,1} ; masque health∈{0,1,2,3} des ports valides. La permutation échange exactement les deux sorties ; sortie observée = permutation(orientations) ∩ health.
5. **État initial.** Aucun sertissage, service de base actif pour tous les états cachés ; états ultérieurs orientation(s) engagée(s), réserves restantes, effort, nombre de pas. Monde latent est constant pendant chaque scénario.
6. **Fonctions.** D1 X, D2 Y, D3 X et Y simultanément (masques 1,2,3). Capacité présente du bus distincte du répertoire futur des ports ; aucun score de richesse universel.
7. **Transformations.** Avant révélation : sertir une orientation, les deux si stock/effort/horizon le permettent, ou attendre seulement dans le contrôle wait. Après révélation : stop, basculer si reversible et une prise, ou ajouter l'autre prise si stock.
8. **Moyens.** Keys, réversibilité déclarée, budget d'effort C et horizon H ; chaque installation engage une clé et un effort, une bascule réversible ajoute un effort sans clé supplémentaire.
9. **Modification des moyens.** L'engagement d'une clé en version irréversible empêche de l'utiliser autrement ; une réserve double ou un mécanisme réversible fournit un moyen supplémentaire, distinct de l'information.
10. **Lois.** Permutation de bits et intersection de masques, inventaire entier, transition déterministe conditionnelle au monde. Ce ne sont pas des lois de tension, puissance ou comportement matériel calibrées.
11. **Ressources.** Nombre de clés, étapes, effort par opération, coût d'observation (unités synthétiques), volume de modèle (paires monde-demande), coût de calcul (évaluations). Aucun total arbitraire entre unités.
12. **Information.** Avant choix : none (service de base), continuity (signal idéal 1/4 ou 3/4, bin width en quarts), health, global (perm+health). Après choix : masque de sortie observable, demande révélée, première action connue. Information postérieure n'est jamais gratuite avant décision. Bruit non modélisé ; quantification seule.
13. **Demandes.** Family de masques possibles, connue ou révélation après engagement. Les scénarios de monde et demande sont produits en produit cartésien explicite, pas choisis après résultat.
14. **Horizon.** Une étape ou deux dans les témoins, actions initiales doubles comptent deux. Une recourse après révélation peut consommer le reste.
15. **Budgets.** Keys, effort C, horizon H, observation O et limite d'évaluations distincts. Observation dépassant O = OBSERVATION_INADMISSIBLE ; travail interrompu = UNKNOWN.
16. **Tolérances.** Fonctions exactes ; observation quantifiée par arithmétique entière sur quarts, largeur 4 (coarse indistinguable) ou 2 (fine distincte), sans erreur perturbative inventée.
17. **Préservation.** Pour chaque monde, demande accessible avant et encore possible après une action fixée sous même budget total ; distinguer de la garantie causale sur tous mondes.
18. **Disparition.** Demande précédemment accessible et non réalisable après action sous ressources restantes, peut être révélée tardivement.
19. **Ouverture.** Avant sertissage seuls bus actif et aucun port engagé ; les ports actuels peuvent s'ouvrir. Dans ce modèle à budget total commun, l'ensemble futur post-action est un sous-ensemble de celui préaction : l'ouverture stricte de possibilités futures n'est pas forcée par construction, témoin négatif. Elle exigerait changement de contrat, horizon renouvelé ou dynamique d'apport externe.
20. **Restauration.** Après demande révélée, politique stop/bascule/ajout ; l'oracle calcule l'effort minimal par demande et monde lorsque clairvoyant. Certificats causaux retournent maximum effort, clés et étapes effectivement requis par le témoin.
21. **Variables.** Permutation, santé, précision/coût d'observation, demandes, ordre, clés, réversibilité, horizon, effort, budget d'observation/travail.
22. **Réfutation.** H0 contrôle central par jeu de croyance ; H2 testé en comparant observation locale coarse/fine et complète, H3 par une vs deux clés et réversibilité. Possibilité de NO_GUARANTEE même plein état si demande inconnue, ou OFFLINE impossible si port dégradé. Refus de garantie n'est pas preuve de nouveauté.
23. **Limites.** Un seul engagement initial et une recourse discrète, monde fixe, observation post-action parfaite, aucune dynamique probabiliste, horizon minuscule, aucune calibration physique ou démonstration d'originalité. Les coûts de conception réels restent inconnus ; le nombre de paires de modèles est un compteur.

## Oracles et comparateurs

1. Offline : monde ET demande connus avant choix, énumération des séquences admissibles (upper bound, non concurrent équitable).
2. Jeu à information partielle : partition selon observation initiale et demande si connue ; une action commune à toute cellule ; partition après par masque de sortie et demande (une recourse commune à chaque cellule). Intersection des actions admissibles, preuve sous information donnée.
3. Oracle indépendant énumère toutes les affectations de recourse avant test sur les scénarios ; ne passe pas par l'intersection d'admissibilité.
4. Contrôle de certificat : chaque politique retournée est ré-exécutée sur chaque monde/demande compatible, coût max calculé.
5. Prédiction pour une action fixée : ensemble monde compatible, options pré/post et coûts clairvoyants, certificats YES seulement si chaque monde satisfait, NO si aucun, UNKNOWN si divergents. Compare à une prédiction naïve par représentant arbitraire (pas une méthode industrielle).
6. Limite de travail certifiée : si le calcul n'a pas terminé sa preuve dans la limite d'évaluations, réponse UNKNOWN et aucune politique promise. L'observation inadmissible reste un autre statut.

La satisfaction de chaque demande séparément et la possibilité de recourse clairvoyante dans chaque monde ne garantissent pas la politique causale. Les prédictions 5 ne prétendent donc jamais certifier le jeu 2. L'instrument ne représente pas des garanties probabilistes ni un résultat empirique de terrain ; le contrat uniforme exact est le seul contrôlé.

## Antériorités / filtre Chen–Wei

Réutilise les références et décisions de qualification-internationale-ciblee. Chen & Wei, [10.1016/j.isatra.2026.09.021](https://doi.org/10.1016/j.isatra.2026.09.021), ISA Transactions 178, 487–505, éditeur accessible (résumé, introduction, extraits ; nouvelle recherche ciblée du texte intégral le 28 décembre, non trouvé gratuitement). Ils étudient déjà des actions prédiagnostic qui préservent récupération pour chaque hypothèse compatible, composition de contrats et horaires. Ici un petit faisceau déterministe, objectifs booléens, comparaison causal/hors ligne ; aucun résultat concurrent complet de leur DES, pas de nouveauté du jeu.
Haddad et al. [10.4230/LIPIcs.CONCUR.2026.37](https://doi.org/10.4230/LIPIcs.CONCUR.2026.37), diagnostic actif et coûts ; Reissig et al. [10.1109/TAC.2016.2593947](https://doi.org/10.1109/TAC.2016.2593947), raffinements ; Coppola et al. [10.1016/j.automatica.2026.113129](https://doi.org/10.1016/j.automatica.2026.113129), abstractions avec garanties ; Lange et Middendorf [10.1016/j.jpdc.2005.01.003](https://doi.org/10.1016/j.jpdc.2005.01.003), hyperreconfiguration ; Nguyen et Vu [arXiv:2609.06582](https://arxiv.org/abs/2609.06582), directions d'observabilité cachées (pas réouverture de ce chantier). La future comparaison à ces méthodes doit facturer même modèle, mêmes observations et garanties ; l'énumération seule n'est pas le meilleur comparateur de performance.

## Validation exécutée

`node b4.mjs > b4-reproduction.json` reproduit la sortie ; contrôle initial effectué réellement par évaluation JS V8 sans dépendance. 13 cas nommés et 288 configurations générées, 301 comparaisons des solveurs, 1 956 évaluations robustes, 3 223 626 évaluations de politique exhaustive, 17 640 vérifications offline, 410 829 politiques complètes examinées, **40** certificats de politique rejoués sans erreur, **408** contrôles du budget de travail à zéro ou partiellement consommé, tous UNKNOWN comme attendu. Prédiction : 781 décisions certifiables et 272 abstentions (aucun faux certificat uniforme) ; la méthode représentante naîve produit 272 décisions non uniformément valides sur 1 053, comptage agrégé dans ce corpus synthétique et non taux terrain. Sortie brute inclut les 13 contrats détaillés et les 288 lignes générées, champs fail vides. Ne pas assimiler le volume de tests ou évaluations à un gain calculatoire démontré (oracle complet privilégie indépendance, pas efficacité).

| Cas | Hors ligne uniforme | Politique causale |
|---|---|---|
| Demande X connue, perm cachée, aucune observation | oui | non |
| Idem, observation coarse | oui | non |
| Idem, observation fine locale | oui | oui (coût observation 2) |
| Idem, globale | oui | oui (coût observation 3) |
| Locale fine au-dessus budget | oui | observation inadmissible |
| Demande X/Y inconnue, global, clé unique | oui | non |
| X/Y inconnue, deux clés | oui | oui |
| X/Y inconnue, clé réversible | oui | oui |
| Attente autorisée avant demande | oui | oui (observation fine connue) |
| Port parfois absent, demande X | non | non |
| X+Y simultanés, une clé | non | non |
| X+Y simultanés, deux clés | oui | oui |
| Deux clés mais effort limité à 1 | oui | non |

**Aptitude :** instrument minimal implémenté, exécuté, vérifié numériquement à arithmétique exacte entière, zéro divergence. Aucune validation matérielle, aucun nouveau théorème. Poursuite conditionnelle : mesurer une vraie opération civilisée de reconfiguration de connecteurs avec coûts observables, comparer à superviseur robuste, abstraction à retour contrôlé et modèle complet aux mêmes garanties. Instrumentaliser un diagnostic sur le port et vérifier indépendamment la précision, le bruit, les dommages éventuels de mesure, les coûts de maintien et le domaine de validité. Ne pas faire l'équivalent d'un diagnostic hors ligne en ignorant la consommation matérielle. Avant recherche originale, obtenir texte complet de Chen–Wei et comparer contrat ex ante et composition, au-delà de ce modèle élémentaire.
