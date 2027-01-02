# Campagne 15 — Structure intrinsèque candidate de l'agencité et trois projections

Direction scientifique : Ir Gilbert BEMWIZ — 2 janvier 2027. Continuité : campagnes 09, 11–14, notamment 005cf96f57e34a57bf9b056bdc6e68370fb81b98 (architecture des niveaux), f2956ce09ce71813428bf352cd8458952ac349dc (feuilles de réalisation). Branche research/structuration-dynamique. Cette campagne ne modifie pas b historique. Elle construit un candidat intrinsèque, le particularise et le soumet à des impossibilités.

## 1. Point de départ : transformations du contenu, non valeurs effectives

Conserver FA01,04,08–19,20–32 de 09. Is : conteneur matériel et constitution. Le contenu agencitique articule Iint, Ipot (configurations accessibles, pas seulement possibles) et Icaus (configurations mobilisées). L'agencité b est la capacité à participer à la structuration de sa dynamique ; elle n'est ni Icaus ni le résultat observé Ieff. Aucune condition de conscience, intention, intelligence ou autonomie de la source. Une transformation naturelle du substrat et une transformation organisée peuvent obéir aux mêmes lois. Le caractère organisant n'est pas certifié par le simple nom de computation.

Hypothèse de construction : la structure cherchée n'est ni un espace d'états effectifs, ni uniquement un ensemble de futurs, mais une **structure relative des opérations par lesquelles le contenu particularise les transformations admises par les lois**. Les transformations de l'organisation elle-même font partie du domaine. Une capacité correspond à l'ensemble des opérations matériellement réalisables (y compris leurs compositions permises) ; l'exercice correspond à une réalisation effectivement mobilisée. Un mécanisme actif peut être unique ; l'agencité n'est donc pas le cardinal d'un ensemble de choix.

Dans un contrat S,A fixé : X espace des configurations complètes (incluant mémoires et interfaces requises), D contextes, m mécanisme dont la disponibilité et la mobilisation sont qualifiées par Iint/Ipot/Icaus. Pour une classe déterministe à temps fini, on peut avoir une transformation Φ_m:X→X, sur son domaine ; les contextes peuvent être fixés ou inclus dans X si leur évolution est décrite. Pour les preuves d'algèbre ci-dessous, on restreint à un domaine commun invariant et à transformations totales sur ce domaine. Dans la classe générale de 13–14 conserver les relations situées et ne pas imposer cette hypothèse. Le concurrent de référence Φ_0 (même lois, conteneur et contexte, sans l'exercice de l'opération examinée) doit être physiquement défini. Il n'existe pas nécessairement de référence unique ni réalisable ; l'objet relatif n'est défini que là où elle l'est.

Soit F une algèbre de fonctions de configuration, non de mesures prélevées sur une trajectoire. Un mécanisme induit l'opérateur de substitution

    T_m f(x) = f(Φ_m(x)).

Pour un mécanisme de référence, définissons le contraste d'opérateurs

    Δ_m = T_m − T_0.

Dans la classe continue lisse, T_m(t) est le pullback du flot, et son générateur est la dérivation de Lie L_m. Pour un champ de vecteurs F_m défini sur X par les lois physiques et la configuration du mécanisme,

    ΔL_m = L_m − L_0 = (F_m − F_0)·∇.

Cette expression n'est pas une nouvelle force. Les champs sont des champs d'évolution complets compatibles avec les lois ; la différence encode une modification d'opérations, non une modification de la nature. On construit l'objet en amont, à partir des mécanismes et du conteneur, même si des données peuvent être nécessaires à l'identification des paramètres physiques. Le choix de référence intervient explicitement.

**Candidat intrinsèque :** famille étiquetée des opérations relatives Δ_m (ou générateurs et leur flot lorsqu'ils existent), avec domaines, disponibilité, contenance, composition temporelle, et les opérations d'actualisation du contenu. On la note mathfrak B à titre d'objet structurel ; on ne redéfinit pas la grandeur historique b. L'enveloppe algébrique contenant les opérateurs est utile au calcul, mais une somme ou un produit formel n'est pas nécessairement une opération physiquement disponible.

Ce choix synthétise les facettes opératoire, relationnelle et géométrique de 13 : les réalisations et gardes déterminent quels opérateurs existent, la famille d'opérateurs détermine comment les feuilles de 14 sont générées dans la classe déterministe.

## 2. Composition intrinsèque : les opérations relatives ne s'additionnent pas en général

Avec une référence propre à chaque segment, la composition chronologique m puis n agit sur les fonctions par T_m T_n. Si T_m=T_0m+Δ_m et T_n=T_0n+Δ_n, alors

    Δ_(m,n) = Δ_m T_0n + T_0m Δ_n + Δ_m Δ_n,

où la référence composée est T_0m T_0n. Preuve par distributivité de la composition linéaire des opérateurs, sous compatibilité des domaines et disponibilité des actes. Le terme croisé ne disparaît pas par principe. Il ne prouve pas à lui seul une interaction physique : vérifier la réalisation de la composition et l'attribution. Cette identité explique pourquoi une structuration exercée sur un constituant peut modifier les conséquences d'un autre mécanisme. Elle n'est ni une loi de conservation ni une règle de somme des b.

Cette construction est covariante : si Ψ est un changement bijectif de représentation de X, transportant champ, lois, mécanisme et référence, les opérateurs sont conjugués par le pullback associé. Les contrastes se transportent par la même conjugaison. Il n'est pas nécessaire de choisir une métrique pour définir l'objet. Aucune invariance universelle du b historique ne s'en déduit.

## 3. Comment trois caractères agencitiques peuvent en découler

**Ne pas faire trois calculs indépendants sur les Ieff mesurées.** Les trois géométries effectives définissent seulement les fonctions de configuration que chaque représentation sait lire.

Pour j=mec,th,em, choisir O_j fonctions du substrat (p. ex. q,v ; U,V,n ; composantes de E,B dans un modèle valide). Le choix n'implique pas que l'état réduit soit complet. Soit L l'algèbre unitaire d'opérateurs linéaires générée par les transformations admissibles sur F, avec composition ; les produits formels sont une enveloppe, distincte des mots physiquement réalisables. Dans la classe commune invariante, construire

    W_j = span{ T_w f : f∈O_j, w mot de générateurs (y compris identité) }.

W_j est le module des fonctions nécessaires pour décrire l'effet des transformations successives sur le substrat j. C'est une fermeture par continuation, non une collection de mesures. W_j est invariant par L. Il peut contenir des fonctions d'autres substrats : un courant, invisible dans une lecture mécanique instantanée, peut être requis pour prédire son évolution. Le caractère effectif retenu ne constitue donc pas nécessairement un système dynamique autonome.

**Projection structurale candidate**

    mathfrak b_j(m) = Δ_m|_(W_j).

On peut également la représenter par la classe de Δ_m dans L/K_j, où K_j={D∈L : D|_(W_j)=0}. Il s'agit de trois caractères opératoriels de la même déformation du mécanisme ; pas trois substances, pas trois scalaires déjà identifiés à b historique. Pour une transformation infinitésimale, utiliser la classe de ΔL_m si l'algèbre est générée par les dérivations correspondantes sur un domaine commun stable. Les fermetures en temps fini et infinitésimales ne sont identifiées que sous hypothèses de régularité/analyticité.

**Théorème 15.1 (quotient joint de projections).** Chaque K_j est un idéal bilatère de L : restriction à W_j est un morphisme d'algèbres, donc son noyau est un idéal. La représentation

    L/(K_mec ∩ K_th ∩ K_em) → (L/K_mec) × (L/K_th) × (L/K_em)

est injective. Preuve : le noyau du triplet est exactement l'intersection des noyaux. L'image n'est pas en général le produit entier. Sur un espace vectoriel de contrastes de dimension finie V⊂L, poser N_j=V∩K_j. Les dimensions vérifient

    dim V − dim(∩N_j) ≤ Σ_j(dim V − dim N_j).

Il y a égalité exactement lorsque la représentation conjointe atteint le produit des espaces quotients de V. Preuve : application linéaire de noyau ∩N_j, puis rang et dimension du codomaine. Une dépendance transversale n'est pas une somme de b. Les compositions binaires et triple correspondent à des intersections de noyaux appropriées.

Le triplet détermine l'opérateur dans le quotient conjoint ; il ne détermine pas forcément tout le contenu, encore moins la capacité à mettre en œuvre les autres actes, les coûts ou la constitution. Seuls les contrats physiquement admissibles comptent : l'algèbre de mots complète peut contenir des continuations impossibles ; les résultats de reconstruction sont alors algébriques, pas des certificats physiques. Pour des domaines partiels ou dépendants des ressources, reprendre la catégorie de réalisations gardées de 13. La projection doit alors être indexée par les continuations admissibles, sans postuler d'idéal universel.

Contraste nul sur un module ≠ aucune activité, ni incapacité. Un opérateur matériellement différent peut être invisible à toutes fonctions retenues. Référence identique signifie Δ=0 ; une autre opération peut néanmoins être exercée dans le contrat. Une géométrie complète doit conserver les configurations informationnelles et les témoins de réalisation, même en présence d'un quotient effectif nul.

## 4. Épreuve analytique : une seule opération interne, trois modes de manifestation

Reprise du dispositif de 14, avec charge extérieure nulle, choix de signe de consigne r∈{-1,0,+1} A et tension u=Rr+kv. La consigne peut résulter d'une organisation interne ou d'un ordre externe accessible ; on ne suppose pas de conscience. Même actionneur, même état physique initial q=v=i=U=0, même lois. U est énergie interne relative à l'ambiance ; V,n constants. k, m, L, R, d, C_th, h comme en 14. Dans les expressions numériques normalisées aux unités SI de ce dispositif :

    q̇=v ; v̇=i−v ; i̇=r−i ; U̇=i²+v²−U.

Le champ associé à la mobilisation r est F_r=(v,i−v,r−i,i²+v²−U). Le mécanisme de référence est la consigne nulle avec même loi, et la différence des générateurs, dérivée du modèle sans observer de trajectoire, est

    L_r − L_0 = r ∂/∂i.

**Une seule direction primitive de transformation.** Elle est directement électromagnétique, mais la composition avec les mécanismes passifs la propage aux autres substrats. Le module W_mec inclut i puisque L_r v=i−v. Le module W_th contient i²+v²−U, et pour r≠0 la différence L_r²U−L_0²U=2ri ; le module invariant sous toutes consignes contient donc des fonctions dépendant du signe du courant. Le module électrique contient i, sa dérivée dépend de la consigne.

Par calcul de dérivées de Lie au même état initial (les dérivées successives temporelles sont L_r^k f(x0)) :

- champ électrique réduit par la tension u : réponse directe r dès 0+, si la tension est imposée idéalement ; champ magnétique réduit par le courant i : première dérivée r ;
- vitesse : première dérivée nulle, deuxième r ;
- position : première et deuxième dérivées nulles, troisième r ;
- U : première et deuxième dérivées nulles, troisième 2r².

D'où les expressions caractéristiques locales, en unités physiques générales :

    i(t) = (Rr/L)t + O(t²)
    v(t) = (kRr/(2mL))t² + O(t³)
    q(t) = (kRr/(6mL))t³ + O(t⁴)
    U(t) = (R³r²/(3L²))t³ + O(t⁴).

Les ordres ne sont pas universels ; ils découlent de la structure de couplage, préparation initiale et mécanisme de ce modèle. La tension et le courant représentent des observables EM concentrées, non toute la distribution E,B. L'expression thermique est du deuxième degré en r ; une linéarisation autour de r=0 manque complètement ce canal (dans ce modèle U(t) est exactement proportionnelle à r² à tout temps pour r constant). Le modèle donne donc des projections de nature et d'ordre différents.

### Contre-épreuve : le signe invisible peut redevenir visible sous composition

Pour r constant et départ nul, le système possède la symétrie

    (r,q,v,i,U) ↦ (−r,−q,−v,−i,U).

Par unicité, les deux orientations opposées produisent **exactement la même histoire thermique** et des histoires mécaniques et magnétique opposées. Cela ne signifie pas même organisation agencitique ni même potentiel de continuation.

Appliquons r=+1 à t=1 s dans les deux cas. Avant ce changement, i_+=1−e^(−1), i_−=−i_+, v_−=−v_+, U_+=U_−. Les dérivées thermiques U̇ sont identiques au moment du raccord. Pour le nouveau régime commun,

    Ü = 2i(1−i)+2v(i−v)−U̇.

La différence vaut Ü_+−Ü_−=4(1−e^(−1)) au raccord. Donc, pour ε>0 petit dans les unités du modèle,

    U_+(1+ε)−U_−(1+ε) = 2(1−e^(−1)) ε² + O(ε³).

Ainsi deux opérations indiscernables thermiquement dans le premier contrat deviennent distinguables **sans ajouter de nouveau capteur thermique**, par une continuation commune pouvant être matériellement mise en œuvre. L'orientation n'est pas créée par la seconde phase : elle appartenait déjà à la configuration électromécanique. Ceci justifie la fermeture W_j plutôt que la lecture instantanée ou la seule trajectoire précédant le raccord. L'expérience reste un modèle mathématique, pas une mesure de laboratoire.

Bilan global exact : H=mv²/2+Li²/2+U, Ḣ=ui−hU/C_th ; pas de conservation de H dans cet appareil ouvert. Les sources de courant et les coûts d'organisation/sélection externe ne sont pas comptabilisés en entier. La référence r=0 à départ nul est un exemple choisi, pas un zéro universel.

## 5. Contrôles exécutés

Le script controles.js a vérifié exactement par polynômes à coefficients entiers les ordres et coefficients des dérivées de Lie sur q,v,i,U (neuf vérifications, dont les annulations). Il a exécuté les simulations RK4 des deux signes, du zéro et leur continuation commune, pour les trois pas 0,02 ; 0,01 ; 0,005 s. Il a aussi évalué les quotients asymptotiques aux petits temps pour cinq durées, puis quatre durées après raccord.

Au pas 0,005 s, à 1 s : q±=±0,1036383235 m ; v±=±0,2642411177 m/s ; i±=±0,6321205588 A ; U±=0,1434324432 J. Après une seconde de commande commune +1, U_+=0,5876362341 J, U_−=0,1352366785 J ; différence 0,4523995557 J. Résidu maximal de bilan 5,34×10^−11 J. Les trois pas donnent la même distinction. Les quotients U/t³ tendent vers 1/3 et la différence thermique après raccord divisée par ε² tend vers 2(1−e^−1). La preuve symbolique ne dépend pas de ces approximations. Les traces aux points évalués et contrôles sont dans resultats.json. Aucune mesure physique.

## 6. Pourquoi nous n'avons pas encore trois valeurs universelles de b

La construction donne trois projections structurales en amont. Pour en tirer trois nombres, il faut une fonctionnelle sur les classes d'opérateurs, et une structure qui justifie cette fonctionnelle (métrique, unités, référence et domaine, ou autre principe). Sans elle, le choix d'une norme serait arbitraire. Exemple élémentaire : sur un espace vectoriel non nul, une magnitude homogène de degré positif invariante sous toutes les transformations linéaires inversibles doit être nulle (appliquer l'homothétie d'un facteur 2). Ce résultat ne nie pas l'existence de structures physiques supplémentaires ou de magnitudes invariantes sous leur groupe de symétrie plus restreint. Il interdit seulement d'inférer la magnitude à partir de la seule structure vectorielle sous symétrie GL complète.

La formule historique calculée depuis les Ieff peut être confrontée à l'objet en produisant des trajectoires par les opérateurs, puis en appliquant les références historiques. Ce serait une estimation prédite par le modèle, non une dérivation intrinsèque du scalaire. Une identification aux b_mec,b_th,b_em demande de prouver que cette fonctionnelle descend sur les classes pertinentes, respecte leur transport et distingue ce que la théorie veut caractériser. À ne pas prétendre démontré. Ni agrégation ni nouvelle variable ad hoc assimilée à b.

## 7. Antériorités, portée et décision

Recherche préalable ciblée :
- R. Hermann, A.J. Krener, Nonlinear controllability and observability, IEEE Transactions on Automatic Control (1977), https://www.math.ucdavis.edu/~krener/1-25/11.AMES77.pdf : calcul des espaces/algèbres d'observation via dérivées de Lie ; antériorité directe du principe de fermeture. Article consulté par extrait.
- J.C. Willems, Modelling dynamical systems using manifest and latent variables (2000), DOI 10.1016/S0378-4754(00)00209-3 : comportement, variables latentes et manifestes ; résumé consulté en 14.
- Théorie de la linéarisation par rétroaction et degrés relatifs : exemple d'application, LPV modeling of nonlinear systems: A multi-path feedback linearization approach, https://pmc.ncbi.nlm.nih.gov/articles/PMC9293367/ ; extrait consulté. Les dérivées successives utilisées ici ont une forte antériorité ; aucun nouveau théorème de contrôlabilité n'est revendiqué.
- Le quotient par intersection de noyaux est un résultat élémentaire d'algèbre, non une découverte. Les pullbacks et identités d'opérateurs sont classiques.

Composition des démarches : Maxwell (fédérer les trois domaines sans abolir leurs lois), Einstein/Poincaré (changement de représentation et géométrie d'évolution), Hamilton (générateurs et lois d'évolution, sans imposer une structure hamiltonienne), Noether (recherche d'invariance de représentation, pas invocation de son théorème pour un appareil dissipatif), Feynman/Faraday (reconstruction, variation de signe et seconde intervention), Prigogine (prise en compte de la dissipation et des irréversibilités). Opérations réalisées : abstraction, composition, reconstruction, contre-exemple et qualification. Les fondements FA sont gardés ; aucune conservation ou unité de b n'est postulée.

Avant : niveau agencitique décrit par trois architectures et feuilles de réalisations ; pas de loi de projection intrinsèque aux trois domaines. Après : candidat de structure relative opératorielle, composition exacte, trois quotients de projection et un test triple avec retard, parité et réapparition d'une distinction. Sans ce passage, une description à partir des seuls états instantanés ou de la réponse à un seul mécanisme perd ces propriétés. Les théories classiques les expliquent déjà ; aucune supériorité prédictive indépendante ni priorité internationale démontrée. Contribution interne : construction cohérente, falsification du raccourci projection instantanée/linéarisation unique, distinction entre objet et magnitude recherchée.

Conserver le candidat, conditionnel à un contrat, comme architecture opérationnelle intrinsèque complémentaire aux architectures relationnelle et géométrique de 13. Ne pas éliminer les relations, ressources, disponibilité temporelle et témoins ; l'algèbre totale n'est pas un modèle universel des systèmes partiels, stochastiques ou irréversibles. Réserver b à la grandeur d'agencité et distinguer l'objet structurel. Prochaine question : identifier un principe de projection/mesure physiquement justifié, commun mais non nécessairement identique dans les trois substrats, et montrer un avantage scientifique sur les descriptions classiques, ou reconnaître qu'il n'en existe pas dans ces classes. Ne pas rouvrir les résultats classiques comme des revendications de nouveauté.
