# A3 — Mécanismes d'acquisition et conservation (étoile résistive)

Direction scientifique : Ir Gilbert BEMWIZ. Proposition indépendante dans Recherche A, 28 décembre 2026. **Instrument numérique qualifié sur son petit domaine**, non découverte et non validation matérielle. 

## Contrat scientifique

1. Phénomène : une stratégie peut échouer même lorsque l'acquisition cumulative est physiquement accessible sous des contraintes explicites, en distinguant l'incompatibilité statique, l'inaccessibilité, la perte temporaire et l'échec de règle.
2. Question : distinguer les causes H0/H2/H3 dans des cas contrôlés. H4 n'est pas identifiable ici (laboratoire A4) ; H1/H5 ne sont pas démontrées.
3. Système : étoile ohmique passive, trois sources idéales à potentiel imposé et un noeud flottant mesuré à haute impédance. Deux conductances ajustables g1,g2 ; troisième conductance positive fixe f.
4. État initial : g1,g2 entiers dans {1,…,K}, capacité A déjà réalisée. L'acquisition historique de A n'est ni simulée ni gratuite par affirmation : elle est hors contrat.
5. Capacité : fonction d'entrée-sortie, vérifiée pour une excitation et une tolérance.
6. Tâche A, puis B : entrées (1,0,0) et (0,1,0) respectivement ; sortie commune mesurée dans deux essais distincts. Cible de tension rationnelle et erreur absolue rationnelle acceptable. La satisfaction est vérifiée exactement.
7. Transformations : une écriture admissible modifie une seule conductance de ±1 dans la grille ; option de coordonnée verrouillée, option de sens croissant seulement. Pas d'écriture simultanée ni transition libre continue.
8. Lois : Ohm et KCL donnent G=g1+g2+f>0, u=(g1 V1+g2 V2+f V0)/G. Pour chaque tâche, perte L=.5(u−target)^2, gradient dL/dg_j=(u−target)(V_j−u)/G. Positivité garantie. Grille et verrouillage sont hypothèses de commande, pas propriétés intrinsèques de tout résistor.
9. Règles comparées sur les mêmes actions : gradient coordonné libre, ordre décroissant de pente et acceptation seulement en cas de diminution stricte ; seuil τ sur le module du signal ; ancrage quadratique λ/2 ||g−g_initial||² ; filtrage de mouvements adjacents A-admissibles (proxy de projection discrète, pas projection euclidienne générale) ; optimisation gloutonne jointe L_A+L_B ; contrôle localVoltage signal (u−target)(V_j−u)=G fois le gradient. Ce dernier a le même ordre de préférences et exige une diffusion de l'erreur, une sélection et une évaluation centrale ; ce n'est ni un mécanisme autonome local physique, ni EP/CL/AL. Avec une sortie unique cette maquette ne permet pas de distinguer les trajectoires EP/CL ; ne pas la présenter comme leur comparaison. L'optimisation jointe complète sous les mêmes contraintes est l'oracle O2 explicite, pas le glouton.
10. Informations : tous connaissent g,f, B, tolérance B, actions légales. Seuls projection et glouton conjoint accèdent à A, sa cible et sa tolérance. L'ancrage requiert deux coordonnées historiques, soit 2 ceil(log2 K) bits suffisants pour le contenu logique minimal ; taille JS non mesurée. L'évaluateur indépendant lit A après coup et n'informe pas les règles B. Les évaluations hypothétiques de candidats supposent un modèle exact ou une mesure sans écriture additionnelle ; instrument numérique, pas mesure d'accès RAM ou de capteur.
11. Ressources : nombre d'écritures acceptées, compteurs d'évaluations A/B, appels gradient, coordonnées d'ancrage ; états visités et arêtes testées pour oracle. Aucun coût physique, capacité de stockage matérielle ou joule inféré. Pour O2, calcul préparatoire et connaissance complète non gratuits.
12. Contraintes du support : K, f, verrou et sens ; modèle idéal sans transitoire, charge, bruit, dégradation ou vieillissement.
13. Horizon : au plus 100 tentatives strictement descendantes ; le calcul oracle fournit les budgets minimaux d'écriture (0…64 pour les cas de test), donc sépare coût et impossibilité.
14. Erreurs : arithmétique rationnelle par produits croisés BigInt pour faisabilité et traces ; gradients flottants comparés par différence centrale h=1e−5. Le garde de stricte descente 1e−14 est une décision numérique, pas un bruit physique. 
15. Variables : K, f, cibles, initialisation, verrou, sens, tolérances, règle, budget. Évaluées séparément dans les contrôles et en corpus synthétique.
16. Conservation continue : sur chaque rampe mono-coordonnée, u(s) est quotient de deux expressions affines avec dénominateur positif, dérivée de signe constant. Ainsi les deux extrémités dans l'intervalle admissible de A impliquent maintien sur l'intégralité du segment, sous l'hypothèse quasi-statique. Conservation terminale ne l'impose pas.
17. Restauration : si A est perdue provisoirement, un chemin terminal O1 peut la restaurer en acquérant B ; absence d'un tel chemin est certifiée seulement dans le graphe et le contrat considéré.
18. Hypothèses testables : H2 correspond à absence de chemin admissible malgré faisabilité O0 ; H3 à échec de règle malgré témoin O1 ; défaut de convergence ≠ impossibilité. H0 plausible pour ces mécanismes classiques. 
19. Validation : oracle indépendant et tests analytiques, témoins de trajectoire, KCL, gradient, contrôles positifs et négatifs, calibration séparée des tests et variations de tolérance (voir ci-dessous).
20. Limites : une sortie, petite grille, deux conductances ajustables, topologie fixe, modèle synthétique et sans coûts réels de préparation/mesure. Pas de modèle causal partiellement observé O3 ici, ni de physique transitoire ou biologiques. Pas d'inférence statistique mondiale.

## Oracles et séparation des mécanismes

O0 énumère tous les K² états de la grille nominale sans la restriction de trajectoire, renvoie nombre de témoins communs et nombre de témoins A et B séparément. Les droits de modification et l'irréversibilité sont appliqués par O1. BFS calculant la fermeture accessible et la longueur minimale d'une trajectoire fournit O1 terminal (pertes transitoires autorisées) et O1 continue (seuls états A-admissibles). La fermeture indépendante itère à partir d'une matrice de voisinage recomputée entre paires de points, vérifie distance minimale par couches. O2 full-info ici est le témoin shortest-path de O1, qui minimise exactement le nombre d'écritures pour atteindre A∩B sur le même graphe ; il voit A/B et toutes les transitions. O3 est étudié séparément, aucune pseudo-garantie causale n'est obtenue par la seule comparaison entre heuristiques. 

## Instrument et résultats

`node laboratoire.mjs > resultats.json` ; JS ES module sans dépendance (Node ≥18 compatible). Exécution effective du script dans moteur JavaScript V8, version précise non exposée, pas de Node externe nécessaire. Chaque ligne brute inclut configuration, cible rationnelle, point initial, statut, trajectoire écrite de chaque politique, coût abstrait et oracle avec chemin. Graine xorshift32 0x1268af4. Calibration K=4..6, test K=6..8 ; ce terrain synthétique différent du bench historique (360 huit-noeuds) ajoute l'oracle et la conservation de trajectoire, pas reproduction redondante. Paramètres τ/λ choisis uniquement sur calibration à nécessité de nouvelle tâche, tri réussite jointe, B, moins d'écritures, plus petit paramètre ; pas de recalibrage sur test.

- Six contrôles analytiques : identité (distance 0), A exact impose perte temporaire (O1 terminal=2, continue absent), A relâché permet une trajectoire continue de 2 écritures alors que joint glouton s'arrête (limite de mécanisme), verrouillage bloque bien que O0 non vide, tâches incompatibles avec A et B séparément faisables (3 et 1 états), sens croissant seul bloque malgré existence statique.
- 156 contrôles d'oracles exacts, 6070 contrôles KCL (résidu max 8.881784197001252e-16), 12140 contrôles dérivée par différences finies (écart max 1.2351883404981834e-11), 4956 contrôles exacts de segments aux fractions 1/8…7/8. Tous passés. La preuve de monotonie, pas l'échantillonnage, donne la propriété sur tout segment.
- 24 cas calibration, 48 cas test (47 nécessitent B). Les 47 ont témoin conjoint, dont 32 terminalement accessibles, 28 continûment accessibles. Optimum O2 à budget selon les comptes bruts : 0/15/20/27/32/32/32 en terminal et 0/15/20/26/28/28/28 en continu, pour budgets 0/1/2/4/8/16/64. 
- Hyperparamètres choisis τ=0.001, λ=0.0005.

| Test (47) | B | A+B terminal | A+B continu | Écritures | Évaluations A | Évaluations B | Gradients |
|---|---:|---:|---:|---:|---:|---:|---:|
|gradient|38|20|17|77|0|383|86|
|threshold|35|18|16|72|0|369|84|
|anchor|33|18|16|70|0|371|84|
|projection|19|19|19|42|101|272|70|
|joint|23|21|19|56|280|358|164|
|localVoltage|38|20|17|77|0|383|86|

Le seuil n'améliore pas nécessairement la rétention à coût/garantie équivalents ; projection perd l'accès à certains chemins de par sa règle de descente même quand O1 continue existe ; joint glouton peut stagner alors qu'O2 existe. Le proxy de voltage produit exactement les mêmes comptes que gradient (normal pour son facteur positif local). Ne pas appeler l'écart O2–glouton une impossibilité physique. Le test synthétique obligatoire par choix des points ne permet pas d'estimer prévalence dans la réalité. Pour tolérance A 1/40 (au lieu de 2/40) 27 des 48 configurations n'ont plus de départ valide et sont exclues explicitement ; 20 nécessitant B restent. Les effectifs 4/13 continus/terminaux ne se comparent pas directement au corpus 47. À 3/40 l'échantillon est intact, 34/35 continus/terminaux possibles. Pas de supériorité générale démontrée.

## Références et validation physique

- [Chatterjee, Guzman et Liu, Remembrance of Tasks Past in Tunable Physical Networks, arXiv:2512.03799v1](https://arxiv.org/abs/2512.03799), notice et résumé primaires consultés : seuil sur signal d'apprentissage, simulation de réseaux résistifs, rétention et coût de réglage. Le module ci-dessus est un minimum analytique inspiré du problème, pas reproduction de leur protocole.
- [Banc antérieur de 360 réseaux](../../../../investigation-approfondie/04-BENCHMARK-SEQUENTIEL.md) : comparaisons existantes et données préservées ; contrôle historique terminal. 
- Ibrahim DOI 10.1103/584w-2mxq déjà discuté au dépôt de qualification ciblée, lien direct non accessible cette session ; pas de nouvelle assertion.

 Pour valider matériellement : calibrer conductances programmables, source/load impedance, bruit thermique, temps de stabilisation, mesures de tension indépendantes à chaque rampe de conductance sous deux excitations. Mesurer coûts d'activation, observation/réinterrogation, maintien et ressources consommées, ne pas déduire l'énergie d'un nombre de réglages ou évaluations. Justifier modèle actualisé avant généralisation aux réseaux élastiques, modulaires ou biologiques. Contrôles utiles aux confrontations futures, pas recherche originale.
