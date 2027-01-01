# Boucle informationnelle : distinction entre comportement réalisé, capacité de réaction et structuration observée

Direction scientifique : Ir Gilbert BEMWIZ, AgencityLab, 1 janvier 2027. Construction analytique indépendante, qualification computationnelle du modèle, pas validation matérielle.

## 1. Référentiel et règles de recherche

Les cinq catégories ne sont pas des noms interchangeables pour des nombres de bits ou pour des grandeurs mécaniques. Le volume I, §§12.2–12.7, 14.2–14.6, définit :
- I_s : configuration du substrat structurel dans le domaine étudié, notamment masse et architecture matérielle ;
- I_int : configuration des états internes organisés, programme et données ;
- I_pot : configuration environnementale accessible et relative au système ;
- I_caus : configuration causale actualisée qui produit effectivement un changement dans le domaine ;
- I_eff : configuration effective observable, non exhaustive ;
- les conditions P=(I_s,I_int,I_pot), actualisation Ω, manifestation Ψ, rétroaction F forment la boucle P→I_caus→I_eff→P_suivant. En mécanique, Ψ emploie notamment les lois de Newton ; l'application de ces lois ne confère pas à b la nature d'une force.

Le calcul mécanique b est une fonction de l'histoire d'une sélection de I_eff (position vectorielle), avec références et fenêtre. Le volume I §12.6.3 énonce déjà une limite de reconstruction d'I_int et I_caus à partir d'I_eff ; le volume avancé précise la construction et les conditions de mesure. Il ne s'agit pas de redécouvrir cette limite générale, mais de la rendre discriminante face à une hypothèse précise de **relation d'ordre** dans un système à rétroaction. b peut devenir une donnée mobilisée par F seulement si le système utilise effectivement une telle information : sa seule analyse a posteriori ne prouve pas qu'il a participé à sa cause ou à sa rétroaction. Ni les paramètres du CRM ni l'équation théorique ne sont modifiés.

Ces règles constituent des interprétations opérationnelles tirées des volumes, non des axiomes nouveaux ratifiés. Les soupçons S02/S03/S05/S11/S14/S26 et les stratégies ST01/ST04/ST06/ST08/ST13/ST15 du référentiel [structuration dynamique](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique) motivent l'intervention qui sépare comportements indiscernables, réponse effective et traitement interne.

## 2. Construction analytique indépendante des campagnes

Une masse m suit une référence commune r(t)=A sin(ωt), grâce à un actionneur idéal. Le même matériel peut exécuter plusieurs programmes emportant des gains k,c. La commande est
```text
F_act(t) = m r''(t) − k (q(t)−r(t)) − c (q'(t)−r'(t)).
```
On considère une impulsion mécanique extérieure identique J à t=0, après un passé strictement sur la référence. Cette écriture est le modèle de construction, pas une régression dont les relations candidates contiendraient position/vitesse. La force est la force classique, pas b. I_int contient les gains et la trajectoire de référence ; l'impulsion est une interaction extérieure. Les forces effectivement réalisées font partie de la manifestation/activité causale définie pour ce système, sans supposer d'intention, ni d'autonomie de la source.

L'erreur e=q−r suit m e''+c e'+k e=0, e(0)=0, e'(0+)=J/m. Sa solution analytique est calculée dans les régimes sous-amorti, critique et suramorti. L'énergie relative E_rel=(m e'²+k e²)/2 satisfait E_rel'=−c e'². Il s'agit d'un bilan dans le système d'erreur : W_rel=∫c e'² dt représente l'extraction relative de rétroaction, **pas une chaleur mesurée**, ni nécessairement un bilan électrique de l'actionneur. Le travail inertiel du moteur est calculé séparément. Pas de nouvelle énergie agencitique.

Deux programmes différents ont exactement la même histoire mécanique réalisée avant l'impulsion et les mêmes forces, énergie cinétique, puissance, ainsi que β, Θ et b ; la différence des gains est inactive lorsqu'il n'y a pas d'erreur. Après la même impulsion, les réponses et leurs bilans changent. Cette preuve par construction exclut une règle universelle qui, à partir du passé des grandeurs finales et des bilans mécaniques, donnerait la réponse à une intervention sans connaître les conditions de possibilité. C'est une conséquence du principe d'identifiabilité déjà reconnu : pas une loi nouvelle.

**Relation candidate plus fine :** à m, k, référence, impulsion, horizon et opérateur d'observation fixés, l'augmentation de c/m ordonne-t-elle l'intégrale de la différence complexe du flux au comportement de référence,
B_dev=∫|b(t)−b_ref(t)| dt ?
Plus ambitieusement, B_dev est-il monotone en sens inverse de W_rel ? Il s'agit d'une relation entre le flux complexe final et des coefficients de rétroaction/bilans classiques, pas entre b et les variables de construction. Un seul renversement suffit à exclure l'universalité ; une forte proportion dans un régime est seulement une indication de domaine.

## 3. Exécution, stress et résultats

[Code](intervention.py) avec le calcul mécanique archivé exact; [audit d'ordre](ordre_conditionnel.py). Paramètres théoriques fixes (τ=1 s, w=2,5 s, Aref=1 m, Pc=6 W). On ne calcule les observations du passé que pour t<−1,5δ : aucun accès futur par la dérivée centrée. En unités SI, k/m en s⁻², c/m en s⁻¹, impulsion N·s. L'intégrale B_dev est en J·nat.

**Grille initiale :** 2 pas {.025,.05}s, 3 masses {6,12,24}kg, 2 amplitudes {.5,1}m, 2 fréquences {.6,1.2}rad/s, 2 impulsions {1,3}N·s, 4 raideurs k/m {.25,1,4,16}, 4 amortissements c/m {0,.25,1,4}. 768 scénarios, 48 familles, 115 200 vérifications pré-intervention de b, égalité exacte (0). À passé identique, dispersion maximale des moyennes cinétiques post-intervention =1,37951 J et de l'intégrale des modules =7,84652 J·nat. Les différences ne signifient pas que b a déterminé les mouvements : les programmes distincts ont modifié I_caus après l'intervention.

Dans cette grille à k/m fixé, **1 152/1 152** comparaisons d'augmentation d'amortissement donnent une diminution de B_dev. Parmi les 1 152, 1 104 opposent également une extraction W_rel plus grande à une déviation B_dev plus faible ; pour k/m=1 et un passage c/m=1→4, W_rel peut au contraire diminuer sur horizon fini (48 cas) alors que B_dev reste plus faible. Comparaisons sans ajustement de coefficients. Quand la raideur peut varier, 4 474 des 5 424 paires comparables ont un ordre opposé, 950 non : aucun ordre universel de B_dev en fonction de W_rel.

Exemple m=12 kg, amplitude 1m, fréquence 1,2 rad/s, J=3 N·s, δ=.025s et k/m=1 : la moyenne de |b_ref| avant intervention =0,492878 W·nat pour tous. Les c/m de 0, .25, 1, 4 donnent B_dev=3,165896 ; 2,117017 ; .957709 ; .402656 J·nat. W_rel=0 ; .321589 ; .374914 ; .374540 J. L'extraction énergétique plus grande ne doit pas être confondue avec une agence plus grande ou plus petite ; les deux mesures ont des unités, objets et mécanismes différents.

**Stress décidé après le résultat initial**, sans optimisation : amplitudes .1 et 1.5, pulsations .2 et 2.5, impulsions .2 et 5, k/m .05,.5,64, c/m 0,.1,2,8,32, masses 12, cadence .025/.0125. 240 scénarios, 16 familles, 72 000 vérifications d'égalité du passé, 0 écart. Diminution de B_dev sous augmentation de c/m dans **462/480** comparaisons conditionnelles ; 18 violations sur la nouvelle grille. Des hausses de B_dev atteignent 1,234 J·nat. Il faut donc abandonner l'énoncé d'ordre universel même à raideur, horizon et référence fixés ; la tendance conditionnelle mérite d'être conservée comme observation dans ce modèle, non une propriété intrinsèque de tout système. 442/480 paires ont une extraction et B_dev de sens opposés. L'extraction ne détermine pas seule le flux.

Validation numérique : premier essai a révélé une différence de représentation décimale lors de deux appels séparés au calcul stabilisé ; les deux trajectoires sont désormais codées dans **la même échelle décimale exacte**. Pas de modification de la fonctionnelle. La quadrature trapézoïdale de W_rel avait un biais maximal .0100 J sur grille initiale et .21393 J sous stress ; une quadrature indépendante de la solution analytique corrige la *mesure du bilan classique*, sans régler β. Erreurs maximales E_rel(8)+W_rel−J²/(2m) : 1,19×10⁻¹⁴ J initial, 6,82×10⁻¹⁴ J stress. La vérification du bilan confirme que le témoin n'invente pas de ressource physique.

[Prévisions analytiques et scénarios initiaux](resultats/scenarios.csv) · [Ordre conditionnel](resultats/ordre_conditionnel.csv) · [Contre-ordres](resultats/contre_ordre.csv) · [Manifeste](resultats/manifest.json) · [stress complet](stress/scenarios.csv) · [stress ordre](stress/ordre_conditionnel.csv) · [manifeste stress](stress/manifest.json).

![Témoins initiaux](resultats/intervention.png)

![Stress](stress/intervention.png)

## 4. Qualification internationale et décisions

L'observabilité et l'identifiabilité classique établissent déjà qu'un comportement entrée-sortie ne détermine pas tout l'intérieur du système ; voir R. E. Kalman (1963), [Mathematical Description of Linear Dynamical Systems](https://doi.org/10.1137/0301010), et J. C. Willems (1986), [From time series to linear system — Part I](https://doi.org/10.1016/0005-1098(86)90066-X). Ils n'établissent pas le comportement spécifique du CRM agencitique ici évalué, mais expliquent le mécanisme général d'indiscernabilité. La comparaison n'est pas une revendication de priorité internationale.

Avant : théorie de la boucle et non-reconstruction, commande classique et bilans d'erreur déjà connus. Après : témoin discriminant appliqué aux grandeurs finales, et une relation d'ordre expérimentalement forte mais réfutée à l'élargissement du domaine. Sans lui : risque de considérer la régularité d'une réponse à la perturbation ou la décroissance de b comme une propriété intrinsèque ou comme un coût physique. Le potentiel utile est un diagnostic de stabilisation relatif à une référence explicitement choisie, à comparer avec des outils classiques de suivi de trajectoire et des incertitudes avant toute revendication. Aucun avantage comparatif démontré. **Conserver** le témoin et la tendance conditionnelle ; **rejeter** la fermeture universelle et la monotonie universelle ; ne pas modifier la théorie et ne pas postuler la conservation de b. Les vrais transferts thermiques, masses et matériaux hors modèle, contraintes de saturation et coût de commande réel ne sont pas qualifiés par cette expérience.

Reproduction : `python intervention.py --stable /chemin/calcul_stable.py --out resultats`, puis `python ordre_conditionnel.py --out resultats`; utiliser `--stress --out stress` et refaire l'audit pour le stress. Les journaux intermédiaires gardent les échecs et la quadrature corrigée. Aucune donnée matérielle réelle. Pas de modification Git historique.
