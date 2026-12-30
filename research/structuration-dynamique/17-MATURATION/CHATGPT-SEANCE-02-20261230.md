# Maturation indépendante — ChatGPT — 30 décembre 2026 (séance suivante)

**Direction scientifique : Ir Gilbert BEMWIZ. Auteur des constructions, déductions, nouveaux calculs et contre-exemples de cette séance : ChatGPT (OpenAI).** Idée directrice et méthode : Gilbert BEMWIZ. Les apports antérieurs ne sont pas fusionnés ni réattribués : voir [registre de provenance](PROVENANCE-20261230.md), [contre-expertise précédente](CONTRE-EXPERTISE-INDEPENDANTE-20261230.md) et archives immuables C01/C02. SD-P04 reprend le réseau à six nœuds de Gemini ; l'extension au bilan physique, l'intervention temporelle et la preuve asymptotique à trois nœuds sont réalisées ici par ChatGPT. SD-P01 répond à la conjecture spectrale de DeepSeek, SD-P03 prolonge les questions de mesure/mémoire de plusieurs contributeurs (les constructions ci-dessous sont de ChatGPT), SD-P02 fait suite à la discussion de composition de Meta, DeepSeek, Grok et Dot sans les assimiler. Aucun travail sur les jumeaux engagé.

## Cadre
La capacité de structurer SA dynamique est l'objet scientifique, non la structure en elle-même, ni une obligation de choix conscient ou autonome. Les quatre pistes demeurent distinctes. Les allégations de nouveauté sont soumises aux antériorités. Les modèles idéalisés ne sont pas des expérimentations matérielles. Aucune modification de b, aucune nouvelle grandeur imposée. Les modèles sont des instruments pour interroger des relations et ne sont pas assimilés à la définition de l'agencité.

## SD-P04 — Une intervention sur les couplages peut changer la loi de coût temporelle

### 1. Bilan électrique physique (extension de Gemini)
Circuit à six condensateurs C_i=1 F, réseau résistif K=0,2 I+L en siemens, chaîne d'arêtes unitaires, raccourci commutable 0–4 de conductance 1,5 S. Courant u injecté au nœud 0 par source idéale et résistance série R. Tension x, dx/dt=-Kx+Bu. Énergie stockée U=||x||²/2. dU/dt=u x_0-x^T Kx. Puissance fournie à la source avec perte série : u x_0+R u². Par intégration, le travail net à fournir (source idéale bidirectionnelle) est exactement W=U(T)-U(0)+int(x^TKx+Ru²)dt. x(0)=0. Ce bilan inclut les pertes Joule du réseau et de R et le stockage final. Il n'inclut pas fabrication, électronique de commande, reconfiguration non idéale, limitations de courant/tension et pertes du générateur. Les valeurs très élevées à temps court sont des conséquences du modèle idéal sans contraintes d'amplitude.

Minimisation convexe pour R>0 et K positive : Hamiltonien de demi-coût u=-B^Tp/R, x'=Ax-BB^Tp/R, p'=-Kx-A^Tp. Avec x(0)=0, l'exponentielle du bloc 2n x 2n permet de résoudre p(0) par contrainte finale. Si seule la cible est imposée, les autres composantes satisfont p_i(T)=x_i(T)/2 (gradient du demi-coût terminal U/2). Identité d(p^T x)/dt=-(x^TKx+Ru²), donc W=-p(T)^Tx(T)+||x(T)||²/2. Pour plusieurs segments on compose les propagateurs dans l'ordre temporel, continuité d'état et de coétat pour commutation idéale imposée, sans coût propre de commutation. Les paramètres énergétiques et électriques sont explicitement définis, ce n'est plus simplement int u².

Calcul à 180 chiffres après qu'un premier calcul à 60 chiffres a échoué à une assertion de précision sur le cas R=.01, T=4. Tous les cas du nouveau calcul ont passé les assertions terminales. Pour R=1 et cinq horizons, l'inversion temporelle du résultat de Gemini demeure dans le coût physique du modèle :

| T (s) | Gain fixe raccourci/chaîne (état complet) | Gain fixe raccourci/chaîne (cible seule) |
|---:|---:|---:|
|0.5|0.25934|180098.29|
|1|1.56416|3529.46|
|2|11.89659|162.56|
|4|63.84942|26.087|
|8|95.27488|12.4598|

Convention de gain : coût de référence / coût candidat. Les configurations fixes ne sont pas par elles-mêmes une capacité de restructuration mobilisée.

### 2. Mobiliser effectivement une modification pendant l'action
Comparaison même circuit, deux réglages disponibles, 18 séquences à un changement (deux ordres, fractions de 0.1 à 0.9), deux réglages fixes, R=1. Calcul à 80 chiffres. On ajoute un contrôle de robustesse contre 16 conductances fixes échantillonnées de 0 à 1,5 S par pas 0,1 (pas preuve d'optimum statique continu). Même cible complète e4 et même horizon. Le changement est imposé de l'extérieur, et non une décision autonome. Les résultats sont conditionnels à ce contrat.

| T (s) | Meilleur fixe parmi 16 (J) | Meilleure commutation testée (J) | Gain par rapport aux 16 réglages |
|---:|---:|---:|---:|
|0.5|879717773041.9735|150114.8944115|5860296 environ|
|1|722750765.5513|50001.3288518|14454.6|
|2|1960401.2556|11237.9214433|174.45|
|4|78016.5738973|12038.3607497|6.4807|
|8|34314.3125622|12112.4488838|2.8330|

Pour la cible seule, aucune des 18 commutations testées ne bat le meilleur fixe à chacun des cinq horizons. Il n'est pas montré que toutes les séquences possibles sont inefficaces. Pour T=.5, chaîne pendant .4 puis raccourci pendant .1, contrôle indépendant du bilan par quadrature Gauss-Legendre 48 points/segment en scipy : dissipation 150114.3944115006 J ; stockage 0.5000000000001463 J ; travail source 150114.89441150063 J ; résidu terminal 6.71e-13. Gain relatif impressionnant mais coût absolu très grand et cible complète artificiellement exigeante. Ne pas présenter les gains comme économies industrielles réelles.

Le coût propre de commutation peut être comparé à la différence W_fixe-W_commuté, seulement si ce coût est additif, que les deux contrats de service et états finaux de configuration sont admissibles, et si commutation sans délai. Le contrôle de la commutation et les contraintes du générateur ne sont pas encore modélisés.

### 3. Résultat analytique : changement d'exposant à temps court (construction ChatGPT)
Circuit élémentaire à trois condensateurs, centre 0 commandé, feuilles 1 et 2, fuite gamma=0,2 S, capacités unitaires. Réglages (a,c) des deux conductances : (1,2) et (2,1), somme totale identique. A=-K et B=e0. Objectif x(T)=e1, autres coordonnées terminales nulles. Comparer (a) chacun des deux réglages fixes, (b) réglage (1,2) durant T/2 puis (2,1) durant T/2. Temps en unités de référence SI du modèle ; les coefficients asymptotiques portent les unités correspondantes.

Pour J=int u² dt, gramien W(T)=int Phi(T,s)BB^T Phi(T,s)^T ds. J_min=e1^T W^-1 e1.

Fixe : base orthonormée e0, v=(0,a,c)/sqrt(a²+c²), w=(0,c,-a)/sqrt(a²+c²). Les projections de exp(At)B commencent respectivement à l'ordre 0, 1 et 2. Plus précisément w^T A² B=ac(c-a)/sqrt(a²+c²); le coefficient de t² est la moitié de cette expression. Après projection du monôme r² sur l'espace engendré par 1,r sur [0,1], la norme carrée résiduelle est 1/180. La projection de la cible sur w vaut c/sqrt(a²+c²). En inversant le gramien à échelle diagonale T^(0,1,2), le terme dominant est donc :
J_fixe ~ 720/[a²(a-c)²] T^-5, pour a,c>0, a != c constants.
Pour (1,2) le coefficient est 720 ; pour (2,1) 180.

Commuté : écrire r=s/T. Les composantes feuilles de Phi(T,s)B valent au premier ordre T f1(r), T f2(r). Pour r dans [0,1/2] : f1=3/2-r, f2=3/2-2r ; pour r dans [1/2,1] : f1=2(1-r), f2=1-r. Le gramien redimensionné selon T^(0,1,1), divisant par T, converge vers G=int (1,f1,f2)(1,f1,f2)^T dr.
G=[[1,7/8,5/8],[7/8,23/24,35/48],[5/8,35/48,7/12]]. det G=1/256>0 et (G^-1)11=148/3 (indices 0,1,2). Donc J_commuté ~ (148/3) T^-3.

Passage au travail physique : K(t) positive et bornée, x(0)=0. La propagation est contractante en norme euclidienne, donc ||x(t)||² <= t int_0^T u². Par conséquent int x^T Kx <= Kmax T² J/2. Le travail minimal est encadré entre R J_min + 1/2 (stockage terminal fixe) et (R+Kmax T²/2)J_min+1/2, en évaluant notamment la commande minimisant J. Pour R>0 fixe, T tendant vers 0, W_min ~ R J_min. Les deux exposants -5 et -3 s'appliquent donc au travail physique net de ce modèle, pas uniquement à une norme de commande. L'avantage sur le meilleur des deux réglages fixes croît asymptotiquement comme (135/37) T^-2. Pas de prétention d'optimalité parmi toutes les architectures ou tous les contrôles de commutation. Aucun usage de jumeaux.

Vérification numérique indépendante du gramien à 70 chiffres :
| T | T^5 J_fixe (1,2) | T^5 J_fixe (2,1) | T^3 J_commuté |
|---:|---:|---:|---:|
|.1|816.1423|224.9817|58.8999|
|.03|746.7519|192.3342|51.9876|
|.01|728.7311|184.0096|50.1988|
|.003|722.6002|181.1924|49.5910|
|.001|720.8649|180.3965|49.4190|
|limite analytique|720|180|49.3333|

**Soupçon (non démontré en général).** La capacité effective de modifier les mécanismes pendant la transformation peut, dans certaines classes, modifier non seulement le coefficient mais le régime d'échelle d'une loi reliant grandeurs physiques. Ceci motive la recherche d'une caractérisation des mécanismes qui rendent accessibles de nouvelles directions à ordre temporel plus faible, intégrant l'information et le coût de cette mobilisation, sans présupposer une interprétation universelle.

**Antériorités fortes et limites.** Li, Cornelius, Liu, Wang, Barabási, The fundamental advantages of temporal networks (Science 2017, https://arxiv.org/abs/1607.06168) et Control energy scaling in temporal networks (https://arxiv.org/abs/1712.06434) établissent déjà les avantages et lois d'échelle de la commande des réseaux temporels ; commande ciblée Klickstein et al. 2017 https://doi.org/10.1038/ncomms15145. Le présent cas est une déduction et une reproduction propre dans un bilan électrique explicite, **pas une revendication de première découverte mondiale**. L'accès au texte complet du second préprint via l'outil web a échoué ; résumé consulté. Qualifier l'originalité exacte du changement d'exposant avec bilan physique intégral et coût de commutation avant tout discours de découverte. Hypothèses idéales (capacités unitaires, source réversible, commutation sans coût propre et sans délai, courant illimité). Une commutation à durée minimale fixe est impossible dans la limite T->0 ; les coûts qui croissent aussi vite que le gain peuvent effacer la conclusion. Une borne d'amplitude rend la cible inaccessible à temps suffisamment court. La structure physique n'est pas toute la capacité de structuration ; information de déclenchement, règles et sources méritent des contrats distincts.

## SD-P01 — Transport d'une description dynamique ET énergétique (ChatGPT)
Soit une famille linéaire A_sigma et une projection surjective P. Une fermeture exacte indépendante des états cachés pour toutes les conditions initiales et entrées exige et suffit que P A_sigma = F_sigma P pour chaque régime, c'est-à-dire ker P invariant sous chaque A_sigma ; alors z'=F_sigma z+P B_sigma u. La validité sous commutation connue résulte de cette identité instantanée et de l'état continu (ou doit aussi respecter les réinitialisations). Une seule violation suffit à produire une ambiguïté sur les dérivées. Ce fait est classique, lié à la réduction des systèmes commutés. Voir Trenn, Model reduction for switched linear systems, https://stephantrenn.net/wp-content/uploads/2024/06/20240611_Delft.pdf (présentation consultée), et comparer Petreczky et autres sur la réalisation/réduction.

En revanche, une fermeture dynamique exacte n'implique pas la fermeture du bilan du travail et de l'énergie. Si l'énergie quadratique U(x)=x^T Hx/2, H symétrique positive, est une fonction de z=Px seule pour tout x, alors elle doit être constante sur les fibres x+ker P ; équivaut à H annihilant ker P (preuve par U(x+v)-U(x)=x^T Hv+v^T Hv/2 pour tout x). Si H est définie positive et P réduit strictement la dimension, impossibilité pour l'énergie totale. Un bilan réduit du travail aux ports peut néanmoins être exact si B^Tx est reconstructible depuis P (B^T = C P), et une énergie sur un sous-espace invariant/autre contrat peut être suffisante. Il ne s'agit pas d'une impossibilité générale des bilans réduits ; un état augmenté d'énergie, des connaissances préalables ou une restriction aux trajectoires admissibles peuvent éliminer l'obstruction. La même condition appliquée à une forme de dissipation quadratique teste sa reconstructibilité.

Piste à maturation : rechercher précisément la quantité de connaissance transportable d'une description lorsque certains mécanismes changent et ce qui est physiquement impossible à transporter sans états/observations supplémentaires. Déduction élémentaire, originale au sens du présent chantier uniquement ; qualification internationale non exhaustive. Pas de développement sur les jumeaux.

## SD-P03 — Même chaleur totale, effets de mémoire différents (ChatGPT)
Modèle phénoménologique de deux relais hystérétiques indépendants, contrôlés par deux champs, états s=±1, énergie des branches U_s(h)=-s h (unités choisies), seuils +theta,-theta ; passage relâche la différence d'énergie, travail mécanique externe dW=-s dh. A a theta=1, B theta=.5. Départ h_A=h_B=0, deux états négatifs. Quasi-statique, pas de fluctuations spontanées, sauts aux seuils et aucune autre perte. 
- Intervention A : monter h_A à 1,1, revenir à 0, B intact. A change définitivement dans ce modèle, chaleur 2, travail 2, variation U=0.
- Intervention B : monter h_B à .6, descendre à -.6, revenir à 0, A intact. B commute deux fois et revient au départ, chaleur 2, travail 2, variation U=0.

Le contrôle numérique événementiel exact vérifie s_A=+1, W=Q=2 et s_B=-1, W=Q=2. Les champs finaux, travail total, chaleur, variation de l'énergie sont identiques ; l'effet de transformation durable de la réponse ne l'est pas. Les deux directions de sollicitation sont distinctes et les seuils choisis. C'est un contre-exemple à une proportion universelle entre dissipation et modification durable de mémoire, non une démonstration du contenu informationnel de la mesure ni un résultat expérimental. Le système B subit bien deux transformations transitoires. Matériaux réels : couplages, température, dépendance au temps, lecture intrusive, dissipation continue peuvent rompre le contrat. Comparateurs : modèle de Preisach, Shohat/Lahini 2023 https://doi.org/10.1103/PhysRevLett.130.048202, littérature sur mémoire hystérétique et return-point memory. Le travail futur doit porter sur les conditions d'alignement ou de séparation des directions d'information, de dissipation, et de changement de réponse dans des systèmes couplés, pas seulement sur ce contre-exemple.

## SD-P02 — Les transformations individuelles compatibles séparément ne le sont pas forcément simultanément (ChatGPT)
Exemple réseau collectif diffusif à trois nœuds, centre commandé et deux branches de conductances a,c. Deux mécanismes locaux indépendamment activables, le premier augmente a de 1 à 3, l'autre augmente c de 2 à 3 ; l'activation simultanée est permise. A=-L-gamma I, B=e0 et rang de Kalman calculé symboliquement avec sympy. det[B,AB,A²B]=a c(a-c). 
| Activation | a | c | Rang |
|---|---:|---:|---:|
|aucune|1|2|3|
|première seule|3|2|3|
|seconde seule|1|3|3|
|simultanée|3|3|2|
Les deux mécanismes augmentent la conductance totale chacun ; ensemble ils restaurent une symétrie qui rend la différence des deux feuilles incontrôlable depuis le centre (pour ce régime fixe). Ce n'est pas la preuve que la capacité collective de choisir parmi les quatre réglages diminue : si les mécanismes peuvent ne pas être activés ou peuvent commuter, l'ensemble d'options ne se réduit pas forcément. Il s'agit d'une perte sous activation conjointe, pas de la capacité potentielle totale. Les symétries et modes incontrôlables sont des antériorités fortes (Farrugia/Sciriha https://doi.org/10.1016/j.laa.2014.04.022 et littérature equitable partitions). Soupçon à approfondir : conditions où une augmentation locale des possibilités de restructuration crée des incompatibilités lors de leur mobilisation collective sous contraintes communes, et conditions où la composition révèle des capacités nouvelles. Ce projet ne dépend pas de P04 malgré la classe illustrative commune.

## Arbitrage
P04 : résultat analytique le plus intéressant du tour ; poursuivre la qualification internationale et recherche de relation de régime sous coûts physiques et de mobilisation. P01, P03, P02 : contre-exemples / déductions élémentaires éclairent les soupçons mais ne sont pas revendiqués comme découvertes. Ne pas les fondre dans P04. Les directions non traitées (activité-dissipation, seuils hétérogènes, non-réciprocité, mémoire mobilisée, coût d'observation, etc.) demeurent dans le patrimoine avec leur auteur ; aucune clôture forcée.
Les références citées ont été consultées au niveau des résumés ou contenus accessibles, non toutes au texte intégral. Pas d'expérimentation matérielle. Noter que les preuves mathématiques de cette séance sont produites par ChatGPT, pas par les auteurs des antériorités ni ceux des rapports externes.

## Résultats bruts (calculs exécutés)
```text
R 0.01 T 0.5 full W0 W1 gain, partial W0 W1 gain: 3.28304722e+10 1.43462478e+11 0.228843616 559400.008 10.2314816 54674.3892
R 0.01 T 1.0 full W0 W1 gain, partial W0 W1 gain: 201875597 175949581 1.14734912 11714.6458 8.21393631 1426.19145
R 0.01 T 2.0 full W0 W1 gain, partial W0 W1 gain: 4455176.84 624016.512 7.13951756 856.41991 7.25503047 118.044978
R 0.01 T 4.0 full W0 W1 gain, partial W0 W1 gain: 591357.025 17204.2861 34.372657 217.251828 6.74292411 32.2192307
R 0.01 T 8.0 full W0 W1 gain, partial W0 W1 gain: 328272.343 6113.31567 53.6979213 135.608158 6.61115198 20.5120316
R 1.0 T 0.5 full W0 W1 gain, partial W0 W1 gain: 2.92072456e+12 1.12622071e+13 0.259338558 15947095.2 88.5466205 180098.293
R 1.0 T 1.0 full W0 W1 gain, partial W0 W1 gain: 1.37499888e+10 8.79065864e+09 1.56415912 156839.013 44.4370935 3529.46155
R 1.0 T 2.0 full W0 W1 gain, partial W0 W1 gain: 172864295 14530576.5 11.8965889 4900.96179 30.1491749 162.557078
R 1.0 T 4.0 full W0 W1 gain, partial W0 W1 gain: 11902114.9 186409.135 63.8494186 622.667575 23.8688778 26.0870067
R 1.0 T 8.0 full W0 W1 gain, partial W0 W1 gain: 4612436.95 48411.8872 95.2748843 270.129685 21.6800486 12.4598284
R 100.0 T 0.5 full W0 W1 gain, partial W0 W1 gain: 2.91704569e+14 1.12304098e+15 0.259745259 1.47060814e+09 7640.17814 192483.489
R 100.0 T 1.0 full W0 W1 gain, partial W0 W1 gain: 1.36820477e+12 8.69460729e+11 1.57362458 13419538.6 3511.83765 3821.22977
R 100.0 T 2.0 full W0 W1 gain, partial W0 W1 gain: 1.69680386e+10 1.39678925e+09 12.1478875 364988.298 2176.38594 167.703848
R 100.0 T 4.0 full W0 W1 gain, partial W0 W1 gain: 1.12290563e+09 16731888.2 67.1117104 37327.4361 1584.43064 23.5588956
R 100.0 T 8.0 full W0 W1 gain, partial W0 W1 gain: 407910588 4074231.61 100.119636 12872.6245 1348.71416 9.54436813
T 0.5 only False best fixed 2920724558063.041 best switched 150114.89441149836 gain 19456594.0276165 first 0 fraction 0.8 max switching cost 2920724407948.1465
T 0.5 only True best fixed 88.54662051531805 best switched 89.11572787496115 gain 0.993613839293984 first 0 fraction 0.1 max switching cost -0.5691073596430927
T 1.0 only False best fixed 8790658642.063866 best switched 50001.328851838545 gain 175808.50037229827 first 0 fraction 0.8 max switching cost 8790608640.735014
T 1.0 only True best fixed 44.43709350950309 best switched 44.57988086387714 gain 0.9967970449537528 first 0 fraction 0.1 max switching cost -0.14278735437405407
T 2.0 only False best fixed 14530576.463711895 best switched 11237.921443261142 gain 1292.9950202157006 first 0 fraction 0.9 max switching cost 14519338.542268634
T 2.0 only True best fixed 30.14917492201325 best switched 30.236827578943878 gain 0.9971011291875187 first 0 fraction 0.1 max switching cost -0.08765265693062917
T 4.0 only False best fixed 186409.13495999202 best switched 12038.360749734184 gain 15.48459452538902 first 1 fraction 0.9 max switching cost 174370.77421025783
T 4.0 only True best fixed 23.868877809393812 best switched 23.921807893659818 gain 0.9977873710673836 first 0 fraction 0.1 max switching cost -0.05293008426600471
T 8.0 only False best fixed 48411.88716800769 best switched 12112.4488837893 gain 3.996870297037931 first 0 fraction 0.6 max switching cost 36299.43828421839
T 8.0 only True best fixed 21.680048601257166 best switched 21.69779352211819 gain 0.9991821785545644 first 0 fraction 0.1 max switching cost -0.017744920861023555
T 0.5 only False static best sampled 879717773041.9735 weight 0.9
T 0.5 only True static best sampled 88.54662051531805 weight 1.5
T 1.0 only False static best sampled 722750765.5513197 weight 1.0
T 1.0 only True static best sampled 44.43709350950309 weight 1.5
T 2.0 only False static best sampled 1960401.255601282 weight 1.1
T 2.0 only True static best sampled 30.14917492201325 weight 1.5
T 4.0 only False static best sampled 78016.5738973413 weight 1.3
T 4.0 only True static best sampled 23.868877809393812 weight 1.5
T 8.0 only False static best sampled 34314.312562154664 weight 1.4
T 8.0 only True static best sampled 21.680048601257166 weight 1.5

```
## Programmes de reproduction
Copier les blocs dans les fichiers nommés du même dossier, Python 3, mpmath 1.3.0, numpy 2.3.5, scipy 1.17.0, sympy. Exécuter les scripts. sd_asympt.py calcule les limites numériques ; sd_integral.py contrôle séparément le bilan. Le premier échec à 60 décimales est documenté plus haut.

### sd_phys.py

```python
import mpmath as m
m.mp.dps=180
n=6
def Knet(extra=False):
    K=m.mpf('.2')*m.eye(n)
    edges=[(i,i+1,m.mpf(1)) for i in range(n-1)]
    if extra: edges.append((0,4,m.mpf('1.5')))
    for i,j,k in edges:
        K[i,i]+=k;K[j,j]+=k;K[i,j]-=k;K[j,i]-=k
    return K

def endmap(K,T,R):
    B=m.matrix(n,1);B[0]=1
    A=-K
    H=m.matrix(2*n)
    for i in range(n):
        for j in range(n):
            H[i,j]=A[i,j];H[i,n+j]=-(B*B.T)[i,j]/R
            H[n+i,j]=-K[i,j];H[n+i,n+j]=-A[j,i]
    M=m.expm(H*T)
    return M[:n,n:], M[n:,n:],H
def solution(K,T,R,only):
    X,P,H=endmap(K,T,R)
    M=m.matrix(n);y=m.matrix(n,1)
    for i in range(n):
        for j in range(n):
            M[i,j]=X[i,j] if (i==4 or not only) else P[i,j]-X[i,j]/2
    y[4]=1
    p0=m.lu_solve(M,y)
    x=X*p0;p=P*p0
    W=-m.fdot(p,x)+m.fdot(x,x)/2
    # boundary residuals and positive energy
    assert abs(x[4]-1)<m.mpf('1e-35')
    if only: assert max(abs(p[i]-x[i]/2) for i in range(n) if i!=4)<m.mpf('1e-35')
    else: assert max(abs(x[i]) for i in range(n) if i!=4)<m.mpf('1e-35')
    assert W>=m.fdot(x,x)/2
    return W, x, p0, H

if __name__=='__main__':
    K0,K1=Knet(),Knet(True)
    for R in [m.mpf('.01'),m.mpf(1),m.mpf(100)]:
        for T in [m.mpf('.5'),1,2,4,8]:
            ans=[]
            for only in [False,True]:
                v0,*_=solution(K0,T,R,only);v1,*_=solution(K1,T,R,only)
                ans.extend([float(v0),float(v1),float(v0/v1)])
            print('R',float(R),'T',float(T),'full W0 W1 gain, partial W0 W1 gain:',*[f'{x:.9g}' for x in ans],flush=True)
```

### sd_switch.py

```python
import mpmath as m
from sd_phys import Knet,endmap,solution,n
m.mp.dps=80
R=m.mpf(1);K0,K1=Knet(),Knet(True)
def M(K,T):
 X,P,H=endmap(K,T,R)
 return m.expm(H*T)
def cost(M,only=False):
 X,P=M[:n,n:],M[n:,n:]
 D=m.matrix(n);y=m.matrix(n,1);y[4]=1
 for i in range(n):
    for j in range(n):D[i,j]=X[i,j] if (i==4 or not only) else P[i,j]-X[i,j]/2
 p0=m.lu_solve(D,y);x=X*p0;p=P*p0
 assert abs(x[4]-1)<m.mpf('1e-35')
 if only: assert max(abs(p[i]-x[i]/2) for i in range(n) if i!=4)<m.mpf('1e-35')
 else: assert max(abs(x[i]) for i in range(n) if i!=4)<m.mpf('1e-35')
 return -m.fdot(p,x)+m.fdot(x,x)/2
for T in [m.mpf('.5'),1,2,4,8]:
 mats=[[M(K,m.mpf(i)*T/10) for i in range(11)] for K in [K0,K1]]
 for only in [False,True]:
  fixed=[cost(row[10],only) for row in mats]
  cand=[]
  for a in [0,1]:
   for i in range(1,10):
    cand.append((cost(mats[1-a][10-i]*mats[a][i],only),a,i))
  opt=min(cand)
  best=min(fixed)
  print('T',float(T),'only',only,'best fixed',float(best),'best switched',float(opt[0]),'gain',float(best/opt[0]),'first',opt[1],'fraction',opt[2]/10,'max switching cost',float(best-opt[0]),flush=True)
```

### sd_static_scan.py

```python
import mpmath as m
from sd_phys import Knet,solution
m.mp.dps=80
K0=Knet(False); dK=(Knet(True)-K0)/m.mpf('1.5')
for T in [m.mpf('.5'),1,2,4,8]:
 for only in [False,True]:
  ans=[]
  for i in range(16):
   w=m.mpf(i)/10
   # Some weights may be uncontrollable; no result at singularity.
   try: v,*_=solution(K0+w*dK,T,m.mpf(1),only)
   except (ZeroDivisionError,AssertionError,ValueError): continue
   ans.append((v,w))
  v,w=min(ans)
  print('T',float(T),'only',only,'static best sampled',float(v),'weight',float(w),flush=True)
```

### sd_integral.py

```python
import mpmath as m
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from sd_phys import Knet,endmap,n
m.mp.dps=80
R=m.mpf(1);K0,K1=Knet(),Knet(True)
T=m.mpf('.5'); dt=[m.mpf('.4'),m.mpf('.1')]
H=[endmap(K,d,R)[2] for K,d in zip([K0,K1],dt)]
M=m.expm(H[1]*dt[1])*m.expm(H[0]*dt[0])
X,P=M[:n,n:],M[n:,n:]
y=m.matrix(n,1);y[4]=1
p0=m.lu_solve(X,y)
def arr(x): return np.array(x.tolist(),float)
v=np.concatenate([np.zeros(n),arr(p0).ravel()])
z,w=leggauss(48); integ=0; src=0
for K,h,d in zip([K0,K1],H,dt):
 K=arr(K);h=arr(h);d=float(d)
 for zz,ww in zip(z,w):
  p=expm(h*(zz+1)*d/2)@v
  x=p[:n];u=-p[n]
  integ+=(x@K@x+u*u)*ww*d/2
  src+=(u*x[0]+u*u)*ww*d/2
 v=expm(h*d)@v
print('terminal x residual',np.linalg.norm(v[:n]-arr(y).ravel()))
print('integral dissipated',integ,'stored',.5*v[:n]@v[:n],'total',integ+.5*v[:n]@v[:n],'source integral',src)
```

### sd_asympt.py

```python
import mpmath as m
m.mp.dps=70
def mat(a,c):
 g=m.mpf('.2')
 return -m.matrix([[a+c+g,-a,-c],[-a,a+g,0],[-c,0,c+g]])
def G(A,T):
 lam,V=m.eigsy(A); v=m.matrix(3)
 for i in range(3):
  for j in range(3):
   z=lam[i]+lam[j];v[i,j]=V[0,i]*V[0,j]*m.expm1(z*T)/z
 return V*v*V.T
A0,A1=mat(1,2),mat(2,1)
for T in map(m.mpf,['.1','.03','.01','.003','.001']):
 w0,w1=G(A0,T),G(A1,T)
 P=m.expm(A1*T/2)
 W=P*G(A0,T/2)*P.T+G(A1,T/2)
 print(float(T),float((w0**-1)[1,1]*T**5),float((w1**-1)[1,1]*T**5),float((W**-1)[1,1]*T**3))
```

### sd_other.py

```python
import sympy as s
a,c,g=s.symbols('a c g',positive=True)
L=s.Matrix([[a+c,-a,-c],[-a,a,0],[-c,0,c]])
A=-L-g*s.eye(3); B=s.Matrix([1,0,0]); M=B.row_join(A*B).row_join(A**2*B)
print('P02 det',s.factor(M.det()))
for aa,cc in [(1,2),(3,2),(1,3),(3,3)]:
 print(aa,cc,M.subs({a:aa,c:cc,g:s.Rational(1,5)}).rank(),M.det().subs({a:aa,c:cc}))
# P03 two independent Preisach relays, U=-s*h; switch exactly at threshold
def cycle(th,hs):
 state=-1;W=Q=0.
 for h0,h1 in zip(hs,hs[1:]):
  target=th if state==-1 else -th
  if (state==-1 and h0<target<=h1) or (state==1 and h1<=target<h0):
   W-=state*(target-h0)
   Q+=-2*state*target
   state=-state
   W-=state*(h1-target)
  else: W-=state*(h1-h0)
 assert abs(W-Q)<1e-12
 return state,W,Q
print('P03 A',cycle(1,[0,1.1,0]),'B',cycle(.5,[0,.6,-.6,0]))
# P01 energy/observable after switch; symmetric initial evolution: y=2, E=2; hidden z sign
import math
for T in [0.5,1,2]:
 y1=2*math.exp(-1.5*T);y2=2*math.exp(-.5*T)
 print('P01',T,y1,y2)
```

