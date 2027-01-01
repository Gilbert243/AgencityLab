# Campagne 12 — Rapprochements, équivalences, compositions et déductions fondamentales

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** Programme de recherches fondamentales multidisciplinaires. Base scientifique immuable : [campagne 11, fafb4b1](https://github.com/Gilbert243/AgencityLab/commit/fafb4b15c956abfb59286c54a0cdac6b35e53d3d). Nous prolongeons les structures 05–09, la particularisation [10](https://github.com/Gilbert243/AgencityLab/commit/4d0d9bf11e646eb206b595c287727d6c2b36adba), le socle des 32 fondements [09](https://github.com/Gilbert243/AgencityLab/commit/8189371b76c78bbb6fb4c4649e4d83672e283b61) et les qualifications historiques du flux complexe. Aucun résultat ne modifie les textes historiques ni ne remplace les structures complémentaires par un scalaire.

## 1. Résumé des véritables avancées

Sept investigations ont été réalisées (six indépendantes puis l'investigation et la synthèse du coordinateur). Elles convergent sur trois résultats directeurs : la capacité, son coût et ses manifestations peuvent avoir des équivalences différentes ; les configurations composées contiennent des contraintes irréductibles à leurs marges ; certaines relations simples peuvent néanmoins réduire exactement ces descriptions, sous des hypothèses explicites. Nous avons construit des liens, pas créé arbitrairement sept nouveaux objets.

### A. Le coût, les possibilités, la causalité et la mesure se raccordent par des équivalences précises

Pour un opérateur de réponse linéarisée normalisé M et une ressource quadratique, le Gram \(G=MM^T\) détermine complètement les sorties possibles à **tout** budget et le coût minimum de production de toute sortie. Deux opérateurs peuvent avoir même Gram mais des réponses opposées à la même intervention. La réponse appariée contient alors une orientation supplémentaire que les coûts ne déterminent pas. Ce défaut s'annule dans la classe positive symétrique colocalisée : \(M=\sqrt G\).

L'architecture C (possibilités) et E (coûts) se réduisent donc à un même descripteur dans cette classe restreinte, tandis que D (réponse causale) ne s'y réduit automatiquement que sous une condition supplémentaire. La relation exacte entre les deux réponses, le protocole F et la quantité de ressource minimale d'un test de distinction est :

$$
J_{\min}(\delta)=\frac{\delta^2}{\|M_1-M_2\|_2^2}.
$$

C'est un coût **par essai** pour le modèle déterministe, entrée commune, ressource quadratique déclarée ; un coût physique réel exige de compter préparation, deux essais, capteurs, pertes et contraintes. Le témoin \(\operatorname{diag}(2,1)\) et \(\operatorname{diag}(-2,1)\) donne coût 1/16 pour un écart normalisé de 1, malgré mêmes possibilités et coûts de réalisation. En régime réciproque positif, une mesure suffisante des possibilités est déjà une mesure de la réponse ; ajouter un nouveau descripteur ne servirait pas. Voir [preuve et contre-modèles](root/RAPPORT.md).

Dans le modèle probabiliste, le risque quadratique optimal de prédiction d'un contraste est exactement une covariance conditionnelle sous la préparation et l'observation déclarées :

$$
\mathcal R_Y(L)=\operatorname{tr}(L\,\mathbb E[\operatorname{Cov}(R|Y)]\,L^T).
$$

Le risque est également la moitié de l'écart quadratique de deux répliques conditionnelles. Ainsi une information supplémentaire peut réduire une direction d'incertitude sans en réduire une autre ; deux mesures d'un bit peuvent offrir des risques 0 et 1/4 pour la même cible. Dans un témoin de contacts thermiques AB/AC, les marges ont chacune variance 625/1024 K² et le contraste variance 625/256 K² ; un couplage statistique aux mêmes marges donne variance nulle (réalisation matérielle de ce second couplage non affirmée). [Lot 1](lot1/RAPPORT.md).

### B. Composition spatiale, probabiliste et matérielle : ce que les relations locales ne déterminent pas

Le recollement géométrique et la description des capacités ont une obstruction précise. Sur un graphe de transports homogènes réversibles en groupe, une section complète dans les torseurs existe si l'holonomie est triviale et la préparation admissible. Mais une section dans l'observation quotient G/K peut exister malgré une holonomie non triviale, dès qu'elle est conjuguée dans K. Les mesures conjointes réduisent les stabilisateurs par intersection et ne sont pas un produit libre. Il est encore possible d'avoir un recollement apparent avec des gardes matériellement incompatibles, même sans holonomie. Le S₃ à deux observations montre six paires réellement compatibles contre neuf paires possibles si on oublie la préparation commune. [Lot 3](lot3/RAPPORT.md).

Le pendant probabiliste permet une simplification exacte :

$$
h^Tp\text{ identifiable à partir de } Ap=m
\iff h\in\operatorname{im} A^T
$$

sur le support effectivement réalisable, lorsque tous les mélanges compatibles sont admissibles. Dans le cas bipartite, c'est l'annulation des sommes alternées de h sur chaque cycle. Le nombre minimal de probabilités d'arêtes qu'il faut mesurer pour identifier tout le couplage vaut \(|E|-|V|+\kappa\) ; le coût minimal additionnable des mesures s'obtient en laissant inconnue une forêt couvrante de poids maximal. Ce n'est pas un nombre universel de capteurs ou d'essais.

Le témoin le plus frappant : deux préparations à trois secteurs peuvent avoir **toutes les marges simples ET binaires identiques**, et une probabilité de réalisation sous la même unité de budget respectivement de 1/4 et 3/4. Une seule direction conjointe de parité reste invisible. Le linéaire-quadratique de Gram est plus favorable : les blocs croisés suffisent exactement pour ses ellipsoïdes, mais pas au-delà de ce contrat. La contre-expertise relie le résultat au bus idéal : avec deux ports binaires équiprobables et un chevauchement de 1 J, le coût économisé a espérance possible entre 0 et 0,5 J ; une mesure conjointe d’arête l’identifie, sans nécessairement identifier le risque individuel. Cette confrontation établit pourquoi il ne faut pas postuler une somme ou une agrégation générale des trois manifestations agencitiques. [Lot 6](lot6/RAPPORT.md), [lot R](root/RAPPORT.md).

### C. Une relation caractéristique entre temps, relaxation et réalisation physique

La relation la plus intéressante à approfondir indépendamment du calcul historique est une borne démontrée pour une famille de systèmes passifs à énergie quadratique, dont les états internes relaxent par

$$
\dot\xi=-S(\xi+Cu), \quad S=S^T>0.
$$

Les paramètres de réduction statique, la friction de basse fréquence \(G=C^TS^{-1}C\) et les états limites étant donnés, la dissipation Q d'une transition entre équilibres sur une durée T obéit à

$$
Q\ge \frac{\Delta u^TG\Delta u}{T}+
\frac{12}{T^3}\,a^T(N^TSN)^{-1}a,\qquad a=N^TS^{-1}C\Delta u,
$$

où N est une base de \(\ker C^T\). La pénalité du second terme encode le désalignement du sous-espace de commande et du mécanisme de relaxation. Elle disparaît pour toutes les directions de commande si et seulement si ce sous-espace est invariant par S. Sans saturation, la première borne peut alors être atteinte au sens infimum. Ce n'est pas une correction d'énergie agencitique.

Deux systèmes passifs avec **exactement la même rigidité statique (1), rigidité haute fréquence (3), métrique lente (1,5) et état cible** donnent à T=1 et déplacement de commande 1 des coûts minimaux de **1,5 et 10,79580729** (rapport ≈7,20). Le deuxième est calculé analytiquement :

$$
Q_{2,\inf}(T)=\frac{3}{2[T-\sqrt{2}\tanh(\sqrt{2}T/2)]}.
$$

Le coût croît comme \(9/T^3\) au lieu de \(3/(2T)\) pour T petit (unités réduites du modèle). Un chemin polynomial réalisable a coût 15, bilan signé exact. Expériences matérielles non exécutées. Le résultat étend notre articulation 10/11 par une contrainte explicite et vérifiable. Les théories de longueur thermodynamique et contrôle restreint constituent des antériorités fortes ; la priorité de la forme exacte de la borne n'est pas établie. [Lot 5](lot5/RAPPORT.md).

Un rapprochement complémentaire clarifie les coûts par interconnexion : pour un bus de récupération idéal sans stockage, avec exutoire du surplus, l'économie d'achat égale l'intégrale du minimum des puissances positive et négative disponibles **au même instant**. La même quantité locale d'énergie ne garantit pas le même coût composé. Pour deux changements opposés de longueur libre dans un assemblage élastique, mêmes états mécaniques finaux et travail net nul, le différentiel de travail positif sans récupération est \(h^2/C\). Le témoin donne 1 mJ de différence et des pics de stockage de 2 mJ vs 0,5 mJ. Ce sont des identités et contre-modèles classiques sous contrats, distincts de la pénalité de commande. [Lot 2](lot2/RAPPORT.md).

## 2. Ce que les rapprochements déduisent directement au sujet de b, β et Θ

Il ne suffit pas de disposer d'une architecture plus riche pour déclarer que la formule historique doit être abandonnée. Nous avons analysé sa propre structure algébrique et réellement repris les **194 472 observations** fusionnées des campagnes 001–002. Parmi elles, 146 620 possèdent l'historique, l'orientation et le stencil sélectionnés. Toutes celles-ci sont non nulles au seuil de module déclaré.

La formule historique \(b=P_cJ e^{i\Theta}\) n'implique pas que Θ=arg b. Connaissant r=|b|/Pc et φ=arg b, les deux branches J=±r ont des orientations décalées de π. La limite des corrélations Pearson donne un critère précis :

$$
S_+=(e+D)e^{-r}-e,\quad S_-=(e+D)e^r-e,\qquad
0<S_\pm\le\frac1{\max(|\cos\phi|,|\sin\phi|)}.
$$

Avec D connu, l'admissibilité algébrique d'une seule branche identifie le signe. Le critère ne prouve pas la réalisabilité historique de chaque branche dans un système. Les résultats des données :

| Qualification algébrique avec b,D | Lignes |
|---|---:|
| Une seule branche admissible | 102 032 |
| Deux branches admissibles | 44 168 |
| Pratiquement indécidables (S sous 10⁻¹⁰) | 420 |
| Total sélectionné | 146 620 |

Aucune erreur de signe parmi les branches uniques hors quasi-singularité. Dans 7 573 cas le module et la phase seuls excluent le signe négatif. Les 420 situations quasi singulières ne sont pas des erreurs démontrées, et ne sont ni supprimées ni rectifiées. À D fixé, le conditionnement tangentiel de β est \(|J|/S\) ; le maximum observé atteint \(1,8143\times10^{16}\), alors même que les flux ont un module de 1,89 à 2,49 W·nat dans ces situations. Une borne de précision des corrélations est nécessaire avant d'en déduire une abstention physique. La projection signée de J, la reconstruction de D et la substitution mécanique énergie–puissance ont des résidus de l'ordre de \(10^{-15}\) : vérification de définition, pas validation physique indépendante.

Le rapprochement avec la géométrie est négatif mais substantiel : une réflexion orthogonale peut changer le signe d'une holonomie dans un repère matériel fixé sans changer les termes de b, alors que l'involution algébrique de branche peut changer J et Θ en conservant b. Ces deux symétries ne sont pas le même groupe de transformations, et mesurer Θ ne lève pas nécessairement l'ambiguïté géométrique. [Lot 4 et confrontation](lot4/RAPPORT.md), [contre-expertise](lot4/CONTRE-EXPERTISE.md).

Les masses étaient toutes de 12 kg ; pourtant |b| vaut 0 à 8,10467688 W·nat. Les dimensions de puissance et la présence éventuelle de constantes fondamentales ne suffisent pas à relier la grandeur à la masse ou à la gravitation : \(Gb/c^5=(Gm^2/\hbar c)(\hbar b/m^2 c^4)\) est une identité de normalisation, pas une loi. Le catalogue donne les expressions implicites avec énergie cinétique et puissance résultante en conservant les facteurs structurels historiques ; on ne les supprime pas pour obtenir une formule plus courte.

## 3. Ce qui ressort dans les sept territoires

Les particularisations démontrées antérieures constituent le support, sans recommencer les campagnes 05–10. Dans cette campagne les preuves génériques sont spécialisées sous contrats, et les tests réellement exécutés sont rationnels, symboliques, numériques, ou sur les données historiques de mécanique. Les sept territoires ne représentent pas sept bancs expérimentaux physiques nouveaux.

| Territoire | Rapprochement et conséquence |
|---|---|
| Mécanique | Compliance positive : identification par Gram ; holonomie signée vs b ; coûts d'ordre sous compatibilité élastique ; relaxation viscoélastique et pénalité de commande. |
| Thermodynamique | Couplage des deux contacts et risque de contraste ; réciprocité de petit signal conditionnelle ; disponibilité et dissipation de réalisation dans la classe gradient. |
| Électromagnétisme | Réponse résistive colocalisée vs transferts de champ orientés ; transports non commutatifs ; modes RC/déphasages sous hypothèses, sans réduire Maxwell à un circuit. |
| Thermomécanique | Compatibilité et coûts signés des déformations ; même réponse statique et friction lente ne fixent pas la transition ; bloc croisé thermostat–déformation. |
| Électromécanique | Signe de transduction aux ports étiquetés ; même coût minimal de sortie et réponse appariée différente ; bus et échange d'énergie, modèle local de relaxation. |
| Thermo-électromagnétisme | Réponse Onsager conditionnelle, bloc de Gram croisé, cycles de compatibilité et coût de mesure ; contraintes et sources non interchangeables. |
| Triple | Préparation commune, budget et parité invisible aux marges binaires ; blocs croisés suffisants uniquement dans la classe linéaire-quadratique ; aucune addition de b_mec, b_th et b_em. |

## 4. Décisions et portée scientifique

1. Conserver l'architecture articulée de 11 ; appliquer les réductions **conditionnelles** prouvées ici (Gram, covariance, espaces de lignes, stabilisateurs, invariance de commande). Les différentes notions d'égalité ne se confondent pas.
2. Conserver la relation de pénalité en T⁻³ comme candidat prioritaire à approfondir : rechercher la frontière exacte dans des classes de systèmes plus générales et la comparer aux travaux de contrôle à ressources restreintes. Les sources primaires identifiées empêchent une revendication prématurée ; l'expression et le contre-exemple exacts sont acquis dans le programme.
3. Conserver la fibre du flux b et sa singularité ; une caractérisation numérique robuste doit distinguer direction structurelle, argument du flux et sens des transformations physiques. Aucune modification de paramètre pour améliorer les relations.
4. Conserver le théorème marginal comme outil de qualification des futures descriptions multi-substrats. La nature de la préparation et la compatibilité globale doivent faire l'objet d'un contrat, pas d'une hypothèse d'indépendance tacite.
5. Rejeter l'égalité des valeurs de b ou des coûts minimaux comme preuve d'identité complète des mécanismes, ainsi que la déduction d'un coût global à partir de coûts séparés sans vérifier les contraintes. Rejeter la normalisation de Planck comme loi de masse non démontrée.
6. Séparer les preuves mathématiques, contrôles numériques et propositions expérimentales. Les résultats les plus intéressants sont des relations conditionnelles et des impossibilités; aucune loi universelle nouvelle ni originalité internationale n'est démontrée à ce stade.

**Science avant / après.** Le monde connaissait déjà les systèmes dissipatifs, les géométries et quotients, la discrimination de modèles, les problèmes marginaux et le contrôle optimal. Notre avance consiste à obtenir des connexions explicites entre ces familles, à caractériser précisément certaines équivalences et à construire des contre-exemples chiffrés qui écartent des raccourcis de notre programme. La borne de commande limitée et le conditionnement effectif de b sont les directions avec le meilleur potentiel de qualification supplémentaire. Sans confirmation d'une conséquence utile à information et ressources comparables, il serait excessif de parler de découverte fondamentale internationale. Nous n'écartons pas les relations classiques : elles deviennent désormais des outils de déduction utilisables.

Les [rapprochements](02-REGISTRE-RAPPROCHEMENTS.md), [expressions mathématiques](03-CATALOGUE-EXPRESSIONS.md), [conséquences et verdicts](04-CONSEQUENCES.md), [preuves de reproductibilité](05-REPRODUCTIBILITE.md) et rapports détaillés de chaque lot conservent le patrimoine. La priorité de l'agencité en amont de l'information effective reste conceptuelle ; aucune grandeur nouvelle n'est introduite comme une force, une énergie ou une variable indépendante des observations physiques.
