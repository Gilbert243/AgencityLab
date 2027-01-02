# Épreuves de l'articulation : particularisations, contre-modèles et limites

Ce document n'est pas une campagne expérimentale. Les systèmes sont des modèles classiques, certains repris de B et des campagnes 10, 12, 13 et 17. Une expression est dite exacte seulement dans son modèle et ses hypothèses. Les réserves de mesure et de réalisation matérielle demeurent. Les catégories S/A/E sont des rôles au contrat, pas trois substances.

## 1. Sept territoires

| Territoire | Conteneur S (exemples de décorations) | Contenu A (acte/possibilité situé, exercice distinct) | Manifestation E et relation physique L |
|---|---|---|---|
| Mécanique | Masse, inertie, géométrie, liaisons, contraintes et structure des mécanismes | Maintien d'une liaison, modes, relâchement, commande ou excitation selon disponibilité; témoin d'action | Trajectoires q,q̇; Lagrange/Hamilton sous hypothèses; forces et contraintes réelles |
| Thermodynamique | Matière, capacités constitutives, contact, interfaces, géométrie des échanges | Disponibilité et activation d'un contact/régime; une règle peut être passive ou externe | U,V,n; flux, gradients, entropie et mémoire selon échelle, lois d'état et transport |
| Électromagnétisme | Milieux, constitutives, géométrie et interconnexions, sources comme objets physiques | Conditions de commutation, mobilisation d'un champ ou d'une source disponible | E,B, champs complémentaires, charges/courants, lois Maxwell et frontières |
| Thermomécanique | Sections thermiques/élastiques et leurs corrélations, liaison mécanique et contact thermique | Couplage d'actes sur interfaces et possibilités de relaxation; disponibilités différentes selon préparation | Déformation, positions, énergie interne, gradients; jet constitutif et bilans couplés, relaxation |
| Électromécanique | Matériaux, géométrie magnétique, contacts/mécanisme, circuit | Modes de commande ou maintien, conditions d'interface, états de continuation | Trajectoires et champs, énergie stockée, force/couple et retour électrique sous constitutives |
| Thermo-électromagnétisme | Matériaux, jonctions, orientations, coefficients de transport, frontières thermiques | Conditions de connexion, garde thermique, source et contact | Champ/courant et thermodynamique, transports conjugués, effets Joule/Peltier/Seebeck selon modèle |
| Triple | Trois couches constitutives, interfaces communes et non factorisables, support évolutif | Actes compatibles sur les trois domaines, préparation et ressources; contraintes conjointes | Histoire multiphysique satisfaisant lois, couplages et bilans jointement; ne se déduit pas des marges seules |

Chaque ligne constitue un raccord à la géométrie effective explicite conservée dans le catalogue B et au conteneur C, non un remplacement de ces structures. Une architecture effective conjointe peut demander des variables de continuation qui ne figurent pas dans les observables de référence. On ne peut attribuer un domaine physique unique à Iint/Ipot/Icaus.

## 2. Passif et entretenu, même support différent exercice

Oscillateur de masse m, ressort raideur k, amortissement c≥0, position q. Loi
$$
m\ddot q+c\dot q+kq=f(t),\quad
\frac{d}{dt}\left(\frac{m\dot q^2}{2}+\frac{kq^2}{2}\right)=f\dot q-c\dot q^2 .
$$
Si l'exercice de structuration considéré est la mobilisation d'un actionneur externe disponible, le chemin d'exercice peut être vide et f=0 alors qu'une oscillation libre existe pour q(0) ou q̇(0) non nul. Le travail réalisé peut aussi être nul instantanément dans une oscillation non constante; aucune grandeur agencitique n'est déduite. Même conteneur matériel du corps, même conditions initiales, mais f choisi différemment sous les moyens disponibles, donne des histoires différentes si les entrées diffèrent sur un intervalle (pour m>0, solution unique du problème linéaire). S alone ne détermine pas le chemin A ou E. Deux dispositifs de commande ou deux mécanismes externes produisant exactement le même f(t) sur ce corps produisent la même histoire mécanique; inversement, la mesure de q,q̇ ne reconstruit que la résultante dans ce contrat, pas les mécanismes qui l'ont réalisée. La relation S–E directe contient la physique passive, tandis que le témoin A–E distingue les modes incorporés. Aucun caractère intentionnel requis.

## 3. Thermique : manifestation identique, provenance différente

Corps homogène à capacité thermique constante C>0 (volume et composition fixes, T>0), environnement T_a, conductance h≥0. Dans ce modèle U(T)=U_ref+C(T−T_ref). La loi réduite
$$
C\dot T=q_{in}(t)-h(T-T_a)
$$
ne distingue pas une entrée thermique par contact ou une conversion électrique interne lorsque la même puissance échauffante est offerte et le modèle de corps homogène est licite. Les alimentations, sources, entropies de leur environnement ou pertes en amont peuvent être différentes, et ne sont pas arbitrairement assimilées. Pour les mêmes T(0), h et q_in(t) l'histoire thermique est identique (unicité de l'ODE linéaire). A et conteneurs incluant le dispositif diffèrent; même E_th ne démontre pas l'équivalence des transformations, des coûts totaux ou de l'histoire électromagnétique. Cas q_in=0 et T(0)≠T_a : relaxation passive, pas d'intervention supplémentaire. Ce témoin est une déduction du modèle; des gradients réels, changement de phase ou coefficients variables exigent une autre L. Les contre-exemples de campagnes 10/17 (mêmes températures moyennes ou bilans mais modes latents différents) sont conservés.

## 4. Deux mêmes constituants, autre organisation, autre manifestation

Deux résistances R>0 identiques, source idéale de tension V constante, régime DC stationnaire (aucun transitoire de commutation modelé), deux architectures de connexion série ou parallèle. Même inventaire des deux résistances, autre organisation des contacts. Le témoin causal abstrait « appliquer la tension V » a la même étiquette ; le témoin incorporé est différent parce que les interfaces sont différentes. Les bilans classiques imposent
$$
R_s=2R,\qquad R_p=R/2,\qquad
P_s=V^2/(2R),\qquad P_p=2V^2/R.
$$
Ainsi P_p=4P_s pour ce modèle, y compris égalité nulle si V=0. Le rapport est 4 lorsque V≠0. Si le domaine thermique est inclus, le bilan doit attribuer la puissance dissipée à la chaleur avec stock et frontières adaptés, non supposer T identique. Les 16 cas rationnels sont rejoués dans verify_articulation.py. Ce résultat est un exemple élémentaire d'Ohm/Joule/Kirchhoff, aucun résultat original. Il discrimine précisément les modèles S→E, et montre pourquoi une même étiquette d'acte ne peut déterminer E indépendamment de S. L'assemblage des deux configurations ne présume aucune opération de reconfiguration effectivement disponible : celle-ci exige un dispositif, des gardes et un chemin d'états.

## 5. Composition triple : témoin des ports et bilan

Exemple symbolique classique d'un moteur de laboratoire à courant continu modèle lumped, paramètres constants J,L,R,C>0, visqueux d≥0, h≥0, constante électromécanique kappa commune sous convention SI et modèle réciproque. Couple extérieur tau, tension d'entrée u, vitesse angulaire omega, courant i, température homogène T. On retient un secteur sans changement de régime ni réaction chimique :
$$
J\dot\omega=\kappa i-d\omega+\tau,\qquad
L\dot i=u-Ri-\kappa\omega,\qquad
C\dot T=Ri^2+d\omega^2-h(T-T_a).
$$
Si le frottement et l'effet Joule dissipent à l'intérieur de la frontière thermique choisie, alors
$$
\frac{d}{dt}(J\omega^2/2+Li^2/2+C(T-T_{ref}))=\tau\omega+ui-h(T-T_a).
$$
Preuve : multiplier les deux premières équations respectivement par omega et i et additionner la troisième; termes de conversion électromécanique opposés et pertes transférées au stock thermique s'annulent. Cette relation est exacte dans le modèle énergétique annoncé. Le changement de repère ou d'orientation d'un port doit transporter les deux variables conjuguées. On ne peut changer le signe d'une seule équation et conserver l'égalité. Sans modèle de captation des dissipations, le bilan thermique ne suit pas des deux autres. Un chemin de commande de tension ou une garde thermique (si une règle physique est implantée) appartient aux mécanismes A gardés, son incorporation dépend des composants S, et ses manifestations E sont les solutions compatibles. L'équation physique ordinaire est valable sans cette classification conceptuelle; elle ne fait apparaître aucune source supplémentaire. L'architecture articulée conserve les deux ports réciproques et l'interface dissipative; pas de somme des manifestations agencitiques. Les géométries de champs distribués, contacts thermiques non homogènes et contraintes mécaniques restent des particularisations supplémentaires, non équivalentes à ce circuit entretenu.

## 6. Naturel, artificiel, hybride : cas JERPAT-9

Le référentiel historique a été consulté (`research/systems-hybrids/02-JERPAT-9-REFERENTIEL.md`, base 1cc74a9), avec le corpus prospectif F20–F25 (`recensement-phenomenes-2026-12-27/02-JERPAT-PHENOMENES-POSSIBLES.md`). On retient F24, support équivalent aujourd'hui et histoire interne non conservée, futurs distincts, et F20, capacité locale de calcul limitée par le budget thermique. Comme **expérience de pensée**, un support hybride peut remplacer une voie de lecture par une autre à inventaire compatible; la même valeur instantanée de température ou de signal ne certifie ni équivalence des états de continuation ni égalité des gardes et témoins futurs. Deux contextes admissibles peuvent exiger des actuations compatibles différentes alors que leurs marges partielles sont égales (D18.2). Si le calculateur et le support vivant partagent des limites thermiques et d'alimentation, examiner le budget conjoint et non additionner des capacités locales. Les travaux historiques sur les mécanismes de coût et de mémoire demeurent valables dans leurs contrats. Aucune capacité biologique inventée, expérimentation, réalisation de JERPAT ni prédiction quantitative non paramétrée. Cette épreuve signale les témoins manquants, sans revendiquer un nouveau phénomène.

**Décision.** Les cas démontrent la pertinence de la relation située, mais toutes ces lois particulières sont classiques. Aucune mesure physique en laboratoire n'a été effectuée durant cette campagne, aucun modèle de moteur concret n'a été construit ou testé. Le modèle minimal et les données historiques suffisent pour cette phase de consolidation. Une qualification comparative ultérieure sur des mesures nécessitera un protocole, des observables, une frontière et des comparateurs définis avant toute déduction d'une grandeur.
