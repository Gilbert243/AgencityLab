# Qualification de la puissance caractéristique électromagnétique — campagne 003

Direction scientifique : Ir Gilbert BEMWIZ. Date : 2026-12-31.

## Canon et décision

Volume I, §20.3.1–20.3.3, §20.4.1–20.4.4, §30.3 : Pc est une capacité structurelle externe au signal et fixe ; pour un système actif, c'est la puissance maximale soutenable sans dégradation. La puissance nominale physiquement spécifiée est privilégiée. L'inertie généralisée n'est pas forcément la masse : inductance et capacité sont explicitement citées. Volume II, §12.1.4 (12.2–12.3) : les flux complexes multivariés sont additionnés. Les deux définitions sont conservées. La prescription scientifique du projet est de prendre une même Pc pour les coordonnées du même substrat.

Dans le modèle électrique concentré, u=(Q,i), Q=CV, i=courant commun aux deux moteurs symétriques. Ce ne sont pas les trois coordonnées spatiales d'un même vecteur. Les champs sondés E et B sont déduits dans la géométrie idéalisée ; ils ne fournissent pas une intégrale d'énergie complète du robot. La masse mécanique de 12 kg ne doit pas être transplantée ici. Le champ possède énergie et quantité de mouvement ; aucune masse au repos propre du photon n'est requise. Pour un système fermé, l'énergie EM peut contribuer à sa masse invariante ; E/c² n'est pas un paramètre inertiel de circuit.

Dans le vide, U_EM=∫(epsilon0|E|²+|B|²/mu0)/2 dV, et le flux d'énergie est donné par le vecteur de Poynting E×B/mu0. Référence : [MIT 8.07 Electromagnetism II, lecture 12](https://ocw.mit.edu/courses/8-07-electromagnetism-ii-fall-2012/2962d6094e9c671bbd3b26e4a23f5f39_MIT8_07F12_ln12.pdf). Pour ce circuit, U_EM=Q²/(2C)+2Li²/2. C=10 F, L=0.05 H par moteur. Au point de référence 1 V et 1 A, U_EM=5.05 J ; ce n'est pas une puissance maximale. Les constantes de temps locales RC=5 s et L/R0=0.0416667 s diffèrent. Le recours à une durée choisie parmi elles ne permet pas de déduire une unique Pc de l'ensemble. Ne pas additionner arbitrairement les anciens 1 W et 1.2 W.

## Pc commune, portée exacte

La source possède une limite structurelle positive de 40 W, commune à la branche des deux moteurs, au chargeur du condensateur et au chauffage. Le code du banc impose max(0,2ui)+P_chauffage+(V+R_c i_c)i_c <= 40 W. Le sous-ensemble électromagnétique (moteurs et chargeur sans chauffage) peut recevoir jusqu'à 40 W si le chauffage n'en demande pas. Cette borne est indépendante des observations et des programmes. Elle ne signifie pas que le chauffage et les moteurs peuvent simultanément disposer chacun de 40 W.

Un état stationnaire admissible des équations (hors des six scénarios, axe maintenu immobile par contrainte mécanique idéale, chauffage nul, condensateur à 6 V et sans courant, charge externe nulle) atteint la borne : T=319.8166667 K, R=1.3248 ohm, i=3.8854367 A par moteur, tension=5.1474265 V, réaction externe=-13.9875721 N. La dissipation Joule est 40 W et égale le flux thermique sortant ; les dérivées électrique, mécanique et thermique s'annulent. Vérification algébrique dans le script. Ce n'est pas un essai matériel, ni une certification thermique, ni une preuve pour les programmes et perturbations exactement exécutés.

Décision : Pc_EM=40 W **pour le contrat de puissance positive au port d'alimentation du modèle simulé**, référence nominale commune des six systèmes. Ce n'est pas une identification de la puissance bidirectionnelle maximale ni d'une puissance nominale matérielle soutenable sans dégradation : le freinage régénératif n'a pas la même limite explicite, et l'échauffement admissible réel n'est pas spécifié. Pour ces interprétations plus larges, Pc reste non qualifiée. Une source partageable constitue une capacité potentielle, pas une allocation permanente ou une garantie dans toutes les conditions.

## Recalcul sans changement de formule

Avant : b_EM = 1 beta_Q + 1.2 beta_i.
Après : b_EM = 40 (beta_Q + beta_i).
Le poids commun est appliqué aux deux composantes selon la convention multivariée fixée par le projet ; la somme n'est pas une seconde puissance d'alimentation, ni un bilan énergétique. La moyenne pondérée beta_multi=(beta_Q+beta_i)/2 est distincte du flux total ; ne pas confondre 2 Pc dans la normalisation mathématique avec 80 W disponibles. L'extensivité du volume II exige une vigilance particulière pour les coordonnées redondantes/dépendantes qui ne sont pas des systèmes indépendants.

Les coefficients dynamiques sont conservés exactement au niveau des valeurs sérialisées : b_Q nouvelle = 40 b_Q ancienne ; b_i nouvelle = (40/1.2) b_i ancienne. Les sommes hybrides UVn et UST sont actualisées. Aucune modification de tau, w, E0, CRM, trajectoires, ni de Pc mécanique/thermique. Les deux durées locales restent les références préfixées du protocole, pas un temps propre EM global démontré. L'échantillonnage 0.1 s ne résout pas entièrement L/R0. La qualification temporelle reste ouverte.

## Reproductibilité et conséquences

Les six séries historiques compressées sont relues avec leurs SHA-256 vérifiés contre le manifeste gelé, 25 206 lignes au total dont 24 912 à mémoire complète. Vérifications de l'addition complexe originale, conservation du repos initial et reconstruction des deux agrégats hybrides. Pas de simulation physique supplémentaire ni de CRM réexécuté : repondération algébrique suffisante puisque Pc est un facteur multiplicatif. Les fichiers complets corrigés sont régénérables sans dupliquer les séries historiques :

    python calcul_pc_em.py

Le script écrit les six séries corrigées, leur synthèse et leurs empreintes dans resultats/. Ici, seule la synthèse et le manifeste sont versionnés avec le script ; les séries complètes restent reproductibles depuis le dossier contrat-fixe. Source gelée : commit 50b7a1e64f87fb8face8c7bd7caff311e7d925ad. Les valeurs non EM restent disponibles dans les séries originales.

Les anciens rapports sont historiques et ne doivent plus servir pour les amplitudes EM absolues sous ce contrat. Les verdicts précédents C1/C3 ne sont pas requalifiés globalement ici : C1 nécessite de recroiser les grandeurs physiques, C3 au départ stationnaire conserve b=0, C2 purement thermique est inchangé. Une réévaluation des relations quantitatives est indispensable avant toute revendication. Aucune originalité mondiale revendiquée.
