# Axe II — Frontière exacte de coût et d'accessibilité d'un plateau agencitique mécanique
Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Investigation indépendante, 1 janvier 2027. Démonstration conditionnelle, qualification numérique; aucune expérience matérielle, ni nouvelle loi universelle.

## 1. Problème et maturation
Les travaux 02–05 ont montré que des réalisations distinctes peuvent préserver les sorties agencitiques tout en changeant les bilans physiques, et que leurs relations ne sont généralement pas invariantes sous changement matériel. Ici, l'inversion est motivée par une question différente : dans un système parfaitement spécifié, peut-on obtenir **une frontière atteignable de ressources** pour une configuration mesurée de b, et montrer que cette frontière n'est pas monotone en son module ? Une telle frontière n'est pas un simple ajustement de coefficients.

Le volume théorique distingue I_s (configuration structurelle), I_int, I_pot, I_caus et I_eff. L'agencité résulte conceptuellement de l'articulation de I_int, I_pot et I_caus, qui déterminent la structuration, avec I_s comme support/contrainte, et précède conceptuellement I_eff. Ici, seule l'agencité mécanique *estimée* depuis la manifestation effective est calculée par l'algorithme stable. Ce n'est pas une force ni un apport d'énergie. Une commande physique est seulement une possibilité de réalisation admissible de la manifestation.

La démarche combine l'inversion (ST06), la construction de cas limites (ST08/ST13), le changement matériel et la comparaison de ressources selon le référentiel [structuration dynamique](https://github.com/Gilbert243/AgencityLab/tree/4ad22b7/research/structuration-dynamique). La dissociation entre stockage récupérable et fourniture nécessaire est classique : J. C. Willems, *Dissipative dynamical systems, part I* (1972), [DOI](https://doi.org/10.1007/BF00276493). La commande bornée et le coût minimal relèvent de Pontryagin et al., *The Mathematical Theory of Optimal Processes* (1962). Notre contribution applique un argument de comparaison scalaire à une cible agencitique explicite. Il n'est pas prétendu que l'optimisation classique est inconnue.

## 2. Contrat étudié : un plateau de mouvement rectiligne uniforme
Système ponctuel de masse m>0, déplacement sur un rail rectiligne sans obstacle, vitesse non négative, initialement au repos. On peut appliquer une force longitudinale signée f, |f|≤F, F>0. Le frottement linéaire modélisé est γv (γ≥0). Le mouvement satisfait m v'=f−γv. Source de force idéale, pas de coût électrique caché ni rendement arbitraire ajouté. Les résultats ne concernent ni les manœuvres multidirectionnelles, ni les performances d'un actionneur réel, ni une construction offensive. La cible n'est pas toute trajectoire donnant momentanément la même valeur b : **un plateau rectiligne uniforme de durée L**, avec une histoire complète et un échantillonnage compatible. Cette restriction est essentielle. Les possibilités hors de cette famille demeurent ouvertes.

Références de calcul inchangées : τ=1 s, Aref=1 m, Pc=6 W, w=2.5 s. On choisit L>2w et des marges d'échantillonnage suffisantes pour que les différences centrées utilisées par le calcul stable ne traversent pas le changement de régime. Dans le calcul discret, il suffit d'avoir 2n+3 échantillons exactement alignés, n=w/δ. Une valeur obtenue dans les premières minutes de l'histoire partielle ne constitue pas un plateau qualifié. La durée minimale ci-dessous est T_a+L, à marges fixées; elle n'est pas une durée minimale globale de réalisation de b.

Pour vitesse constante v>0, les corrélations normalisées donnent M=1, O=0 et Θ=0; le produit accélération-vitesse est nul, la vitesse normalisée vaut τv/Aref. Donc, **par la définition existante uniquement**,
```text
b = Pc log[(e+τv/Aref)/(e+1)]      (réel, Θ=0)
v = (Aref/τ) [(e+1) exp(Re b/Pc) − e].
```
Cette identité n'est pas un résultat physique nouveau et n'est utilisée que pour traduire la cible du problème. Au repos exact les dispersions centrées sont nulles et la chaîne fixe b=0; l'orientation n'est pas définie physiquement. La limite lorsque v→0+ est Pc log[e/(e+1)] = −1.879570125 W·nat, mais cette valeur limite n'est **pas** atteinte par un plateau rectiligne de vitesse constante, et le repos n'a pas cette valeur. β=b/Pc par définition, pas une équation supplémentaire.

## 3. Théorème conditionnel de coût minimal
Soit v*>0 la vitesse imposée par la cible réelle b*. Pour γ=0, la durée minimale de montée depuis repos est
```text
Ta = m v*/F.
```
Pour γ>0, la vitesse d'équilibre sous force maximale est F/γ. Si v*≥F/γ, la cible est inaccessible en temps fini depuis repos. Sinon :
```text
Ta = −(m/γ) log(1−γv*/F).
```
Preuve et frontière de travail : à instant terminal t_a, pour toute trajectoire respectant f≤F et v≥0, l'intégration de l'équation scalaire vers le terme impose une enveloppe inférieure de vitesse à instant s≤t_a :
```text
si γ>0 : v(s) ≥ max[0, F/γ − (F/γ−v*) exp(γ(t_a−s)/m)].
si γ=0 : v(s) ≥ max[0, v*−F(t_a−s)/m].
```
La borne provient directement de la restriction sur le contrôle; elle est atteinte avec attente au repos puis f=F pendant Ta, puis f=γv* lorsque le plateau commence. Aucune trajectoire admissible ne peut avoir une moindre intégrale de v ni de v² pendant la préparation. La trajectoire optimale minimise simultanément temps de mouvement, déplacement nécessaire et dissipation avant plateau, sous **ce** contrat. Avec une échéance plus longue, l'attente ne consomme rien dans le modèle; la frontière ne change pas. Ce n'est pas le raisonnement classique avec un coût arbitraire attribué à b.

Le bilan inertiel donne W_net = m v*²/2 + γ∫v²dt. Ainsi, même si freinage régénératif idéal autorisé, le travail net fourni à la fin de l'acquisition et du maintien ne peut descendre sous
```text
W_min = m v*²/2 + γ ∫₀^Ta v_max(s)² ds + γ v*² L,
v_max(s) = F s/m (γ=0), sinon (F/γ)(1−exp(−γs/m)).
distance_min = ∫₀^Ta v_max(s) ds + v*L.
```
Cette solution n'a pas de phase de travail négatif, si bien que son travail net et son travail positif brut coïncident; elle minimise donc aussi le travail positif fourni (toujours ≥ travail net). Si la source idéale peut freiner ensuite et récupérer toute la cinétique, dans le cas γ=0 le cycle retour au repos peut avoir zéro travail net mais pas zéro travail positif de préparation. En présence de γ>0 le bilan dissipe une quantité positive; le contrôle optimal de la restauration après une autre perturbation n'est pas extrapolé de ce résultat. Le coût du rail, du moteur, de la préparation matérielle et des dispositifs d'information n'est pas inclus : aucune prétention à un coût complet. Les pertes de freinage, à définir selon le dispositif, ne sont pas reconstruites fictivement.

### Frontière de réalisabilité, non-connexité et Pareto
Avec délai H≥L, le plafond de vitesse depuis repos est v_lim=F(H−L)/m pour γ=0 et v_lim=(F/γ)(1−exp[−γ(H−L)/m]) pour γ>0. Un budget de travail et/ou déplacement ajoute une limite qui s'obtient par l'inversion monotone des coûts précédents, tous strictement croissants en v*>0. Sous le contrat, la condition de réalisabilité est donc nécessaire **et suffisante** : v* dans l'intervalle fermé admissible [0,v_cap], où le cap est le minimum des limites de temps, de travail et de distance. Pour v_cap>0 et inférieur à Aref/τ, l'ensemble des sorties complexes accessibles contient l'intervalle réel négatif **ouvert en bas** (b_limite, b(v_cap)] et le point isolé {0} obtenu au repos. Il est **disconnexe**, bien que les vitesses admissibles forment un intervalle convexe. La rupture vient de la convention dégénérée du calcul agencitique (normalisation de corrélations), non d'une transition de nature physique établie. Si v_cap≥Aref/τ, le plateau mobile traverse zéro et le point au repos ne sépare plus les valeurs de b, bien que Θ puisse être non définie au repos. On ne parle ni de connexité ni d'invariance des régions de toutes trajectoires.

Exemple m=12 kg, F=4 N, γ=.25 N·s/m, L=5.05 s (exemple avec pas de mesure au plus 0.025 s), échéance H=7 s : cap v≈.637 m/s <1 m/s. Des valeurs de b négatives avec module proche de 1.88 restent réalisables à préparation et maintenance très faibles alors que certaines valeurs négatives proches de zéro ne sont pas accessibles dans ce délai, malgré le repos b=0. Ce contre-exemple montre pourquoi la région des configurations estimées et la région des ressources ne se correspondent pas par une simple équivalence d'ordre.

Lorsque b*<0, une augmentation de |b*| **diminue** v* et donc diminue le travail et la puissance minimale de maintien. Pour b*>0, l'ordre s'inverse. Il n'existe pas, dans ce contrat, de coût positif universel du type « |b| grand ⇒ énergie nécessaire grande ». Pour le module r dans (0,1.879570...), deux valeurs signées opposées de b donnent deux vitesses, la négative ayant systématiquement le coût inférieur si les deux sont réalisables. À r=0, la stationnarité peut être obtenue avec coût nul, alors que le plateau mobile v=1 m/s a une énergie et éventuellement un coût de maintien positifs. Cette ambiguïté du module provient de la structure de la mesure complexe et ne désigne pas deux ressources nouvelles. Dans la limite v→0+ le coût tend vers zéro mais le module tend vers 1.879570..., endpoint non réalisable sur le signe négatif de la famille; on ne confond donc pas une limite de couples coût-sortie avec un minimum atteint. À masse et rayon moléculaire fixés, une limite d'observabilité, un bruit ou un seuil de précision pourrait exclure des vitesses arbitrairement faibles; ce n'est pas une observation matérielle.

## 4. Exécutions effectives et limites
Le script [cost.py](cost.py) effectue 40 calculs stables sur vitesses 0, .001, .01, .1, .5, .9, 1, 1.1, 2, 4 m/s, et 4 cadences indépendantes .1/.05/.025/.0125 s, positions décimales exactes. Écart maximal entre valeur attendue et sortie complexe : 6.66×10⁻¹⁶ W·nat. Il calcule ensuite 1 080 cas de ressources distinctes (trois masses, trois bornes de force, quatre amortissements, trois durées de plateau et dix vitesses) par quadrature de la solution analytique. 927 atteignables en temps fini, 153 inaccessibles pour la contrainte de force/drag; aucune assimilation de l'infini à une donnée finie. Un contrôle du bilan W=K+D est appliqué à chaque cas atteignable. 168 rampes linéaires alternatives dont la force maximale reste admissible sont comparées à temps compatible : toutes respectent la borne du travail, à erreur d'arrondi près (écart minimal −2.8×10⁻¹⁷ J). Ce sont des tests numériques de cohérence de modèles analytiques, pas une mesure indépendante de physique réelle.

| v (m/s) | b (W·nat) | préparation min (s) | travail préparation + plateau (J) | maintien (W) |
|---:|---:|---:|---:|---:|
| .001 | −1.877363 | .003 | .000007 | .00000025 |
| .01 | −1.857538 | .030009 | .000727 | .000025 |
| .1 | −1.662806 | .300941 | .072876 | .0025 |
| .5 | −.866484 | 1.523938 | 1.847626 | .0625 |
| 1 | 0 | 3.097849 | 7.524837 | .25 |
| 2 | 1.429098 | 6.409507 | 31.258438 | 1 |

Exemple m=12, F=4, γ=.25, plateau 5.05 s. Les mêmes vitesses donnent la même estimation du flux sur masses et frottements différents dans la chaîne fixe, mais les frontières de coûts changent. Le cas γ=0 a une maintenance mécanique gratuite après préparation initiale, et le plateau peut durer tant que la trajectoire libre et le contrat d'espace le permettent. γ>0 exige de fournir γv² en permanence, donc un budget fini borne la durée même si l'état est accessible. Une seule valeur b ne distingue pas ces deux configurations structurelles. On ne prétend pas que les paramètres caractéristiques doivent être constants pour tous matériaux; c'est le contrat de comparaison de cette étude.

[Manifest](resultats/manifest.json) · [vérifications stable](resultats/pipeline_checks.csv) · [grille coûts](resultats/cost_grid.csv) · [comparaisons](resultats/comparison.csv).

![Frontières conditionnelles](resultats/cost.png)

## 5. Portée, fécondité et qualification
Avant : contrôle borné, dissipativité, stockage et atteignabilité sont établis. La non-continuité du CRM au repos et le témoin du mouvement libre faisaient déjà partie du patrimoine des investigations antérieures. Après : combinaison explicite d'une cible agencitique avec un problème inverse de ressources **atteignant** simultanément un minimum de temps, de distance et de travail net/positif sur une famille; preuve d'un ensemble de valeurs b disconnexe sous une borne de ressources et d'une inversion d'ordre selon la branche du module; distinction de l'acquisition, de la maintenance, de la récupération et du coût matériel non inclus. Sans ce résultat, on pourrait interpréter l'amplitude de b comme coût monotone, ou supposer qu'une région accessible est convexe comme la région des vitesses physiques. Ces erreurs sont maintenant précisément réfutées dans un contrat. Ce n'est ni une nouvelle loi de la nature ni une supériorité d'optimisation agencitique; dans ce modèle la vitesse classique suffit pour le contrôle. Le point de recherche utile est la géométrie des coûts et des ensembles de manifestation après une mesure réduite, à généraliser uniquement avec des témoins physiquement motivés et des comparateurs classiques. Démontrer un coût minimal global sur toutes trajectoires ayant le même b reste ouvert; il ne faut pas transformer une borne de la famille choisie en borne générale. Priorité : évaluer plusieurs historiques et modes structurels donnant le même état cible, préciser si l'on peut distinguer un coût propre à la structuration des coûts de l'observation; mesurer les coûts complets si une technologie réelle est étudiée. Aucun ajustement de la théorie.
