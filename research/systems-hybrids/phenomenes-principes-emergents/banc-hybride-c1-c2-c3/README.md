# Banc expérimental C1–C2–C3 — robot électrothermomécanique

**Direction scientifique :** Ir Gilbert BEMWIZ  
**Date :** 31 décembre 2026  
**Version :** 0.1, constitution et qualification numérique du banc physique.  
**Statut :** pilote simulé exécuté ; aucun calcul nouveau de l'agencité ni confirmation de C1, C2 ou C3 à ce stade.

## 1. Continuité avec nos robots

Références consultées dans GitHub, branche [research/dynamiques-informationnelles](https://github.com/Gilbert243/AgencityLab/tree/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles) :

- [Campagne 001](https://github.com/Gilbert243/AgencityLab/blob/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles/campagne-001/README.md) : 60 trajectoires et 108 060 observations.
- [Campagne 002](https://github.com/Gilbert243/AgencityLab/blob/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles/campagne-002/README.md) : ville 21×21, trafic, relief, six politiques, moteur CC quasi-statique, batterie idéale, bilan thermique. Les binaires initiaux ne sont pas tous déposés dans GitHub ; les programmes et les rapports le sont.
- [Moteur physique de la campagne 002](https://github.com/Gilbert243/AgencityLab/blob/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles/campagne-002/moteur.py), blob d5b4514aeadb02b9dcef4662f97aecb7376fb740.
- [Configuration de la campagne 002](https://github.com/Gilbert243/AgencityLab/blob/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles/campagne-002/resultats/configuration.json), blob 5e22ba6957f80b5c96463fe579346c2fef6b737e.
- [Recalcul vectoriel](https://github.com/Gilbert243/AgencityLab/tree/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel), script blob 42eb594cf3e1c47898c6e7ebe04bb4a347b4a384. Les archives de résultats par axes et vectorielle ont aussi été consultées. Le recalcul vectoriel comprend 72 trajectoires, 194 472 instants et 191 424 instants à historique complet. La position est traitée comme un observable vectoriel unique. La sensibilité des corrélations aux fenêtres presque constantes reste à résoudre.
- [Candidats C1–C3](../CANDIDATS-AUDACIEUX-AGENCITE-GRANDEURS-PHYSIQUES.md) et [référentiel des substrats](../Referentiel_substrats_information_et_grandeurs.md).

**Correction importante :** les anciennes simulations n'étaient pas exclusivement mécaniques dans leurs équations. L'électricité et la chaleur étaient déjà modélisées, mais la comparaison des agencités et le pilotage de mission privilégiaient la trajectoire. Les manifestations électriques et thermiques étaient surtout des conséquences de la propulsion. On conserve leurs paramètres communs et leur bilan de conversion, tout en introduisant des commandes propres et une véritable compétition pour les ressources.

Le présent banc est une extension expérimentale simplifiée du modèle matériel, pas un remplacement du moteur de la ville. Le rail horizontal évite les chocs, les décisions de navigation et les différences d'historique qui compliqueraient les premiers tests. Après qualification, des modules équivalents pourront être intégrés aux six robots historiques, sans réécrire les campagnes 001–002.

## 2. Objet et frontière

Un chariot robotisé expérimental de 12 kg sur une piste horizontale rectiligne idéalement longue, muni de deux moteurs identiques, d'une masse thermique chauffée, d'un condensateur de service et d'un bus électrique de 12 V. Le chariot peut agir sur trois phénomènes : sa position, la température du bloc thermique et la tension du condensateur. Ce dernier alimente une charge extérieure contrôlée.

Le système étudié comprend chariot, moteurs, inertie des roues, bloc thermique, chauffage, condensateur, résistance de branche et convertisseurs idéaux. La source réversible extérieure fournit un budget de puissance commun. Elle accepte la régénération moteur, sans réutilisation simultanée de cette énergie dans le pilote. Les perturbations et la charge de service appartiennent à l'environnement. Les pertes de roulement et les transferts thermiques quittent la frontière. L'énergie des actionneurs et leur dissipation ne sont comptées qu'une fois.

- Mécanique : position vectorielle $(x,0,0)$, vitesse, accélération, effort, quantité de mouvement, énergie cinétique.
- Thermodynamique : température, énergie interne relative, transferts et pertes thermiques.
- Électromagnétique : courant de bobinage, tension moteur, énergie magnétique, charge et tension du condensateur, courants de charge et de service, énergie stockée.
- Chimique : constitution matérielle fixée. La source extérieure n'est pas une batterie électrochimique simulée.
- Computationnel : règles de régulation et de répartition de la puissance, différentes d'une politique à l'autre ; pas de puissance de calcul inventée. Les coûts réels des capteurs, commandes et convertisseurs seront nécessaires pour une qualification matérielle.
- Biologique : absent dans ce premier banc. Ne pas ajouter artificiellement un mécanisme biologique. JERPAT-9 reste le cas prospectif intégrateur.

## 3. Équations physiques, indépendantes de b

Le symbole $b$ n'intervient pas dans le simulateur. Les sorties physiques seront ultérieurement utilisées pour calculer et confronter l'agencité sans fabriquer une dynamique qui satisfasse par construction les conjectures.

Deux moteurs entraînent le chariot. Avec rayon $r$, masse inertielle équivalente $m_e=m+2I_{\rm roue}/r^2$ et courant identique $i$ dans chaque moteur :

$$\dot x=v,\quad m_e\dot v=2ki/r+F_{\rm ext}-cv,$$

$$L\dot i=V_m-R(T)i-kv/r,\qquad R(T)=R_0[1+\alpha_R(T-T_a^{\rm ref})].$$

L'inductance explicite est un ajout par rapport au modèle quasi-statique antérieur. L'énergie magnétique des deux inductances vaut $Li^2$. Le couple moteur et la force contre-électromotrice utilisent la même constante en SI, assurant la cohérence de conversion.

Le volume thermique unique reçoit les pertes Joule des deux moteurs, les pertes de la résistance de branche et la puissance du chauffage. Il échange avec un environnement à $T_a$ :

$$C_{\rm th}\dot T=2R(T)i^2+R_c I_c^2+P_h+\dot Q_{\rm ext}-G(T-T_a).$$

Le condensateur de service possède une capacité $C_e$ et une charge externe de conductance $G_{\rm load}(t)$ :

$$C_e\dot V_c=I_c-G_{\rm load}V_c,\quad Q_c=C_eV_c,\quad E_c=\frac12 C_eV_c^2.$$

Le convertisseur de charge idéal doit fournir $(V_c+R_c I_c)I_c$, avec $I_c\ge0$ et tensions/courants de consigne bornés. La charge externe consomme $G_{\rm load}V_c^2$. Les variations du courant moteur affectent le chauffage, la température affecte la résistance du moteur, et la répartition des puissances affecte les trois services.

Le budget commun de puissance positive est

$$\max(0,2V_mi)+P_h+(V_c+R_c I_c)I_c\le P_{\rm source}.$$

Les puissances négatives du moteur sont comptées séparément comme restitution à la source. Ce choix conservateur exclut la redistribution instantanée de la régénération.

**Bilan énergétique de qualification :** variation de l'énergie cinétique totale, magnétique, thermique et du condensateur = énergie reçue de la source moins énergie restituée + travail externe + chaleur externe − chaleur exportée − frottements − énergie de la charge extérieure. Les puissances converties en internes ne sont pas additionnées aux pertes externes.

### Paramètres

| Grandeur | Valeur | Provenance |
|---|---:|---|
| Masse du chariot $m$ | 12 kg | campagnes 001–002 |
| Rayon des roues | 0,10 m | campagnes 001–002 |
| Inertie d'une roue | 0,006 kg m² | campagnes 001–002 |
| Masse inertielle équivalente | 13,2 kg | déduite |
| Résistance de référence d'un moteur | 1,2 Ω | campagnes 001–002 |
| Constante moteur | 0,18 N m/A | campagnes 001–002 |
| Bus | 12 V | campagnes 001–002 |
| Capacité thermique | 180 J/K | campagnes 001–002 |
| Conductance thermique | 1,5 W/K | campagnes 001–002 |
| Ambiance de référence | 293,15 K | campagnes 001–002 |
| Inductance d'un moteur | 0,05 H | hypothèse de banc |
| Coefficient thermique de résistance | 0,0039 K⁻¹ | hypothèse de banc, à calibrer physiquement |
| Capacité du condensateur | 10 F | hypothèse de banc |
| Résistance de la branche condensateur | 0,5 Ω | hypothèse de banc |
| Température régulée | 303,15 K | hypothèse de banc |
| Tension régulée du condensateur | 6 V | hypothèse de banc |
| Budget commun | 60 W et 40 W | deux régimes expérimentaux contrastés |

Tous les gains de commande, limites et paramètres sont dans le code et dans les fichiers qualification. Il s'agit de valeurs simulées, pas de caractéristiques nominales d'un matériel identifié.

## 4. Systèmes comparés et perturbations

L'état initial et toutes les propriétés matérielles sont exactement communs. À l'équilibre initial, $x=v=i=0$, $T=303{,}15$ K, $V_c=6$ V, le chauffage fournit 15 W. Les cinq politiques présentent les mêmes états et flux pendant 20 s (hors cumuls d'énergie qui croissent identiquement).

| Politique | Règle |
|---|---|
| open | Commandes fixes : moteur à tension nulle (freinage électrique passif), chauffage 15 W et pas de recharge du condensateur. Le témoin n'est pas un corps sans interactions. |
| balanced | Trois régulations proportionnelles/PD, allocation proportionnelle aux demandes en cas de saturation. |
| mechanical_first | Mêmes régulations, priorité mécanique ; les deux autres demandes partagent le reste. |
| thermal_first | Mêmes régulations, priorité chauffage ; partage du reste. |
| electrical_first | Mêmes régulations, priorité charge du condensateur ; partage du reste. |

Aucun nom historique de robot n'est réaffecté à ces nouvelles règles. Les anciennes politiques de navigation restent disponibles pour la suite.

Dans l'essai en séquence de 140 s, les perturbations sont introduites avec rampes cosinus d'une seconde :

| Intervalle | Sollicitation |
|---|---|
| 0–20 s | aucune, stationnarité témoin |
| 20–35 s | force extérieure jusqu'à −12 N |
| 45–60 s | extraction thermique jusqu'à 20 W |
| 70–85 s | charge électrique de conductance jusqu'à 0,3 S |
| 95–110 s | les trois simultanément |
| 110–140 s | récupération |

Un second essai réinitialise tous les systèmes et applique uniquement les trois perturbations conjointes entre 20 et 35 s. L'option scenario permet également chacun des trois essais isolés depuis l'état initial commun. La séquence à elle seule ne suffit pas pour identifier C3, puisque les états portent l'historique des perturbations précédentes.

## 5. Pilotes exécutés et résultats

États intégrés par RK4 à 0,01 s ; deuxième calcul à 0,005 s pour comparaison numérique. CSV à 0,05 s, 2 801 observations par politique. Les CSV contiennent les états, flux, puissances, énergies et contributions aux bilans. La cadence de sortie est configurable.

- Premier essai en séquence, 60 W : les quatre régulations restent identiques. Le maximum de puissance positive demandé est environ 53,12 W, donc aucune concurrence forcée par le plafond. Ce régime constitue un témoin particulièrement utile ; accroître la complexité de la politique ne modifie pas nécessairement la dynamique effectivement présentée.
- Séquence, 40 W : le partage contraint devient effectif. Les politiques se différencient. L'écart maximal d'état entre pas et demi-pas est inférieur à 0,00035 dans les unités respectives des variables testées.
- Essai conjoint réinitialisé, 40 W : même état initial, même environnement, même matériel, même budget, quatre règles de répartition différentes et un témoin à commandes fixes.

Résultats du dernier essai pendant 20–35 s (température cible 303,15 K, tension cible 6 V) :

| Politique | Écart de position max (m) | Écart de température max (K) | Tension min (V) |
|---|---:|---:|---:|
| open | 23,560 | 0,381 | 3,942 |
| balanced | 1,796 | 0,140 | 4,939 |
| mechanical_first | 0,670 | 0,083 | 4,859 |
| thermal_first | 4,719 | 0,339 | 4,885 |
| electrical_first | 2,837 | 0,083 | 5,252 |

La priorité au chauffage ne fournit pas la meilleure stabilité thermique. Le bilan inclut en particulier l'échauffement moteur ; l'intégration indicative des puissances échantillonnées sur l'essai donne 205 J de chauffage et 359 J de pertes Joule moteur pour thermal_first, contre 119 J et 396 J pour mechanical_first. Le premier présente une surchauffe d'environ 0,339 K. Les différences s'expliquent dans le modèle par les transferts, les rétroactions et la répartition choisie ; aucun principe inédit n'est revendiqué. Ces intégrales issues des échantillons sont indicatives, contrairement aux cumuls intégrés du bilan global.

Qualification des pilotes : tests de l'identité stationnaire initiale, finitude, budget positif, bilan instantané et cumulé, courant moteur et tension minimale, convergence au demi-pas. Pour l'essai conjoint, le plus grand résidu énergétique absolu observé est inférieur à 8×10⁻⁷ J, le plus grand écart entre résolutions inférieur à 0,00046 dans les unités respectives. Ces tests ne certifient pas une réalisation matérielle. La piste théorique est isolée, pas d'obstacles, pas de collisions, pas de limite d'adhérence, ni de saturation thermique de sécurité ou de vieillissement. La température uniforme et les convertisseurs idéaux sont des approximations.

## 6. Préparation de C1, C2 et C3 et calcul ultérieur de b

Il est impératif de calculer $b$ indépendamment des relations candidates. Le calcul de $b$ sera un post-traitement des manifestations effectives. Le simulateur ne contient aucune de ces relations.

| Candidat | Contrat expérimental à utiliser | Mesures |
|---|---|---|
| C1 | Essais isolés, état initial commun, sollicitation témoin et plusieurs amplitudes, horizon fixé ; mesurer les capacités atteintes et distinguer maximum observé et maximum démontré. | $p$, $U$, $Q_c$, temps, masse, capacités, température |
| C2 | Modifier les gains de réponse avec même matériel et mêmes perturbations, déterminer des temps caractéristiques sans les ajuster à $b$ ; tester aussi les réponses non exponentielles et la saturation. | Temps de réponse et relaxation, énergie de référence, écart de température, position, tension |
| C3 | Isolés puis conjoints réinitialisés, régimes avec et sans saturation, plusieurs partages ; comparer aux bilans et à une frontière de capacités classiques. | Puissances, énergies, impulsions, différences conjointement réalisables |

Pour le calcul historique :

- Mécanique : la position est un seul vecteur $\mathbf r=(x,0,0)$, et non trois observables séparés ; conserver vitesse et énergie comme mesures comparatrices. Le cas 1D permet de vérifier la convention vectorielle historique, avant intégration d'une trajectoire 3D. Reprendre les paramètres de l'ancienne étude pour la comparaison historique si le contrat le permet ($L_0=1$ m, $\tau=1$ s, $P_c=6$ W), sans prétendre que cela représente la puissance nominale de ce banc ou son temps caractéristique mesuré.
- Thermodynamique : privilégier le signal $T(t)$ ou l'énergie interne relative équivalente pour ce modèle à capacité constante ; ne pas compter deux fois ces deux descriptions.
- Électromagnétisme : $Q_c(t)$ (équivalent à $V_c$ pour capacité constante) et courant de bobinage $i(t)$, deux états physiques indépendants du modèle. Le courant de charge et la tension de commande sont des flux/signaux complémentaires. Les contributions doivent rester distinguables ; aucune somme arbitraire des agencités ni duplication de grandeurs déductibles.
- Les échelles, $P_c$, normalisations et fenêtres doivent être fixés à partir du canon historique et des propriétés physiques avant confrontation aux conjectures. Le temps thermique passif vaut 120 s, l'échelle inductive moteur est de l'ordre de 0,04 s, la constante RC de la branche vaut 5 s ; ces échelles différentes imposent de revoir l'échantillonnage. La sortie 0,05 s n'est pas suffisante pour résoudre proprement toutes les variations de courant. Utiliser une sortie plus fine pour le calcul électromagnétique concerné et effectuer une vérification de sensibilité à pas, résolution, translations et fenêtres quasi constantes. Ne pas imposer partout l'ancienne fenêtre de 2,5 s sans justification.
- Préserver les parties réelle, imaginaire, module et orientation de $b$, les indications d'historique suffisant et les composantes par substrat. Le calcul historique reste un descripteur des manifestations, notamment nul sur des observables constantes. L'identification d'une capacité latente indépendante reste une question scientifique ouverte. Un échec est à consigner, pas à compenser en ajustant des paramètres.

Aucune égalité candidate avec $b$ n'a été testée ici. Les capacités maximales n'ont pas été déterminées. La qualification internationale du différentiel scientifique reste à mener sur les énoncés précis selon les protocoles du projet.

## 7. Reproduction

Python 3.10+, NumPy. Avec le script banc_hybride.py dans ce dossier :

    python banc_hybride.py --source-w 60 --out resultats_60W
    python banc_hybride.py --source-w 40 --out resultats_40W
    python banc_hybride.py --source-w 40 --scenario joint --out resultats_joint_40W

Essais séparés à partir du même état initial : remplacer joint par mechanical, thermal ou electrical. Une cadence de sortie plus fine est configurable via --observation-s, avec --dt choisi pour diviser exactement la cadence. Les commandes génèrent les CSV (un par politique), le fichier qualification.json et les diagnostics. Ne pas confondre les 2 801 échantillons par pilotage avec des observations humaines ou matérielles. Les synthèses numériques sont déposées ici ; les CSV volumineux sont régénérables par les commandes ci-dessus.

**Décision :** banc v0.1 retenu comme support expérimental contrôlé C1–C3. Les campagnes urbaines restent intactes. Le prochain travail porte sur les séries physiques des essais normalisés et le calcul d'agencité, puis sur la confrontation des conjectures et des modèles classiques.
