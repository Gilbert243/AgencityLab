# Composition des grandeurs physiques et agencité — investigation 02

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab, 1 janvier 2027.
Référence de départ : `3e6104e6188dd300bbdf66b69b639fe83f6527e6`. Rapport consolidé : les expériences et analyses ci-dessous ont été effectivement exécutées. Il ne s’agit ni d’une loi physique universelle ni d’une validation matérielle de l’agencité.

## Résultat discriminant : mêmes histoires scalaires d'énergie, agencité différente

Le problème est plus fort que la comparaison d'intégrales voisines entre robots. Construisons un point matériel horizontal, de masse fixe, qui exécute six excursions lisses prescrites à partir du repos. Pour la j-ième excursion, sur un intervalle de durée T, sa position est `r(t) = A_j p(s) d_j`, avec `s=(t-t_j)/T`, `p(s)=64 s^3(1-s)^3`, et `d_j` un vecteur unitaire constant pendant cette excursion. Position, vitesse et accélération s'annulent aux jonctions ; il n'y a aucun changement d'orientation du corps à énergétiser dans ce modèle de point matériel. Prenons des directions différentes sans changer les amplitudes, les instants ni les durées.

Les identités mécaniques sont exactes : la norme de la vitesse et le produit scalaire accélération-vitesse sont indépendants de `d_j`. Donc la totalité des séries scalaires `K = m |v|²/2`, puissance résultante `dK/dt = m a·v`, puissance d'actionnement `dK/dt + γ|v|²`, dissipation visqueuse `γ|v|²`, chaleur évacuée et production d'entropie isotherme `γ|v|²/T0` est identique entre les trajectoires. Énergie potentielle horizontale et énergie interne constantes ; l'actionneur idéal externe échange du travail réversible et, si γ>0, compense les frottements. Ce n'est pas un modèle de batterie, de moteur ou de calcul physique complet. Toute composition arbitraire de ces historiques scalaires possède donc exactement la même entrée.

Le calcul de b n'est pas modifié : `pipeline()` du calcul vectoriel stabilisé, même τ=1 s, w=2,5 s, Aref=1 m, Pc=6 W pour le substrat mécanique initial. Positions échantillonnées en entiers exacts sur une grille rationnelle ; coefficients analytiques de la cinématique physique ; masse modifiée dans les stress tests avec Pc proportionnel à m selon la référence canonique, sans réestimer les paramètres à partir des données. La CRM vectorielle est la convention opérationnelle des travaux antérieurs ; le cas 1D est aussi une immersion du calcul scalaire.

### Résultats exécutés

65 trajectoires (13 réglages × 5 séquences de directions), 45 215 échantillons bruts conservés, 130 paires à histoires scalaires identiques, écart maximum exact des historiques 0. Le résidu de quadrature du bilan de travail est au plus 4,41e-13 J. Pour m=12 kg, γ=0, amplitude 1 m, T=2,5 s, observation 20 s et pas 0,0125 s :

| Directions | Re ∫b dt | Im ∫b dt | ∫\|b\|dt |
|---|---:|---:|---:|
| Parallèles | 9,4613 | -0,3846 | 23,1898 |
| Alternées ±x | -7,6778 | -1,5536 | 21,8596 |
| Trois positives puis trois négatives | 4,4259 | -2,0325 | 24,1814 |
| Axes x/y alternés | -18,9498 | -1,6833 | 31,3198 |
| Axes x/y/z cycliques | -20,3638 | -16,4479 | 32,7945 |

Unités J·nat. Dans chacun de ces cas, énergie cinétique moyenne = 3,830026 J, travail entrant et sortant = 135,887462 J chacun, travail net et dissipation = 0. Pour parallèles/alternées 1D, distance complexe de l'intégrale = 17,178873 J·nat ; pour parallèles/trois axes = 33,875635 J·nat. Ainsi toute fonction déterministe des historiques scalaires déclarés, même une IA de capacité illimitée, doit faire au moins 16,937818 J·nat d'erreur complexe sur l'une des deux dernières trajectoires (inégalité triangulaire). Pour l'intégrale du module, cette borne d'erreur vaut 4,802363 J·nat. Dans 129/130 paires explorées, les intégrales complexes et les intégrales du module diffèrent ; une paire orthogonale/trois axes égale au régime de pulses de 5 s est conservée, pas une universalité de distinction.

Les quatre pas 0,1, 0,05, 0,025 et 0,0125 s, les durées des excursions 1 / 2,5 / 5 s, les amplitudes variées et les masses 6/12/24 kg testent la persistance du contre-exemple. Il demeure une expérience contrôlée numérique sur des mouvements prescrits, pas une mesure de laboratoire matériel. Démonstration d'égalité des historiques par orthogonalité ; distinction de b vérifiée numériquement, robuste aux pas étudiés, non preuve de convergence générale.

![Trajectoires et flux](resultats/01_directions_b.png)

![Histoires énergétiques communes](resultats/02_bilans_identiques.png)

### Sens inverse

Même trajectoire ±x, paramètres inchangés, γ=0, 2 ou 5 kg/s : b est exactement identique à la précision calculée, ∫|b|dt = 21,751017 J·nat (pas 0,05 s), alors que la chaleur et le travail net de l'actionneur passent de 0 à 25,533507 et 63,833768 J, et l'entropie produite de 0 à 0,087100 puis 0,217751 J/K. La position n'identifie pas la dissipation ou l'énergie de l'actionneur. Ce résultat ne concerne pas une éventuelle agencité thermique ou multi-substrat ; il interdit seulement de déduire ces bilans du b mécanique calculé avec l'observable position et le même Pc de référence.

### Statut et portée

Les lois de Newton, le théorème travail-énergie et la non-localité de la CRM (Volume 2, §3.4) préexistaient. Le résultat est un contre-exemple spécifiquement construit pour les compositions de bilans scalaires, pas la découverte d'une énergie cachée ni d'un nouveau principe naturel. Il montre quelle information de structure temporelle directionnelle est perdue par des historiques d'énergies scalaires, et où une recherche de composition doit changer de variables. Les vecteurs de force, trajectoires orientées, covariance temporelle ou autres descripteurs historiques ne sont pas inclus dans la classe d'impossibilité. Les candidats et échecs restent tous disponibles.

Reproduction : `python experience_direction.py --out resultats`. Le calcul stable historique n'est ni écrasé ni modifié.

## Résultat analytique : composition énergie-puissance donnant une borne de b

Cette relation est spécifique au calcul mécanique à observable position, à métrique euclidienne, masse constante et paramètres caractéristiques fixés. Elle résulte des définitions et du théorème travail-énergie ; ce n'est pas une modification de la théorie ni une nouvelle loi de conservation.

Soit $h$ le pas physique entre les observations. Définissons les deux vitesses d'intervalle $v_-=(r_n-r_{n-1})/h$ et $v_+=(r_{n+1}-r_n)/h$. La cinétique centrée $K_c=m\|(v_++v_-)/2\|^2/2$ est celle associée au stencil du calcul de b, et $P_{\Delta K}=(m\|v_+\|^2/2-m\|v_-\|^2/2)/h$. Il s'agit d'une puissance **résultante de variation de cinétique translationnelle échantillonnée**, pas de la puissance électrique, du travail moteur signé, ni de l'énergie totale incluant les roues et la rotation. Par l'identité $(v_+-v_-)\cdot(v_++v_-)=\|v_+\|^2-\|v_-\|^2$ et les stencils discrets du Volume 2 (§12.1), on obtient exactement :

$$
D^2 = \frac{2\tau^2}{m A_{ref}^2} K_c + \left(\frac{\tau^3}{m A_{ref}^2} P_{\Delta K}\right)^2.
$$

Les deux termes sont sans dimension. Dans la limite continue, $K_c$ est remplacé par la cinétique translationnelle et $P_{\Delta K}$ par sa dérivée. La relation ne dit pas que D est la totalité de b ; elle isole une composition physique qui désigne le contraste dynamique, en laissant subsister la structure historique. Elle confirme pourquoi une seule énergie ne suffit pas, et pourquoi le carré de la puissance résultante, y compris lorsque le travail net est nul, est informatif. La contribution énergétique de roues ou de rotation ne peut pas être substituée arbitrairement.

### Bornes

Soit $C=\log(1+\sqrt{2}/e)=0,418881435\ldots$, $H(D)=\log(1+D/e)$. La borne Pearson de Volume 2 (§4.1) donne $0\le S\le\sqrt2$. Pour $S>0$, $|b|/P_c=|H(D)-\log(1+S/e)|$. Pour $S=0$, b est nul selon la convention de calcul. Par conséquent, une borne valide dans les deux cas est

$$
|b| \le P_c\max\{H(D), |H(D)-C|\}.
$$

Pour $S>0$ seulement, on a aussi $|b|\ge P_c\max(0,H(D)-C)$ ; ce n'est pas une borne inférieure applicable sans cette condition. Nous ne convertissons pas S en une grandeur physique fictive. La borne supérieure est un maximum sur l'intervalle algébrique des valeurs de S ; elle n'est pas revendiquée comme optimale sur les signaux réalisables. Quand $P_c=0$, le flux est nul.

Sur un intervalle de durée $T$, désignons la moyenne temporelle par une barre, et supposons $P_c$ fixe. Une borne véritablement macroscopique ne requiert que deux descripteurs physiques : $\overline{K_c}$ et $P_{rms}=\sqrt{\overline{P_{\Delta K}^2}}$. Posons

$$
D_{rms}=\sqrt{\frac{2\tau^2}{m A_{ref}^2}\overline{K_c}+\left(\frac{\tau^3 P_{rms}}{m A_{ref}^2}\right)^2}.
$$

Comme $|H(D)-u|\le\max(H(D),|H(D)-C|)\le\sqrt{H(D)^2+C^2}$ pour $0\le u\le C$, l'inégalité de Jensen pour la racine carrée donne une première moyenne. La fonction $f(x)=\log^2(1+\sqrt{x}/e)$ est concave sur $x\ge0$ : pour $x>0$ sa dérivée vaut $\log(1+\sqrt{x}/e)/(\sqrt{x}(e+\sqrt{x}))$, décroissante (le rapport $\log(1+y)/y$ et $1/(1+y)$ décroissent). Une deuxième application de Jensen donne :

$$
\boxed{\quad |\overline b|\le \overline{|b|}\le P_c\sqrt{C^2+\log^2(1+D_{rms}/e)}\quad}
$$

La même preuve vaut pour une quadrature à poids non négatifs normalisés (trapèzes). Pour un $P_c$ variable, la factorisation par une constante n'est plus valable ; on peut utiliser son supremum fini, mais ce n'est pas le cas des campagnes. Le facteur $P_c$ est celui du substrat étudié, indépendant des valeurs observées : Volume 1, §§20.3–20.4.4. Pas d'identification arbitraire de $P_c$ avec la puissance thermique, le moteur ou les pertes.

### Vérification sur les campagnes et portée physique

Les archives originales des campagnes 001/002 sont retrouvées, empreintes SHA256 conformes aux archives de référence, et le Parquet fusionné comme les fenêtres macroscopiques ont des empreintes identiques à leurs manifestes GitHub. Reconstruction des 6 395 fenêtres initiales (194 472 observations), 6 trajectoires b effectivement rejouées par `calcul_stable.py` avec un écart complexe maximal nul ; les seules différences des clés temporelles à la lecture CSV sont de 4,55e-13 s maximum, vérifiées avant normalisation de la clé à 1e-9 s. Les 194 328 points intérieurs (191 352 avec historique complet) sont confrontés au calcul indépendant de D par énergie et différence des stocks de cinétique d'intervalle. Écart absolu maximal : **8,88e-16**. Aucune violation de la borne instantanée supérieure ni de la borne inférieure conditionnelle sur les lignes admissibles. Aucune violation de la borne macroscopique sur les 6 004 fenêtres distinctes testées. La borne est volontairement assez large : rapport médian module observé / borne RMS = 0,2134 (non estimation précise). Pour 002, 10 s, moyenne de |b| = 0,8008 W·nat, borne intégrée moyenne = 2,6022, borne macroscopique RMS moyenne = 3,6009 W·nat.

En revanche, si l'on remplace $K_c$ par la vraie cinétique translationnelle enregistrée par le moteur du simulateur et $P_{\Delta K}$ par une estimation de la dérivée de cette dernière sur les observations échantillonnées, on obtient en moyenne un écart de D de 0,02784 et **1 227 dépassements de la prétendue borne supérieure** sur 191 352 lignes (860 sous la borne inférieure conditionnelle). Ce remplacement est faux en général pour le discret : le dérivé de position n'est pas nécessairement la vitesse instantanée du simulateur, notamment aux transitions/contraintes de mouvement. Les grandeurs physiques mesurées et les grandeurs reconstruites à partir du même observable doivent être distinctes. Cette vérification est un contrôle d'une identité de définition, non une prédiction indépendante de b par mesures matérielles.

![Borne instantanée intégrée et borne macroscopique](resultats/05_borne.png)

Le Volume 2, §18.6, propose aussi une loi du module thermodynamique reliant |b| à la dissipation et à l'évolution de l'entropie interne. Le corpus mécanique ne mesure que b construit depuis la position. Si on assimile à tort ce flux à celui de tous les substrats et $T_0\dot S_{irr}$ à une borne applicable ici, la quantité thermique estimée dépasse le module mécanique dans 6 003/6 004 fenêtres distinctes, et dans 3 313/3 313 fenêtres numériquement stables. L'expérience inverse ci-dessus montre le même avertissement dans le point matériel isotherme. **Ce n'est pas une réfutation du flux complet multi-substrat** ni une qualification de l'entropie interne de la loi ; la construction et l'identification du $P_c$ thermique sont distinctes. Mais la lecture universelle qui appliquerait directement cette inégalité au b mécanique seul est incompatible avec nos résultats. Le second principe n'implique pas de lui-même une inégalité pour un fonctionnel de position ; cette identification requiert une hypothèse scientifique supplémentaire.

## Candidats statistiques : composition minimale, origine physique et prédiction

### Protocole et contrôles

La précédente étude avait exclu Long et la répétition F01. Notre vérification trouve **17 autres trajectoires exactement identiques** parmi les 55 restantes, toutes en 001, en comparant leurs séries physiques et b, sans utiliser b pour sélectionner les descripteurs : 38 trajectoires physiquement distinctes (28 en 001, 10 en 002), 6 004 fenêtres, dont 5 692 actives et 3 313 stables au test numérique (toutes conditions). Les duplications sont constatées à la fois par empreinte et égalité exacte des 19 colonnes de la trajectoire, sans supprimer les archives historiques. Entraînement sur fenêtres y compris inactives ; les résultats actif/stable sont des évaluations diagnostiques, pas une sélection de b servant de prédicteur.

Nous avons évalué séparément 10, 30 et 60 s, cinq partitions scénario/graine/transfert de campagne à chaque durée, et cinq partitions supplémentaires à 10 s **campagne et algorithme inconnu simultanément**. La validation 001 réserve les expériences F03 géométrie, F04 échelle, F05 départ, après regroupement des doublons exacts ; en 002 chaque graine est réservée tour à tour. Aucun groupe trajectoire ne se trouve simultanément en entraînement et test. Les fluctuations entre fenêtres et résolutions restent dépendantes. Les mesures sont des moyennes MAE par trajectoire puis agrégées, pas des p-valeurs sur des milliers d'observations. Ridge régularisée et gradient boosting à hyperparamètres fixes ; dans les cinq tests principaux à 10 s, la référence univariée est sélectionnée uniquement en entraînement par GroupKFold des trajectoires ; ailleurs K seule est la référence fixe. Les valeurs de b, M/O/D/S/J/Theta ne sont jamais données comme prédicteurs de reconstruction. Le candidat `energie_puissance_log` incorpore néanmoins un contraste logarithmique **calculé indépendamment depuis la cinétique et la puissance résultante**, algébriquement apparenté à D : son avantage n'est donc pas une nouvelle source d'information.

Candidats : $K$ seul (énergie cinétique totale du modèle, roues et rotation incluses), triplet $(K,P_m,T_0\dot S_{irr})$, stocks/flux avec et sans potentiel absolu, ratios $K/G,W_m/G,T_0\Delta S_{irr}/G$ où $G=E_{prélevée}+E_{récupérée}$, conversion/dissipation, et composition $\bar K_c,P_{rms},\overline{|P_{\Delta K}|}$ avec ou sans contraste logarithmique calculé depuis l'énergie. Toutes les puissances sont normalisées par $P_c$, les stocks par $P_c\tau$. Rapport indéfini si G=0 (valeur manquante explicite et indicateur d'activité), pas de coefficient de sécurité fictif. Pas de double comptage des quantités d'énergie en un bilan unique. $T_0$ est 293,15 K dans les deux moteurs. Les régressions distinctes sur Re/Im/module peuvent enfreindre $|\bar b|\le\overline{|b|}$ ; anomalie mesurée et projection vers le disque physique rapportée séparément, non cachée.

### Résultats principaux, reconstruction du même intervalle

Gains MAE médians, positifs = amélioration, modèle non linéaire ; toutes fenêtres, colonnes complexes / module moyen :

| Composition | 5 tests principaux 10 s | 5 transferts campagne + robot jamais vu 10 s | 10 tests à 30/60 s |
|---|---:|---:|---:|
| Stocks/flux sans potentiel absolu | +4,7 / +14,9 % | -0,9 / +4,6 % | +5,8 / +5,1 % |
| K, travail, irréversibilité | +2,7 / +4,4 % | +5,3 / +4,1 % | +6,9 / +5,1 % |
| Kc, puissance résultante | +2,4 / +9,1 % | +5,9 / -0,8 % | +3,2 / +20,3 % |
| Kc, puissance et contraste log | +3,2 / +23,2 % | +2,7 / -5,3 % | +7,9 / +26,8 % |
| Conversion/dissipation | -16,4 / +14,6 % | -47,7 / +13,1 % | -20,7 / +11,3 % |
| Rapports énergétiques | -45,5 / -16,1 % | -50,6 / +17,1 % | -61,2 / -22,3 % |

Le triplet physique compact est intéressant mais non universel. En transfert simultané campagne/robot, gain complexe médian +5,3 %, minimum -0,9 % ; sur stable/actif médiane +3,1 %, minimum +2,2 % aux cinq partitions, mais module médian +7,4 % et minimum -5,5 %. Le contraste logarithmique reconstruit le module mieux dans les cinq tests principaux, mais perd sur tous les tests d'algorithmes nouveaux (-2,7 à -20,7 %). Les ratios sont **déclassés pour le flux complexe** malgré certains gains de module. L'invariance des stocks et flux mérite conservation, sans considérer qu'une famille a gagné sur tous les cas.

Le triplet Ridge permet une expression candidate auditable, non une loi. Pour $k=K/(P_c\tau), p=P_m/P_c, s=T_0\dot S_{irr}/P_c$, sur entraînement 001, prédiction 002 à 10 s, l'expression du module normalisé obtenue est approximativement $0,03036+0,03089k+0,00298p+0,00855s$. Dans l'autre sens elle devient $0,03308+0,04036k+0,00374p+0,00175s$. Pour les composantes complexes, coefficients et expressions diffèrent également ; l'entropie change même de signe pour certaines composantes. Les 30 expressions ajustées (10 partitions à 10 s × 3 cibles) sont enregistrées dans `coefs_triplet_ridge_10s.csv` et vérifiées numériquement par rapport à leur modèle. L'instabilité des coefficients interdit toute prétention à une relation générale.

![Gains et échecs des compositions](resultats/03_reconstruction.png)

### Stress de jauge et prédiction réellement prospective

Changer l'origine arbitraire de l'énergie potentielle de +m g × 100 m sans changer le mouvement ne doit pas modifier une loi physique. Avec la famille contenant le potentiel absolu, déplacement moyen des prédictions complexes 10,83 W·nat médian en Ridge (maximum 12,53) et 0,0325 W·nat en non-linéaire (max 0,0658) sur les partitions à 10 s, face à une agencité d'ordre inférieur à quelques watts-nats. La famille sans potentiel absolu donne **0 exact** à toutes les perturbations de jauge. Ce test justifie l'exclusion d'un potentiel absolu non référencé d'une composition universelle ; ΔUg est conservé.

Pour la prospective, les 8 tests 10/30 s utilisent uniquement les bilans de l'intervalle précédent, et les descripteurs de cinétique centrée des positions antérieures sont tronqués d'un échantillon de fin pour qu'aucune dérivée ne lise l'avenir. La persistance utilise aussi seulement les valeurs de b accessibles au moment de décision (dernière observation centrée au plus t−h). Les cibles appartiennent à l'intervalle suivant ; les tests de transfert sont réservés. La famille stocks/flux invariant améliore la persistance de **13,42 % complexe et 5,85 % module** en médiane ; mais K seule l'améliore déjà de 12,01 % et 4,72 %. Le gain de la composition sur K seule n'est plus que **2,26 % et 3,98 %** (médianes des 8 tâches). En 001→002, 30 s, elle dégrade K seule de 28,48 % complexe et 46,32 % module. Les gains à 10 s entre graines 002 (+10,59/+9,61 et +12,07/+11,18 % versus K) sont des pistes conditionnelles, pas une prédiction robuste hors modèle. Pas de supériorité universelle démontrée, ni de recherche d'hyperparamètres à partir du test.

![Prospective versus persistance et énergie cinétique seule](resultats/04_prospectif.png)

### Reproductibilité et résultats négatifs

L'intégralité des 273 546 lignes de prédictions de reconstruction (20 partitions × 2 types de modèles × 9 candidats, effectifs de test variables) et 68 544 lignes prospectives est conservée en Parquet, ainsi que les descripteurs dérivés par campagne. Le vérificateur indépendant confirme également les historiques scalaires identiques et les intégrales de toutes les 65 trajectoires depuis les 45 215 échantillons bruts. Il recalcule 1 080 lignes de métriques de reconstruction et 56 de prédiction prospective depuis les tables de prédictions ; écart maximal 2,22e-16 W·nat. Les contrôles de déduplication (17/17 exacts) et d'identité de source sont archivés. Le jeu ne permet pas de conclure sur d'autres substrats, robots physiques, batteries ou matériaux réels ; les variations du simulateur sont dépendantes et aucun intervalle de confiance populationnel n'est revendiqué. La qualification sur position et cinétique ne mesure pas le coût des algorithmes. Aucun ajustement de τ, w, Aref ou Pc n'a recherché l'amélioration du résultat.

## Comparaison internationale et verdict

- [Buckingham, *On Physically Similar Systems* (1914)](https://doi.org/10.1103/PhysRev.4.345) fonde les compositions dimensionnelles. Nos ratios sont homogènes, mais ce principe ne garantit ni leur suffisance ni leur invariance de jauge. Les contre-exemples explicites limitent ces ratios.
- [Mori, *Transport, Collective Motion, and Brownian Motion* (1965)](https://doi.org/10.1143/PTP.33.423) formalise la mémoire dans des dynamiques réduites ; [Takens, *Detecting Strange Attractors in Turbulence* (1981)](https://doi.org/10.1007/BFb0091924) montre sous des hypothèses précises l'utilité des observations retardées. Ces résultats ne disent pas que les scalaires énergétiques suffisent. La non-identifiabilité que nous avons construite est cohérente avec ces connaissances : elle spécialise le problème au fonctionnel b et à la classe déclarée des historiques.
- [Seifert, *Stochastic thermodynamics, fluctuation theorems and molecular machines* (2012)](https://doi.org/10.1088/0034-4885/75/12/126001), et [Kawaguchi/Nakayama, *Fluctuation theorem for hidden entropy production* (2013)](https://doi.org/10.1103/PhysRevE.88.022147) distinguent travail, chaleur et entropie à l'échelle des trajectoires et montrent les conséquences de variables éliminées. Le contre-exemple mécanique contrôlé ne constitue pas une nouvelle loi thermodynamique ; il ne mesure pas une entropie cachée.
- [Brunton, Proctor et Kutz, *Discovering governing equations from data by sparse identification of nonlinear dynamical systems* (2016)](https://doi.org/10.1073/pnas.1517384113) fournit un cadre parcimonieux d'identification, non une garantie à un ajustement multivarié. Nous n'identifions pas une dynamique gouvernante à l'aide de notre seule Ridge ou de boosting. Le théorème de l'énergie cinétique et la non-localité de b (déjà documentée dans le Volume 2 du 30 avril 2026, §§3.4, 4.1, 5.4, 11.3, 12.1–12.2) sont les acquis à partir desquels les bornes et contre-exemples ont été construits.

**Trois conclusions substantielles :** (1) une borne analytique, dimensionnellement cohérente, du b mécanique à position seule combinant énergie cinétique moyenne et puissance résultante RMS : démontrée à partir des définitions, vérifiée sur toutes les observations admissibles, mais pas une loi matérielle indépendante ; (2) une impossibilité d'identification par les historiques scalaires d'énergie et de dissipation déclarés, mise en évidence par une famille mécaniquement cohérente de mouvements à historiques identiques et agencités différentes, y compris dans l'immersion 1D : égalité physique démontrée, différence du flux vérifiée numériquement sur 65 réalisations, pas une prétention à l'antériorité mondiale ; (3) les compositions statistiques peuvent améliorer la description et certaines prévisions, mais leurs gains et coefficients ne sont pas stables sous transfert sévère : aucune équation universelle identifiée. La distinction entre histoire scalaire et histoire directionnelle est le résultat qui ouvre la piste la plus féconde.

**Suite scientifique recommandée :** étudier les descripteurs classiques *historiques et orientés* (tensoriels, covariance des impulsions ou de la position, séquences et rotations), et les comparer à des observables de substrats distincts. L'énergie moyenne et la puissance résultante donnent une contrainte, pas l'orientation. Éprouver sur un système physique indépendant et des mécanismes de commande différents à budget identique ; garder un protocole où les variantes de trajectoires ont la même série de bilans scalaires, sans fabriquer un modèle pour confirmer b. Suspendre l'idée d'une formule universelle à base de ratios énergétiques seuls tant que les contre-exemples persistent. Réserver la lettre b à l'agencité. L'identification de nouvelles grandeurs fondamentales, le rattachement à une loi thermodynamique totale et une priorité internationale demeurent non qualifiés.

## Reproduction

```sh
python experience_direction.py --out resultats
python composition.py --parquet observations_fusionnees.parquet --windows bilans_fenetres.csv --out resultats
python verifier.py --parquet observations_fusionnees.parquet --windows bilans_fenetres.csv --out resultats
python figures.py --out resultats
```
Les deux entrées se trouvent dans les archives existantes `analyse_conjointe_campagnes_001_002.zip` et `analyse_macroscopique_agencite.zip` (membres `resultats/observations_fusionnees.parquet` et `resultats/bilans_fenetres.csv`). SHA256 : Parquet `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`, CSV `39b37f89534332877fdbf922d06d33abf7e4e40c15d0271f7acee4d0f03aab03`; archives primaires `campagne001_complete.zip` `38d3654776c232058cc9d7395fb1aab85d5bbb2ac1962471193c0ac727061a11`, `campagne002_complete.zip` `b52178a4cf8ca2f21ba89c3115fb0ba0d77c6ebb22625621ef0170e07ade6ef3`. Elles restent dans le patrimoine existant ; les fichiers dérivés nouveaux, prédictions brutes, figures, manifestes, scripts, notebook et preuves sont publiés avec ce rapport. Les versions exactes sont dans `requirements-execution.txt`. Aucun secret ni lien d'accès privé n'est publié. Le notebook a été généré et ses cinq cellules de configuration/lecture/vérification exécutées dans Python, sans noyau Jupyter distinct ; les scripts complets ont été exécutés en ligne de commande. Le CSV fusionné temporaire de toutes les anciennes colonnes n'est pas dupliqué dans GitHub ; il est régénérable à partir des deux sources vérifiées, tandis que les colonnes nouvellement dérivées sont fournies directement en Parquet.
