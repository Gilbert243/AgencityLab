# Recherche A — Témoins de référence accessibles à tous
Direction scientifique : Ir Gilbert BEMWIZ — 28 décembre 2026.
Statut : couche de qualification pédagogique et analytique, complément du socle numérique provisoire Dot. Ni découverte internationale, ni validation physique. Recherche B et M-SLAB hors périmètre.

## Décision de confrontation
- Dot : conserver A1–A4, leurs sources et oracles dans leurs domaines qualifiés, sans refaire la campagne ni postuler leur validité physique.
- Meta AI : retenir les contrôles de compatibilité/accessibilité et la séparation acquisition/conservation/horizon. Notre nouveau témoin A2 démarre expressément dans un état possédant A, contrairement au témoin initial (0,0) de Meta.
- Gemini : garder son prototype pour correction ; ne pas retenir ses premiers résultats. Voir contre-expertise fb0ffc7 (gradient conjoint incohérent, faisabilité par échantillonnage, résidu Kirchhoff).
- DeepSeek : retenir la checklist, non les confusions d'oracles : échec d'une règle ≠ impossibilité ; invariant ≠ fonction ; politique particulière ≠ garantie optimale.

Références internes : dc831e3 (Dot), fb0ffc7194d95f960a0396afe7700712aebf4669 (confrontation), 34cc10d (qualification internationale). Aucun nouveau contrôle bibliographique dans cette passe de construction.

## A1 — Deux curseurs : les fonctions sont-elles compatibles ?
Matériel : feuille quadrillée 5×5, deux curseurs ou un pion, crayon. Coordonnées x,y entières 0 à 4.
Ancienne exigence A : x≥2. Nouvelle B : y≥2. Colorier les deux régions, compter leur intersection : neuf cases. Remplacer B par x≤1 : aucune intersection.
Contrat : un seul état doit satisfaire toutes les exigences, bornes incluses ; pas de notion de chemin dans A1. Oracle exhaustif sur 25 états. Il démontre la compatibilité dans le modèle fini, pas la conservation en cours d'apprentissage.
Domaines : réglage de machines, règles logicielles, planification de ressources. Ces correspondances sont des analogies et non des preuves de transfert.

## A2 — Les curseurs verrouillés : une solution compatible peut-elle devenir inaccessible ?
Même feuille, initial (2,0) : A déjà acquise, B non acquise. Déplacer un curseur d'une unité par action. Les deux libres : neuf états communs accessibles sans violer A. Immobiliser le curseur y avec une pince ou imposer la règle y=0 : aucun état commun accessible, bien que neuf restent nominalement compatibles.
Contrôle : enlever la pince rend la solution accessible. Verrou maintenu = contrainte d'intervention, non destruction démontrée d'un matériau. Pour tester une réelle irréversibilité dans ce modèle, définir un événement qui retire définitivement l'action de déverrouillage, et inscrire le verrou dans l'état. Ne pas confondre le domaine nominal des configurations avec le domaine après verrou.
Oracle : parcours exhaustif des actions autorisées ; état final et chemin préservant A distingués. Ressources : nombre d'actions. Application analogique : réglage bloqué, permission logicielle, mécanisme à butée.

## A3 — Le chemin court et le chemin sûr : acquisition et conservation sont-elles confondues ?
Dessiner cinq cases S,P,U,V,G. Inscrire A sur S,U,V,G ; B sur P,G. Flèches à sens unique : S→P, S→U→V→G. Départ S, un déplacement par tour, repos autorisé.
Trois politiques : aller à P (apprend B mais perd A) ; rester S (conserve A mais n'apprend pas B) ; suivre U,V,G (acquiert B en conservant A).
À trois tours, le dernier chemin réussit ; à un ou deux tours, aucune politique ne réussit conjointement. Comparer toutes les politiques au même budget et à la même information ; le chemin sûr suppose le graphe visible, pas une garantie d'apprentissage à information cachée.
Évaluer séparément B acquis, A terminale, A continue, temps et coût. L'exemple est une démonstration de biais de mesure et d'horizon, non un test physique d'EP/CL, du seuillage ou de l'ancrage. Le banc résistif Dot reste nécessaire pour comparer les véritables mécanismes.

## A4 — Deux couvercles et une consigne oubliée : la mémoire manque-t-elle ?
Matériel : boîte en carton (ou deux enveloppes) avec deux couvercles gauche/droite, carte secrète indiquant lequel doit rester fermé. État initial : les deux fermés, donc A satisfaite quel que soit l'historique.
Montrer la carte à l'opérateur puis la retirer ; nouvelle demande B : ouvrir exactement un couvercle. L'action est le choix du côté à laisser fermé. Deux exigences anciennes possibles ; elles sont toutes deux compatibles séparément avec B, mais imposent des choix différents.
Contrat : aucune trace de la carte n'est disponible dans les couvercles, aucune consultation ultérieure, aucun essai suivi d'un retour d'information avant la décision. L'opérateur sans mémoire a le même état observable dans les deux cas ; avec une note d'un bit (gauche/droite) il réussit les deux. Oracle : énumérer deux actions et quatre politiques à historique connu. Sans mémoire : aucune décision garantissant les deux. Avec mémoire : une politique garantissante. Une décision aléatoire ne peut garantir une réussite certaine pour les deux cartes.
Cette expérience isole une insuffisance informationnelle à support et action égaux. Le bit est une mémoire minimale de distinction pour ces deux cas, pas une mesure de mémoire totale du contrôleur ni une borne générale. Application analogique : configuration logicielle, consigne de fabrication, procédure organisationnelle.

## Témoin matériel commun — Trois résistances en série, deux sorties
Modèle électrique idéal : source 1 V, trois résistances R1,R2,R3 en série depuis la masse, valeurs entières 1 à 3 en unité commune (par ex. kΩ), voltmètres idéaux sans charge. Deux prises : V1=R1/(R1+R2+R3) et V2=(R1+R2)/(R1+R2+R3), en volts. Loi connue (Ohm/Kirchhoff), pas une loi nouvelle.
A : V1=1/4. B : V2=3/4. Départ (1,1,2) : V1=1/4,V2=1/2. Cible unique sur les 27 triples : (1,2,1).
- A1 : compatibilité démontrée par cible explicite.
- A2 : R2 verrouillée à 1 → cible inaccessible ; sans verrou, deux réglages suffisent au sens terminal.
- A3 : sous action modifiant une seule résistance à la fois d'une unité, aucun premier réglage non nul ne maintient V1 exactement à 1/4. L'accès terminal est possible, pas l'accès préservant A à chaque pas. Si R2 et R3 varient ensemble en sens contraire, R2=1+t,R3=2−t pour 0≤t≤1, la somme reste 4, donc V1 demeure exactement 1/4 pendant toute la transformation. La différence provient du contrat d'action, pas d'une impossibilité physique universelle.
Le script vérifie les états finis avec fractions exactes ; la trajectoire continue simultanée est justifiée par calcul. Tolérance nulle idéale, pas de bruit, pas de dynamique de commutation. Tout montage réel exigerait tolérances et mesures indépendantes ; aucun montage ni mesure réalisé ici. On peut tout reproduire sur papier sans électricité.

## Exécution et critères de réception
Lancer `python3 experiences_A.py` (Python 3 standard, pas de paquet ni connexion requise). Les assertions passent sur les quatre témoins, plus le circuit idéal ; résultat exécuté lors de la rédaction. Ces témoins doivent être reproduits par les moteurs numériques A1–A4 sur leurs contrats communs, sans modifier rétroactivement leurs conditions pour réussir.
La couche suivante conservera les programmes Dot pour les cas non triviaux ; les modèles élastiques, logiciels ou autres ne seront transférés qu'après définition indépendante de l'état, lois, capacités, actions, informations, coûts, tolérances et vérification du même phénomène. Pas de généralisation interdisciplinaire sur la seule ressemblance narrative.
La Recherche A n'est pas déclarée définitivement qualifiée : reproduction externe du socle Dot, correction des instruments et modèles matériels plus riches restent nécessaires pour une campagne originale.
