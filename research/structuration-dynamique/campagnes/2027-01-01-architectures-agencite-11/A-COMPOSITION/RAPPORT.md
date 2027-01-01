# Candidat A — Architecture relationnelle de structuration et de composition

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Campagne 11, travail indépendant avant confrontation. **Objet candidat de caractérisation de l'agencité**, non une nouvelle loi validée, non une déduction de la formule historique. Les preuves sont internes aux contrats énoncés ; aucun appareil ni phénomène matériel nouveau testé.

## 1. Source, problème et choix de construction

Les campagnes [09, 8189371](https://github.com/Gilbert243/AgencityLab/commit/8189371b76c78bbb6fb4c4649e4d83672e283b61) et [10, 4d0d9bf](https://github.com/Gilbert243/AgencityLab/commit/4d0d9bf11e646eb206b595c287727d6c2b36adba) ont distingué les architectures physiques, leurs couplages, contraintes, réductions et frontières. Le document 04-PREPARATION-AGENCITE de 10 demande maintenant d'examiner la propriété commune qui pourrait caractériser la participation d'un système à la structuration de sa dynamique, et sa fécondité comparative. Nous préservons les fondements du socle 9791de6, la clarification capacité/manifestation, les FA01–FA32, les registres méthodologiques et les volumes historiques. Le corpus des résultats négatifs (dont l'impossibilité d'identifier une constitution à partir d'une manifestation seule) n'est pas recommencé.

L'information est une configuration matériellement réalisée ; le support et ses rôles sont contextuels, pas cinq objets additifs. L'agencité conceptuellement caractérise l'articulation des configurations interne, potentielle et causale sous le support structurel Is, en amont de la manifestation effective Ieff. Le calcul de la grandeur historique depuis Ieff réalise une estimation, non une inversion causale. L'objet candidat proposé ici **ne présuppose aucun scalaire, aucune loi de conservation de l'agencité, aucune somme b_mec+b_th+b_em**. Il n'identifie ni possibilité, ni énergie, ni quantité de contrôle à l'agencité.

Le soupçon de départ est plus précis que « représenter toute la dynamique » : une représentation structurante devrait conserver les mécanismes qui rendent une transformation accessible, la manière dont ces mécanismes se composent, et les effets de leurs propres transformations, sans exiger une reconstruction de tout le micro-état. Si cela n'apporte rien au-delà des méthodes existantes de contrôle/viabilité, des systèmes ouverts, de la causalité et de la réduction exacte, le candidat doit être déclassé. Le simple constat que la trajectoire provient d'un système structuré ne suffit pas à établir une propriété scientifique nouvelle.

Séquences réellement mobilisées : D01/D02 (reconstruire les interactions par ports), D06/D15 (abstraire et décomposer sans perdre les variables communes), D04 (mettre en cause la suffisance de la manifestation), D23/D25 (intervention et inversion), D13/D18 (transformation des supports et frontières), D08/D11 (bilans et invariances), ST04/ST10/ST11/ST13/ST14/ST15/ST16/ST17/ST18, S03/S05/S08/S09/S11/S12/S15/S17/S18/S21/S25/S28. F19/F20 (passivité, pendule), F22 (régulation), F26 (valves), F30 (mémoire) fournissent des inspirations, pas des observations nouvelles. L'approche méthodologique et la voie structurelle ont mené aux témoins de sections 4–6.

## 2. Objet intrinsèque : deux niveaux de relations et interfaces typées

### 2.1 Contrat et états

Soit un système délimité sur un domaine physique, une échelle, un horizon τ et un contrat de ressources `R`. Les ressources sont un vecteur typé (énergie, puissance, temps, capacité de stockage, préparation, mesure) ; aucune addition entre dimensions incompatibles. Un état enrichi s=(x,μ,r) comporte les configurations d'état x et de réalisation de mécanisme μ, et l'état des réserves r nécessaire au contrat. La séparation peut dépendre de l'échelle : un mode mécanique, une connexion électrique ou une phase matérielle peut constituer une variable de μ à une échelle et une coordonnée dynamique à une autre. La frontière n'est pas un postulat d'autonomie.

Définissons un ensemble `L` d'histoires admissibles par la physique du domaine, y compris contraintes de constitution, frontières et conservation. Une histoire est une trace physique complète au niveau de description choisi (éventuellement une relation si l'évolution est non déterministe ou incomplètement spécifiée). Une histoire `p` inclut l'état enrichi aux extrémités, les histoires de ports `j` (valeurs, orientations, unités, contraintes et temps), les configurations de mécanismes réellement mobilisées `w`, et un éventuel registre des ressources. Les histoires ne sont pas toutes atteignables sous le contrat.

Pour un ensemble de conditions environnementales matériellement disponibles `e`, définissons la relation de réalisation

    P_μ(s,e,R) ⊆ L(s,e,R)

des histoires que la constitution μ et ses interactions rendent effectivement admissibles dans la classe considérée. Cette inclusion exprime le respect des lois ; elle ne prétend pas que les lois naturelles sont matériellement sélectionnées, ni que la structuration consiste toujours à diminuer un cardinal d'options. Changer la constitution ou la frontière change le contrat. On distingue les lois communes, les données aux limites, les contraintes, les mécanismes et la réalisation.

Les ports sont typés par le domaine propriétaire : force/vitesse et couple/vitesse angulaire, tension/courant, flux de chaleur et température d'interface, etc. Un échange de chaleur peut transporter énergie et entropie ; dans le recollement d'interfaces à températures différentes, ses productions ne disparaissent pas en additionnant deux flux. Les mécanismes de contrôle, de transfert, les contraintes matérielles et les interactions passives peuvent tous contribuer. Une interface physique peut être décrite par une relation sans imposer une causalité entrée/sortie arbitraire. Une quantité mesurée n'est pas une capacité de port.

### 2.2 Transformations sur les mécanismes : la possibilité de structurer les possibilités

Une seconde relation `D_a` sur les états enrichis décrit l'effet d'une opération admissible a de préparation, maintien, restauration ou reconfiguration sur μ, x et r, avec ses propres échanges et sa durée. Elle peut résulter d'une interaction externe, d'un état interne, d'une évolution naturelle ou d'un couplage. Une opération de maintien peut laisser μ inchangé avec coût non nul. Le passage μ→μ' ne doit pas être une substitution de coefficient sans réalisation ; `D_a` énonce précisément les conditions auxquelles le changement est autorisé par le modèle.

L'architecture candidate est la famille **indexée** :

    A(s ; R,e,frontière,H) = ( {P_μ}, {D_a}, interfaces, préparations compatibles, projection d'observation H ).

On ne baptise pas A une grandeur fondamentale de la nature. C'est un objet candidat susceptible de représenter la propriété « participer à structurer sa dynamique » en reliant la constitution, les interactions, les transformations produites et **les transformations qui modifient ces moyens**. La capacité au présent s'exprime par la correspondance `P_μ` et ses restrictions physiques ; la capacité de transformation s'exprime par les relations `D_a` et leurs effets sur cette correspondance. La capacité ne se réduit pas à la taille de `P_μ`, ni à une simple atteignabilité depuis un état déjà fixé. La particulière structure de l'articulation, et non le seul ensemble de manifestations possibles, est le contenu que l'on cherche à préserver.

Un opérateur sur prédicats est déduit de chaque relation physique : pour un ensemble cible de traces ou d'états finaux B, `⟨a⟩B` contient les états depuis lesquels une exécution admise atteint B. Pour exprimer une garantie, il faut que l'opération soit effectivement disponible et que toutes ses exécutions admissibles satisfassent B ; ne pas utiliser une vérité vacue si aucune ne l'est. La composition séquentielle utilise les **mêmes** états enrichis intermédiaires. Ce sont des opérateurs d'atteignabilité familiers ; le candidat n'a d'intérêt que si leur indexation par configurations articulées et leur composition apporte une distinction utile au-delà du modèle classique.

### 2.3 Les quatre niveaux et les cinq rôles

| Niveau | Objet du candidat | Ce qu'il ne certifie pas |
|---|---|---|
| Capacité | Relations P_μ, D_a et domaine physiquement accessible, avant la réalisation | Ne certifie pas que toutes les transformations seront réalisées et ne classe pas les systèmes par un nombre de possibilités. |
| Exercice | Histoire particulière avec les mécanismes effectivement mobilisés w et les échanges correspondants ; contexte causal déclaré | Ne certifie pas à elle seule que chaque mécanisme était nécessaire. Une corrélation, permission ou étiquette de rôle n'est pas une preuve d'usage réel. |
| Manifestation | Projection H(p) de l'histoire effectivement réalisée | Ne reconstruit pas systématiquement les moyens ni leur articulation. Un maintien peut masquer des échanges. |
| Mesure / estimation | Exploitation des observations disponibles, expériences contrôlées et incertitudes pour inférer des propriétés de A | Ne crée pas d'information absente de ses entrées. Une capacité théorique et sa mesure ne sont pas interchangeables. |

Les cinq rôles deviennent des applications ou relations de **qualification contextuelle** sur les configurations d'une histoire : Is décrit les supports et contraintes qui rendent les relations possibles, Iint les configurations internes effectivement pertinentes, Ipot les configurations environnementales pertinentes et accessibles (non toute liste abstraite de potentiels), Icaus les configurations causalement mobilisées dans l'histoire, Ieff les manifestations réalisées. Un même élément peut remplir plusieurs rôles selon la frontière et le moment ; les annotations se chevauchent. L'agencité conceptuelle caractériserait l'articulation d'Iint/Ipot/Icaus sous Is, non un de ces rôles ni une force dans les équations. La manifestation ne définit pas rétroactivement sa cause.

Pour comparer deux réalisations on introduit un **contrat d'intervention contrefactuelle physique**, non une cause déduite de seules corrélations : histoires appariées par des préparations compatibles, conditions environnementales partagées lorsqu'elles sont exogènes, opérations autorisées et budgets vérifiés. On fixe ce qui doit rester commun et ce qui varie ; l'interface réagit éventuellement à la variation, donc on ne prescrit pas un même flux endogène incompatible dans les deux histoires. Le contraste est la relation entre issues des deux histoires sous ce contrat explicite. Si aucune paire n'est réalisable sous le contrat, le contraste n'est pas défini, et non nul. L'exercice d'un mécanisme ne suppose pas que le contre-test a réellement été exécuté ; il faut distinguer l'exercice observé, l'attribution de rôle et le contraste inféré.

## 3. Composition, équivalences et démonstrations

### Théorème A1 — Recollement des relations enrichies et obstruction au quotient prématuré

Considérons deux sous-systèmes A,B dont des histoires p_A,p_B partagent une interface j. Fixons un ensemble de contextes communs `c` qui contient les conditions de préparation, réserves partagées et opérations réellement corrélées. Les traces typées R_A(x_A,j,c), R_B(j,x_B,c) sont des relations ; inclure dans j leurs flux, histoires temporelles et conditions de compatibilité (signes opposés, variables duales et sources d'interface selon le modèle). La composition physique est la jointure sur (j,c) suivie de projection sur la nouvelle frontière. Pour le contrat donné,

    P_AB(x_A,x_B) = ∃j,c [ R_A(x_A,j,c) ∧ R_B(j,x_B,c) ].

Si l'on retient les interfaces et contextes communs en réduisant séparément les variables **strictement locales** l_A,l_B, la réduction commute avec la composition :

    ∃l_A,l_B,j,c (R_A ∧ R_B)
       = ∃j,c ((∃l_A R_A) ∧ (∃l_B R_B)).

Preuve : après fixation de (j,c), chaque variable strictement locale n'apparaît que dans sa relation ; les deux témoins sont indépendants. Le résultat s'étend à une famille finie, et l'associativité de l'intersection et de la quantification existentielle donne une composition sans ordre arbitraire de recollement, **si toutes les clés encore utilisées sont conservées** jusqu'à leur dernière contrainte. Le théorème concerne les relations déclarées ; il ne prouve pas l'existence d'une solution matérielle au-delà de celles-ci. Les coûts additifs de chemins ne peuvent être totalisés que si les dépenses portent sur des événements disjoints. Une réserve commune doit être transportée comme donnée partagée, pas dupliquée dans les budgets locaux. L'énergie et les flux se conservent quand les lois de bilan et les conditions d'interface sont explicitement imposées.

Le même théorème s'applique aux **paires de traces d'intervention** en remplaçant j par (j_ref,j_test) et c par le contrat appariant les contextes. Cette opération conserve les clés nécessaires à comparer l'effet d'un mécanisme après composition. Un contraste local isolé n'est pas nécessairement un contraste du système composé : l'autre composant et ses contraintes peuvent amplifier, neutraliser ou exclure une réponse. Une projection d'un contraste vers un seul écart ne préserve pas les témoins du contexte qui l'ont rendu possible.

Contre-exemple combinatoire minimal : même clé de préparation j∈{0,1}. A peut atteindre son service si j=0, B s'il j=1. Chacun admet une transformation sous le contrat local, mais aucun j commun ne réalise les deux. Deux modèles dont le premier possède B admissible à j=0, et l'autre seulement j=1, ont exactement mêmes projections booléennes isolées des services disponibles, mais des capacités conjointes différentes. Les bilans peuvent être neutres dans cet exemple ; l'obstruction porte sur l'interface commune, non une grandeur commune manquante. Ce témoin connu de jointure prolonge le problème de synchronisation des préparations de 08/09 : il faut conserver ces clés également lors des comparaisons causales.

### Théorème A2 — Conservation d'une équivalence de manifestation après intervention

Soit une classe déterministe bien posée de transformations admissibles sur états enrichis, indexées par un alphabet A, et une observation O. Appelons deux états équivalents pour O et A si, pour tout mot fini d'opérations de A (y compris le mot vide), les disponibilités et valeurs de l'observation terminale coïncident. Si les coûts ou étiquettes de rôles sont requis par le contrat, ajouter ceux effectivement enregistrés. Cette relation est une congruence pour les opérations du contrat : les successeurs après une même opération disponible ont mêmes réponses aux mots suivants (préfixer par l'opération), et les opérations descendent dans le quotient. Elle donne le quotient canonique le plus grossier pour cette famille de réponses, par argument déjà utilisé dans 08. Si l'on élargit A à des reconfigurations physiques ou à une nouvelle interface, l'équivalence peut se raffiner. Une condition suffisante pour qu'elle demeure valide est que toute nouvelle réponse requise (y compris conditions de disponibilité et coût de port) se factorise par les mêmes classes et que ses successeurs restent compatibles. Ni la conservation d'énergie ni une équivalence nominale ne garantissent cette factorisation.

Conséquence : une représentation calculée exclusivement à partir du passé d'Ieff ne suffit pas pour déterminer cette congruence si deux configurations ont même histoire d'Ieff et des réponses distinctes à une opération physiquement admise. Le calcul historique de b, étant déterministe pour une histoire et des conventions fixées, ne peut départager un tel couple par cette seule manifestation. Cela n'est pas une réfutation de la théorie historique dans son contrat, ni la démonstration que la présente architecture constitue une grandeur physique indépendante : le modèle classique complet peut aussi départager les deux réponses.

Ces théorèmes sont précis mais largement classiques (jointure, équivalence comportementale et simulation). Leur fécondité potentielle est une représentation commune des distinctions qu'il faut garder pour une comparaison physique après modification de la frontière. La qualification comparative reste indispensable.

## 4. Particularisations dans les trois substrats

### M — Géométrie et mécanisme mécanique

Un oscillateur conservatif m q̈=−kq, support et mécanisme élastique k>0, au repos q=v=0, a même manifestation immobile quelle que soit k. Pour une préparation mécanique admissible q(0)=q_*,v(0)=0, l'accélération initiale vaut −kq_*/m et la période 2π√(m/k). Le contrat d'intervention porte ici sur la préparation ; un changement de k lui-même nécessite une reconfiguration matérielle (et ses bilans) à déclarer. Le phénomène distingue état actuel, constitution et réponse conditionnelle. Ce n'est pas de la conscience ou du contrôle intentionnel. La structure particulière requiert une métrique inertielle, la loi du ressort, ses contraintes et son domaine. Le mouvement reste régi par la mécanique. À q_* nul, le contraste des accélérations s'annule même si les constitutions diffèrent ; un test inopérant ne prouve pas équivalence globale.

### Th — Interface de contact et maintien

Deux corps de capacités C_1,C_2, isolés ensemble, reliés par conductance k≥0, obéissent à C_1 Ṫ_1=−k(T_1−T_2), C_2 Ṫ_2=k(T_1−T_2). Même manifestation à T_1=T_2 quel que soit k. Sous une préparation avec écart thermique ΔT₀ non nul, ΔT(t)=ΔT₀ exp[−k(1/C_1+1/C_2)t]. L'ouverture/fermeture physique du contact est une transformation des moyens, non une modification de la loi du second principe, et doit appartenir à D_a (temps, fonctionnement de valve, bilan). La frontière thermique fermée conserve l'énergie totale et produit kΔT²/(T_1T_2)≥0 ; ce phénomène ne présuppose aucune autonomie. Le modèle T02/10 fournit les conditions de flux et relèvement temporel lorsque les ressources sont bornées : la présente architecture doit les intégrer, non les remplacer.

### EM — Réponse électrique à même manifestation stationnaire

Deux circuits RC quasi-statiques à même C>0 et résistances R distinctes, charge initiale Q=C V_0 en régime stationnaire pour tension V_0. La tension de condensateur est identique, le courant nul, donc dans l'approximation concentrée les manifestations stationnaires principales sont identiques (champ électrique de condensateur ; champ magnétique de courant nul, sans prétendre à un même champ électromagnétique global près de la source). Après une variation de tension V_1 admissible, Q(t)=C V_1+(CV_0−CV_1)exp[−t/(RC)], i=Q̇ ; la puissance résistive R i² et le temps de réponse diffèrent. Le support inclut les terminaisons et sources, l'environnement potentiel les configurations accessibles de la source, la configuration causalement actée le circuit fermé et la tension effective ; les rôles sont contextuels. La théorie des champs complète (contraintes Maxwell, propagation, énergie) impose d'autres interfaces ; le RC n'est pas une caractérisation universelle de E,B. Une observation qui contient le courant transitoire distingue déjà les deux réalisations classiquement.

Ces trois cas indiquent une distinction structurelle commune sans supposer que ressort, conductance et résistance seraient trois expressions d'une même grandeur physique. La différence entre manifestation et possibilités de réponse s'exprime par des contrats distincts.

## 5. Composition particulière : contre-témoin discriminant électrothermomécanique

Le modèle symétrique concentré d'une masse libre de vitesse v, frottement mécanique d≥0, transducteur idéal à coefficient g, résistance R>0, charge électrique en limite quasi-statique sans inductance et sans source externe, et corps thermique homogène C>0 fournit un test explicite. Dans cette approximation,

    m v̇ = −d v −g i,    i=g v/R,
    C Ṫ = d v² + R i²,    q̇=v.

Le signe réciproque du couplage est celui d'un générateur résistif passif. On postule que les deux dissipations sont déposées dans le même corps isolé, pas de rayonnement, et l'inductance est négligeable sur l'échelle considérée. Le stockage mv²/2+CT est constant ; la production d'entropie est (d+g²/R)v²/T≥0. Les échanges de force et puissance obéissent à la physique classique. Posons κ=d+g²/R. Pour v₀≠0, T₀>0 et κ>0,

    v(t)=v₀ exp(−κ t/m),
    q(t)=q₀+(m v₀/κ)(1−exp(−κ t/m)),
    T(t)=T₀+m v₀²/(2C)(1−exp(−2κ t/m)).

Deux réalisations avec m=1 kg, C=10 J/K, même R normalisé, κ=2 kg/s :
- A : d=1 kg/s, g²/R=1 kg/s ;
- B : d=0, g²/R=2 kg/s.

Les histoires **mécanique et thermique entières** coïncident, même énergie et entropie du corps, à mêmes conditions initiales ; la partition des pertes diffère. La manifestation électrique, si elle inclut le courant, peut distinguer les réalisations : nous ne prétendons pas indistinguabilité de tous les substrats ni de tous les observables. Les deux modèles sont des systèmes physiques idéalisés de générateur avec frottement et dissipation commune ; aucun appareil particulier n'est certifié.

Considérons désormais une opération de reconfiguration admissible qui ouvre la terminaison, supprimant le courant et la contribution électromécanique, en gardant le frottement d et les conditions restantes. Il faut réaliser ce changement matériel, comptabiliser l'énergie et la durée de commutation, et s'assurer que la limite sans inductance reste applicable ; une commutation instantanée avec inductance finie n'est pas prétendue. Le test peut être fait par deux préparations indépendantes à l'état mécanique/thermique identique et terminaison déjà ouverte. Après cela :

    v_A(t)=v_* exp(−d_A (t−t*)/m),
    v_B(t)=v_*    (d_B=0).

Le test constitue une **prédiction discriminante et réfutable dans le modèle** : à v_*≠0, mesures de la décroissance après ouverture distinguent les deux réalisations malgré la même histoire nominale de q,v,T. Une autre source d'information (courants, mesures de frottement, spectres) peut naturellement fournir la même distinction. Le contraste ne nécessite pas de mesurer une nouvelle grandeur. Les ressources du test et de l'intervention doivent être comptées avant toute comparaison d'efficacité.

La valeur de cette construction pour l'objet candidat : P_μ sous fonctionnement nominal admet des manifestations identiques ; D_a (connexion ouverte) permet une autre famille de réalisations dont les réponses diffèrent. Le contraste conserve les conditions de préparation, l'articulation de la résistance et du frottement, et les ports thermiques. L'agencité caractériserait conceptuellement cette articulation, mais ni κ ni le résultat du contraste n'en est par définition la mesure. Aucune nécessité n'est prouvée d'attribuer une nouvelle quantité physique à l'effet.

Dans ce cas, une prédiction quantitative à établir ultérieurement est la suivante : la pente mécanique après suppression de la voie électromagnétique fournit d/m, et la différence entre pente nominale et cette pente vaut (g²/R)/m ; à v≠0, les fractions instantanées de chaleur résistive et de frottement sont donc identifiables dans **ce contrat**, sans capteur thermique séparé des deux voies. La dérivation découle de ces deux lois de décroissance, non d'une nouvelle loi. Si une intervention modifie aussi le frottement ou les limites thermiques, cette inférence échoue ; ce cas doit être testé, pas écarté par définition.

## 6. Invariants, limites, utilité et contre-expertise propre

- L'architecture A est invariante par renommage bijectif des configurations et des interfaces si leurs relations, observables, unités et rôles sont transportés simultanément. Une transformation matérielle n'est pas un renouvellement de notation.
- Une extension de permissions optionnelles ne réduit pas l'ensemble des possibilités lorsque la constitution, l'horizon et les budgets restent identiques. Activer matériellement un mécanisme peut au contraire exclure des possibilités ; aucun axiome universel de croissance de capacité.
- Deux histoires identiques sous une projection ne suffisent pas à établir une équivalence sous tout port ou toute intervention. Une réduction qui ne conserve pas les clés de contexte peut fabriquer une capacité collective fictive.
- Le candidat **a une faiblesse fondamentale** : il peut devenir aussi détaillé que le modèle physique complet. Sans réduction motivée ni critère de suffisance, A se confond avec un système hybride muni de relations d'intervention et de ports, autrement dit une représentation générale classique. Il ne donne pas de magnitude universelle, ne confère pas une causalité empirique à une étiquette de rôle et ne prédit rien sans modèle constitutif. Il n'est donc pas démontré que « l'agencité » ainsi représentée ajoute un pouvoir explicatif ou prédictif à la science actuelle.

Le critère discriminant de poursuite doit être préenregistré : pour une même frontière de test et un budget de mesure donné, comparer une représentation réduite qui préserve la relation structurante (préparations, interventions et ports nécessaires) au meilleur modèle comportemental/hybride réduit classique, à l'identification de paramètres, à la viabilité et au contrôle sous contraintes. Sur un dispositif électrothermomécanique non armé, prédire à l'aveugle les réponses et bilans après une reconfiguration non utilisée dans l'identification. Mesurer exactitude, refus correct des transformations non réalisables, information et coût de préparation/mesure. Si les mêmes observations et hypothèses permettent à une méthode classique de donner la réponse au même coût, le candidat n'établit aucune valeur scientifique nouvelle ; le conserver éventuellement comme architecture de clarification, sans prétention de théorie fondamentale. Les conditions d'expérimentation matérielle restent à établir ; aucun essai réel n'est effectué ici.

## 7. Antériorités principales et verdict

Sources scientifiques primaires consultées au niveau des notices, résumés et extraits accessibles, sans revue exhaustive :
- J.C. Willems, 2007, [The Behavioral Approach to Open and Interconnected Systems](https://ieeexplore.ieee.org/document/4384643/), [texte auteur](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf), comportements et contraintes par variables communes : A1 est une opération élémentaire de ce patrimoine.
- J.C. Baez et B. Fong, 2018, [A Compositional Framework for Passive Linear Networks](https://tac.mta.ca/tac/volumes/33/38/33-38abs.html), composition typée par relations externes en réseaux passifs : antériorité directe du choix de structure relationnelle, plus riche dans leur contrat catégorique. Ne pas étendre automatiquement aux changements de mécanismes irréversibles.
- J. Pearl, 1995, [A Causal Calculus for Statistical Research](https://proceedings.mlr.press/r0/pearl95a.html), interventions et hypothèses causales ; distinguer un contre-test d'une association. Le candidat ne fait aucune nouvelle inférence causale sans hypothèses.
- J.-P. Aubin, 1991, [Viability Theory](https://viability-theory.org/en/node/51), atteignabilité et viabilité sous contraintes : la capacité ne peut être annoncée comme un concept neuf du seul fait qu'elle renomme un ensemble viable.
- Grmela–Öttinger 1997, [GENERIC](https://doi.org/10.1103/PhysRevE.56.6620), van der Schaft & Maschke 2013, [Port-Hamiltonian Systems on Graphs](https://doi.org/10.1137/110840091), et Ramírez et al. [multi-énergie irréversible](https://doi.org/10.1016/j.ejcon.2013.09.009) : bilans, lois réversibles/irréversibles et compositions physiques établis. L'objet A exige leur compatibilité sans les remplacer. Les conclusions du modèle de générateur découlent des lois ordinaires de conversion et de dissipation.
- Campagnes 08–10 : antériorités internes fortes des quotients de transitions, préparations communes, coûts et relèvements, et fermeture électrothermomécanique. Les reprendre est intentionnel : la contribution de ce passage est d'examiner si leur articulation fournit véritablement un candidat de caractérisation de la structuration, non de les recompter comme découvertes.

**Verdict** : conserver A comme candidat structurel conditionnel de la capacité à participer à la dynamique, avec distinction des rôles et du changement de mécanismes. Les deux théorèmes et le cas électrothermomécanique sont analytiquement démontrés dans leurs contrats et le script en vérifie les témoins. Le caractère compositionnel n'est ni une définition universelle ni une preuve d'indépendance de l'agencité. Il existe une prédiction réfutable en fonction de la reconfiguration, mais son explication est également classique et le gain scientifique du candidat **n'est pas encore démontré**. La bonne suite serait une confrontation avec d'autres candidats et la recherche d'une réduction ou conséquence discriminante, non la confirmation forcée de la théorie. Aucune somme des trois manifestations, nouvelle force ou géométrie unique n'est postulée.
