# A1 — Contrat définitif et qualification indépendante

Direction scientifique : Ir Gilbert BEMWIZ. Recherche A, consolidation uniquement. 
**Statut : qualifié analytiquement et numériquement dans les contrats compacts rationnels et finis annoncés ; aucun essai matériel réalisé ni loi nouvelle revendiquée.** Socle conservé : [source A1 historique](../../dot/A1-compatibilite/a1.mjs), [contrat historique](../../dot/A1-compatibilite/01-CONTRAT-ET-QUALIFICATION.md), [résultats historiques](../../dot/A1-compatibilite/resultat.json) (dc831e3). Confronter également [audit des quatre propositions](../../contre-expertise-independante/00-CONFRONTATION-QUATRE-PROPOSITIONS-2026-12-28.md), fb0ffc7, et [témoins accessibles](../../temoins-accessibles/README.md), 7d250f2. M-SLAB et B hors périmètre.

## 1. Contrat scientifique en vingt points
1. **Phénomène :** des tâches peuvent être individuellement compatibles avec un support, sans état qui les satisfasse conjointement.
2. **Problématique :** déterminer la faisabilité statique indépendamment de l'acquisition, des transitions, de la mémoire ou du succès d'une politique.
3. **Hypothèses :** H0 géométrie et contraintes établies suffisent dans la classe annoncée ; H2 obstruction statique à distinguer d'une obstruction de chemin ; H1/H3/H4/H5 non décidables par ce seul instrument. Des cas neutres, compatibles, partiels et incompatibles sont tous autorisés.
4. **Système et environnement :** domaine fini explicite (grille / positions / jetons), domaine continu compact en deux coordonnées et circuits DC idéaux à source 1 V, mesures à haute impédance.
5. **État :** configuration complète q=(x,y), ou tensions U,V avec conductances g1,g2 admissibles ; pas de dépendance à l'état initial dans O0. Le domaine brut des instruments continus de consolidation est non vide et contenu strictement dans l'enveloppe [-1,5]² ; les domaines historiques sont effectivement vérifiés. Un domaine initial vide doit être signalé comme absence de configuration admissible, avant classification de tâches, non comme échec de l'apprentissage.
6. **Capacités :** bande fermée l ≤ s(ax+cy) ≤ u, s>0, a,c,l,u,s rationnels ; satisfaction exacte. Sur grille, les points autorisés et leurs quantifications font partie du contrat.
7. **Tâches :** anciennes et nouvelles considérées ensemble ; O0 ne favorise aucune. La compatibilité partielle est le maximum de tâches simultanément satisfaites dans le même état, cardinal et identifiants à distinguer d'une priorité métier ou d'une conservation des anciennes fonctions.
8. **Actions :** O0 autorise le choix d'une configuration dans le domaine, non le déplacement depuis une autre configuration. Les trajectoires relèvent d'A2.
9. **Lois :** géométrie convexe, intersections de demi-plans, Ohm/Kirchhoff pour réseaux résistifs linéaires idéaux ; aucune hypothèse sur la dépendance de la plasticité.
10. **Modélisation :** contraintes et sources connues exactement, prédicats strictement définis par des inégalités larges. Circuit sans charge, transitoire ni bruit ; tensions normalisées par 1 V et conductances positives. Le circuit n'est pas un modèle biologique ou élastique.
11. **Contraintes :** domaine, seuils, ressource statique éventuellement x+y≤C, bornes de conductances, géométrie du support, couplage physique. Information complète pour O0.
12. **Ressources :** plafonds admissibles à l'instant statique (capacité de stock/borne matérielle), nombre de tests arithmétiques du contrôleur mesuré séparément ; aucune consommation d'énergie de reconfiguration mesurée.
13. **Information :** toutes les tâches, les contraintes et leurs unités sont disponibles à l'oracle. Un mécanisme privé de cette information n'est pas un concurrent équitable.
14. **Horizon :** un état terminal statique ; ordre des tâches sans effet sur O0 ; aucune conservation continue revendiquée.
15. **Incertitudes :** arithmétique rationnelle exacte, tolérance explicite ; toute requête approximative/sous-échantillonnée requiert un contrat séparé. La représentation entière est une convention, pas une approximation du réel.
16. **Mesures :** YES/NO/UNKNOWN, neutralité, compatibilité individuelle/par paires/conjointe, maximum de tâches simultanément satisfaites, témoins, comptes finis, changements de verdict sous variation de tolérance/ressource, résidus exacts KCL. Les compteurs ne sont ni temps physique ni joules.
17. **Oracles :** moteur Dot existant (BigInt, sommets, Fourier–Motzkin, énumération de grille) conservé. Contre-exécution Python Fraction par découpes polygonales indépendantes ; recherche exacte du maximum par sous-ensembles décroissants. Une recherche par échantillonnage peut certifier YES par témoin mais NO uniquement pour un alphabet fini explicite dont la couverture a été effectivement vérifiée. Sinon UNKNOWN.
18. **Protocoles :** expériences de pensée et papier ci-dessous ; simulation native Node et Python ; corpus historiques, calibration/heldout, contrôles analytiques, tests de mutation.
19. **Contrôles :** neutre 0 tâche sur domaine non vide ; total 2 curseurs, incompatibilité, paire trompeuse (chaque paire satisfiable mais triple non), 0 tâche réalisable, seuils exacts de ressources et de tolérances, singleton rationnel manqué par grille ; contrôles électriques exacts et mutations de source.
20. **Qualification/invalidation :** toute divergence sur contrat partagé, témoin invalide, résidu KCL non nul, verdict définitif sans couverture, ou confusion de grille/continu invalide l'instrument. Domaines non bornés/non convexes, systèmes stochastiques, poids de tâches, tolérances instrumentales, circuits actifs/non linéaires, acquisition et mémoire nécessitent d'autres contrats.

Aucune nouvelle grandeur d'agencité n'est introduite.

## 2. Architecture à quatre niveaux et protocole accessible
### Niveau 1 — expérience de pensée
Deux réglages x et y, chacun entre 0 et 4. Un responsable exige x≥2 ; un autre exige y≥2. Les deux exigences ont des états communs. Remplacer la seconde par x≤1 : aucun état commun, mais on peut satisfaire l'une ou l'autre. Question : le conflit appartient-il aux exigences/domaines ou au mécanisme utilisé pour atteindre une configuration ? O0 ne répond qu'à la première partie.

### Niveau 2 — matériel ordinaire, proposé non réalisé
Sur papier quadrillé 5×5, marquer les contraintes et leur intersection (coordonnées entières 0 à 4). Contrôle total : neuf cases communes ; contrôle contradictoire : zéro. Ajouter jusqu'à huit jetons représentant, par convention, un stock total C ; placer x jetons dans une boîte et y dans l'autre, laisser le reste inutilisé. Les exigences x≥2 et y≥2 sont compatibles si et seulement si C≥4 ; avec C=2 ou3 une seule peut être satisfaite. C=0,1 aucune. Ce protocole n'est pas une mesure physique.
Pour la tolérance, dessiner deux intervalles fermés sur une règle continue, centrés en 2 et3 et de rayon τ. Première intersection à τ=1/2, exactement en 2,5. Une grille entière manque ce point ; le verdict d'une grille ne détermine pas celui du continuum.
Ces dispositifs permettent la reproduction scolaire, sans appareil électrique. Le montage trois résistances historique est proposé sur papier : 27 triples Rᵢ∈{1,2,3} ; sous source idéale 1 V, U=R1/(R1+R2+R3), V=(R1+R2)/(R1+R2+R3). A U=1/4, B V=3/4 : unique (1,2,1) ; départ (1,1,2) satisfait A, pas B. L'ordre réel des prises doit suivre le sens depuis la masse. Contrôles reproduits numériquement, aucun montage réel.

### Niveau 3 — simulations et preuve
Le moteur historique ne doit pas être recodé pour la production de résultats : il est déjà exact sous contrat. La contre-exécution Python part de son JSON brut, reconstruit les inégalités depuis les bandes, commence dans un rectangle englobant, découpe un polygone convexe par chaque demi-plan avec interpolations Fraction, et conserve points et segments dégénérés. Une intersection non vide après toutes les découpes certifie YES ; vide certifie NO dans le domaine exact. L'enveloppe est vérifiée à partir de la géométrie des domaines connus. Cela ne dépend aucune convergence ni choix d'initialisation et ne réutilise ni le solveur par sommets ni Fourier–Motzkin. Une erreur commune de spécification reste néanmoins possible.
Le maximum partiel est calculé par énumération des sous-ensembles, de taille décroissante ; premier sous-ensemble faisable est maximal en cardinal. Complexité exponentielle au pire : référence pour quelques tâches, pas moteur scalable. Pour le continuum, le capteur incomplet ou l'échantillonnage sans témoin reste UNKNOWN, et un alphabet fini n'est exhaustif que si l'ensemble de points inspectés couvre réellement l'alphabet déclaré.

### Niveau 4 — physique spécialisée retenue
Le réseau de deux diviseurs et le réseau à prise fixe historique restent les instruments spécialisés. La contre-exécution reconstruit les tensions directement par équations nodales (déterminant 2×2 pour la prise), et inverse la seconde topologie par intervalle de g2 admissible, pas par le choix de g1 historique. Cas positifs et négatifs sont conservés. Conductances positives, bilan de courant et puissance d'une source idéale vérifiés exactement ; n'en déduire aucune consommation d'acquisition ou d'énergie de mémoire. Le circuit est une modélisation spécialisée algébriquement qualifiée, pas un montage réel. Les autres substrats exigent nouvelles lois et vérification indépendante ; le même prédicat logique sur un support n'établit pas une universalité physique.

## 3. Confrontation et corrections
- **Dot :** 535 lignes régénérées en Node v24.24.0, Git blob historique exact `7f4a241f56956b8c185a07bd249eae295d2e7b94`, donc aucune correction du moteur exact requise dans son domaine. Il ne connaissait pas de catégorie UNKNOWN pour un outil incomplet ni le maximum de satisfaction partielle : la consolidation les ajoute explicitement sans dupliquer le moteur de référence.
- **Meta AI :** la grille [-1,1]² au pas 0,25 reproduit neuf états communs pour x,y≥0,5 ; zéro pour x≥0,75 et −x≥0,75. Contrôles statiques retenus. L'état (0,0) ne satisfait pas A≥0,5 : ne pas l'utiliser comme témoin d'acquisition cumulative ; le témoin A2 corrigé utilise (2,0) dans la nouvelle grille.
- **Gemini :** le test de faisabilité par 300 échantillons n'est pas un oracle d'infaisabilité ; aucune raison de reproduire ici son moteur stochastique quand le moteur Dot exact existe pour cette classe. La différence de grandeur électrique (tension/impédance sous courant injecté et rapport de tension) et les résidus Kirchhoff doivent être corrigés dans tout prototype conservé. A1 n'utilise pas le mode gradient conjoint défaillant.
- **DeepSeek :** ne pas remplacer le prédicat de satisfaction par un invariant sectoriel, ni déduire l'incompatibilité d'un échec d'optimiseur. Retenir les contrôles et distinctions méthodologiques.
- **Témoins accessibles :** deux curseurs et trois résistances retenus, reproduits par les Fractions. Conserver séparément accessibilité A2, mécanismes A3, information A4. Aucun déploiement, montage ni article scientifique.

## 4. Résultats exécutés et reproductibilité
Environnement propre : Node v24.24.0 et Python 3.12.16, standard uniquement ; scripts exécutés en mémoire/entrée standard, sans modification locale de source historique. 
```sh
# depuis consolidation/A1-compatibilite
node ../../dot/A1-compatibilite/a1.mjs | python3 a1_qualification.py
python3 a1_qualification.py --witness-only
python3 mutations_a1.py ../../dot/A1-compatibilite/a1.mjs a1_qualification.py
```
La première commande vérifie chaque ligne source avec la qualification indépendante ; comparer le JSON à [resultats.json](resultats.json). La seconde exécute uniquement les témoins accessibles et contrôles paramétriques ; la troisième lance en mémoire les mutations sur sources, sans écrire les versions mutées. Le SHA Git de la sortie brute Node se vérifie avec `node ../../dot/A1-compatibilite/a1.mjs | git hash-object --stdin`, qui doit rendre `7f4a241f56956b8c185a07bd249eae295d2e7b94`. 

| Contrôle indépendant | Résultat |
|---|---:|
| Lignes historiques | 535 |
| Individus / paires | 2295 / 4579 |
| Témoins historiques validés | 140 |
| Cas lattice / points admissibles inspectés | 204 / 5052 |
| Relaxations / restrictions | 384 / 192 |
| Points physiques directs (conductances entières) | 4370 |
| Sommets de domaine vérifiés par inverse | 944 |
| Témoins physiques inverses indépendants (joint, seul, paires) | 2158 |
| Sources conditionnées physiques revalidées | 798 |
| Divergence de verdict | 0 |

Classification exacte du maximum sur les 535 configurations (y compris contrôles positifs, négatifs, conditionnés et heldout, sans exclure aucun cas) : **139** non neutres entièrement compatibles, **1** neutre (liste vide sur domaine non vide), **352** partiellement compatibles, **43** à maximum zéro. Parmi eux, **226** incompatibilités conjointes alors que toutes les tâches prises seules sont réalisables. La classification du maximum n'est pas une affirmation sur la possibilité de conserver les tâches prioritaires et n'a pas vocation à être une contribution originale. Les cas, leurs maxima et la méthode figurent dans `resultats.json`, colonnes perCase.

Variations indépendantes : C∈{0,…,8} établit la frontière de contrôle à 4 ; τ∈{0,1/8,…,1} établit la frontière à 1/2 ; grilles de dénominateur d∈{1,…,8} montrent que le singleton (1/2,1/2) appartient aux grilles paires, pas impaires. Pour une grille explicitement complète, NO est correct dans son contrat, mais pour un simple échantillon du continuum, UNKNOWN est seul statut défendable en l'absence de témoin. La discrétisation n'est pas monotone pour des maillages non emboîtés.

**Mutations réelles :** sept mutations de source effectivement exécutées, sept détectées. Quatre dans le moteur historique interceptées par ses tests (inégalité strictifiée, signe d'élimination, relâchement partagé de borne, mauvais nœud KCL). Une cinquième, ignorant la restriction de ressource, **passe les tests historiques** mais est détectée par la nouvelle contre-exécution Python. Deux erreurs dans le supplément sont détectées (déclarer NO pour échantillon incomplet, frontière strictifiée). Les résultats et diagnostics exacts sont dans [mutations.json](mutations.json). Les six contrôles sémantiques illustratifs du script ne sont pas dénombrés comme des mutations additionnelles du moteur source.

## 5. Verdict et limites
**Qualifié analytiquement et numériquement** pour les contraintes affines rationnelles compactes connues, les grilles finies explicitement dénombrables et les deux réseaux résistifs idéaux historiques. Le contrôle exhaustif de 535 cas et les mutations améliorent la capacité de falsification, mais ne prouvent pas l'absence de toute erreur ; les générateurs restent synthétiques et ne représentent aucune distribution matérielle. La vérification du modèle physique repose sur Ohm/Kirchhoff idéal et des paramètres exacts ; étalonnage, bruit, non-linearités, charges, variabilité et accès aux capteurs réels ne sont pas qualifiés. A1 permet une future recherche de compatibilité et de séparation des échecs, sans engager elle-même les travaux originaux. Toute impossibilité annoncée doit rester relative au domaine et contrat de ressources explicites.