# Investigation indépendante : la flèche agencitique peut-elle caractériser l'irréversibilité physique ?

Direction scientifique : Ir Gilbert BEMWIZ — 1 janvier 2027. Travail computationnel, pas expérience matérielle. Aucune modification du formalisme ou de ses paramètres.

## Génération intellectuelle et sources méthodologiques

Le référentiel de départ a été retrouvé à l'identique dans la branche scientifique `research/structuration-dynamique`, HEAD vérifié `9791de605b17c44c3c21f2aa06473b8f326c7ce1` : [programme](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique), [référentiel méthodologique](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/01-REFERENTIEL-METHODOLOGIQUE.md), [démarches](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/02-DEMARCHES-INTELLECTUELLES/REGISTRE.md), [soupçons](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/03-SOUPCONS-SCIENTIFIQUES/REGISTRE.md), [stratégies](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/04-STRATEGIES-DE-DECOUVERTE/REGISTRE.md), [phénomènes](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/05-CORPUS-DE-PHENOMENES/REGISTRE.md), [composition des recherches](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/07-COMPOSITION-DES-RECHERCHES/SEANCES.md). Les modules historiques sont des opérations et non des autorités.

- Newton D01 : rapprochement d'une orbite fermée, d'un oscillateur entretenu (F20) et de la flèche des processus thermodynamiques ; mécanismes différents, mêmes invariances possibles.
- Einstein D04 : réexaminer la prémisse selon laquelle une dissymétrie temporelle d'une grandeur fondée sur l'histoire est nécessairement physique.
- Prigogine D08, Noether D11, Curie D16, Landauer/Bennett D17, Onsager D26 : localiser la cause de la dissymétrie, dissocier conservation, symétrie de trajectoire, irréversibilité logique d'un traitement et production d'entropie.
- S03 (indiscernabilité à un niveau), S10/S14 (composition de descriptions), S26 (cycle, histoire et réversibilité), S28 (relations entre organisation et dissipation). Les soupçons ne sont pas imposés comme hypothèses vraies.
- ST01 (remise en question), ST03 (unification), ST04 (composition), ST08 (limites), ST10 (construction), ST13 (indiscernables contrôlés), ST18 (cartographie des invariants). Le phénomène F05 (effacement) est un rappel de la nécessité de définir frontière et information ; F06 (mémoire de cycles) motive la question de l'histoire ; F20 motive physiquement la paire libre/entretenue.

**Question** : la non-invariance de b sous inversion du temps, déjà signalée au volume avancé §5.4, pourrait-elle fournir un pont quantitatif positif entre l'agencité mécanique et la dissipation ? Au lieu de réajuster la théorie, composer les lois de Newton, les symétries et un bilan thermodynamique et rechercher une expérience discriminante. Dans une vraie relation universelle entre la dissymétrie des modules et l'irréversibilité, une flèche non nulle ne devrait pas apparaître dans un cycle Hamiltonien parfaitement réversible ; une flèche nulle ne devrait pas coexister avec une dissipation positive. Si les deux implications échouent, ne pas interpréter cette flèche comme un thermomètre d'irréversibilité. Le critère est délibérément étroit : aucune revendication sur les autres compositions possibles ou l'agencité thermodynamique.

## Maturation et expérience de pensée

Prenons le potentiel central harmonique $U(q)=m\omega^2\|q\|^2/2$ avec deux coordonnées spatiales. Les solutions exactes $q(t)=(a\cos\omega t,c\sin\omega t)$ vérifient $m\ddot q=-m\omega^2 q$ et $E=m\omega^2(a^2+c^2)/2$, constante. Fixer E et faire varier le rapport c/a permet de changer la forme et la distribution temporelle des vitesses sans modifier E ni le Hamiltonien. L'énergie cinétique et potentielle se redistribuent mais il n'existe ni frottement, ni chaleur transférée, ni réservoir ; la dynamique est réversible et sans production dissipative d'entropie. La transformation de renversement change le signe de la vitesse ; la même position instantanée est revisitée. Le calcul opérationnel de b est inchangé (fenêtre 2,5 s, τ=1 s, Aref=1 m, Pc=6 W).

Comparons à un instant de phase identique deux histoires, celle qui précède t dans la trajectoire et celle qui précède son image dans la trajectoire **effectivement inversée**. Définissons

```text
A_mod = sqrt( moyenne sur un cycle de ( |b_F(t)| − |b_R(Tobs−t)| )² ).
```

Le symbole A_mod désigne uniquement ce diagnostic, pas une nouvelle grandeur fondamentale de la théorie et pas l'ancienne accélération. Il est insensible à une convention de conjugaison ou de signe du flux. Le test utilise a posteriori la série renversée ; il n'est pas un prédicteur causal en ligne. Un échantillonnage régulier et la comparaison loin des extrémités éliminent les stencils unilatéraux. Les positions analytiques sont arrondies à une grille décimale 10⁻¹⁴ m avant le calcul vectoriel stabilisé.

Sur une orbite circulaire, les décalages temporels sont des rotations spatiales et le renversement peut être obtenu par une réflexion globale, transformation sous laquelle les produits scalaires, normes et CRM vectorielles restent invariants. Par conséquent le module de b est constant et A_mod est exactement zéro pour la géométrie analytique (sous réserve de fenêtres complètes, paramètres fixes). Sur une ellipse, les vitesses et puissances cyclent et la fenêtre privilégie un ordre temporel ; l'argument circulaire ne s'applique plus. L'écart est testé et non présupposé.

## Résultat 1 — Même Hamiltonien et énergie, flèches différentes malgré zéro dissipation

80 conditions effectivement exécutées : 4 périodes (2,5/4/5/10 s), 5 rapports c/a (0/0,1/0,3/0,6/1), 4 pas (0,1/0,05/0,025/0,0125 s). Toutes à m=12 kg et E=12 J. Conservation analytique d'E ; résidu des valeurs numériques au plus 8,88×10⁻¹⁵ J. Travail résultant net en un cycle, quadrature à pas régulier sur un nombre entier de périodes : au plus 8,53×10⁻¹⁵ J. Entropie dissipative exactement nulle dans le modèle Hamiltonien idéal, indépendamment de ces résidus numériques.

Cas période 4 s, pas 0,0125 s :

| c/a | E (J) | production d'entropie dissipative (J/K) | A_mod (W·nat) |
|---:|---:|---:|---:|
| 0 | 12 | 0 | 0,413846 |
| 0,1 | 12 | 0 | 0,405424 |
| 0,3 | 12 | 0 | 0,343108 |
| 0,6 | 12 | 0 | 0,186841 |
| 1 | 12 | 0 | 1,64×10⁻¹⁵ |

Le maximum ponctuel de l'écart des modules pour le premier cas est 0,588013 W·nat. Pour c/a=0, T=4 s, le RMS reste 0,356…0,414 sur les quatre grilles ; il ne s'agit pas seulement d'un effet de la résolution. En revanche période 5 s et 10 s, la décroissance avec le pas invite à ne pas interpréter les petites différences comme des asymétries continues ; à 2,5 s tous les écarts sont au plancher numérique, résultat négatif conservé. Cette variation est cohérente avec la nature temporelle de la fenêtre. Les 80 résultats sont disponibles et aucune période n'a été éliminée du tableau brut. Même sur les ellipses, la moyenne signée sur un cycle de la différence des modules est quasi nulle : la mesure positive testée est le RMS, pas une dérivée d'entropie ni un bilan net d'agencité.

## Résultat 2 — Dissipation positive avec module invariant au renversement

Pour une orbite circulaire de même classe, ajouter un amortissement visqueux $-\gamma v$ et une force externe tangentielle $+\gamma v$ compensée exactement. Le bilan de la mécanique est inchangé ; l'actionneur idéal apporte $W=\gamma\int\|v\|^2dt$ et le milieu à température constante $T_0=293{,}15\,\mathrm{K}$ reçoit $Q=W$. Le modèle isotherme donne une production d'entropie du milieu $Q/T_0>0$ dès que γ>0, avec cycle de l'état mécanique fermé. La frontière comprend l'actionneur comme source idéale de travail ; aucun coût supplémentaire de fabrication, capteurs ou calcul n'est évalué. Ce n'est pas un modèle d'agencité thermique du milieu.

18 conditions effectivement exécutées : E=18/24 J, trois pas et γ=0/1/5 kg/s. À E=24 J, période 4 s, pas 0,0125 s :

| γ (kg/s) | W = Q (J/cycle) | Q/T0 (J/K/cycle) | moyenne abs(b) (W·nat) | A_mod (W·nat) |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0,633587 | 1,51×10⁻¹⁵ |
| 1 | 8 | 0,027290 | 0,633587 | 1,51×10⁻¹⁵ |
| 5 | 40 | 0,136449 | 0,633587 | 1,51×10⁻¹⁵ |

La mécanique et donc b calculé depuis la position sont identiques par construction ; l'entropie ne l'est pas. La circularité entraîne l'absence du diagnostic de renversement, ici avec b **non nul**, ce qui exclut une explication par le simple cas de repos. Cette réalisation complète le contre-exemple à trajectoire identique et dissipation variable de l'étude 02 en ciblant spécifiquement la flèche du module dans une orbite fermée, et ne se présente pas comme une découverte indépendante de l'identifiabilité par position.

![Deux flèches non équivalentes](resultats/fleche_entropie.png)

**Portée précise du résultat négatif** : A_mod>0 n'est ni nécessaire ni suffisant pour une production dissipative positive. Toute borne universelle $\Delta S_{irr}\ge f(A_{mod})$ strictement positive dès que A_mod>0, ou $A_{mod}\ge g(\Delta S_{irr})$ strictement positive dès que l'entropie dissipative>0, est incompatible avec ces contrats mécaniques et cette construction. En revanche une fonction incluant d'autres observables (par ex. flux thermique réel) peut naturellement lever l'indétermination. Le résultat n'invalide pas la théorie multi-substrats, ni un indicateur statistique d'irréversibilité qui emploierait une définition différente de la transformation de trajectoires.

## Convergence indépendante — identité de réciprocité aux frontières

En parallèle, nous avons dérivé une réparation conceptuelle : localiser la dissymétrie dans la représentation temporelle plutôt que lui attribuer arbitrairement une dissipation. Pour deux fenêtres alignées de n points échantillonnés à pas h, soient x et y les positions centrées tardive et ancienne respectivement, et vx/vy les dérivées centrées. Pour le calcul inversé, les blocs sont échangés et les vitesses changent de signe. Alors, avec écart-types au sens de la norme euclidienne centrée et S récupéré par les quantités finales (cf. étude 03),

```text
S_F = (e+d_F)exp(−Re(β_F exp(−iΘ_F)))−e
S_R = (e+d_R)exp(−Re(β_R exp(−iΘ_R)))−e
S_F sinΘ_F σ_x σ_vy − S_R sinΘ_R σ_y σ_vx
  = ( x[n−1]·y[n] + x[n]·y[n−1] − x[0]·y[−1] − x[−1]·y[0] )/(2hn).
```

Les points hors fenêtre sont centrés par les mêmes moyennes que leurs blocs, non par de nouvelles moyennes. Le membre gauche est la somme des covariances croisées, car O_F=cov(x,vy)/(σ_xσ_vy), O_R=−cov(y,vx)/(σ_yσ_vx). L'identité découle de la somme télescopique de (x_i\cdot(y_{i+1}-y_{i-1}) + (x_{i+1}-x_{i-1})\cdot y_i), qui laisse uniquement les quatre termes de frontière. Dans la limite continue, c'est le terme ([x\cdot y]_0^w/w) de l'intégration par parties. Le d utilisé provient de la composition Kc et PΔ de l'étude 02, et le script vérifie son identité avec le calcul discret. Unités des deux membres : m²/s.

Si la covariance croisée Cxy est non nulle et cosΘ_F et cosΘ_R non nuls, M_F=M_R donne aussi l'identité ne contenant que les orientations et les grandeurs classiques :

```text
Cxy [ (σ_vy/σ_y) tanΘ_F − (σ_vx/σ_x) tanΘ_R ] = frontière.
```

Le premier énoncé n'exige pas cette division singulière. Le F/R compare les **mêmes blocs échangés**, donc ses instants d'évaluation ne sont pas la même phase que dans A_mod. L'identité ne prétend pas expliquer toute valeur de A_mod par le seul terme de frontière ; d_F et d_R peuvent différer et la causalité des fenêtres importe. C'est une identité classique composée avec la définition de β et Θ. Un autre agent a indépendamment trouvé une identité de sommation par parties apparentée ; retenir une seule synthèse, conserver les deux preuves et contrôles.

Vérification finale avec Kc/PΔ explicitement calculés sur 85 500 lignes synthétiques admissibles (écart maximal 3,20×10⁻¹⁸ m²/s) et 146 111 paires admissibles dans 72 trajectoires archivées des campagnes (écart maximal 1,23×10⁻¹⁶ m²/s). Vérification angle seul : 145 597 lignes archivées, écart maximal 8,78×10⁻¹³ m²/s. Les tolérances du filtre angle seul sont numériques et non une nouvelle règle du formalisme. Le script est indépendant de la preuve de l'autre agent ; le manifeste final contient les résultats du rejeu avec Kc/PΔ calculés explicitement.

## Antériorités et qualification

- [Seifert, *Entropy Production along a Stochastic Trajectory and an Integral Fluctuation Theorem*, PRL 95, 040602 (2005)](https://doi.org/10.1103/PhysRevLett.95.040602), [texte auteur](https://arxiv.org/abs/cond-mat/0503686). Définition de l'entropie le long des trajectoires stochastiques incluant le milieu, déductions sous hypothèses explicites. Notre modèle déterministe sans bruit ne cherche pas à remplacer ce formalisme.
- [Kawai, Parrondo, Van den Broeck, *Dissipation: The Phase-Space Perspective*, PRL 98, 080602 (2007)](https://doi.org/10.1103/PhysRevLett.98.080602), [texte auteur](https://arxiv.org/abs/cond-mat/0701397). La dissipation moyenne est reliée à une **divergence relative entre distributions** dans l'espace de phase sous le contrat thermodynamique de l'article, et non à un écart RMS entre deux valeurs d'un descripteur causal.
- [Roldán, Parrondo, *Estimating Dissipation from Single Stationary Trajectories*, PRL 105, 150607 (2010)](https://doi.org/10.1103/PhysRevLett.105.150607), [texte auteur](https://arxiv.org/abs/1004.2831). La dissymétrie statistique des séries stationnaires est exploitée sous forme de divergences entre lois de trajectoires. Il ne suffit pas à notre calcul de b d'être sensible à un ordre temporel pour qu'il hérite de leur interprétation. Pour une mesure d'équilibre invariante par renversement, le traitement des observables et la transformation de leur histoire doivent être cohérents ; une comparaison point à point de deux histoires distinctes n'est pas un rapport de probabilités.
- Volume avancé de l'agencité §5.4 : absence générale de parité temporelle de b déjà explicitement documentée. Nous ne découvrons pas cette asymétrie. L'expérience ci-dessus lui donne une épreuve de qualification vis-à-vis des flux dissipatifs et une limite d'interprétation physique.

**Avant** : flèche de temps du fonctionnel connue dans le volume avancé ; thermodynamique statistique possède déjà ses propres quantifications rigoureuses. **Après** : une distinction concrète et un test de falsification pour cette représentation précise, étayés par une paire de contre-exemples physiques exacts dans les modèles déclarés. **Sans le résultat** : risque d'assimilation abusivement universelle entre l'écart de module sous renversement et la dissipation ; pas de perte d'une loi fondamentale indépendante. La contribution est avant tout un résultat négatif défendable et une clarification des conditions de mesure, non une priorité internationale. Conserver cette famille et la réciprocité discrète. Ne plus chercher une loi universelle de production d'entropie à partir de cette flèche mécanique seule ; une piste de recherche sur les probabilités de trajectoires correctement transformées et des mesures thermodynamiques indépendantes reste possible, non qualifiée.

## Reproduction

Scripts et preuves dans ce dossier. `test_reversal.py` utilise le calcul stabilisé inchangé et accepte `--stable` (chemin vers `stabilisation/calcul_stable.py`), `--source` (Parquet fusionné de SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`) et `--out`. La seconde expérience `physical_balance.py --stable ... --out ...` ne requiert aucune donnée externe ; `figures.py` produit la figure à partir des CSV. Les trajectoires analytiques se régénèrent depuis les paramètres conservés ; les tables de contrôle incluent les valeurs brutes au cas de référence, les bilans par configuration et les erreurs par trajectoire. Les sorties correspondent à des exécutions computationnelles, sans prétention d'expérience de laboratoire. Aucun ajustement d'Aref, Pc, τ ou w et aucune modification du calcul original.
