# Confrontation 09 — Réserve, débit, horizon et préparation dans la composition thermique

Direction scientifique : Ir Gilbert BEMWIZ. Contre-expertise indépendante, sur `03-EM.md` (EM09 Debye), `02-THERMODYNAMIQUE.md` (T02, coupe B1) et `01-MEC-EM-TRIPLE.md` (quota commun mécanique/EM). Ces trois documents ont été lus intégralement. Aucun des objets d'origine n'est modifié et aucune équation d'agencité n'est introduite.

## 1. Accord mathématique et différences de niveau

- **EM09 :** les amplitudes internes à somme nulle de chaque famille de Debye décroissent comme exp(−r_g t) ; leur stock libre H_g décroît comme exp(−2r_g t). C'est une réserve interne physiquement stockée, pas une capacité externe d'évacuation, ni une réserve d'impulsion. L'égalité complète des réponses au port ne garantit pas l'égalité des besoins thermiques. Les valeurs 3/4 et 15/16 J à 1 s pour H=1 J sont exactes sous les hypothèses dites. Le cas de préparation commune depuis équilibre interdit les états cachés : essentiel.
- **Triple :** le quota Q_cap est un plafond opérationnel de réception de chaleur d'un service idéal isotherme, pas une capacité calorifique ; il n'a pas été compté comme énergie de stockage du système. Le critère Q_m(j_*)+Q_em(τ)≤Q_cap est exact pour horizon fixé, rejets non négatifs, débit non limité et frein passif sans récupération. Si un débit instantané est plafonné, la somme terminale n'est plus suffisante. Si le service est un vrai corps à température variable, ses états et bilans doivent être ajoutés.
- **T02 :** B1 porte sur prélèvement de chaleur aux bains plus chauds, besoins affines par créneaux, contacts bornés et budgets globaux. Même énergie cumulée et même capacité locale ne garantissent pas réalisation conjointe. La dualité flot/coupe s'applique aussi aux besoins de rejet *sous une nouvelle spécification explicite de ports et réservoirs récepteurs*. On ne peut pas simplement identifier besoins de chauffage avec charges thermiques de relaxation/freinage : le sens et le signe physique des flux, et leur attribution à chaque frontière, importent.

Ces différences empêchent de traiter « ressources » comme scalaire universel. Le stock interne et le quota externe ont tous deux unité J mais sens et contraintes distincts ; les débits ont unité W ; l'horizon donne l'intégration, non une ressource interchangeable ; la préparation désigne une classe d'états initiaux matériellement admissibles, pas un paramètre numérique libre. Une réserve d'impulsion, en N·s, n'est jamais sommée à un stock libre.

## 2. Composition constructive : coupes temporelles et fibre cachée

Modèle conditionnel de rejet sur créneaux j=[t_(j−1),t_j]. Fixons une émission mécanique **prescrite** et la part électrique visible commune, de chaleurs non négatives M_j et V_j. Nous ne prétendons pas optimiser ici l'actionnement mécanique sur tous ses contrôles admissibles : le résultat triple précédent seul garantit j_* pour son critère terminal. Fixons les taux de relaxation r_g des familles effectivement préparables et le stock initial total H≥0. Écrivons H_g=H w_g, w≥0, somme w=1 (pour H=0 le choix w est inutile). La demande de rejet au créneau est exactement

    L_j(w) = M_j+V_j+H Σ_g w_g a_gj,
    a_gj = exp(−2r_g t_(j−1))−exp(−2r_g t_j) ≥ 0.

Tous les termes sont des chaleurs, sans double comptage de l'énergie stockée : H_g n'est pas ajouté une seconde fois à la chaleur de sa perte. Les récepteurs i sont des interfaces de rejet isotherme capables d'absorber chacun B_i J sur tout l'horizon, et c_ij J sur le créneau. Ce sont des plafonds de **quantité par fenêtre** et de quantité globale, pas des puissances ponctuelles. Pas de stockage transitoire entre créneaux, pas de transport différé, pas de rétroaction de la sélection des récepteurs sur r,c, comportement mécanique ou température source. Les demandes L_j sont servies intégralement dans leur fenêtre, sans mélange des stocks de sources et récepteurs. Les routes accessibles et la classe de préparation sont imposées. Ce contrat décrit une planification idéale de rejet ; la réalisation par de vrais transferts exige des gradients, conductances, interfaces et temps de commutation compatibles.

Pour une préparation w donnée, le même réseau que B1, à sens de flux transposé (source→récepteur i de capacité B_i→créneau j de capacité c_ij→puits de demande L_j), établit la condition nécessaire et suffisante de **routage des quantités** :

    Σ_(j∈I)(M_j+V_j)+H Σ_g w_g A_g(I) ≤ C(I)        pour tout I,
    A_g(I)=Σ_(j∈I) a_gj,
    C(I)=Σ_i min(B_i,Σ_(j∈I)c_ij).

Une telle allocation e_ij peut être réalisée au niveau des flux abstraits en prenant f_i(t)=e_ij/L_j × L(t) dans le créneau si L_j>0 (et zéro sinon), où L(t) est le débit total de chaleur prescrit. Cela impose Σ_i f_i(t)=L(t) à chaque instant et le bon bilan de quantités ; **cela n'assure aucun plafond ponctuel de débit non spécifié**. Pour une réalisation physique idéalisée à température source T constante supérieure aux températures R_i des récepteurs, choisir conductances k_i(t)=f_i(t)/(T−R_i), à condition qu'elles soient permises. Cette extraction équilibre la chaleur produite : T se maintient si son propre bilan n'a pas d'autre terme. L'entropie des interfaces additionnelles Σ_i ∫f_i(1/R_i−1/T)dt≥0 doit être ajoutée au bilan interne, pas attribuée à la relaxation Debye elle-même. Avec des récepteurs directement au même T, ce mécanisme conducteur ne peut pas être invoqué (gradient nul) : il faut un autre contrat d'interface et il n'est pas démontré ici.

### Deux certificats distincts selon la préparation

Si toute la simplexe des préparations cachées est **effectivement admissible**, un routage après connaissance de la préparation existe pour **toute** préparation si et seulement si

    Σ_(j∈I)(M_j+V_j)+H max_g A_g(I) ≤ C(I)        pour tout I.

Preuve : le maximum de la fonction linéaire de w sur la simplexe est atteint à un sommet. Exiger toute coupe et toute préparation est équivalent à exiger ces maxima de coupes. Avec une classe W de préparations plus restreinte, remplacer max_g par sup_(w∈W) Σ_g w_g A_g(I), sans prétendre que ce supremum est atteint si W n'est pas compacte. Cette condition est ∀w∃routage, *pas* ∃routage identique pour tous w. Une stratégie causale satisfaisant les contraintes sans connaître la fibre et ses usages futurs exige une autre preuve, et l'observabilité électrique ne la garantit pas.

L'existence d'au moins une préparation admissible est, pour W=simplexe, un problème de faisabilité linéaire en w (ou directement en H_g et e_ij). **Il ne suffit pas de remplacer max_g par min_g dans chaque coupe séparément**, car la même préparation doit satisfaire toutes les coupes. Une préparation libre n'est pas gratuite : une sélection physique des modes ou un coût préalable est supposé en amont. La distinction est donc entre compatibilité existentielle, garantie conditionnelle de routage et garantie causale pour une ressource inconnue.

## 3. Contre-témoin exact : le mode rapide n'est pas toujours le plus contraignant

Deux créneaux [0,1],[1,2] s, deux groupes Debye à taux ln2 et ln4 s⁻¹, stock H=1 J, partie visible et mécanique nulle (un cas inclus du contrat). Les quantités par créneau pour les préparations extrêmes sont :

| préparation | premier créneau | second créneau | total 2 s |
|---|---:|---:|---:|
| lent | 3/4 | 3/16 | 15/16 |
| rapide | 15/16 | 15/256 | 255/256 |

La préparation rapide produit davantage de chaleur sur tout intervalle initial [0,t], mais **moins** sur le deuxième créneau. Le pire mode dépend donc de la coupe temporelle ; prendre uniquement la préparation de chaleur maximale à l'horizon manque un risque tardif.

Exemple avec un récepteur, B=1 J, c_1=1 J, c_2=1/10 J. Le mode rapide respecte les coupes ; le mode lent échoue au second créneau de 3/16−1/10=7/80 J malgré son plus petit bilan total. Ainsi une qualification par le pire bilan terminal ne garantit pas la compatibilité robuste.

**Contre-exemple à min par coupe pour existence :** prendre le même B=1 J et c_1=4/5, c_2=3/20 ; le total cap=19/20 J et min total 15/16, donc chaque minimum séparé satisfait sa coupe. Pour w fraction rapide, la première demande 3/4+(3/16)w≤4/5 impose w≤4/15 ; la deuxième 3/16−(33/256)w≤3/20 impose w≥16/55. Or 4/15<16/55, donc aucune préparation commune n'est réalisable. La coupe totale minimale ne détecte pas l'incompatibilité croisée. Les bilans et réponses électriques restent les mêmes conditions de départ. Ce témoin illustre exactement la non-commutation du minimum de préparation et de la conjonction des contraintes, sans analogie forcée avec une somme d'agencités.

## 4. Un débit maximal est une contrainte additionnelle

Même dans un seul créneau, un quota d'énergie peut être suffisant sans être réalisable à puissance bornée. Pour le mode rapide à champ nul, H=1 J, r=ln4 s⁻¹, le débit de chaleur vaut 2 ln4·exp(−2 ln4 t) W. Avec une évacuation maximale de 1 W et aucun stockage transitoire, il est strictement impossible de servir ce flux au voisinage de t=0 (2 ln4>1), malgré une quantité à 1 s de 15/16 J, inférieure au quota de 1 J. Cela ne réfute pas B1 : sa suffisance physique exigeait des débits constants admissibles pour la trajectoire prescrite. Ici la demande n'est pas constante. Si un tampon est autorisé, il faut modéliser son état/stock, la température et éventuellement les effets sur les taux de relaxation. Le quota terminal peut être pleinement suffisant dans un contrat et insuffisant dans l'autre, sans contradiction.

## 5. Qualification, connaissances et décision

La coupe de flot est classique (Ford–Fulkerson 1956, DOI 10.4153/CJM-1956-045-5 et Gale 1957, article primaire déjà vérifié dans T02). L'observabilité et la dissipativité des modes cachés sont antérieures (Tip 1998, DOI 10.1103/PhysRevA.57.4818 ; Willems 1972, DOI 10.1007/BF00276493, antériorités établies par EM09). La condition robuste ci-dessus est une réduction linéaire élémentaire aux sommets de la fibre ; elle n'établit pas une théorie nouvelle de l'optimisation robuste ni une priorité internationale.

Le rapprochement produit cependant une propriété concrète absente des trois énoncés pris isolément : la frontière de robustesse n'est pas gouvernée par le seul pire stock, le pire taux, ou le pire bilan à l'horizon mais par **le pire contenu de chaque coupe temporelle**, et l'existence de préparation demande un même relèvement pour toutes les coupes. La donnée du stock caché H seule et de chaque plage thermique marginale ne suffit pas pour décider la compatibilité avec des récepteurs dont les disponibilités diffèrent. L'histoire de relaxation fait partie de cette condition. C'est une conséquence utile pour la distinction possibilité/manifestation/maintien, et une forme de composition de propriétés déjà classiques.

Statut : preuve analytique conditionnelle, contre-exemples rationnels vérifiés par le [script adjacent](verify_04_thermo_ressources.py), avec [sortie brute](verification_04_thermo_ressources.json) ; aucun essai matériel, aucune validation de dispositifs réels, aucune identification de β, Θ, b, ni nouvelle géométrie d'agencité. Conserver comme benchmark de composition de ressources et de quantificateurs. Abandonner toute transposition automatique aux corps finis, interfaces non passives ou sélectivité de préparation non démontrée. Ne pas assimiler compatibilité de bilans du graphe triple à réalisation avec quotas/débits.
