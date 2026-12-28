# Recherche A — Confrontation indépendante de quatre propositions de laboratoires
**Direction scientifique : Ir Gilbert BEMWIZ — 28 décembre 2026.**
**Statut : audit initial des instruments ; pas validation physique, pas découverte originale, pas lancement de recherche.**

## 1. Périmètre et provenance
- **Dot :** sources, contrats, résultats bruts et contre-vérifications effectivement consultés au commit `dc831e3cb8f0f6ccb5a6d95065614f4ea1dcf707`, dossier `laboratoires/recherche-A/dot/` ; 30 fichiers visibles dans le commit. Les comptes reproduits par le coordinateur Dot sont **documentés**, mais les quatre programmes de Dot n'ont **pas été réexécutés indépendamment par cette contre-expertise**.
- **Meta AI :** rapport et noyau Python collés par la direction ; quatre essais analytiques O0/O1 reproduits indépendamment en Python local ; aucun fichier GitHub fourni par Meta.
- **Gemini :** source Python de deux blocs `lab_core.py` et `run_qualification.py` fournie en pièce jointe ; exécutée réellement en Python local dans cette contre-expertise, puis variante expérimentale de correction de gradient exécutée. Gemini n'avait pas exécuté son prototype dans son propre rapport.
- **DeepSeek :** document conceptuel fourni en pièce jointe ; contrats et pseudo-code inspectés, aucune exécution numérique ni fichier programme complet démontré.
- Aucun instrument n'a fait l'objet de mesures matérielles, calibration physique ou validation sur des données de laboratoire réelles. L'audit n'a pas effectué de revue nouvelle des textes scientifiques internationaux ; utiliser le registre de qualification ciblée, commit `34cc10d`.

## 2. Verdict comparatif
| Proposition | Réalisation | Verdict avant consolidation |
|---|---|---|
| Dot | A1–A4 implémentés, sources et données enregistrées, réexécutions et croisements **rapportés** | **Socle numérique de référence provisoire** dans les contrats limités ; contre-reproduction extérieure encore souhaitable. |
| Meta AI | Banc affine discret, états carrés [-1,1]² à pas 0,25 ; code O0/O1 collé | **Contrôles minimaux admis** (analytique et discret), non laboratoire matériel A2/A3/A4 qualifié. |
| Gemini | Prototype résistif en Python, source complète de deux blocs ; exécution locale de cette contre-expertise | **À corriger, non qualifié** ; O0 stochastique, O3 absent et erreur substantielle de gradient du mode conjoint. |
| DeepSeek | Contrats, modèles et pseudo-code sans exécution | **Documentation de contrôle**, pas d'oracle qualifié ; plusieurs classifications à corriger. |

## 3. Contrôles analytiques indépendamment reproduits : Meta AI
Pour la grille de 81 états du carré [-1,1]², tâche x≥0,5 et tâche y≥0,5 : **9** états communs, **9** accessibles depuis (0,0) par déplacements axiaux ±0,25 si aucune coordonnée n'est verrouillée ; **0** accessibles si x est verrouillé à 0. Pour x≥0,75 et -x≥0,75, **0** état commun. Vérifié par réimplémentation indépendante en Python sur la grille. Ces conclusions ne s'étendent pas au continuum sans preuve supplémentaire. Le verrouillage définit ici une restriction de commande, non une loi de matériau.

Le témoignage Meta sur la sous-acquisition de B par seuillage/ancrage est méthodologiquement important : une politique peut « conserver A » seulement parce qu'elle n'apprend pas B. Les valeurs y=0,375 et 0,333 et la comparaison de 50 pas n'ont pas été reproduites ici, faute du code intégral des politiques.

## 4. Défaut critique découvert dans le prototype Gemini et reproduction
Le programme `run_qualification.py` calcule l'erreur nouvelle `err0=task_error(state,task)`, puis, pour chaque perturbation de conductance, additionne les erreurs des tâches historiques à `ep`. Il pose toutefois `grad=(ep-err0)/eps`, **sans ajouter les termes historiques au point de base**. La dérivée obtenue contient une contribution parasite d'ordre `sum(old_error)/eps`, sans justification mathématique. De plus, `replay_tasks=tasks` inclut la tâche courante, qui est donc comptée deux fois dans l'objectif du mode conjoint.

**Exécution effective du code transmis :** `joint_o2` produit erreurs absolues finales T1 = **28,799999993481872** et T2 = **29,39999999348187** ; `free` produit **0,015433946466766102** et **0,5851277639809908**. Ce mode n'est donc pas un oracle O2.

**Contrôle expérimental de correction limitée :** en remplaçant le calcul par `base_objective = err0 + sum(task_error(state, rt) for rt in replay_tasks)` lorsque la liste existe, puis `(ep-base_objective)/eps`, les mêmes données donnent pour `joint_o2` T1 = **0,027270796028094457**, T2 = **0,4534991965156271**. Cette correction de ligne **ne suffit pas** à qualifier O2 : objectif redondant, optimisation locale et comparaison informationnelle restent à traiter.

Autres défauts bloquants :
1. `oracle_o0_joint_feasibility` échantillonne aléatoirement 300 conductances ; `false` signifie **témoin non trouvé**, non impossibilité.
2. O1 et O3 ne sont pas réalisés comme oracles complets ; A4 n'instrumente pas une garantie causale optimale sous mémoire bornée.
3. L'étiquette `target_ratio` et la mesure `v[source]-v[sink]` sous injection de courant unitaire correspondent à une tension/impédance effective, **pas** à un rapport de tension entrée-sortie.
4. Le solveur itératif teste uniquement la variation `max_diff`, sans certification du résidu KCL ni traitement explicite des configurations déconnectées.
5. Le seuil fixé à `0.5` peut empêcher toute acquisition ; la protection des anciens acquis doit être évaluée **conditionnellement à l'acquisition de B** et à budget et accès comparables.
6. L'indice `b` choisi comme fraction d'arêtes non saturées est une définition ad hoc d'agencité non justifiée par le programme ; le supprimer du laboratoire A plutôt que d'introduire un nouveau formalisme non nécessaire.
Ces défauts ne réfutent pas les lois d'Ohm/Kirchhoff ; ils concernent le contrat scientifique et le moteur de calcul.

## 5. Précautions sur la proposition DeepSeek
- Le **nombre de masses/invariants sectoriels** étudié par Dangol ne constitue pas un oracle O0 de faisabilité conjointe pour des tâches arbitraires.
- Définir O1 par l'itération d'une règle d'apprentissage donnée confond l'accessibilité matérielle avec la réussite de cette règle. Un autre oracle doit explorer toutes les actions autorisées.
- Un essai SLSQP ou mille initialisations aléatoires sans succès ne démontre pas l'incompatibilité.
- O3 doit quantifier **toutes les politiques causales admissibles sous le même contrat d'information**, non une politique heuristique isolée ; un O3 optimal est une limite supérieure de réussite sous cette information, pas une « borne inférieure » générale.
- L'affirmation qu'un meilleur réglage des hyperparamètres prouverait une simple erreur d'implémentation est trop forte : elle peut indiquer un effet de calibration ou d'horizon.
La proposition reste utile pour sa taxonomie de problèmes et ses tests proposés, pas comme laboratoire exécuté.

## 6. Valeurs et limites du socle Dot
Les fichiers du commit `dc831e3` documentent :
- A1 : 535 cas, 8 177 appels de faisabilité, solveurs rationnels géométriques et contrôles KCL idéaux.
- A2 : 73 configurations, 97 151 comparaisons croisées d'accessibilité, distinction terminal/continu.
- A3 : 78 configurations résistives étoile, 48 tests réservés dont 47 exigeant B. Parmi ces 47 : 32 accessibilités terminales, 28 continues ; mécanismes dans ce domaine : gradient B38 / conjoint20 ; seuil B35 / conjoint18 ; ancrage B33 / conjoint18 ; projection B19 / conjoint19 ; glouton conjoint B23 / conjoint21 ; contrôle proxy local B38 / conjoint20. **Ne pas annoncer que seuillage ou ancrage domine**. O2 exact de trajectoire et glouton conjoint sont distincts ; le proxy local n'est pas EP/CL/AL.
- A4 : 590 essais, 8 626 contrôles d'oracles causaux indépendants rapportés ; plafonds de calcul YES29 / NO521 / UNKNOWN666 ; l'état de politique et sa mémoire d'exécution ne sont pas inclus dans une simple taille `k` de code historique.
Les contrôles A1–A3 enregistrent zéro divergence sur leurs contrats communs. Ces nombres sont des **résultats déclarés et documentés par Dot**, pas de nouvelles exécutions de la présente contre-expertise. Les modules partagent néanmoins des hypothèses synthétiques ; accord interne ne démontre pas l'absence de biais de modèle ni la validité matérielle.

## 7. Décisions pour la passe de consolidation
1. **Conserver Dot en référence instrumentale provisoire**, non le déclarer universel ni physiquement validé ; préserver codes, résultats, contre-exemples et états UNKNOWN.
2. **Intégrer les contrôles analytiques Meta** comme tests de non-régression explicites A1/A2, avec la limitation de grille et le signal « sous-acquisition B » pour A3.
3. **Mettre Gemini en quarantaine méthodologique** jusqu'à correction de son gradient, de la physique mesurée, des résidus KCL, d'O0 et du rôle des règles O2/O3. Comparer des sorties seulement après correction.
4. **Exploiter DeepSeek comme checklist de contre-expertise**, en rejetant ses raccourcis sur Dangol, O0/O1/O3 et l'impossibilité par échantillonnage.
5. Faire exécuter une **reproduction externe** des codes Dot (environnement/versions/graines et sorties comparées au SHA), ainsi que des tests de mutation et de propriété, sans relancer la recherche originale.
6. Retenir les laboratoires **A1/A2 comme première couche de référence**, **A3 pour politiques sous contrat résistif minimal**, et **A4 uniquement pour oracles causaux finis** ; ne pas extrapoler les résultats à l'apprentissage physique multi-sorties.
7. Confronter puis perfectionner les contrats par niveaux ; la recherche B suit sa propre qualification.
8. Mettre fin à cette phase lorsque des tests indépendants reproductibles et des contrats révisés justifient la décision de consolidation. Une nouvelle accumulation de tests n'est pas un objectif autonome.

## 8. Qualification
**Propriété scientifique obtenue ici :** démonstration d'un défaut de calcul de gradient dans un prototype et contrôles analytiques élémentaires, utiles à la fiabilité du futur laboratoire. **Aucune découverte scientifique fondamentale, performance matérielle ni originalité internationale revendiquée.**
