# Matrice de réexamen — 65 fiches et relations génératrices
Direction scientifique : Ir Gilbert BEMWIZ. 27 décembre 2026.
Source immuable : [recensement, commit 87d744b](../recensement-phenomenes-2026-12-27/README.md). Les sources individuelles et preuves d'observation restent celles de cette campagne. R01=O33 (alias exclu). Les fiches anciennement ARCH/SUSP/Q sont toutes reprises ; leur statut antérieur demeure inchangé. Les colonnes décrivent des relations connues, pas 65 lois nouvelles. Les symboles et unités sont locaux, non des variables universelles. JERPAT n'est qu'un objet de pensée.

## Mécanismes transversaux utilisés
- M1 : mécanique/structure/transport : bilan de force, bilan de flux, élasticité et dissipation, loi de Fourier ou Fick dans leur régime. Force N, travail J, flux selon espèce et surface. Ni passivité ni géométrie n'impliquent optimalité globale.
- M2 : ressources et régulation : conservation, contraintes conjointes, stabilité, saturation, délais ; budgets propres à chaque ressource. L'optimisation et le contrôle dépendent du contrat.
- M3 : mémoire, bruit, information et mesure : réponse dynamique, observabilité, covariance, bruit thermique, précision de restitution (sans unité), temps s, énergie J. Shannon n'est pas une conversion universelle d'énergie.
- M4 : évolution du matériau/vivant : transport/réaction, état interne, viabilité, cinétique et plasticité. Une fonction retrouvée n'implique pas toutes les fonctions retrouvées.
- M5 : composition et dynamique collective : conservation, covariance, stabilité spectrale, synchronisation et interactions ; l'agrégat n'est pas la somme des performances individuelles.
- M6 : énergie et computation : travail/flux thermique, contrainte puissance, conversions, dissipation et contrat informationnel. Le coût d'un calcul n'est pas sa complexité abstraite.
- M7 : causalité et portée : identifiabilité, dépendance aux paramètres et frontière d'observation. Association, mécanisme et prédiction distincts.

## Extraction et conséquences conjointes
| ID | Grandeurs / propriétés (unités principales) | Relation établie ; interaction à considérer | Classe |
|---|---|---|---|
| O01 | force N, surface m², géométrie, énergie d'adhésion J/m² | adhésion/contact et orientation ; tenue vs libération | M1 |
| O02 | T K, flux chaleur W, débit m³/s, porosité | convection et inertie thermique ; oscillation jour/nuit et renouvellement | M1 |
| O03 | débit, conductance, longueur m, coût réseau | conservation des flux et adaptation de conductance ; robustesse/capacité | M5 |
| O04 | géométrie m, effectifs, débit individus/s, charge N | pont et trajet raccourci ; perte de travailleurs vs gain du flux | M5 |
| O05 | diffusion m²/s, taux réaction s⁻¹, longueur m, croissance | réaction-diffusion et domaine croissant ; stabilité et motifs | M4 |
| O06 | contrainte Pa, déformation, Ca mol/m³, croissance | mécanotransduction et cinétique ; sollicitation et remodelage | M4 |
| O07 | Ca et glutamate mol/m³, vitesse m/s, délai s | excitable propagation et réponse ; vitesse vs distance | M4 |
| O08 | potentiel V, K mol/m³, métabolisme, fréquence Hz | transport ionique et oscillations ; coordination sans messages symboliques | M5 |
| O09 | énergie J, puissance W, activité, compensation | bilan métabolique ; coûts fonctionnels non indépendants | M2 |
| O10 | biomasse kg/m², diversité, variance/covariance | variance de somme, covariance et production ; diversité ≠ stabilité nécessaire | M5 |
| O11 | évaporation kg/s, flux, géométrie, tension N/m | transport capillaire et condition bord ; contrôle mono-disciplinaire | M1 |
| O12 | entropie, information, T K, chaleur J | borne d'effacement conditionnelle ; comparaison logique/physique | M6 |
| O13 | temps de cohérence s, fréquence Hz, rendement | dynamique quantique et spectres ; signature non-identifiante de mécanisme | M7 |
| O14 | flux ions, courant A, contrainte Pa, T, fissure m | chimie/transport et fracture ; contrainte et vieillissement | M4 |
| O15 | flux spectral W/m², T K, absorption/émission | bilan radiatif net ; gain refroidissement dépend météo et convection | M1 |
| O16 | ténacité J/m², temps s, stock réactif kg | fracture et réaction ; réparation demande matière et délai | M4 |
| O17 | contrainte Pa, déformation, coefficient de Poisson | élasticité effective géométrique ; contrôle mono-disciplinaire | M1 |
| O18 | état interne, énergie J, force N, hystérésis, cycles | bifurcation/mémoire ; distinguabilité et endurance | M3 |
| O19 | tension V, charge C, déplacement m, force N, temps s | actionnement ionique ; force/réponse/endurance | M4 |
| O20 | pression Pa, granulométrie m, force N, puissance W | jamming et friction ; adaptation mécanique remplace sélection explicite | M1 |
| O21 | travail J, stabilité, cadence Hz, distance m | dynamique passive et énergie ; stabilité pour une tâche | M1 |
| O22 | état mécanique, relaxation s, bruit, erreur, énergie J | réservoir dynamique, capacité IPC ; durée, bruit et travail stocké (P1) | M3 |
| O23 | photons, puissance W, débit, erreur | transformée optique et conversions ; précision/coûts bout-en-bout | M6 |
| O24 | erreur numérique, conditionnement, lectures, temps, énergie | raffinement itératif sous convergence ; coût correction vs approximation | M6 |
| O25 | structure nm, séquences, erreur, données | contraintes/molécules et inférence statistique ; structure vs cinétique | M7 |
| O26 | signal électrique, latence s, précision, mouvement | observation/commande et plasticité ; récupération vs assistance | M3 |
| O27 | paramètres décodeur, signal, erreur, apprentissage | coadaptation et observabilité ; substitution apparente vs trajectoire | M3 |
| O28 | glycémie mol/L, dose, mesure, délais, risque | bilan et contrôle sous latence ; sécurité vs performance | M2 |
| O29 | activité électrique, mémoire, bruit, nutriments, énergie | réservoir neuronal et viabilité ; mémoire vs coût de maintien | M3 |
| O30 | potentiel V, force N, distance m, nutriments | signal-actionnement ; efficacité et maintien distincts | M4 |
| O31 | ribosomes, flux synthèse, croissance s⁻¹, énergie | ressources partagées ; fonction nouvelle réduit capacité native | M2 |
| O32 | volume m³, distance m, diffusivité m²/s, consommation | transport-réaction ; longueur de diffusion vs viabilité | M4 |
| O33 | densité véhicules/m, vitesse m/s, délai s, débit | stabilité et propagation d'ondes ; flux non monotone en densité | M5 |
| O34 | énergie J, coût monétaire, usage, erreur de prévision | bilan réel vs modèle ; identification causale/rétroactions | M7 |
| O35 | masses, temps dormance, reprise, viabilité, coût | conservation et cinétique ; fonctions selon horizon | M4 |
| R02 | eau kg, évapotranspiration kg/s, T K, chaleur W | chaleur latente et stress hydrique ; refroidissement/stock d'eau | M1 |
| R03 | C kg, flux CO2/DIC kg/s, SOC/SIC, pH | bilan carbone ; altération+priming+export ; cible nette indispensable | M4 |
| R04 | eau, pH, ions, biomasse, génotype | réaction-transport et croissance ; même bilan conjoint que R03 | M4 |
| R05 | P mol, flux, temps renouvellement s, abondance | bilan et seuil écologique ; retard ≠ hystérésis nécessaire | M4 |
| R06 | aérosols, flux radiatif, concentration, météo | microphysique nuages et émissions ; attribution causale non déterminée | M7 |
| F01 | raideur N/m, force N, travail J, cadence | élasticité et locomotion ; bilan métabolique | M1 |
| F02 | erreur, assistance W, environnement, délai adaptation | contrôle/adaptation ; changement de distribution | M2 |
| F03 | temps relaxation s, bruit, erreur, énergie J | mémoire dynamique et thermique ; P1 | M3 |
| F04 | états internes, cycles, force N, erreur | hystérésis et observabilité ; P1 modèle linéaire ne couvre pas bistabilité | M3 |
| F05 | force N, signal, calibration, coût requalification | réparation vs observabilité ; Q-IF inchangée | M3 |
| F06 | humidité, ténacité, viabilité, temps | réaction et mécanique ; conditions conjointes | M4 |
| F07 | géométrie, erreur, apprentissage, délai | diagnostic et contrôle adaptatif | M2 |
| F08 | paramètres, fonctions, dépendance, erreur | coadaptation et composition ; Q-IF inchangée | M3 |
| F09 | signal, capacité, temps, plasticité | assistance et adaptation ; causalité rétention | M4 |
| F10 | activité, mémoire, bruit, énergie, délai | réservoir vivant ; P1 ne couvre pas vie/plasticité | M3 |
| F11 | taux réaction, ressources, capacité native | contraintes de ressources et croissance | M2 |
| F12 | précision, vitesse adaptation s⁻¹, énergie J | compromis biochimique énergie-vitesse-précision ; P2 | M2 |
| F13 | précision, travail J, coût correction, débit | raffinement + bilan complet | M6 |
| F14 | débit, conversions, erreur, puissance | goulots et coûts hétérogènes | M6 |
| F15 | puissance récoltée W, réserve J, disponibilité | conservation et intermittence | M6 |
| F16 | conductance, coûts, robustesse, flux | optimisation adaptative de réseau | M5 |
| F17 | densité m⁻², vitesse, interactions | matière active ; auto-piégeage | M5 |
| F18 | fréquence Hz, phase, amortissement | oscillateurs couplés ; synchronisation | M5 |
| F19 | effectifs, taux de fautes, délai, géométrie | autoassemblage distribué ; robustesse et congestion | M5 |
| F20 | puissance W, énergie par opération J, T K, débit s⁻¹ | limite thermique et débit ; le jouet ne mesure rien | M6 |
| F21 | débits s⁻¹, délais s, stock | contrainte de débit série ; file d'attente | M2 |
| F22 | précision, âge s, changement s⁻¹, délai s | estimation et échéance ; P2 | M3 |
| F23 | probabilité commune, fiabilité, alimentation | mélange conditionnel ; plancher de défaut commun | M5 |
| F24 | état, sortie, futur, action | observabilité ; données instantanées insuffisantes | M3 |
| F25 | J, W, temps, stock | conservation ; régime fermé impossible | M6 |

## Réduction des croisements
M1–M7 sont des regroupements opératoires, non une nouvelle classification de la nature. Les 21 couples interclasses sont une borne de cartographie brute (pas 21 problèmes indépendants). Examen :
- M1×M2/M4/M5 : optimisation structure-flux, viabilité et conditions de stabilité (O02, O04, O06, O21, R02). Connaissances déjà structurées ; pas de résidu isolé.
- M1×M3/M6 : dissipation mécanique, état physique et calcul (O18/O22/F03/F04). P1 : déduire une frontière de mémoire récente à énergie de sollicitation et stockage bornés dans une réalisation thermomécanique explicite.
- M1×M7, M2×M7, M3×M7, M4×M7, M5×M7, M6×M7 : observabilité/attribution/contrat, sans identification fournie par le seul croisement. Pas une loi nouvelle.
- M2×M3/M4/M6 : budget, délai, bruit et maintien (F11/F12/F20/F22). P2 : préciser la frontière du capteur binaire rapide et dissipatif ; comparer aux résultats de thermodynamique stochastique et régulation.
- M2×M5, M3×M5, M4×M5, M5×M6 : concurrence, covariance, fiabilité distribuée, synchronisation et systèmes de flux. Pas de réduction universelle à une seule grandeur ; cas connus.
- M3×M4 : état caché, réparation et mémoire ; Q-IF exige les données spécifiques de la campagne précédente ; pas réouvert.
- M3×M6 : P1/P2.
- M4×M6 : bilan matière/vivant/énergie, notamment Q-CARB. Bilan carbone intégral n'est pas loi nouvelle ; données nettes compatibles manquent. Pas réouvert.
Ce réexamen des mécanismes a sélectionné deux contrats mathématiques à éprouver, pas deux découvertes. Les dépendances de contexte ne justifient pas de fabriquer des croisements à 3–8 dimensions. P1 examine énergie d'entrée, énergie stockée, température, temps de relaxation, cadence, dimension physique, horizon et capacité. P2 examine rythme du milieu, rythme interne, délai, précision, dissipation et température.
