# B3 — Observation 02 : restaurer une fonction, restaurer une organisation, préserver des possibilités

Direction scientifique : Ir Gilbert BEMWIZ. Recherche B indépendante. Campagne computationnelle, non mesure physique.

## Contrat et protocole

Moteur B3 qualifié chargé sans modification (SHA-256 dfa7c208b20d5df14701df8bdc68e1dfcda92ef3a944492415a0a1de7b8ff765). Quatre nœuds S,A,B,T, cinq arêtes SA,AT,SB,BT,AB, actions connecter/déconnecter (1), installer (2). L'état exact inclut présence, connexions, verrouillage, fils libres, stock de pièces typées, arêtes autorisées, identité de remplacement (proxy). Fonctions : connexion S–T (service), S–A, S–B, deux chemins disjoints S–T (redondance). Les 15 demandes futures sont simultanément réalisables à leur état terminal individuel; elles ne sont pas garanties successivement.

400 interventions exploratoires indépendantes de la première campagne et 240 holdout à perturbations composées (perte de relais et interdiction topologique en plus de coupure). Graine 994731, sans sélection par résultats. Les combinaisons état/événement/contrats sont distinctes dans leurs groupes. Tous partent avec service; 569 configurations initiales ont deux relais : aucune estimation de fréquence dans tous les systèmes.

Deux étapes : restaurer service avant H∈{3,4,5} actions et C∈{3,4,6} unités; depuis chaque état restauré atteindre une demande future. Deux conventions : budget/horizon total Htot,Ctot avec consommation cumulative, ou fenêtre renouvelée fixée à 2 actions/2 unités, sans renouveler la matière. Le coût initial n'est pas effacé dans la comptabilité. Les coûts complets dans ce contrat incluent toutes les actions des deux étapes, stock et remplacement; aucun temps de panne, énergie, fatigue, coût d'observation ou coût matériel physique n'est chiffré. Les interruptions pendant transformations sont autorisées.

DP exacte par étape et état, conservation des couples (actions, coût) non dominés par état. Pour chaque état de restauration, calcul des coûts futurs minimaux pour les 15 demandes sous les deux conventions. Pareto : actions initiales, coût initial, inclusion de la fonction immédiate et coûts futurs cumulativement contraints pour toutes demandes. Cibles : service, toutes fonctions originales simultanées, configuration de rôles (p,e), série (p,e,repl), état intégral.

## Résultats effectivement exécutés

| Quantité | Développement | Holdout |
|---|---:|---:|
| Interventions |400|240|
| Pertes initiales service |185|197|
| Pertes restaurables dans contrat |137|71|
| Cas service réalisable (y compris service intact) |352|114|
| Candidats état/coût/actions |1390|239|
| Candidats Pareto |706|217|
| Toutes fonctions originales réalisables |292|54|
| Rôles restaurables |276|24|
| Série restaurable (proxy) |264|19|
| État intégral restaurable |115|0|
| Service moins coûteux que toutes fonctions (quand les deux réalisables) |55|25|
| Service moins coûteux que rôles |93|13|
| Service moins coûteux que série |84|10|
| Service moins coûteux que état intégral |28|0|

Parmi les cas avec perte initiale, écarts stricts service/rôles 8+3, service/série 5+2, service/toutes fonctions 10+9. L'absence de restauration intégrale holdout ne signifie pas impossibilité physique : changements exogènes d'arêtes autorisées, d'identité et de verrous ne sont pas annulables par les actions autorisées.

**Possibilités futures :** témoin strict = il existe un état service restauré non conforme à la cible plus exigeante, et une demande future inaccessible depuis aucun état conforme à cette cible sous le même contrat.

| Cible plus exigeante | Cumulative dev./holdout | Fenêtre renouvelée dev./holdout |
|---|---:|---:|
| Toutes fonctions originales |1 / 0|1 / 0|
| Rôles |1 / 0|18 / 1|
| Série |1 / 0|18 / 1|
| État intégral |0 / 0|7 / 0|

Les lignes se recouvrent. La préparation initiale modifie davantage les options dans la fenêtre renouvelée; ne pas assimiler ces cas à un avantage total. Aucun avantage cumulatif strict reproduit en holdout.

### Témoins et contre-épreuves

- **development:352** (perte réelle de service) : origine SB+BT, BT verrouillée. Coupure BT non salvagée, un fil disponible; H=3,C=3, Htot=5,Ctot=4. Voie exacte rôle/série : reconnecter BT (coût1), maintient S–T et S–B. Alternative : connecter SA, déconnecter SB, connecter AT (coût3), maintient S–T mais pas S–B. Avec deux fils seulement, demande conjointe S–T et S–A exige SA+AT, inaccessible depuis SB+BT avec effort restant 3 (quatre actions nécessaires). À l'issue de l'alternative cette demande est déjà vraie. Ce choix protège une option spécifique et abandonne l'autre port; il ne domine pas globalement. Le retrait de verrou est imputé à la coupure exogène. Les deux stratégies existent avant révélation de la nouvelle demande; aucune garantie causale déduite.
- **holdout:125** : perte de B, seules SB,BT,AB autorisées. Réparation exacte rôle/série : installer B puis SB,BT, coût4. Autre stratégie : installer aussi A, coût6; mêmes fonctions immédiatement, mais S–A devient une action de coût1 au lieu de deux actions coût3. Dans le créneau renouvelé (2 unités), seule la préparation supplémentaire permet S–A. En comptabilité cumulative (Ctot=9), les deux chemins coûtent 7 jusqu'à S–A : aucun avantage total démontré. Contre-exemple précis à l'inférence « nouvelle option future = économie totale ». L'installation supplémentaire consomme le stock A.
- **holdout:25** : restauration service coût1 (SB+BT), fonctions originales coût4 (avec A). La restauration rapide garde l'ensemble des options ultérieures conjointes accessible sous enveloppe totale; elle ne fournit pas une demande inaccessible à la restauration complète. Les coûts futurs résiduels diffèrent, la préparation complète fournit les trois fonctions déjà au point de bascule. 27 cas analogues du holdout (cibles jointes réalisables, alternative moins exacte, aucun témoin strict cumulatif). Ne pas prétendre que toute restauration partielle protège des options autrement perdues.
- **development:0**, contrôle sans perturbation effective : préparation A coûte2, ouvre S–A dans fenêtre renouvelée via une action; garder état exact coût0 puis installer A et connecter coûte3 dans fenêtre future. Dans budget total les deux confèrent S–A. Un effet sur la latitude peut donc venir de préposition de ressources indépendamment de dommage.

## Contre-vérification

Oracle Python réimplémentant transitions, connectivité, coupe, exhaustive sans invocation du moteur JS. Échantillon préétabli par pas d'index et premiers témoins de chaque groupe : 58 interventions, 272 profils futurs conjoints et 11 lignes de témoins stricts vérifiés, zéro désaccord; chemins rejoués. Données brutes intégrales : états, coûts, actions, matière, demandes, Pareto, témoins et paramètres. Reproduction JS à graine figée : gzip identique octet à octet. SHA256 brut 1f727e8ba9a370c515dbf3178d6d3fb31ea00c334c9006675730853a9bb88474. Exécuter dans ce dossier node observe.mjs /chemin/vers/b3.mjs puis python verify.py.

## Verdict

Deux causes distinctes : concurrence des demandes sous ressources matérielles fixes et préparation temporelle d'une option par investissement anticipé. Résultats classiques au niveau de la robustesse récupérable et de l'atteignabilité; la séparation de l'horizon renouvelé et du coût total est déterminante. Antériorités pertinentes déjà vérifiées en observation 01 : Liebchen et al., Recoverable Robustness (2009), DOI 10.1007/978-3-642-05465-5_1; Reissig et al., abstraction et raffinement par relations de feedback, DOI 10.1109/TAC.2016.2593947; Qi et al., récupération des robots modulaires, DOI 10.1002/aisy.202300774. Aucun nouvel audit exhaustif de priorité dans cette campagne de confirmation. Évaluations sous coûts physiques, réparation/remplacement réels, usure, continuité du service et incertitude non identifiées. Conserver le témoin strict comme terrain, suspendre généralisation empirique et revendication de supériorité universelle de restauration partielle.
