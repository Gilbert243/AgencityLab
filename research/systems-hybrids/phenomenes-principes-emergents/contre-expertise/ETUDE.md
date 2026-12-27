# PE-CE-01 — Atteignabilité dynamique du verrouillage statique d'un matériau actif

Direction scientifique : Ir Gilbert BEMWIZ, 27 décembre 2026. Observation publiée, modèle jouet démontré et testé ; relation de stabilité exactement classique. Pas de découverte revendiquée.

## Continuité
Matrice des 65 fiches et verdict historique au commit 1c1e61c41a0a84355a7e0ba1eb0054139105bf86 effectivement lus. Le phénomène étudié ici ne constitue pas une fiche distincte de cette matrice, malgré les territoires voisins matière active et mécanique. P1, P2 et F15/F21/F25 demeurent clôturés comme classiques. Q-CARB et Q-IF restent conditionnels à des données spécifiques. Lobi, clôture BDF : B3, D, F restent candidats mathématiques spécialisés sans priorité mondiale établie ; C02 adaptatif réfuté. Pas de réouverture.
Autres pistes présélectionnées puis écartées après consultation documentaire : transitions de phase non réciproques (Fruchart et al. Nature 2021, DOI 10.1038/s41586-021-03375-9), refroidissement anormal Mpemba (Kumar & Bechhoefer, Nature 2020 DOI 10.1038/s41586-020-2560-x) ; aucun différentiel identifié.

## Phénomène réel et antériorité
Binysh, Baardink, Veenstra, Coulais & Souslov, *More is Less in Unpercolated Active Solids*, PRX 16, 021012 (13 avril 2026), [DOI](https://doi.org/10.1103/flhb-kjyd), [texte arXiv v2](https://arxiv.org/html/2504.18362v2). Fig.1, eq.1, §IV.2 et §IX-X lus. Un métamatériau robotique sous-percolé réagit de manière contre-intuitive : à gain actif local croissant, le module macroscopique impair atteint un pic puis décroît, avec rigidification concomitante. Des déformations non-affines locales verrouillent les cellules actives ; dans le réseau étudié, le module impair tend vers zéro en raison de la sous-percolation. Ils supposent un équilibre de forces dans l'analyse statique mais étudient aussi des modes vibratoires actifs. Acquisition angulaire 100 Hz, communication entre voisins, actionneurs et contrôleurs électroniques, saturation ; mesure après 2 s d'attente par palier. Aucun paramètre dynamique de ce dispositif n'a été calibré ici. Scheibner et al., *Odd elasticity*, 2020, [DOI](https://doi.org/10.1038/s41567-020-0795-y), et Chen, Li, Scheibner, Vitelli & Huang, *Realization of active metamaterials with odd micropolar elasticity*, 2021, [DOI](https://doi.org/10.1038/s41467-021-26034-z), introduisent réponse active antisymétrique et réglage de phase à fréquence finie.

Question étroite : peut-on toujours atteindre le régime de verrouillage quasi-statique à gain élevé avec interface active de bande passante finie ? Critère de réussite minimal : frontière exacte distinguant équilibre formel et convergence, contre-exemple à extrapolation naïve. Abandon de prétention à nouveauté dès qu'une réduction classique absorbante est identifiée. Coût limité à analyse et calculs synthétiques.

## Contrat et démonstration
Module mécanique idéal 2D, déplacement imposé x, déplacement interne q en m, ressort k>0 N/m, friction ζ>0 N·s/m, force active f en N, constante de temps τ>0 s, gain g≥0 N/m, J rotation de π/2. Modèle de filtre causal de premier ordre, pas délai pur ni réseau original. Dans ce contrat suramorti, l'inertie physique est négligée :
```math
\zeta\dot q=k(x-q)+f,\qquad \tau\dot f=-f+gJq.
```
h=g/k, ρ=kτ/ζ, temps adimensionné u=tk/ζ. À l'équilibre q=(I+hJ)x/(1+h²), force au bord F=k(x−q). Ainsi
```math
K_{\mathrm{eff}}=k[h^2I-hJ]/(1+h^2).
```
Module impair absolu O(h)=kh/(1+h²), pic k/2 en h=1, décroissance k/h à fort gain ; partie paire k h²/(1+h²) croissante. Cette forme illustre le mécanisme publié, sans prédire la géométrie du réseau. Stabilité à x fixé : les modes chiraux satisfont (s+1)(ρs+1)=±ih ; le polynôme caractéristique réel est
```math
p(s)=\rho^2 s^4+2\rho(1+\rho)s^3+[(1+\rho)^2+2\rho]s^2+2(1+\rho)s+1+h^2.
```
Coefficients positifs, seconde condition de Hurwitz satisfaite ; dernière condition proportionnelle à (1+ρ)²−ρh² (facteur positif 4ρ(1+ρ)²). Convergence exponentielle si et seulement si
```math
h < H(\rho)=(1+\rho)/\sqrt\rho.
```
À égalité : racines imaginaires pures de fréquence adimensionnée 1/√ρ, donc pas convergence exponentielle. Au-delà : perturbation générique croissante, pas de prédiction de cycle limite (saturation hors modèle).

Contre-exemple : actionnement instantané τ=0, même K_eff, taux réel −k/ζ et stabilité quel que soit h. Avec h>2, filtre à ρ intermédiaire instable alors que filtre très rapide ou très lent stable. Le mode lent tend vers taux réel 0 négatif lorsque ρ→∞ à h fixé : la stabilité ne garantit pas une réponse rapide.

Sur branche post-pic h≥1, infimum non atteint, à ρ fixé et stabilité stricte :
```math
\inf_{1\le h<H(\rho)}O(h)/O(1)=2H(\rho)/(1+H(\rho)^2).
```
À ρ=1, H=2 : impossible de réduire le module impair à ≤80% du pic par augmentation de h sans perdre stabilité stricte. Pour atteindre O(h)/O(1)≤δ, h≥(1+√(1−δ²))/δ ; faisable avec stabilité stricte ssi H supérieur à ce seuil. Pour δ=0,1 (suppression 90%), h_min≈19,949874 et ρ<0,002525285 ou ρ>395,994962. Le régime lent n'a pas de garantie de délai.

## Contre-expertise : réduction exacte à la dynamique classique des rotors
Éliminer f donne sans approximation :
```math
\tau\zeta\ddot q+(\zeta+\tau k)\dot q+kq-gJq=kx+\tau k\dot x.
```
Système circulatoire isotrope classique, masse effective m=τζ (pas une masse matérielle), amortissement c=ζ+τk, raideur directe k, couplage antisymétrique g. Waumans, Peirs, Reynaerts & Al-Bender, *On the dynamic stability of high-speed gas bearings: stability study and experimental validation*, 2011, [PDF §2.2 p.345](https://scad.ugent.be/journal/2011/SCAD_2011_2_2_342.pdf#page=4), donne exactement |k_ij|≤c_ii√(k_ii/m), égalité marginale pour configuration Jeffcott symétrique. Passage et formule effectivement lus. Substitution terme à terme reproduit notre frontière. Statique inspirée de Binysh et stabilité de rotor déjà connues : leur combinaison est algébrique élémentaire. Recherche ciblée non exhaustive, pas de prétention de priorité.

## Exécutions
odd_actuation.py exécuté en Python avec numpy/scipy. 101 valeurs log-espacées ρ de 0,001 à 1000, 121 ratios h/H de 0 à 2, exclusion du point marginal pour classification : 12 120 classifications par spectre de matrice 4×4, aucune divergence. Erreur max K_eff 2,22e−16. Comparaison secondaire des racines du quartique au spectre dense : différence max de partie réelle dominante 2,19e−4 (racines répétées mal conditionnées). Huit intégrations solve_ivp, rtol 1e−10, atol 1e−12, durée 50 temps adimensionnés, état initial [1,0,0.5,−0.25], x=0, force adimensionnée. ρ=1,h=1,9 : croissance −0,0253205655 ; h=2,1 : +0,0246950766 ; pentes du log-norme concordantes. h=3, ρ=0,1 ;1 ;10 : taux −0,187525 ;+0,224745 ;−0,0187525. Confirmé numériquement : intervalle instable entre régimes stables. Reproduction : python odd_actuation.py. Résultats joints odd_actuation_results.json. Pas de mesure matérielle.

## Qualification
Prédiction falsifiable pour module filtré et calibré : franchir gain critique entraîne perte de convergence malgré K_eff statique régulière. Une autre dynamique, p.ex. délai pur, change la frontière. Pas modèle du réseau sous-percolé ; application réelle requiert matrice dynamique, paramètres d'actionnement et communication, mesure des temps et frottements, saturation, bruit et inertie, comparaison aux modèles dynamiques complets. Coûts électriques, matériels, calorifiques, interfaces et temps de préparation non mesurés. Aucune dépense.
Validité : démontré sous contrat. Originalité : 0–1, transposition connue et conséquence élémentaire. Portée : exacte pour jouet, limitée pour matériau complet. Utilité : contre-exemple aux extrapolations statiques et outil pédagogique. Robustesse : conditionnelle au filtre. Reproductibilité : code et sortie.
Avant : disparition du module impair connue, critère circulatoire connu. Après : mise en correspondance exacte et conséquence de suppression limitée. Sans : aucun savoir fondamental inédit ne serait perdu, uniquement cette transposition interne. Décision : archiver revendication, garder contrôle négatif. Réouvrir uniquement avec dynamique de réseau réaliste identifiée et prédiction non absorbée par les méthodes classiques. Aucune prépublication.
