# Campagne 04 — Transportabilité de la structuration des dynamiques couplées

Direction scientifique : Ir Gilbert BEMWIZ — 1er janvier 2027.

Suite directe du commit 65bb03c8c7469535023320431980daf179410774 (composition des trois agencités). Ne pas rouvrir le résultat précédent : trois estimations historiques égales ne garantissent pas les mêmes capacités futures. Cette campagne ne recalcule pas b historique, et ne propose pas une définition de remplacement. Elle cherche les propriétés que toute définition prétendant mesurer la capacité de structuration doit pouvoir distinguer.

## 1. Problème et contrat

Un même système mécano-thermo-électromagnétique peut être équipé de plusieurs mécanismes de traitement et de commande. Une fonction mécanique bien réalisée séparément et une fonction thermique bien réalisée séparément peuvent-elles être composées sans réévaluer toute la dynamique ? Une propriété indépendante de la réalisation pourrait-elle prédire le couplage lorsque les mécanismes changent ?

L'information structurelle Is est la constitution physique. Iint est l'organisation des deux commandes et leur éventuelle interaction programmée; Ipot comprend les perturbations et les signaux accessibles au système; Icaus comprend la tension appliquée et le flux thermique imposé. La capacité b est postulée en amont d'Ieff; ni force, ni énergie, ni synonyme de commande. Les trois domaines d'expression restent séparés. On étudie la famille de manifestations Ieff sous interventions, pas seulement une trajectoire donnée. Pas de somme des b.

Critère : une représentation ou propriété issue des interventions doit améliorer la prédiction hors des réalisations d'apprentissage par rapport à une méthode classique à protocole comparable. Un résultat de non-identifiabilité peut limiter la théorie. Abandon de toute prétention universelle devant un contre-exemple; abandon de priorité pour tout résultat couvert par la théorie causale, les plans factoriels ou surfaces de réponse. Budget : trois modèles réduits, 225 cas déterministes + raffinements et contre-épreuve. Aucune mesure physique ni expérience humaine.

## 2. Modèles physiques

[study.py](study.py) contient tous les paramètres et états initiaux (q=v=i=Q=0, T=293.15 K). Horizon 8 s. Les commandes A et B sont des gains d'activation entre 0 et 1 (noms locaux du plan d'essais, ne désignent pas les variables historiques de l'agencité). A agit par la tension u=.85+.12 sin(1.5t)+3.5 A(.12−q), B par extraction thermique P=P_ext−1.8 B(T−Ta). Deux sollicitations externes lisses de profil sin², force négative entre 2 et 6 s et chauffage entre 3 et 7 s; multiplicateur D=.6,1,1.4. Le flux extrait est comptabilisé dans le bilan, mais ni la consommation électrique de la réfrigération ni les coûts de capteurs et de calcul ne sont modélisés; aucune comparaison de rendement global. Le choix des gains, durées et échelles numériques est un choix exploratoire, non un calibrage de matériel réel.

Tous les modèles incluent masse m, raideur k, frottement d, inductance L, résistance R(T)=R0[1+alpha(T−Ta)], capacité calorifique Cth et échange h(T−Ta).

- **Électrodynamique** : force kap i, f.é.m. réciproque kap v.
- **Électrostatique** : capacité variable, Q'=i; C(q)^−1=(1−a q)/C0; énergie de champ Q²(1−a q)/(2C0). Force aQ²/(2C0), tension Q(1−aq)/C0. Capacité positive vérifiée.
- **Thermoélastique** : force g(T−Ta), terme thermique réciproque −g T v. Ce n'est pas un modèle chimique ni métabolique; Cth est constante. Les équations résultent par exemple de l'énergie libre F=k q²/2−gq(T−Ta)+F0(T), avec S=−dF/dT, U=F+TS.

Équations réunies lorsque les termes absents sont nuls :
q'=v ; m v'=kap i+Fcap+g(T−Ta)−kq−dv+Fext ;
L i'=u−Ri−kap v−Vcap ;
Cth T'=Ri²+dv²+P−h(T−Ta)−gTv.
H=mv²/2+kq²/2+Li²/2+Hcap+Cth(T−Ta)+gTa q.
Par dérivation et annulation des termes de couplage, H'=ui+Fext v+P−h(T−Ta). Le terme gTa q est indispensable au bilan thermoélastique. H est une énergie relative, pas une somme de mesures d'agencité.

Ieff mécanique q,v; Ieff thermique T et énergie interne du corps (avec contribution thermoélastique lorsque présente; volume du réservoir thermique et quantité de matière ne sont pas modélisés comme degrés indépendants); Ieff EM, Q ou tension résistive et i comme proxys de E/B concentrés (géométrie fixe / approximation locale). Aucun champ Maxwell spatial complet. Les sorties utilisées pour prédire sont trois grandeurs physiques : position finale q(8), élévation maximale de T échantillonnée, énergie EM finale (inductance et condensateur éventuel). Elles sont divisées par .1 m, .25 K, .1 J pour la comparaison numérique; ce ne sont ni b, ni une agrégation physique d'unités.

Solve_ivp RK45, tolérance relative 2e−9, absolue 2e−11, pas max .05 s, observation .05 s. Trois répétitions à .025 s et tolérance 2e−11. Énergie résiduelle max grille 1.25e−10 J (résidu intégrateur, pas validation expérimentale). Variation max sorties normalisées après raffinement sur le coin A=B=1,D=1.4 : 6.02e−10 moteur, 1.79e−5 électrostatique, 9.49e−4 thermoélastique (pic thermique échantillonné); prudence pour de petits écarts. Python 3.12.16, numpy 2.3.5, scipy 1.17.0; aucune graine nécessaire.

## 3. Résultat exact : indistinguabilité de la composition à partir des tests isolés

Deux programmes diffèrent par un terme de commande conjoint lambda A B sin²(pi t/8), lambda=0 ou −.55 V. Même Is et mêmes sollicitations. Sur tous les axes A=0 ou B=0, ce terme est rigoureusement nul. Par unicité de l'ODE, les histoires complètes Ieff sont identiques, pour tout gain isolé, tout état initial admissible et toute perturbation commune correspondante, pas seulement aux valeurs testées. Cela implique que tout estimateur déterministe fondé sur ces expériences, y compris chacun des trois b historiques avec contrat commun, est identique. Pourtant à A=B=1, la commande change. Les différences d'Ieff correspondantes sont démontrées numériquement sous les hypothèses simulées.

[Witness](witness.py), [données](witness.json) : 30 couples de trajectoires isolées par famille (90 couples au total, dont répétitions du point origine; 81 couples distincts au total), égalité bit à bit dans les sorties observées du script; 6 trajectoires conjointes. Les sorties jointes pour lambda=0 et −.55 sont :

| Famille | q final m, 0 / −.55 | échauffement max K, 0 / −.55 | énergie EM finale J, 0 / −.55 |
|---|---:|---:|---:|
| Électrodynamique | .0949819 / .0971318 | .137610 / .094218 | .0137946 / .0133520 |
| Électrostatique | .0146355 / .0218506 | .0564154 / .0544553 | .326206 / .288558 |
| Thermoélastique | .0172353 / .0097380 | .509069 / .479279 | .0265913 / .0277870 |

Théorème d'impossibilité sous contrat : pour les deux réalisations indistinguables sur l'ensemble des axes, une méthode ne recevant que ces observations produit la même prédiction yhat du résultat conjoint. Par inégalité triangulaire max(||yhat−y0||,||yhat−y1||) >= ||y0−y1||/2, dans toute norme fixée. Sur chacune des composantes physiques, les bornes minimax sont par exemple .021696 K (pic thermique du moteur), .018824 J (énergie EM de l'électrostatique), .003749 m (position thermoélastique), indépendamment du nombre de tests isolés. Une méthode aléatoire ne peut améliorer cette borne en erreur absolue attendue au pire des deux réalisations (espérance de l'inégalité triangulaire). Pour une classification de faisabilité avec seuil entre les deux valeurs, aucune règle sur les axes seuls ne décide les deux cas correctement; seuils illustratifs a posteriori 0.1 K maximum pour le moteur et 0.02 m de déplacement minimal pour l'électrostatique. Ce n'est pas une spécification industrielle.

Le résultat ne suppose ni conscience, ni intelligence, ni métabolisme. Il indique qu'une mesure de la capacité de structuration obtenue par la seule activation isolée des mécanismes ne peut caractériser leur composition si leur organisation conjointe est inconnue. Il ne démontre pas que b possède une nature physique supplémentaire. Antériorité : plans factoriels (interaction), identification et abstraction causale. Il s'agit d'une spécialisation utile à notre programme, pas d'un théorème international nouveau dans son principe.

## 4. Test de transport d'une signature entre familles

On utilise maintenant exclusivement les programmes lambda=0 (pas de terme conjoint artificiel) afin de voir si les interactions émergent des couplages physiques et des deux rétroactions ordinaires.

225 trajectoires = 3 familles × 3 perturbations × 5 × 5 gains. Sur chaque famille-environnement Y(A,B) est le triplet de sorties physiques normalisées. On connaît cinq calibrations isolées (origine, demi et pleine activation de chaque commande); test sur 15 points avec les deux commandes actives, coin (1,1) exclu. Les différentes représentations :

1. linéaire additive issue des axes, baseline classique;
2. quadratique additive: identifie séparément les courbures de chaque commande;
3. conjecture de transférabilité inter-familles: écrire la correction mixte comme combinaison des deux vecteurs de réponse à activation isolée; ajuster les deux coefficients sur les DEUX AUTRES familles, environnement nominal uniquement, puis transférer vers la famille tenue à l'écart. Les axes de la cible sont connus. Ce n'est pas un transfert sans calibration.
4. une calibration mixte locale (1,1), complément AB[Y(1,1)−Y(1,0)−Y(0,1)+Y(0,0)]. C'est précisément un terme de surface de réponse factorielle classique;
5. même complément, mais calculé uniquement dans l'environnement nominal D=1 et réutilisé pour les environnements D=.6 et 1.4. Les 5 essais isolés sont recalibrés dans chaque environnement; la question est l'économie de répétition du test mixte, pas l'économie de tous les essais.

Les grandeurs normalisées ne sont pas additionnées comme quantités physiques; RMSE est une fonction de perte adimensionnelle explicite et change avec les échelles. Moyenne non pondérée des RMSE des neuf couples famille-environnement, 135 points test:

| Approche | RMSE moyenne |
|---|---:|
| Linéaire isolée | .0521930 |
| Quadratique isolée | .0202609 |
| Transfert entre familles | .0189746 |
| Un essai conjoint local | .0144501 |
| Essai conjoint dans environnement nominal | .0146389 |

Le transfert sans essai mixte cible n'améliore que de 6.35% en moyenne le modèle quadratique, détériore le résultat dans un cas (moteur D=.6), et est souvent très faible pour l'électrostatique. Le gain significatif vient surtout de la mesure mixte, non d'une propriété universelle indépendante de la réalisation. La correction locale classique diminue l'erreur moyenne de 28.68% contre quadratique additive, mais le coût de calibration n'est pas identique (6 essais vs 5). En environnement non nominal seulement, RMSE moyenne .0202295 (isolé quad.), .0190585 (transfert familles), .0145170 (joint local), .0148002 (joint nominal transféré); environ 26.84% de réduction vs quad. et 1.95% de perte vs nouveau test conjoint, sur ces six cas. Pas de garantie hors intervalle testé; résultat exploratoire, 3 familles synthétiques, pas de population statistique indépendante. Aucun coût temps/énergie mesuré. Les meilleurs comparateurs physiques explicites connaissent déjà les équations et prédisent la grille par intégration; ce sont le générateur de la vérité ici, pas un concurrent informationnellement équivalent aux résumés de cinq essais. Les erreurs restantes illustrent l'insuffisance d'une surface bilinéaire dans l'électrostatique, non une loi manquante.

[Grille brute](trials.csv), [écarts de prédiction](predictions.csv), [résultats complets par famille](results.json).

## 4 bis. La fécondité pratique ne se réduit pas à l'erreur de prédiction

[decision.py](decision.py), [résultats](decision.json), [décisions](decision.csv). Réutilisation de la grille, sans nouveau calcul physique. Sur chacune des 9 familles-environnements, choisir parmi les 15 mêmes commandes testées hors calibrations celle qui maximise q(8), sous plafonds de pic thermique et d'énergie EM terminale. Les plafonds sont les trois quartiles de chaque sortie thermique/EM réelle, croisés (81 problèmes effectivement réalisables). C'est un test rétrospectif de décision, NON un protocole de seuils industriels fixé avant la collecte : les plafonds utilisent les données de test pour créer des situations discriminantes, pas pour ajuster les prédicteurs. Les candidats eux-mêmes restent hors calibration. Pas de marge de sécurité, pas de garantie probabiliste.

| Prédicteur | Choix réalisables /81 | Violation d'au moins un plafond | Aucun choix | Regret moyen de q si choix réalisable (mm) |
|---|---:|---:|---:|---:|
| Linéaire isolé |54|9|18|.491|
| Quadratique isolé |75|6|0|.267|
| Transfert inter-familles |71|10|0|.180|
| Un essai mixte local |63|18|0|.117|
| Essai mixte nominal |63|18|0|.117|

Le résultat inattendu : réduire en moyenne l'erreur de la prédiction multivariée (quadratique isolée -> correction mixte) ne garantit pas une meilleure connaissance des possibilités réalisables sous contraintes : ici le nombre de choix violant les plafonds passe de 6 à 18, mais le regret conditionnel des choix réalisables diminue. Même le faible gain moyen du transfert inter-familles s'accompagne de plus de violations. La direction de l'erreur près des frontières importe. Ce constat est un résultat de simulation conditionnel, et la distinction entre perte moyenne et respect de contraintes est classique en optimisation robuste; il ne prouve pas une nouvelle loi. Le modèle quadratique isolé est ici plus fiable pour le critère strict de faisabilité, mais ce n'est pas une garantie universelle. Ne pas confondre énergie EM stockée et coût énergétique global. Le monde n'a pas besoin d'une nouvelle grandeur pour expliquer ce résultat; il indique cependant une exigence plus forte pour la fécondité d'une éventuelle mesure de b : prédire les transformations réellement accessibles plutôt que seulement les sorties moyennes.

## 5. Antériorité et qualification internationale

- G. E. P. Box, K. B. Wilson, On the Experimental Attainment of Optimum Conditions, JRSS B 13 (1951), 1–38, DOI 10.1111/j.2517-6161.1951.tb00067.x. Notice consultée; fondation des surfaces de réponse.
- NIST/SEMATECH e-Handbook of Statistical Methods, §5.3.3, https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm (page consultée) : plans factoriels, estimation d'interactions et effets quadratiques. La correction mixte est une méthode classique.
- P. K. Rubenstein et al., Causal Consistency of Structural Equation Models (2017), https://arxiv.org/abs/1707.00819 et https://proceedings.mlr.press/r15/rubenstein-17a.html (résumés et première page consultés) : transformations exactes entre modèles par préservation des effets d'interventions; antériorité décisive pour l'idée de représenter les mécanismes sans détails inutiles.
- E. P. Hoel, L. Albantakis, G. Tononi (2013), Quantifying causal emergence shows that macro can beat micro, PNAS 110:19790–19795, DOI 10.1073/pnas.1314922110 (résumé/significance consultés) : évaluation causale de descriptions macroscopiques. Pas d'identification à la notion d'information agencitique; antériorité pertinente à l'idée d'une représentation causale plus économique.
- An irreversible port-Hamiltonian model for a class of piezoelectric actuators, IFAC-PapersOnLine 54(14) (2021) 436–441, DOI 10.1016/j.ifacol.2021.10.393 (résumé consulté) : couplage physique et dissipation thermique. Les mécanismes physiques sont classiques.
- Reprendre aussi Willems 2007, van Waarde et al. 2020, Gustavsson et al. 1977 cités dans campagne 03 pour interconnexion et informativité.

Avant : les plans factoriels permettent de mesurer les interactions; la théorie causale étudie la préservation d'interventions. Après : spécialisation quantitative aux trois substrats avec deux familles de résultats : impossibilité d'identifier l'action composée depuis les interventions isolées; transfert partiel d'une correction mixte au changement d'environnement, pas entre réalisations sans test. Sans eux, le programme risquait d'attribuer à une moyenne ou un triplet historique une capacité de prédiction qui dépend de l'organisation des interventions. Le monde ne perdrait pas une loi fondamentale originale. Validité analytique du témoin; numérique conditionnelle des autres résultats; coût de mise en œuvre non mesuré; reproductibilité par scripts; pas de validation physique.

## 6. Décision

Conserver le résultat négatif comme contrainte d'une éventuelle mesure de b : les possibilités conjointes doivent être testées (ou déduites d'un contrat causal explicite), et non obtenues d'un simple classement des manifestations. Garder b_mec, b_th, b_em distincts, la boucle et leurs manifestations en aval. Ne pas baptiser agencité une réponse factorielle, une Jacobienne, une propriété de contrôlabilité, ou une abstraction causale existante. Ne pas revendiquer le transfert marginal de 6% comme découverte : protocole exploratoire et mécanisme déjà connu.

**Piste à poursuivre sous condition** : chercher une propriété de structuration qui reste stable lors d'une transformation des mécanismes, tout en préservant les réponses à une classe d'interventions et les frontières de faisabilité sous coûts de réalisation comparables. Privilégier des mesures matérielles ou données publiques comparables plutôt qu'une nouvelle collection de simulations du même type. Si une abstraction causale classique suffit, utiliser ce résultat; ne retenir une grandeur b nouvelle que si elle fournit une conséquence que les meilleures descriptions réduites ne fournissent pas aux mêmes coûts. Aucun préprint justifié à ce stade.

Reproduction : python study.py puis python witness.py puis python decision.py. Les simulations sont synthétiques; aucune expérimentation physique ou publication externe. Données CSV et JSON enregistrées; trajectoires complètes régénérables par simulate().
