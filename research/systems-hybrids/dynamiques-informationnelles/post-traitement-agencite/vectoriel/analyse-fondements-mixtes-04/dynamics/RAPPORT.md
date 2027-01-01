# Dynamique hélicoïdale : reconstruction conditionnelle d'une force et classes d'indiscernabilité agencitique

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** 1 janvier 2027. Résultat théorique spécialisé, qualification computationnelle, sans mesure matérielle ni revendication de priorité.

## Démarche et motivations

Référentiel historique **research/structuration-dynamique**, état consulté [9791de6](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique). Association motivée : D01 Newton (rapprocher mouvement circulaire mécanique et gyration électromagnétique), D02 Maxwell (relier leurs descriptions), D04 Einstein (interroger les hypothèses du mesurande), D07 Feynman (représenter autrement), D09 Faraday (variations élémentaires), D11 Noether (symétries et contraintes) ; S03 (indiscernabilité d'un niveau descriptif), S05 (structuration interne ou externe), S10 (relations entre réalisations), S11 (inversion). Stratégies ST02, ST04, ST06, ST08, ST10, ST11, ST13 et ST18 : rapprochement, composition, inversion, limites, témoin construit et conservation conditionnelle.

Les mouvements uniformes sans travail mécanique résultant offrent une difficulté nette : le théorème de l'énergie cinétique renseigne sur l'accélération tangentielle mais non la force normale, qui peut réorienter fortement le mouvement. **La question n'est pas d'ajuster b à l'énergie, mais d'établir si une information sur la force résultante transversale et la répartition de l'énergie cinétique subsiste dans les sorties agencitiques finales combinées à une seule grandeur classique.** La preuve et les expériences portent sur un modèle contrôlé, distinct des campagnes robotiques 001/002. Les 194 472 points issus de ces campagnes et le dernier rapport mixte sont acquis ; aucune raison de les recalculer pour ce contrat modélisé propre.

Le volume avancé de la théorie, chapitres 1, 4, 5 et 12, fixe les conventions de corrélation centrée, les limites, les symétries et le calcul discret. Le CRM vectoriel stabilisé utilisé ici est la convention opérationnelle des campagnes. Les paramètres théoriques ne changent pas : w=2,5 s, τ=1 s, Aref=1 m, Pc=6 W. Le signe du contraste doit provenir de Re(β exp(−iΘ)), non de |β|. Θ est structurelle, non arg(b).

Qualification internationale : le mouvement circulaire uniforme et la relation |a|=vω sont classiques (MIT, [Classical Mechanics, Uniform Circular Motion](https://www.ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-3-circular-motion/9-1-uniform-circular-motion/)). L'équation de Lorentz et l'hélice en champ magnétique uniforme sont classiques (MIT, [Electricity and Magnetism, ch. 8 §5](https://ocw.mit.edu/courses/8-02t-electricity-and-magnetism-spring-2005/90510e513af27a2dde30b890a61bbcd1_ch8magneti_field.pdf#page=14), et [Electromagnetic Field Theory, ch. 5](https://ocw.mit.edu/courses/res-6-002-electromagnetic-field-theory-a-problem-solving-approach-spring-2008/c3032bc0c615f6d752a650c45c63fed1_MITRES_6_002S08_chapter5.pdf#page=4)). L'alias de phase à retard fixe est classique ; il ne faut pas le confondre avec l'alias d'échantillonnage au temps h : C. E. Shannon, [Communication in the Presence of Noise (1949)](https://doi.org/10.1109/JRPROC.1949.232969), théorème d'échantillonnage. L'idée étudiée n'est donc pas une nouvelle force ni une nouvelle équation de Maxwell, mais un **contrat d'information exact** de la représentation mécanique agencitique dans ce régime. La comparaison discriminante est une mesure classique du déphasage à partir de l'historique positionnel lorsque l'axe transverse est connu.

## 1. Démonstration circulaire : une relation mixte exacte et ses ambiguïtés

Soit un point matériel de masse m, décrivant un cercle de rayon R à pulsation absolue ω>0 dans un référentiel inertiel donné, sans variation de vitesse. Le cas de signe opposé de la rotation s'obtient par réflexion spatiale : la corrélation vectorielle ne mesure pas la chiralité. Écrivons p(t)=R(cos ωt,sin ωt,0) dans un repère du plan. Les blocs actuels et antérieurs sont reliés par une rotation φ=ωw ; leurs versions centrées également, pour toute fenêtre non constante. Avec la rotation à 90° J2, la vitesse ancienne est ωJ2 p. Le produit scalaire entre les deux blocs centrés divisés par leurs normes vaut cos φ ; le produit scalaire avec le bloc de vitesses antérieures normalisé vaut sin φ (prendre p actuel = rotation(φ)p ancien ; le produit de rotation(φ)p avec J2p vaut |p|² sin φ). Ainsi M=cos φ, O=sin φ et leur norme vaut 1.

Dans le modèle continu K=mv²/2, P=F·v=0, la norme de la force transverse est F=m vω. D=τv/Aref. Le calcul de β livre donc les relations mixtes :

```text
exp(iΘ) = exp(i w F / sqrt(2mK))
β = log[(e + τ sqrt(2K/m)/Aref)/(e + 1)] exp(iΘ)
b = Pc β .
```

Le premier argument sans dimension est la vitesse angulaire parcourue pendant w. Le second facteur représente une grandeur sans dimension logarithmique avec la convention de nat. F concerne la norme de la résultante, et non une force de frottement ou une force moteur.

**Équivalent physique conditionnel :** avec une charge non nulle dans un champ magnétique uniforme sans champ électrique, en ignorant rayonnement, relativité et variations de masse, la force de Lorentz maintient une trajectoire circulaire ou hélicoïdale et ω=|q B|/m. Pour le cercle, exp(iΘ)=exp(i w |q| |B|/m). Cette relation ne permet pas de déduire le signe de la charge ni la direction du champ ; un oscillateur mécanique à force centrale engendre la même relation. Aucune mesure de B n'est inventée. **Ne pas utiliser pour prétendre identifier la nature du mécanisme, que la trajectoire elle-même ne distingue pas.**

Le calcul discret avec pas h et n=w/h entier a une identité exactement compatible avec l'algorithme stabilisé (indices intérieurs, 0<ωh<π, dérivées centrales). La vitesse centrée a module v_c=R sin(ωh)/h, l'accélération centrée a module a_d=4R sin²(ωh/2)/h², leur produit scalaire est nul. Kc=m v_c²/2 et Fd=m a_d. Ce ne sont **pas** nécessairement K et F continus : en particulier K continûment fixé et Kc fixé sont deux expériences distinctes.

```text
2w/h atan[h Fd/(2 sqrt(2mKc))] = ωw
exp(iΘ) = exp[i (2w/h) atan(h Fd/(2 sqrt(2mKc)))]
β = log[(e + τ sqrt(2Kc/m)/Aref)/(e+1)] exp(iΘ).
```

Dès lors, si θ0∈[0,2π) représente Θ, tout entier k admissible donne une force compatible :

```text
ω_k = (θ0+2πk)/w > 0,
F_k = sqrt(2mK) ω_k                                        (continu)
Fd_k = (2/h) sqrt(2mKc) tan(h ω_k/2), 0<ω_k h<π             (discret).
```

**Pas d'inversion globale.** Une borne préalable sur ω permettant une seule branche compatible donne l'inversion unique. La connaissance de l'histoire temporelle complète des sorties β, Θ, b n'enlève pas l'ambiguïté dans ce régime : elles sont constantes et les entiers k ont été perdus avant ces sorties. Le déroulage temporel ordinaire d'une phase continue ne récupère pas un entier de branche global inconnu. Aucun deuxième w n'est introduit pour corriger le problème. À h fixé, le nombre de branches admissibles est fini et dépend de la cadence ; le continuum ne fixe pas de plafond de force (modèle idéal, aucune affirmation sur les limites des matériaux/rayonnement).

Exemple plus fort : **rectiligne uniforme contre cercles d'un nombre entier de tours entre deux fenêtres.** Pour le rectiligne exact de vitesse uniforme non nulle, le bloc de vitesses est constant, O=0 par convention, M=1. Les cercles à ω=2πk/w donnent également M=1,O=0. En fixant la même vitesse et masse, toutes les sorties finales, leurs modules et toutes leurs intégrales sur n'importe quel horizon, K, et P=0, coïncident exactement en continu. Pourtant F vaut 0 ou une valeur non nulle arbitrairement grande dans le régime classique idéal. Les mêmes collisions existent exactement dans la convention discrète à Kc fixé (rayon ajusté, 0<ωh<π). À K continu fixé, l'égalité discrète de β n'est qu'asymptotique à h→0 à cause de v_c/v=sin(ωh)/(ωh).

**Surface nulle :** si v=Aref/τ, ou v_c=Aref/τ en discret, la valeur du logarithme est nulle. Sur ce contrat, b=β=0 pour tous les cercles quel que soit ω ; Θ structurelle est néanmoins définissable indépendamment du flux nul. L'absence du flux ne signifie pas absence de force, ni absence d'une dynamique organisée.

## 2. Extension non triviale : hélice et partage de l'énergie cinétique

Soit maintenant une hélice uniforme à rayon R>0, pulsation ω>0 et vitesse axiale V≠0, orthogonale au plan de rotation. Elle décrit des mouvements admissibles tant pour une contrainte mécanique idéale que pour une particule chargée en champ B uniforme dans le régime déjà précisé. La puissance résultante est nulle ; la vitesse totale est constante, mais l'énergie cinétique totale ne détermine pas sa partition transverse/axiale.

Dans le bloc de n positions séparées par h, soit u_j=exp(iω jh), ū leur moyenne et t_j=jh. Définissons les facteurs de dispersion connus :

```text
C_n = Σ |u_j−ū|²,         L_n = Σ (t_j−t̄)²
λ = R² C_n/(R² C_n+V² L_n).
```

λ est la fraction de **variance positionnelle centrée** portée par le plan transverse, pas une fraction d'énergie cinétique. Le bloc de position axial centré est identique dans les deux fenêtres; le bloc de vitesse axial centré s'annule, et le bloc de vitesse transverse est une rotation à 90° de celui de position. L'orthogonalité des sous-espaces annule les termes croisés. En conséquence :

```text
M = (1−λ) + λ cos φ,
O = sqrt(λ) sin φ,          φ=ωw.
```

Substitution dans les sorties finales. Le seul état cinétique classique connu est la **somme** Kc, ou K en continu :
 
```text
j = Re(β exp(−iΘ));         d = τ sqrt(2Kc/m)/Aref;
s = (e+d)exp(−j)−e;
x = 1−s cos Θ;               y = s sin Θ.
```

On obtient exactement x=λ(1−cos φ), y=√λ sin φ. Ces expressions sont des auxiliaires de démonstration ; le résultat dépend uniquement de β, Θ et Kc. Éliminer φ : y²=2x−x²/λ. Si x>0 et 2x−y²>0,

```text
λ = x²/(2x−y²)
exp(i φ) = 1−x/λ + i y/sqrt(λ).
```

Conditions : 0<λ<1 pour l'hélice non dégénérée, cos²+sin²=1 (au sens exact) et branche ω compatible avec le contrat. Pour λ=1 revenir au cas du cercle, pas diviser par 1−λ. Si x=y=0 (tours entiers entre blocs), λ n'est pas identifiable : l'absence de phase relative a complètement effacé le partage transverse/axial dans les sorties. Une paire (x,y) incompatible n'est pas corrigée artificiellement en la projetant sur le domaine.

Une fois la branche ω choisie à partir d'un intervalle préalable, la fraction d'énergie cinétique transverse est déductible à partir de la même combinaison :

```text
r = v_perp,c²/V²
  = λ/(1−λ) · (L_n/C_n) · sin²(ωh)/h²;
K_perp,c / Kc = r/(1+r);
Fd = (2m/h) sqrt[(2Kc/m) r/(1+r)] tan(ωh/2).
```

Dans la limite continue C=(intégrale sur la durée w) = w[1−sinc²(ωw/2)], où sinc(z)=sin(z)/z ; L=w³/12. Les deux sommes divisées par n→∞ ont les mêmes normalisations, donc L_n/C_n→L/C. D'où r=λ/(1−λ) × ω² L/C et F=mω sqrt[(2K/m)r/(1+r)]. Les unités sont celles de v²/V² (rapport sans dimension), K (joules), F (newtons). Cette démonstration conserve w, τ, Aref et Pc. Il ne s'agit toutefois pas d'une nouvelle grandeur indépendante : les positions dont β dépend suffisent déjà pour reconstruire l'hélice.

**Conséquence fondamentale de compression dans ce contrat :** β, Θ et un seul total classique Kc suffisent, idéalement, à obtenir un partage cinétique et une norme de force qui ne sont pas déterminés par le total Kc seul. Les coordonnées individuelles, signes, chirality, axe physique et mécanisme source restent inaccessibles. À des tours entiers, même cette suffisance est détruite : n'importe quel partage K_perp/K dans [0,1] devient invisible, tout en conservant la même sortie β, Θ, b, K et P=0 pour toute la durée. Ces résultats ne distinguent pas la structuration volontaire, la contrainte passive et l'action externe.

## 3. Expérimentations effectivement exécutées — aucune mesure matérielle

Scripts : [circular_mixed.py](circular_mixed.py), [straight_circle.py](straight_circle.py), [helix_inverse.py](helix_inverse.py), [helix_degenerate.py](helix_degenerate.py). Utilisent le code vectoriel archivé SHA256 `193026fe285cbb2e418c2758e4f4be307a4f7ce21bcb28d7cbeecd43da512688`, paramètres inchangés. Données simulées analytiquement par formules cinématiques, non intégration noire. Toutes les vérifications excluent les bords des différences centrales et respectent la disponibilité des deux blocs. Précision des entrées trigonométriques et arithmétique flottante : les égalités numériques se vérifient à tolérance, la preuve est exacte en arithmétique théorique.

- **Circularité :** 176 configurations (deux conventions de vitesse, deux sens de rotation, sept pas et branches admissibles), 110 928 évaluations intérieures. Écart maximal de β à la formule 1,61×10⁻¹³ ; de la phase mixte 7,95×10⁻¹¹ ; force discrète 1,68×10⁻⁹ N. Collisions numériques à Kc fixé : écarts β≤3,29×10⁻¹⁵, Kc≤2,84×10⁻¹⁴ J, rapport de force maximal 318,56. À h=0,0125 s, branches k=0 et k=40 : facteur 146,84 de force discrète. Pas de prétention que les énergies physiques continues de ces deux trajectoires discrètes sont égales.
- **Rectiligne et circonférences entières :** 42 configurations, 5 016 points. À h=.025 s, v_c=2,2 m/s, Kc=29,04 J : Fd=0 (droite), 66,37 ; 199,64 ; 542,27 ; 1 076,12 N (cercles). Même β≈0,279698 et Θ≈0. L'écart maximal à la formule est 2,25×10⁻¹⁴. La famille nulle Kc=6 J présente |β|≤1,36×10⁻¹⁴ et Fd jusqu'à 660,66 N. Le premier test du rectiligne utilisait un produit flottant v·t, produisant des différences infinitésimales de vitesse dont la CRM normalisée amplifiait les écarts ; la reprise utilise des décimales exactes pour représenter **vraiment** la droite (pas une modification de la chaîne).
- **Hélice inversée :** 54 cas et 6 642 observations (24 réguliers sans bruit, six tours entiers dégénérés, 24 perturbations). Erreurs P95 maximales parmi cas réguliers : fraction cinétique 1,13×10⁻¹⁰, ω 1,90×10⁻¹¹ rad/s, Fd relative 1,21×10⁻¹⁰. Les six dégénérés donnent explicitement aucune inférence. Exemple à h=.025, ω=.8 rad/s et v_perp,c=2,2 m/s : V=.2/1/2,2 m/s donne les fractions .991803/.828767/.5 ; la force Fd=21,120704 N est déduite malgré ces variations du partage. Les mêmes formules ne supposent pas l'axe connu dans l'inversion agencitique, mais supposent le régime hélicoïdal et la branche connus.
- **Collisions hélicoïdales à Kc strictement identique :** 32 configurations (6 336 points), h=.025, Kc=29,04 J, part transverse de .01 à 1 ; pour chacune de quatre branches de tours entiers. Même β et Θ≈0 et puissance résultante nulle à l'arrondi ; Fd varie de 6,64 à 1 076,12 N. Dans la branche k=1 seule, 6,64 à 66,37 N, montrant que même connaître k ne suffit pas à déterminer Fd si le partage invisible reste inconnu.

[Résumé des cas circulaires](summary.json), [table des collisions](collision_summary.csv), [toutes les configurations](force_lattice.csv), [rectiligne/cercle](straight_circle_summary.csv), [points bruts](straight_circle_raw.csv.gz), [hélices et stress](helix_summary.csv), [points bruts hélicoïdaux](helix_raw.csv.gz), [collisions à énergie fixe](helix_degenerate.csv). Les cas circulaires sont reproductibles par leur liste exhaustive des paramètres et le script générateur ; les données synthétiques ponctuelles des autres sous-expériences sont conservées. Les journaux consignent les résultats réellement vérifiés.

![Force discrète au même état cinétique et agencitique](force_lattice.png)

## 4. Conditions de validité, seuils et comparaison classique

Critère préalable : dériver F et partage cinétique exclusivement à partir des sorties finales et du total Kc pour toute hélice non dégénérée dans la branche connue ; reconnaître les ambiguïtés sans inventer une valeur ; vérifier les écarts lorsque le régime ou l'observable change. Pour prétendre remplacer une méthode métrologique, exiger robustesse au bruit et gain effectif à précision/données/coûts comparables. Le premier critère est démontré ; le dernier échoue à ce stade.

Trente variations sur le cercle (7 440 points) : ellipticité .001 donne 0,25 % d'erreur force P95 ; .01 donne 2,53 % ; .1 donne 27,9 % à h=.025. Une hélice avec V axial=1 m/s, interprétée **à tort** comme cercle, cause 4,04 % d'erreur. Les perturbations de positions à h=.025 génèrent des variations du calcul de D (la dérivée seconde amplifie) : ce test ne qualifie pas une précision de capteurs réels.

Stress sur l'inversion hélicoïdale : bruit gaussien indépendant ajouté aux positions (écart type 10⁻⁸, 10⁻⁶, 10⁻⁴ ou 10⁻³ m ; une graine 71 fixée, aucun bruit instrumental mesuré), Kc exact puis Kc reconstruit du signal bruité. À h=.025 s, V=1 m/s, fréquence .8 rad/s et écart type .1 mm, l'erreur force P95 est **8,14 %**, erreur fréquence P95 .159 rad/s. À ω=.15, même bruit : erreur force P95 **316,6 %** (calculée sur les valeurs finies ; 192/198 admissibles). À ω=2.4, erreur force P95 76,3 % (191/198 admissibles). L'inversion de λ devient mal conditionnée lorsque x ou le dénominateur 2x−y² tend vers zéro. Les échecs et refus de calcul sont conservés.

Comparateur classique : produit complexe des deux blocs centrés dans le plan transverse **avec axe connu**, estimation du retard de phase sans dériver deux fois la position. Avec le même bruit .1 mm et ω=.8, erreur fréquence P95 5,81×10⁻⁶ rad/s, bien inférieure à .159. À ω=.15, erreur classique P95 4,44×10⁻⁶ rad/s. Cette comparaison ne prétend pas être une comparaison exhaustive à toutes méthodes d'identification ; elle démontre néanmoins une faiblesse importante de l'outil agencitique pour ce problème, tandis que le comparateur exige la connaissance du plan transverse. Aucun avantage métrologique n'est démontré. Pour une expérience réelle, des estimateurs de fréquence/axe/rayon classiques (ajustement harmonique/état dynamique, dont coûts à comparer) seraient des références nécessaires.

![Stress cercle](stress.png)

## 5. Ce que cette relation apporte — et ce qu'elle n'apporte pas

Le monde savait avant que la vitesse angulaire gouverne le déplacement transversal et que le travail d'une force perpendiculaire est nul. Il connaissait les ambiguïtés de phase et les techniques de reconstruction à partir des positions. Le résultat spécifique démontre les **conditions précises** sous lesquelles les sorties β, Θ en co-observation d'un seul total d'énergie cinétique conservent la partition et la force, et celles où cette description perd complètement cette information. On perdrait sans ce résultat ce test de cohérence explicite et une caractérisation de la frontière de suffisance de la représentation, pas une loi sur les forces ou les champs. Les formules résultent de la composition motivée des lois connues et des définitions agencitiques ; aucune nouvelle équation physique indépendante n'est revendiquée.

À conserver : le théorème spécialisé (cercle, hélice et classes alias), les contre-exemples entiers, la surface nulle et le stress défavorable. À suspendre : application métrologique sans avantage comparatif réel, et toute affirmation de relation générale à la force ou au champ à partir de b seule. Pour rouvrir : définir une tâche réelle où seule une représentation compactée et l'énergie totale sont disponibles ; comparer à un estimateur classique de même coût et budget de sortie, avec calibration instrumentale de K et position. La présence d'une relation exacte n'établit pas, en elle-même, une découverte de physique originale.

## 6. Reproduction

Depuis ce dossier, pointer vers le fichier stable de la branche historique, lancer les scripts dans un dossier de sortie neuf :

```bash
export STABLE=/chemin/vectoriel/stabilisation/calcul_stable.py
python circular_mixed.py --stable "$STABLE" --out reproduction
python straight_circle.py --stable "$STABLE" --out reproduction
python helix_inverse.py --stable "$STABLE" --out reproduction
python helix_degenerate.py --stable "$STABLE" --out reproduction
```

Python avec NumPy 2.3.5, pandas 2.2.3, matplotlib 3.10.8. Code et résultats ont été exécutés. Pour l'étude des conditions de phase exacte les données sont synthétiques ; aucune observation des campagnes antérieures n'est altérée. Les résultats ne sont ni une expérience matérielle ni une qualification d'originalité internationale.
