# 04–05 — Construction issue des fondements : quotient statique, barrières de transition et observation thermique

Direction scientifique : Ir Gilbert BEMWIZ. Campagne 09, voie B. Statut : construction et preuve exactes dans un contrat de modèle, résultats numériques reproductibles, aucune expérience physique ni revendication de priorité. Aucun calcul d'agencité, ni modification de ses équations.

## 1. Genèse explicite, et non habillage

Le socle P5 distingue capacité et manifestation; P7 impose de distinguer admissibilité, accessibilité sous contrainte et réalisation; P10 avertit qu'une manifestation indiscernable peut cacher les réponses futures. P4/P9 exigent de spécifier provenance des causes et frontière. Le référentiel v0.3 §6.2 situe Is, Iint, Ipot et Icaus au niveau de structuration antérieur à Ieff, sans déclarer que le descripteur historique b permette de reconstruire les mécanismes. Cette distinction conduit ici, avant choix de formalismes, aux questions : (i) deux mécanismes indiscernables pour toutes les interventions d'un type sont-ils nécessairement substituables sous un contrat de transition? (ii) un autre substrat de manifestation peut-il lever cette indistinction? (iii) distinguer information pertinente du coût réel d'une intervention.

Rapprocher MT1 chemins vs état et ME2 élimination stationnaire sous frontière explicite; ne pas supposer que la réponse réduite issue de l'élimination transporte les chemins admissibles. Plutôt que réutiliser le quotient linéaire de ME3/08, construire une comparaison non convexe en trois contrats (statique global, chemin continu à pic de stockage borné, observation thermique). Ici le passage depuis les fondements est véritablement **générateur de la question et du choix des hypothèses**. L'inégalité et la monotonie déduites restent des conséquences mathématiques de ces hypothèses, non des théorèmes issus des dix principes seuls.

Composition effectivement effectuée : D04 Einstein (réexaminer suffisance de la réponse) + D20 Legendre/Hamilton (dualité affine) + D10 Poincaré (chemins et barrières d'énergie) + D21 Gibbs/Thom (changer d'ensemble de mesure) + D09 Faraday (variation contrôlée d'un paramètre et effet observable) + D25 inversion; S03/S05/S11/S17/S22/S26; ST01/04/06/08/10/11/12/13/14/16/18. Séquence : isoler le quotient statique → chercher témoin non convexe → épreuve de chemin avec budget → chercher observation indépendante → contre-épreuves et antériorités. F01 géométrie matérielle, F06 mémoire, F20 pendule, F22 thermostat, F30 vieillissement : points de motivation et non identités physiques. La méthode Lobi §§3.1–3.7 est suivie jusqu'à qualification de modèle, pas à preuve internationale ou matérielle.

## 2. Théorème général de perte d'information par réduction d'équilibre

Soit Z⊆R^d l'ensemble de configurations d'un mécanisme, f:Z→R un potentiel de préparation de dimension énergie (étendu à +∞ hors Z), propre et minoré par une fonction affine. On suppose la minoration coercive ou domaine compact lorsque le minimum doit être atteint. L'asservissement extérieur détermine un terme affine ⟨h,z⟩ physiquement homogène à une énergie; h appartient à un espace de charges/forces dual. Le protocole **d'équilibre global** mesure seulement la valeur

V_f(h)=inf_{z∈Z}( f(z)+⟨h,z⟩ ).

En notation de Fenchel, V_f(h)=−f^*(−h). Par biconjugaison f^{**} est l'enveloppe convexe semi-continue inférieure, et (f^{**})*=f*; donc l'égalité de V pour **tous les h** équivaut à l'égalité de cette enveloppe. Preuve directe du premier sens : égalité de V entraîne f* identiques, une nouvelle conjugaison donne mêmes f**. Réciproque par la propriété de conjugaison de la clôture convexe. Il s'agit d'une classe de modèles à chargement affine (pas d'une loi universelle de la mécanique ou de l'EM). Une famille de charges h limitée ne permet même pas cette conclusion : elle ne distingue qu'une restriction de f*. Si f,g sont convexes s.c.i., la réponse globale pour tous h identifie f=g : contre-épreuve du rôle de la non-convexité. Une réponse d'équilibre locale ou hystérétique n'est pas la fonction V; ne pas lui appliquer ce théorème.

**Conséquence négative** : connaître exactement tout V, et toutes ses dérivées lorsqu'elles existent, ne peut en général identifier les barrières de transition, ni le graphe des chemins disponibles. La démonstration de cette conséquence est le témoin ci-dessous; ce n'est pas une conséquence de la terminologie « information » ou « agencité ». Fenchel est une antériorité forte.

## 3. Un témoin exact : même réponse statique intégrale, différentes frontières d'accessibilité

Choisir une coordonnée normalisée x∈[-1,1] (par exemple déplacement/échelle géométrique, ou polarisation/échelle constitutive si une réalisation répond réellement au modèle). Deux matériaux/dispositifs idéalisés diffèrent uniquement par α>0, énergie de barrière. Potentiel sous charge h (unité J) :

U_α(x;h)=α(1−x²)²+h x.

Ce modèle borné nécessite une contrainte matérielle ou un protocole qui limite |x|≤1. Pour tout h∈R et x dans ce domaine, U_α(x;h)≥−|h|, et l'extrémité x=−sgn(h) atteint ce minorant. À h=0, les deux extrémités minimisent U; pas l'intérieur pour α>0. Donc V_α(h)=−|h| pour tout α>0 ; mêmes minimisateurs pour tout h, mêmes branches/dérivées là où elles existent. Le convexifié de f_α sur [-1,1] est f^{**}=0, le graphe des minima et le quotient statique ne voient aucune barrière. Il faut distinguer un état nominal de minimum global atteint instantanément (hypothèse d'équilibre) d'un chemin dynamique qui cherche ce minimum; le modèle ne prétend pas que le changement de signe de h le produit instantanément.

Définir maintenant un autre contrat, sans bruit, h(0)=h(1)=0, état x initial −1, final +1, chemins continus admissibles x:[0,1]→[-1,1], commande extérieure autorisée à régler quasi statiquement x (énergie de stockage incluse, coût de commande non évalué). Le pic minimal de l'énergie de potentiel pour h=0 est exactement α : tout chemin passe par x=0 (théorème des valeurs intermédiaires) où U_α(0;0)=α ; le chemin monotone atteint ce maximum et aucun autre point ne le dépasse. Même si h(t) est autorisé à varier continûment dans une plage bornée contenant 0, U_α(0;h)=α ; la borne et son témoin h≡0 demeurent. Par conséquent, pour un cap de potentiel G vérifié point par point pendant la transition, celle-ci n'est accessible dans cette classe de chemins que si G≥α, et l'est si G≥α **sous l'hypothèse de commande de chemin déclaré réalisable**. Exemple α₁=1 J, α₂=4 J, G=2 J : deux dispositifs statiquement équivalents pour toutes charges, mais chemins admissibles différents. Si h est la seule commande et si l'état n'est pas directement pilotable, le chemin témoin peut ne pas être réalisable : borne nécessaire seule; ne pas déguiser une contrainte de chemin en contrôlabilité. Un contrôleur à états cachés ou un bruit peut modifier ce contrat.

Il s'agit d'un seuil de stockage potentiel sur chemins, non d'un travail net minimal ou d'un coût dissipé. Le trajet lent peut restituer l'énergie en régime conservatif ; un réservoir thermique change également les ressources et la nature des impossibilités. L'origine de cette structuration est explicite : Is porte α et la contrainte |x|≤1, Ipot porte la famille de h et les ressources disponibles, Iint peut porter le programme de préparation si système incluant contrôleur (aucun automate exigé), Icaus est l'interaction effectivement appliquée, Ieff = réponse statique x ou V. Aucune nécessité d'information ou de source autonome nouvelle. C'est le **passage de contrat** qui révèle ce que le quotient perd.

## 4. Composition avec un second substrat d'observation : résolution thermique exacte conditionnelle

Plaçons le même modèle borné dans un bain à température T>0 et h=0, hypothèse d'équilibre canonique échantillonné et loi de mesure connue. Ce n'est pas la trajectoire déterministe précédente. Notons t=k_B T en joules. Pour x normalisé et mesure de référence dx identique dans tous dispositifs,

p_{α,t}(x)=e^{−α(1−x²)²/t}/Z_{α,t}, Z=∫_{−1}^{1}e^{−α(1−x²)²/t}dx.

Normalisation fixe ; une autre mesure constitutive doit être spécifiée avant comparaison. La free energy −t log Z serait croissante en α par différentiation sous l'intégrale (dérivée moyenne de (1−x²)² strictement positive), mais elle peut être difficile à mesurer ou dépendre d'une référence. La **variance observable** est plus robuste ici : symétrie h=0 donne E[x]=0 et

∂_α E[x²]=−(1/t) Cov(x²,(1−x²)²)>0.

Preuve du signe strict : Y=x² sur [0,1], g(Y)=(1−Y)² strictement décroissante. Pour copies indépendantes Y,Y', 2Cov(Y,g(Y))=E[(Y−Y')(g(Y)−g(Y'))]<0 dès que Y n'est pas constant ; densité positive sur l'intérieur pour α,t finis. La dérivation sous intégrale est justifiée sur domaine compact par continuité des intégrandes bornées. Ainsi, à t connu, E[x²] distingue exactement tous les α de cette classe ; ce n'est pas le cas de la réponse V, même complète. La composition concrète des contrats d'observation rend identifiable une propriété structurelle auparavant cachée, au lieu d'imposer une nouvelle grandeur. Pour T inconnu, la loi dépend de α/t et cette seule mesure n'identifie pas séparément α et T; une échelle indépendante nécessaire. Si la distribution n'est pas à l'équilibre, il faut spécifier temps de mélange, lecture et perturbations ; Kramers rappelle barrières et taux de franchissement, mais aucun temps de passage n'est calculé ici.

Contre-épreuves : à température nulle les limites concentrées aux extrémités ont variance 1 pour tout α>0; à t→∞ densité uniforme et variance 1/3 pour tout α fixé. Donc les deux limites détruisent la distinction, et la mesure précisément aux températures accessibles, la préparation du bain et la consommation du dispositif de mesure sont essentielles. À α=0, densité uniforme pour t>0, frontière différente. La limite t→0 est prouvée en bornant la masse hors des voisinages des extrémités par exponentielle : sur tout compact de l'intérieur f_α≥m>0, tandis que le dénominateur admet un voisinage d'extrémité où f_α<m/2 de mesure positive. Dominée pour t→∞. Ce résultat ne s'étend pas automatiquement à d'autres potentiels ni à tout champ électromagnétique. Il n'est pas un thermomètre universel ; h≠0 et une densité de référence différente changent le test.

### Vérification numérique réellement exécutée

Python standard, quadrature trapézoïdale de 20 000 et 40 000 sous-intervalles, domaine et paramètres normalisés α en unités d'énergie de référence, t=kBT en mêmes unités. Pour α₁=1 et α₂=4, résultats V=variance E[x²] ; dérivées positives aux 8 couples.

| t | V_α=1 | V_α=4 |
|---:|---:|---:|
| 0.1 | 0.8080011242 | 0.9081282297 |
| 0.5 | 0.5329935061 | 0.7820028202 |
| 1 | 0.4368511746 | 0.6688268036 |
| 5 | 0.3538245786 | 0.4162261747 |

Écart maximal des deux maillages 1,70×10⁻⁸ sur les quantités calculées (variance, dérivée et free energy réduite), pas une borne d'erreur rigoureuse. Script et résultat JSON associés, aucune donnée expérimentale. Vérification numérique illustrative, preuve analytique indépendante du maillage.

## 5. État international et décision

Les trois composantes ont de fortes antériorités : [Fenchel, On Conjugate Convex Functions, CJM 1, 1949](https://doi.org/10.4153/CJM-1949-007-x), page éditeur et texte indexé consultés (dualité convexe, pas notre formulation de contrat de chemin); [Gibbs, Elementary Principles in Statistical Mechanics, 1902](https://history.aip.org/exhibits/gap/PDF/gibbs.pdf), fac-similé historique indexé (ensemble canonique); [Kramers, Physica 7, 1940](https://doi.org/10.1016/S0031-8914(40)90098-2), résumé éditeur et [fac-similé MIT](https://www.mit.edu/~kardar/research/seminars/translocation/Kramers1940.pdf) indexés (franchissement brownien de barrières). Ce sont des sources primaires vérifiées, pas une revue exhaustive des modèles bistables, noyaux de transitions, métastabilité et expériences d'identification. Il serait faux de revendiquer un invariant mixte inédit ou une nouvelle loi ; la conjugaison est classique, le contraste des barrières et de la thermalisation connu dans son mécanisme. La construction fournit une épreuve explicite, absente sous cette forme dans les six unités MT/ME examinées : (statique de toutes charges identique) ne suffit pas à (possibilités sous cap de stockage identiques); une mesure thermique bien spécifiée peut qualifier une distinction, mais à deux limites et sans étalonnage complet elle échoue.

Monde avant : géométrie convexe, barrières d'énergie, ensembles statistiques et réponse théorique connus. Après : le programme possède un contrat binaire testable de composition de descriptions où une réduction insuffisante peut être corrigée en changeant le substrat et le niveau d'observation. Sans cette construction rien de démontré internationalement n'est perdu ; on perdrait un cas discriminant utile pour évaluer les prochaines constructions issues du socle. **Verdict** : interne démontré, originalité internationale non établie et probablement classique; candidat méthodologique à conserver, pas de publication. Approfondir seulement si un système réel permet de comparer gain d'identification thermique vs mesures mécaniques directes (temps de mélange, bande passante, coût, robustesse), avec reversibilité et dissipation correctement comptées. Sinon suspendre. Aucune conclusion sur b_mec, b_th ou b_em; ne pas confondre le paramètre α avec agencité.

## 6. Source et portée des artefacts

Rapports audit 04/05 et travaux existants 08 (SHA exact cité). Code `04-05-verify.py` et sortie `04-05-resultats.json` préparés sous la même construction. Vérification par quadrature seulement, aucune simulation de contrôle ou expérience matérielle. Les artefacts ne sont pas une qualification complète des phénomènes F cités.
