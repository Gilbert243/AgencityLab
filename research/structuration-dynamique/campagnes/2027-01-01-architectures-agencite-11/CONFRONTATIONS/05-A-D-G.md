# Confrontation 05 — A, D, G : recollement, appariement causal et fidélité des réductions

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab, campagne 11. Contre-expertise après dépôt indépendant de [A](../A-COMPOSITION/RAPPORT.md), [D](../D-CAUSALITE/RAPPORT.md) et [G](../G-RECOLLEMENT/RAPPORT.md). Aucun résultat original n'est réécrit. Aucun nouveau phénomène physique observé.

## 1. Ce qui est validé et ce qui ne l'est pas

A1 est une identité de jointure/existence, correcte à retenir **sous condition suffisante** : les variables projetées sont strictement locales et toutes les interfaces/préparations communes demeurent dans le contrat jusqu'à la dernière contrainte qui les utilise. Ce n'est pas une nécessité pour chaque système particulier : une variable commune peut être éliminée sans erreur si d'autres propriétés garantissent déjà un témoin compatible. A1 s'étend aux paires de traces sans supposer qu'un même flux endogène soit imposé dans les deux mondes.

D1 est une congruence déterministe exacte pour l'alphabet, les observations, la disponibilité des opérations et l'état enrichi fixés ; D3 est une condition suffisante de composition sous fermeture des interfaces. D2 rappelle précisément qu'une loi marginale de réponse à chaque intervention n'identifie pas le contraste causal individuel, même si chaque intervention est disponible. Une préparation commune et l'accès à son étiquette sont des conditions expérimentales, pas une conséquence de la connaissance des marges.

G possède un critère correct d'existence de section dans le contrat linéaire/affine. Le cokernel W/im D_s décrit une obstruction, mais ne démontre ni atteignabilité, ni coût, ni exercice effectif. Le calcul quasi-statique de chaîne élastique est correct ; une fibre de sections n'est pas automatiquement un modèle de réponse temporelle. Petite précision conceptuelle : Is soutient la constitution, les interfaces et les conditions de réalisation ; elle ne crée ni ne remplace les lois naturelles. Le contexte et l'échelle peuvent changer la représentation pertinente des lois sans changer leurs domaines de validité.

## 2. Théorème de confrontation : une paire de sections compatibles n'est pas nécessairement un contre-test apparié

Supposons, dans la sous-classe affine de G, que les deux interventions de référence et de test aient respectivement pour équations D_0 x_0=c_0 et D_1 x_1=c_1, chacune dans son espace typé. Soit U un espace d'exogènes déclarés communs (par exemple une configuration de préparation, une consigne effectivement exogène, une réserve initiale mesurée), et L_i:V_i→U l'application linéaire qui en extrait les composantes pour chacune des deux interventions. L'exigence d'appariement est L_0x_0=L_1x_1. **Elle ne porte pas sur un flux endogène réagissant différemment à l'intervention.** Si le contexte commun est imposé à une valeur fixée u, ajouter L_ix_i=u, ce qui est plus fort que l'égalité.

Le problème apparié équivaut à

    D_pair [x_0;x_1]=[c_0;c_1;0],
    D_pair = [[D_0,0],[0,D_1],[L_0,−L_1]].

Il admet une solution algébrique exactement si le second membre est nul dans le cokernel de D_pair. Ce test affine complète celui de G ; les restrictions de réalisation physique d'A et D restent indispensables.

Supposons les deux problèmes individuels solvables, de solutions particulières a_0,a_1. Avec K_i=ker D_i, les contextes accessibles algébriquement sont les affines L_i a_i+L_i K_i. Ils se rencontrent exactement si

    L_1a_1−L_0a_0 ∈ L_0K_0 + L_1K_1.

Preuve : toute solution de D_i x_i=c_i vaut a_i+k_i ; l'égalité du contexte donne L_0k_0−L_1k_1=L_1a_1−L_0a_0. L'image de −L_1K_1 étant le même sous-espace, la condition suit. Lorsque la paire est compatible, sa fibre de variations est ker D_pair ; l'identité algébrique n'assure ni une préparation physiquement possible, ni sa restauration au même coût dans deux essais. Les bornes non linéaires, ressources, conditions posées sur les réserves et lois temporelles peuvent éliminer des témoins de cette fibre. À D_i et L_i fixés, des changements de bases invertibles transportant toutes ces applications préservent cette obstruction ; une norme du résidu dépend de la métrique.

**Contre-témoin minimal** : V_0=V_1=U=R, D_0=D_1=L_0=L_1=I, c_0=0, c_1=1. Chaque problème a exactement une section et son cokernel individuel est nul ; leur ensemble apparié est vide. Interprétation seulement conditionnelle : une procédure n'est admissible que sous un état exogène de préparation, l'autre sous un état différent. Chacune est réalisable isolément ; elles ne permettent pas une comparaison à préparation inchangée. Il serait erroné de remplacer un appariement impossible par un contraste causal de valeur zéro, ou de comparer les sections comme si elles résultaient de la seule intervention. Un changement de préparation peut rendre une comparaison possible, mais c'est alors un autre contrat.

Un témoin de contexte partiellement ajustable : si D_0=(1,0), D_1=(1,0) sur R² et L_i reprend la seconde coordonnée, les sections individuelles peuvent avoir des premières coordonnées différentes tout en partageant librement la seconde. Le test de la somme des images le certifie. Si la préparation impose en outre la seconde coordonnée, cette liberté peut disparaître. Le rang de D_i ne suffit donc pas à prévoir la qualité de l'appariement : l'image de son noyau par L_i importe.

## 3. Seconde limite : appariement algébrique et identification statistique sont distincts

Les conditions précédentes donnent un **ensemble possible de paires de réponses**. Elles ne fournissent pas une loi probabiliste sur ces paires. Le contre-exemple D2 conserve toutes les marges Y_a sous des préparations équilibrées, mais change la dépendance des réponses sur une même préparation : Y_1=Y_0 ou Y_1=1−Y_0. Les deux lois admettent une structure de recollement local compatible ; une probabilité de sensibilité de 0 ou 1 est pourtant possible à mêmes marges. Il faut conserver une loi de préparation commune et le lien des réponses à cette préparation, ou déclarer seulement des bornes (D2b). Si répéter un essai modifie irréversiblement cette préparation, une expérience appariée n'est pas disponible sans protocole de restauration, modèle causal supplémentaire ou bornes d'incertitude.

Autre variante : les deux mondes sont séparément compatibles et leur paire a un témoin algébrique, mais celui-ci peut supposer une réserve commune que les essais successifs consomment. Si les deux interventions requièrent chacune l'unique charge disponible sans restitution, elles peuvent être comparées comme préparations indépendantes seulement à condition de reproduire cette charge et son état matériel. Sinon la seconde n'est pas le contre-test de la première à préparation identique. Le modèle A doit garder ces réserves comme clés partagées ou états persistants, non comme ressources dupliquées par le quotient. G n'assure pas ce relèvement ; D n'assure pas la restauration d'une histoire réelle à partir de sa seule étiquette.

## 4. Critères d'une réduction qualifiée et verdict

Pour l'objectif de composition de contrastes, conserver séparément :

1. Les potentiels/bilans physiques et les interfaces réellement nécessaires ; le recollement des sections respecte le contrat déclaré.
2. Les clés de préparation et les relations d'intervention, y compris les contraintes de couplage et les conditions d'appariement. Une réduction qui préserve les seules marges ou des tests locaux d'existence n'est pas suffisante.
3. Les réponses sous reconfiguration et la disponibilité de continuation. Dans le cas déterministe, l'exactitude d'une congruence enrichie aux ports, contextes et transitions pertinentes est une condition suffisante. Un quotient plus grossier peut suffire pour une tâche particulière, donc ne pas imposer de micro-état complet sans nécessité.
4. La loi de préparation et les dépendances pertinentes lorsqu'une affirmation probabiliste/causale est faite, avec le coût de lecture/restauration. Ne pas assimiler existence d'une paire de traces, probabilité d'un contraste, exercice réel du mécanisme, ou mesure des manifestations.

La composition A–D–G est cohérente **en couches** : G teste la compatibilité d'une interface ; A articule les relations et leurs transformations sous budgets ; D teste la fidélité d'une représentation des réponses et la dépendance de leurs comparaisons. Le nouveau système empilé est une conséquence classique de la substitution affine et de la théorie des interfaces, pas une preuve de nouvelle propriété physique. Il précise une condition d'appariement qui manque à une lecture exclusivement locale du cokernel. L'objection vaut également pour toute interprétation de données marginales comme cause individuelle. Aucune des trois constructions n'établit une définition universelle de l'agencité, une agrégation des substrats ou une valeur ajoutée scientifique qualifiée. Comparateurs déjà vérifiés : Willems (comportements ouverts), Hansen–Ghrist (faisceaux cellulaires), van der Schaft (bisimulation), Pearl/Tian et Rubenstein et al. (interventions, fidélité causale). Aucun phénomène matériel ni nouvelle priorité internationale affirmé.
