# Rotation hors équilibre apparemment réversible : aliasing et exposition intégrée

Direction scientifique : Ir Gilbert BEMWIZ, 27 décembre 2026. Statut : phénomène expérimental documenté ; démonstrations et tests de modèle réalisés ; originalité internationale non qualifiée. Décision : consolider comme diagnostic de modèle, sans prépublication de découverte.

## Phénomènes et antériorités

- Roichman, Sun, Stolarski & Grier, *Influence of Nonconservative Optical Forces on the Dynamics of Optically Trapped Colloidal Spheres: The Fountain of Probability*, PRL (2008), [DOI](https://doi.org/10.1103/PhysRevLett.101.128301), et Sun, Lin, Darby, Grosberg & Grier, *Brownian vortexes*, PRE (2009), [DOI](https://doi.org/10.1103/PhysRevE.80.010401). Abstracts et passage sur le courant de Fokker–Planck lus : les fluctuations thermiques en piège optique et forces non conservatives entretiennent des courants stationnaires, dont le sens peut même changer avec température ou puissance. Notre modèle n'est pas une reproduction du vortex toroïdal 3D.
- Volpe & Petrov, *Torque Detection using Brownian Fluctuations*, PRL (2006), [DOI](https://doi.org/10.1103/PhysRevLett.97.210603), première page et abstract lus : détection expérimentale d'un couple sur une particule en piège harmonique via auto/cross-corrélations. La force linéaire rotationnelle et la friction y sont explicites.
- Seara, Machta & Murrell, *Irreversibility in dynamical phases and transitions*, Nat Commun (2021), [DOI](https://doi.org/10.1038/s41467-020-20281-2), [arXiv](https://arxiv.org/abs/1911.10696). Sections II/III.A et annexe C (éq. C1) : modèle OU 2D rotationnel et EPR exact identiques à notre contrat (D normalisé à 1) ; diagnostic spectral de l'irréversibilité. Ne pas revendiquer leur modèle ni leur EPR.
- Yue, Thunberg, Ljung, Yuan & Goncalves, *System Aliasing in Dynamic Network Reconstruction: Issues on Low Sampling Frequencies*, IEEE TAC (2021), [DOI](https://doi.org/10.1109/TAC.2020.3042487), [arXiv](https://arxiv.org/abs/1605.08590), abstracts : non-unicité du logarithme matriciel ; non-identifiabilité du continu malgré une identification exacte du discret.
- Cisneros, Fakhri & Horowitz, *Dissipative timescales from coarse-graining irreversibility*, J Stat Mech (2023), [DOI](https://doi.org/10.1088/1742-5468/acdce6), abstract et passages p. 4,6,11,15 : coarse graining temporel réduit l'irréversibilité observable et diagnostic de temps dissipatif dans un modèle de sauts markoviens. Ghosal & Bisker (2022), [texte](https://pmc.ncbi.nlm.nih.gov/articles/PMC7613705/), abstract : borne inférieure de dissipation par observation partielle et résolution limitée dans un modèle des oscillations de faisceau ciliaire.
- Wong & Halvorsen, *The effect of integration time on fluctuation measurements: calibrating an optical trap in the presence of motion blur*, Opt Express (2006), [DOI](https://doi.org/10.1364/OE.14.012517), abstract et [laboratoire](https://www.wonglab.tch.harvard.edu/optical-studies) lus : correction du flou de mouvement par intégration temporelle, testée par simulations et expérience. Le laboratoire présente aussi IMSA, mesure spectrale au-delà de Nyquist par modulation de lumière. L'usage informationnel du flou n'est donc pas nouveau.
- Autres phénomènes examinés sans approfondissement : Scheibner et al., *Odd elasticity*, Nat Phys (2020), [DOI](https://doi.org/10.1038/s41567-020-0795-y), abstract : élasticité non réciproque active donnant un travail non nul sur cycle quasi-statique. *Coherent oscillations of a levitated birefringent microsphere in vacuum driven by nonconservative rotation-translation coupling* (2020), [texte](https://pmc.ncbi.nlm.nih.gov/articles/PMC7269642/), abstract et introduction : oscillations spontanées cohérentes par couplage non conservatif rotation–translation et diminution de l'amortissement. Le phénomène interdisciplinaire est attesté, non une nouvelle loi.

Non-redondance : commit [1c1e61c](https://github.com/Gilbert243/AgencityLab/commit/1c1e61c41a0a84355a7e0ba1eb0054139105bf86), matrice 65 fiches et P2 lus. P1 traite de mémoire scalaire linéaire ; P2 d'un capteur binaire retardé ; F24/M7 de l'observabilité en général. Aucun de leurs résultats classiques n'est rouvert. Recherche par termes « entropy production aliasing », « stroboscopic irreversibility », « system aliasing », « motion blur rotational Brownian », « torque detection cross-correlation », « finite sampling entropy production ». Consultation ciblée, non exhaustive.

## Contrat

X_t ∈ R² stationnaire, deux positions paires par renversement temporel ; a>0, ω∈R (s⁻¹), D>0 (m²/s), J=[[0,-1],[1,0]], W brownien plan :
dX=(-aI+ωJ)X dt+√(2D)dW.
Particule overdamped en bain isotherme de mobilité scalaire μ : force conservative −(a/μ)X et force externe non conservative (ω/μ)JX, D=μ k_BT. Exclure champs de Lorentz et autres parités de réversion. Posons s=D/a (m²), covariance stationnaire sI ; courant stationnaire j(x)=ωJx p(x). EPR (en k_B/s) σ=∫||j||²/(D p)dx=2ω²/a ; chaleur moyenne dissipée k_BT σ dans ce contrat. Ce résultat est connu (Seara et al.). L'appareillage, le contrôle et la production de force sont hors bilan. Les grandes fréquences doivent respecter temps inertiel τ_m=mμ, validité overdamped ; il ne s'agit pas d'un système matériel de dissipation arbitrairement grande.

## Proposition 1 : tout calendrier ponctuel fini fixé a des quasi-alias énergétiques

Pour tout calendrier fixé et fini t_0<···<t_m et tout ε,M>0, il existe ω tel que σ(ω)>M et D_KL(P_ω||P_0)<ε, où P_ω est la loi de (X_t0,...,X_tm). Pour un pas h>0, transition N(ρR(ωh)x, s(1−ρ²)I) avec ρ=exp(−ah), R rotation. Règle en chaîne du KL et E||X||²=2s donnent :

D_KL(P_ω||P_0)=Σ_i 2ρ_i²(1−cos(ωh_i))/(1−ρ_i²), h_i=t_i−t_(i−1).

Grille régulière : ω=2πq/h pour q entier donne identité exacte des lois. Calendrier quelconque : poser ω=2πq/h_1, appliquer approximation simultanée de Dirichlet aux rapports h_i/h_1. Le principe des tiroirs appliqué aux N^(m−1)+1 points qα modulo 1, q=0,...,N^(m−1), répartis en N^(m−1) cubes d'arête 1/N, donne q>0, q≤N^(m−1), de distance entière ≤1/N dans toutes les coordonnées. Si q restent bornés quand N→∞, un q récurrent est une période exacte commune et ses multiples arbitrairement grands conviennent. Sinon prendre sous-suite q→∞. Toutes les phases ωh_i tendent à 0 modulo 2π, donc KL→0 pendant que σ→∞. Pour m=1 utiliser la grille exacte. Pinsker TV≤√(KL/2) interdit une distinction uniforme. Pour n répétitions indépendantes fixées KL est multipliée par n ; même argument. Toute procédure qui renvoie une limite supérieure finie ≤B avec probabilité non négligeable au passif peut être trompée avec probabilité arbitrairement proche sous un modèle σ>B. Le théorème ne vise ni calendrier aléatoire continu ni adaptatif, ni un modèle matériellement borné.

KL entre trajectoire observée régulière et sa renversée (par seconde) :

σ_obs(h)=4ρ² sin²(ωh)/(h(1−ρ²)).

En effet le noyau renversé est ρR(−ωh). La limite h→0 est σ. Contre-exemple : ωh=π donne σ_obs=0 mais autocorrélation négative, donc P_ω≠P_0. Réversibilité apparente et équivalence au modèle passif diffèrent. Si h_2/h_1 est irrationnel, deux noyaux exacts déterminent ω car (ω−ω')h_i∈2πZ implique ω=ω'. Cette identifiabilité exacte n'est pas robuste à précision finie.

## Proposition 2 : une exposition connue restaure une borne supérieure conditionnelle

Y_h=h⁻¹∫_0^h X_1(t)dt, h>0, variance V_h dérivée de l'autocovariance s exp(−a|t|)cos(ωt). Poser z=a−iω.

V_h=(2s/h²) Re[h/z−(1−exp(−zh))/z²]
≤(2s/h²)(ha+1+exp(−ah))/(a²+ω²).

Égalité par intégration de (h−t)exp(−zt) ; inégalité par Re(h/z)=ha/(a²+ω²) et |1−exp(−zh)|≤1+exp(−ah). L'enveloppe décroît vers 0. À ω=0, expression exactement classique de Wong–Halvorsen. Une borne inférieure strictement positive V_min sur variance d'exposition, a,s,h calibrés, fournit :

ω²≤2s(ha+1+exp(−ah))/(h²V_min)−a² ;
σ≤(2/a)[2s(ha+1+exp(−ah))/(h²V_min)−a²].

RHS négatif signale incompatibilité des hypothèses ; V_min=0 ne fournit pas de borne finie. Pour N moyennes gaussiennes indépendantes de moyenne nulle connue, N v_hat/V_h suit χ²_N ; borne de confiance inférieure 1−δ : N v_hat/χ²_(N,1−δ). En présence de bruit de lecture additif connu et indépendant, soustraire sa variance de la borne totale ; si trames corrélées, ne pas supposer N degrés de liberté. Mesure intégrée n'est pas ponctuelle et capture une information différente, pas nécessairement une hausse de cadence. Le résultat n'est pas universel ; ajustement complet des moments et spectres est concurrent direct.

## Exécutions et résultats

Programme : rotation_measurement.py. Sortie brute : rotation_measurement.json. Commande : python rotation_measurement.py > rotation_measurement.json. Python 3.12.16, NumPy 2.3.5 et SciPy 1.17.0, graine maître 20261227, autres graines définies dans script ; aucune donnée physique nouvelle.
- 1 000 modèles pseudo-aléatoires : KL vers P_0 par formule et KL gaussien de covariance jointe 4D, erreur maximale 1,14e−13 ; 1 000 KL vers P_(−ω), erreur max 1,25e−12.
- 200 quadratures SciPy indépendantes de la formule fermée, écart max 2,22e−15 en unités de variance ; 10 000 paramètres log-uniformes (0.01,100) chacun pour a,D,h,|ω| : aucune violation de l'enveloppe, max V_h/enveloppe≈0,999999.
- 8 ensembles de 8 192 trajectoires indépendantes (65 536 réalisations), départ stationnaire, transitions OU exactes, intégration trapézoïdale à 256 et 1024 sous-pas de h=.25, quatre ω∈{0,2π,10π,58π}. Écart max variance simulée/théorique 1,282 erreurs standard empiriques. Ce contrôle simule le modèle, non une observation physique.

Exemple (a=1 s⁻¹, D=1 unité de longueur²/s, h_i=1 s et √2 s) : choisir p,q tels que p²−2q²=±1, ω=2πq. Calcul stable de phase résiduelle 2π(2q²−p²)/(p+√2q).
| q | σ continue (s⁻¹) | KL calendrier deux pas (nats) | Variance intégrée h=.25 s |
|---:|---:|---:|---:|
|1|78,957|0,23346|0,757986|
|29|66 402,698|0,000368536|0,00119644|
|408|13 143 470,616|0,00000186224|0,00000229443|
|2378|446 491 744,112|0,0000000548195|0,000000290808|
Le passif a σ=0, KL=0, variance intégrée 0,9216251. Valeurs extrêmes non calibrées physiquement : illustrations mathématiques uniquement. Pour ω=π au pas 1, σ_obs=0 (résidu flottant 9,39e−33), σ=19,7392 s⁻¹, KL vers passif=0,626071 nat.

## Qualification

Validité : deux énoncés démontrés sous hypothèses. Tests numériques corroborent les expressions, non propriété universelle. Phénomène expérimental de rotation entretenue par forces non conservatives attesté ; prédiction aliasing et borne par exposition non mesurées par le projet. Aucune variable d'agencité n'est nécessaire.

Falsification possible : piège 2D calibré, force rotationnelle contrôlée, amortissement isotrope, choisir ω fini dans régime overdamped et cadence stroboscopique égale à la période ; mesurer covariances et dissipation via référence indépendante (détection rapide des corrélations, étalonnage de force). Maintenir cadence et choisir exposition h>0, comparer variance à formule et borne. Prévoir contrôle sans couple, bruit/exposition, écarts anisotropes, calibration de μ,T,a. Une violation après contrôles réfute le contrat ; la borne seule satisfaite n'identifie pas le mécanisme. Aucune expérience physique autorisée ou réalisée.

Coûts : aucune économie globale démontrée. Temps d'exposition, instrument, photophysique, calibrations, bruit, stockage, source de force, et acquisition de référence rapide entrent dans budget. Inertie limite matériellement ω ; limites mathématiques ne sont pas divergences physiques à paramètres fixes.

Originalité : modèle et EPR exactement connus (Seara et al.), aliasing de matrices exponentielles classique, bornes inférieures de dissipation sous coarse graining classiques, intégration de mesure et usage métrologique connus. Composition explicite « incommensurable mais non robuste en KL, borne supérieure conditionnelle par flou » dérivée et vérifiée ici ; aucune lacune internationale substantielle établie. Antériorités proches et élémentarité imposent de refuser toute revendication de découverte sans preuve d'un différentiel substantiel.

Avant : vortex brownien et rotation OU, méthode de détection de couple, théorèmes d'aliasing, estimation de dissipation par coarse graining, correction de flou accessibles. Après : cas réduit explicite où aucun calendrier ponctuel fini fixé ne garantit une borne supérieure robuste, borne restaurée par mesure intégrée sous contrat calibré, tests reproductibles. Sans ce dossier, le monde ne perdrait aucune connaissance démontrée inaccessible aux méthodes internationales. Valeur interne : ne pas confondre observation réversible, faible consommation et absence de mécanisme actif. Décision : consolider comme diagnostic non qualifié quant à l'originalité ; suspendre étude coûteuse et prépublication à moins d'identifier une classe physique où l'approche est indispensable et surpasse les meilleures méthodes existantes.
