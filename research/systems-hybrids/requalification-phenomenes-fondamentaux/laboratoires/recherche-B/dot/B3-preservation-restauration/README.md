# B3 — Préservation et restauration fonctionnelles

**Direction scientifique : Ir Gilbert BEMWIZ. Qualification instrumentale, 28 décembre 2026.** Modèle abstrait, aucune validation physique, aucune découverte revendiquée. Réutilise le cadre de Porte I et la distinction classique robustesse/atteignabilité, sans répéter les 864 000 contrats du dossier investigation-approfondie.

## Contrat scientifique (23 rubriques)

1. **Phénomène.** Une perte de composant ou de relation affecte le service et ses possibilités de restauration ; une autre organisation peut rétablir le service.
2. **Question.** Quelles fonctions et quelles configurations sont accessibles après une perturbation, sous ressources et horizon déclarés ?
3. **Composants.** Quatre rôles S (source), T (terminal), A et B (relais). S/T obligatoirement présents ; un remplacement de chaque rôle A/B peut être en réserve.
4. **Organisation.** Cinq emplacements de câbles S-A, A-T, S-B, B-T, A-B ; chacun unité de capacité, orientation non privilégiée, câbles effectivement installés et éventuellement verrouillés. Le masque allowed décrit les connexions physiquement admises dans le modèle.
5. **États.** Sept coordonnées entières : p (rôles présents), e (câbles), lock, free (câbles libres), stock (relais de remplacement), allowed, repl (rôles occupés par un substitut). Initial nominal S-A-T avec A relié, B en réserve, deux câbles engagés. Les témoins supplémentaires modifient explicitement ce départ.
6. **Fonctions.** Service S-T, accès au port A ou B, redondance par deux chemins disjoints en arêtes. Distinctes des états. Configurations de rôles (p,e), de série proxy (p,e,repl), et état complet (sept coordonnées) trois objectifs distincts.
7. **Transformations.** Connexion/déconnexion admissible, pose d'un remplacement absent. Pas de suppression volontaire de modules ; les perturbations sont des événements exogènes.
8. **Moyens.** Câbles libres, stock de relais, connecteurs autorisés, absence de verrou empêchant la déconnexion.
9. **Modification des moyens.** Perte de câbles, destruction de relation, suppression du rôle A ou B, changement de masque allowed, verrouillage initial du câble ; récupération de câbles si salvage=true. Supplément de câble déclaré, jamais gratuit.
10. **Lois.** Continuité d'un graphe non orienté ; conservation câbles installés + libres lors d'une opération, conservation du total rôles présents + stocks de relais lors d'une installation ; capacité maximale par minimum de coupe, vérifiée séparément par énumération des chemins disjoints. Ce sont des lois mathématiques/choix de modèle, non une loi de courant électrique mesurée.
11. **Ressources.** Chaque pose/retrait câble consomme une unité synthétique d'effort et un pas ; pose du relais deux unités d'effort et un pas. Les coûts ne sont ni watts ni joules. La destruction perturbe les stocks selon la règle déclarée.
12. **Information.** État complet ici observé pour les oracles. Les états cachés appartiennent à B4.
13. **Demandes.** Fonctions cibles fixées avant restauration. Un invariant de service continu optionnel interdit de le rompre pendant les opérations ; sinon mesure terminale seule.
14. **Horizon.** Nombre maximal de transformations H ; H=0 inclut le départ, démonstration de fonction présente sans opération. Oracle sans limite sur le graphe fini en complément.
15. **Budgets.** C, somme entière d'efforts synthétiques, et H séparés ; stocks ne se compensent pas par C sans action autorisée.
16. **Tolérance.** Exacte et booléenne, pas de flottant ; capacité d'arête exactement 1 dans le modèle.
17. **Préservation.** Fonction présente avant/après ou sur toute trajectoire si keep l'impose ; distinguer de possibilité d'atteindre plus tard.
18. **Disparition.** Une cible accessible auparavant mais inaccessible sous le nouveau contrat ; le programme fournit chaque ensemble et coût, pas seulement taille.
19. **Ouverture.** Une cible devient accessible à partir du nouvel état/horizon contractuel. Aucun principe de création universelle : au même horizon total et sans apport externe, une action connue ne peut créer une cible absente de la fermeture des actions antérieures.
20. **Restauration.** Coût minimal de retrouver service, configuration de rôles, configuration de série proxy ou état complet. Verdict au-delà du contrat distinct d'inaccessible dans le graphe fini.
21. **Variables.** Pertes, câbles récupérés/perdus, réserves, masques, verrouillage, horizon et budget, maintien continu, redondance et type de cible.
22. **Réfutation.** H4/H5 non présupposées : contrôles de mêmes composants et câbles avec relations différentes, différence des moyens de connexion, et cas où absence/préservation de relation est sans enjeu du fait de redondance. Falsifier les prédictions par oracle indépendant et simulation d'un témoin d'action ; ne rien conclure d'une seule configuration.
23. **Limites.** Identité série approximée par repl (pas de vrais identifiants uniques), stocks d'un seul exemplaire par rôle, petite topologie fixe, pas de charge, d'usure ou d'énergie, pas de dégradation probabiliste, pas de commande partiellement observée, pas de validation physique ou certification internationale.

## Oracles et comparateurs

DP exacte par couches H, coût minimal par état à chaque couche ; la dominance à profondeur et état identiques est valide car les transitions et contraintes futures ne dépendent que de cet état. Comparaison indépendante à DFS qui énumère toutes les trajectoires bornées sans dominance ; comparaison même dictionnaire état→coût minimal et cibles→coût. Dijkstra sans horizon ni budget (coûts positifs et espace fini) distingue restriction contractuelle et absence de chemin dans le modèle. Capacités : coupe minimale vs parcours et packing disjoint. Bilans de transition vérifiés durant génération.

Cette comparaison mesure admissibilité/effort abstrait et volumes de calcul (états, visites et transitions). Elle n'est pas un benchmark d'algorithmes industriels ni une économie matérielle. Pour la future campagne comparer au cadre de robustesse récupérable (Liebchen et al., DOI 10.1007/978-3-642-05465-5_1), hypercontextes (Lange–Middendorf, DOI 10.1016/j.jpdc.2005.01.003), restauration de modules (Qi et al., DOI 10.1002/aisy.202300774), et abstractions certifiables (Reissig et al., DOI 10.1109/TAC.2016.2593947). Ces références ont été qualifiées dans les dossiers antérieurs ; pas de nouvelle reproduction de leurs expériences. Chen–Wei, DOI 10.1016/j.isatra.2026.09.021 : filtre de la future originalité encore incomplet (extraits éditeur accessibles, texte intégral non obtenu).

## Vérification effectivement exécutée

Le script ci-joint a été évalué dans un moteur JavaScript V8 sans dépendance externe, puis sa sortie enregistrée. Commande de reproduction indépendante : `node b3.mjs > b3-reproduction.json` puis comparer le JSON à `b3-output.json`. Le champ fail doit être vide. 13 contrôles nommés, 164 générés sans calibration : **177** comparaisons DP/DFS sur coûts de cibles et états, 41 comparaisons coupe/chemins, 176 inversions d'une opération, 10 poses de remplacement (bilan stock), 2 239 visites DP et 8 107 visites DFS, zéro écart. Sortie brute contient 13 scénarios complets avec séquences et coûts et les 164 lignes générées compactes.

Cas décisifs :

| Cas | Coût service | Configuration de rôles | Conclusion |
|---|---:|---:|---|
| Intact | 0 | 0 | Contrôle positif |
| Câble coupé mais récupéré | 1 | 1 | Restauration de relation |
| A perdu, réorganisation B | 4 | impossible | Fonction sans configuration initiale |
| Même cas budget 3 | hors contrat | impossible | Dijkstra trouve coût 4 : non impossibilité globale |
| A perdu, substitut de même rôle | 4 | 4 | Série originelle non restaurable |
| Composants présents, câbles perdus | impossible | impossible | Moyens matériels absents |
| Câble supplémentaire | 1 | 1 | Restauration avec supplément |
| Relations verrouillées | impossible | impossible | Contrôle négatif |
| Mêmes composants/quantité de câbles/verrous, bonne organisation | 0 | impossible | Effet de la relation sur service |
| Même mauvaise organisation sans verrou | 2 | impossible | Limite des moyens de transformation |
| Connexions possibles insuffisantes | impossible | impossible | Restriction de topologie |
| Perte de redondance | 0 | impossible | Service conservé, deuxième chemin perdu |
| Redondance réparée avec maintien du service | 0 | 1 | Préservation continue et restauration |

Les mots « impossible » ci-dessus sont limités au graphe et contrat tels que définis. Aucun solveur divergent, pas de simulation d'un câblage réel ; le contrôle de conservation porte sur les opérations autorisées, pas la matière totale d'un dispositif excluant les casse/pertes. Aucun nombre d'états ne représente directement richesse fonctionnelle.

**Aptitude :** instrument minimal implémenté, exécuté, contrôlé par comparateurs indépendants dans le même modèle, utilisable pour confronter les hypothèses H3/H4/H5 ; **pas de validation physique**. Pour le futur : modules civils réassemblables à connecteurs identifiés, inventaire séparé des pièces de réparation, essais de maintien d'un signal sûr et non critique, mesures réelles d'usure/coût/temps, variation des propriétés de résistance et de verrou, comparaison de plusieurs topologies et témoins hors calibration. Conditions pour valider une prédiction : même contrat, observables fixées, mesure reproductible, témoin de récupération effectif. Ne pas généraliser à toute architecture.
