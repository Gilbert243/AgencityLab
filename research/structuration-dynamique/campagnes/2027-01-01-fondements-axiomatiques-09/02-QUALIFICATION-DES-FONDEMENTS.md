# Qualification des fondements : cohérence, restrictions et contre-modèles

## 1. Test de nécessité, et non simple conformité

Un principe est **respecté** si aucune incompatibilité connue dans le domaine n'est introduite. Il est **constructif** si supprimer sa prémisse modifie l'objet, ses morphismes ou une preuve. Il est **représenté** si une donnée mathématique correspond explicitement à son contenu. Il est **déduit** seulement si l'énoncé suit dans un modèle et sous les hypothèses écrites. Non-pertinence, absence et incompatibilité sont distinctes. Cette distinction commande les audits indépendants.

## 2. Contradictions ou restrictions réelles du patrimoine

| Objet historique | Contre-modèle / audit | Décision scientifique |
|---|---|---|
| V1 8.7 théorème 8.2 et 10.3 : non-conservation, argument fondé sur non-injectivité. | Constantes invariantes pour toute application. Sur C={0,1,2}, f(0)=0, f(1)=0, f(2)=2 est non injective et admet H=1_{2}. Une bijection cyclique de 3 états n'admet au contraire que des invariants constants. Voir la reconstruction algébrique : composantes de la relation engendrée, pas injectivité. | Ne pas retenir la formulation littérale comme théorème universel. Sous la famille de toutes les applications, invariants constants seulement ; même sous toutes les permutations, l'action transitive donne constantes. Pour une famille concrète, qualifier ses invariants. |
| V1 8.5 et lemme 8.1 : espace complet Sigma^S et cardinal k^N. | Si deux bits doivent vérifier x1=x2, seules 00/11 sont admises : 2, non 4. | Exact pour produit indépendant, espace admissible sous contraintes sinon. FA03 ouvre des fibres, relations et sous-espaces. |
| V1 ch.10.6 / ch.12 : information potentielle/effective deux sens. | Ensemble de toutes configurations de mémoire ≠ état du milieu accessible. Rôle Ipot de l'environnement peut changer à Iint donné. | Conserver l'historique et choisir sens fonctionnel ch.12 ; noter espace admissible C, ensemble accessible A(x,contrat) séparément. |
| V1 ch.13 nécessité/suffisance des cinq rôles. | Les observations des robots démontrent l'utilité de certaines distinctions dans les contrats, pas la nécessité/suffisance universelle. Un état complet avec modèle Markov peut suffire ; un état réduit typé en cinq catégories sans données/lois suffisantes ne ferme pas l'évolution. | Typologie analytique, non cinq substances, non partition obligatoire. Distinguer pertinence/complétude. |
| V1 1.1 deux systèmes physiquement identiques, comportements différents à causes prétendument identiques. | Si état complet et lois/entrées égaux et solution unique, trajectoires égales. Programme différent = état interne/mécanisme différent ; ce n'est pas la même donnée physique complète. | Réinterpréter exemples en insuffisance de description réduite, pas réfutation des lois. FA14,22,23. |
| Critère causal historique « modification effective ». | Deux forces opposées maintenant q=constante ont effet résultant nul sur q, chacune peut être causalement pertinente sous suppression. Une corrélation temporelle seule ne distingue pas source commune et action. | Configurations agissantes et maintien distingués ; exigence de modèle/intervention, non causalité par corrélation. |
| R§10.4 computation naturelle. | Pierre se déplaçant n'effectue pas nécessairement l'évaluation symbolique de son équation ; le choix d'une description peut représenter une transformation. | Convention configurationnelle utile, indépendante du sens, ne prouve pas computation universelle au sens des machines. |
| État réduit u mécanique/thermique/EM. | Une même température peut masquer gradient, constitution, milieu ; une même position/vitesse peut cacher contrainte ou commande ; E,B à une frontière ne fixent pas nécessairement sources ou flux. | Trois manifestations retenues, non noyaux universellement exhaustifs. |
| Dynamique stationnaire, structuration et apport de puissance. | Oscillateur idéal sans amortissement ou corps isolé en équilibre peut persister sans apport continu ; maintenir contre une dissipation spécifiée est un autre contrat. | Ne jamais identifier état stationnaire à absence de mécanisme, ni maintien quelconque à dissipation positive. |
| Origine interne/externe. | Pendule forcé par moteur embarqué ou couple extérieur identique sous frontière locale ; même mouvement et travail au port, attribution différente. | L'origine est question de frontière et d'intervention ; la source n'est pas présupposée interne. |
| R§6.2 boucle vs métrique b calculée après observation. | Deux sources avec même u historique et mêmes paramètres donnent même descripteur, même si leur origine diffère. | Distinction causal/métrologique maintenue et non-indépendance informationnelle reconnue. Aucune métrique ni force nouvelle ici. |

## 3. Axiomes historiques V1, ch.22, et principes V1 ch.27

Les énoncés sont préservés, non promulgués.

| Historique | Qualification pour campagne 09 |
|---|---|
| 22.1 existence/objectivité, translation | Définition et propriétés conditionnelles du calcul (u et paramètres, variances, régularité, convention de singularité). La reproductibilité calculatoire n'est pas identification d'une capacité physique. |
| 22.2 contraste | Identité de signe du contraste logarithmique si D,S définis non négatifs ; l'interprétation comme transition physique reste hypothèse. |
| 22.3 renversement temporel | Fenêtre causale orientée non symétrique génériquement ; invariance peut arriver pour signaux constants ou cas symétriques. Ne pas confondre non-invariance d'un algorithme avec irréversibilité thermodynamique. |
| 22.4 orientation/cohérence | Orientation définie sous S>0, distinction de phase essentielle ; seuil d'organisation et lien à phénomène restent convention/hypothèse, pas axiome naturel. |
| 22.5 séparation géométrique | Orthogonalité tangent/normale sous conditions géométriques classiques et régularité (dérivée du carré de norme). Mise à l'épreuve si normalisation dynamique/courbure ou métrique variable. Pas de géométrie de l'agencité dans 09. |
| H22.3a croissance logarithmique | Hypothèse testable dans classes et normalisation données, pas loi générale de puissance. |
| H22.3b additivité | Hypothèse pour systèmes indépendants ; la qualification interne 03–08 a montré nécessité de définir composition et compatibilité. Aucun agrégat supposé. |
| H22.3c borne Landauer | Conditionnelle à une opération logique, un bain, un protocole et une définition de l'information thermodynamique. Pas de borne universelle déduite de la définition configurationnelle. |
| H22.3d stabilité structurelle | Hypothèse de régime, pas preuve générale de bifurcation à J=0. |
| 27.1 existence/objectivité | Recoupe 22.1 ; statut conditionnel. |
| 27.2 bilan complexe production/dissipation/source | Décomposition formelle possible mais non identifiable sans définitions/mesures distinctes ; une égalité posée n'établit pas un bilan matériel. |
| 27.3 irréversibilité | Module non négatif tautologique ; interprétation physique nécessite production d'entropie et conditions. |
| 27.4 contraste critique | Recoupe 22.2 ; signe exact conditionnel, transition physique non déduite. |
| 27.5 cohérence | Recoupe 22.4 ; convention, pas preuve de phénomène. |
| 27.6 minimalité | Norme carrée non négative ; zéro minimiseur uniquement si admissible et réalisable. Contrainte d'extrémité peut l'exclure. La dynamique ne suit pas automatiquement la minimisation. |
| 27.7 couplage mémoire/cohérence | Dépendance analytique des descripteurs sous régularité, signes de variation et interprétation physique non universels. |
| 27.8 extensivité/intensivité | Produit de grandeurs avec dimensions déclarées, non extensivité établie pour toutes réalisations. Additivité déjà hypothèse au ch.22. |
| 27.9 stabilité | Recoupe H22.3d ; non promulgué comme loi. |

## 4. V2 §23.2, principes avancés et écarts documentés

| Numéro | Position actuelle |
|---|---|
| 1 Existence/computabilité | Reproductibilité du calcul sous paramètres, régularité et convention ; pas preuve de la propriété physique. |
| 2 Non-conservation | Pas de loi de conservation générale postulée. La quantification « s'annule seulement quand toute structure disparaît » est à qualifier ; contraste nul ou conventions peuvent donner zéro en présence de structure. |
| 3 Maintien actif | Contrainte de puissance conditionnée à un processus dissipatif et service ; la formulation ne vaut pas pour maintien passif ou conservatif. |
| 4 Mémoire | Le descripteur dépend d'une fenêtre d'histoire par construction ; ce n'est pas la preuve d'une mémoire matérielle. |
| 5 Cohérence directionnelle | Hypothèse d'interprétation, distinguer Θ, phase du flux et stabilité. |
| 6 Flèche temporelle | Orientation de fenêtre ≠ deuxième principe physique. |
| 7 Objectivité et référence d'amplitude | Covariance conditionnelle ; le chapitre 5 distingue non-invariance d'échelle, fixation de Aref et changement de convention. Pas invariance universelle sous renormalisation. |
| 8 Géométrie | Hypothèse de signature de régimes, étudiée historiquement mais explicitement différée ici ; aucune géométrie du flux construite. |
| 9 Additivité | Sépare somme vectorielle postulée et non-linéarité de la fonctionnelle ; préservation des trois manifestations, pas de somme supposée ni relation indépendante. |
| 10 Universalité | Plusieurs signaux peuvent produire le même descripteur ; cette non-injectivité n'établit pas un état physique complet universel. |
| 11 Thermodynamique | Bornes et « loi de phase » requièrent leurs contrats ; aucun lien universel BEMWIZ-Landauer adopté. Le §16.2 postule une action de champ, pas une conséquence mathématique immédiate du descripteur ; l'équation fermée manque selon §23.6. |
 
**Objection de régularité** : V2 §2.2–2.4 dit que les zéros des variances sont génériquement de mesure nulle, puis le théorème 2.1 conclut pour tout u admissible. Un signal constant C², ou constant sur un intervalle plus long que la fenêtre, possède une variance nulle sur un intervalle de mesure positive. Une convention de prolongement peut produire une valeur bien définie, mais ne démontre pas l'assertion générique devenue universelle. Exiger les hypothèses exactes quand elles sont utilisées dans de futures études. Ni réécriture ni recalibrage du descripteur ici.

**Constitution mathématique et physique** : V2 §§16–23 propose champ, action et extensions quantifiées/cosmologiques : conserver comme hypothèses ou constructions mathématiques conditionnelles, hors mission ; aucune mesure matérielle ne les établit dans 09.

## 5. Redondances et non-redondances

FA03–06 séparent support/configuration, transformation et représentation. FA08–13 décomposent des rôles non disjoints, mais FA17–19 ne sont pas des synonymes : possibilités structurelles, accessibilité sous contrat, manifestation choisie. FA15 et FA16 sont indépendants : une dynamique maintenue peut avoir source interne ou externe. FA21 et FA31 distinguent frontière physique et changement de coordonnées. FA22 et FA23 sont compatibles parce que les observables réduites ne sont pas l'état complet. FA26 et FA27 distinguent boucle, lieu conceptuel et estimation. FA29 ne contredit pas FA01 : les quantités physiquement conservées le restent dans leur contrat, même si une projection ne les identifie pas.

Décision : conserver le noyau général FA01–32 comme registre qualifié des fondements, non liste d'axiomes universels. A1–A6 sont des choix locaux et concurrents. Les contradictions historiques sont restituées, aucune correction silencieuse des volumes, aucune promesse d'antériorité mondiale.

Compléments de la relecture V1 §12 : la propriété ancienne « invariance dynamique » de Is est relative à l'horizon et au critère d'identité ; elle ne doit pas annuler FA18 lorsqu'une configuration matérielle est reconfigurable. Ipot y est conditionné à un accès par capteurs ou interactions et décrit l'état extérieur accessible, tandis que « non-causalité directe » ne doit pas exclure le contact ou le forçage externe sans programme. Une action extérieure appartient à la configuration causale lorsque le contrat physique l'établit. Les exemples de capteur numérique ne sont pas des conditions nécessaires de toute transformation.

**Annexes V1 G.3–G.4 vérifiées après contre-expertise** : G.3 démontre bien que la présence d'une application d'effacement constant parmi les transformations rend tout invariant commun constant, et non que toute non-injectivité suffit. La reconstruction A donne la condition exacte. G.4 commence par une coïncidence de positions à un instant puis conclut à égalité de trajectoires jusqu'à cet instant sans le démontrer. Cela n'invalide pas l'existence de mécanismes indiscernables en général : elle exige des exemples de trajectoires entières ou de réponses pour toutes interventions du contrat, comme EM09 et les contre-modèles historiques du programme. La preuve particulière G.4 est donc insuffisante selon son quantificateur, pas nécessairement son énoncé général.
