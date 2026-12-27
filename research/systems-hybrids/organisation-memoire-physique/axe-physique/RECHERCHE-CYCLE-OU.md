# Axe physique — Écriture cyclique finie, interférence et allocation des modes de relaxation

Direction scientifique : Ir Gilbert BEMWIZ. Programme organisation de la mémoire physique, 27 décembre 2026. Base immuable [qualification P1 et troisième campagne](https://github.com/Gilbert243/AgencityLab/commit/1c1e61c41a0a84355a7e0ba1eb0054139105bf86). P1 demeure classique (réduction White–Lee–Sompolinsky 2004) ; sa candidature n'est pas rouverte. Cette note traite une autre question de conception : quel mélange de modes préexistants actionner à budget de travail fixé lorsqu'une nouvelle information arrive avant effacement complet des anciennes ?

**Statut :** théorème conditionnel dans un modèle harmonique idéal, calculs numériques effectivement exécutés ; aucune validation matérielle. Le modèle de lecture est classique et le problème d'allocation a une réduction vers la théorie de l'estimation distribuée. Les seuils spécialisés sont des conséquences exactes, non une priorité internationale établie. Pas de prépublication revendiquant une nouvelle loi fondamentale sur cette base.

## 1. Antériorités examinées et porte scientifique

- White, Lee & Sompolinsky, *Short-Term Memory in Orthogonal Neural Networks*, PRL 92,148102 (2004), [DOI](https://doi.org/10.1103/PhysRevLett.92.148102), [texte](https://arxiv.org/pdf/cond-mat/0402452), éqs.1–4/8 relues lors de la qualification précédente. La covariance et la restitution MMSE d'un réservoir linéaire à entrée iid sont exactement celles utilisées ici. Pour une cible gaussienne de variance 1, $m_0=R^2_{\rm corr}=v^T C^{-1}v$ et $I=-\tfrac12\ln(1-m_0)$ : changer d'indicateur ne constitue pas une découverte.
- Schmiedl et Seifert, *Optimal Finite-Time Processes in Stochastic Thermodynamics*, PRL 98,108301 (2007), [DOI](https://doi.org/10.1103/PhysRevLett.98.108301), [texte](https://arxiv.org/pdf/cond-mat/0701554), cas I et équations (3–4), établissent l'optimisation du travail du piège harmonique mobile à temps fini et les sauts de bord. Notre calcul de travail est une application de cette méthode avec centres initial/final nuls et déplacement de la moyenne prescrit. On ne confond pas leur problème équilibre-vers-équilibre et cette préparation hors équilibre.
- Nagase et Sagawa, *Thermodynamically optimal information gain in finite-time measurement*, Phys. Rev. Research 6,033239 (2024), [DOI](https://doi.org/10.1103/PhysRevResearch.6.033239), [texte](https://arxiv.org/pdf/2307.16757) : borne atteignable de mesure à durée prescrite, par transport optimal. Leur mesure ponctuelle et le contrôle général de distributions ne sont pas notre cycle stationnaire sans réinitialisation. Les références générales à Landauer ne résolvent pas l'atteignabilité sous dynamique et accès restreints. Ici le travail d'écriture supplémentaire est explicité, non substitué à $k_BT I$.
- Hartich, Barato, Seifert, *Sensory capacity: an information theoretical measure of the performance of a sensor*, PRE 93,022116 (2016), [texte](https://arxiv.org/pdf/1509.02111) : distingue information instantanée et information du signal obtenue à partir de l'historique du capteur, analyse la dissipation dans les Langevin couplés. Leur distinction motive le contrat d'accès limité à la lecture présente.
- Still et al., *Thermodynamics of Prediction*, PRL 109,120604 (2012), [DOI](https://doi.org/10.1103/PhysRevLett.109.120604), [texte](https://arxiv.org/abs/1203.3271) : information non prédictive et dissipation. Notre tâche est précisément la restitution de l'entrée courante après un délai, pas la prédiction d'une entrée iid future.
- Ganguli, Huh & Sompolinsky (2008), [texte](https://pmc.ncbi.nlm.nih.gov/articles/PMC2596211/) : mémoire de Fisher et gestion du bruit ; ne pas confondre le conditionnement sur toutes les autres entrées et l'interférence des anciennes entrées inconnues.
- **Antériorité décisive pour le problème d'optimisation :** Fang & Li, *Power Constrained Distributed Estimation with Correlated Sensor Data* (IEEE Transactions on Signal Processing 2009), [DOI](https://doi.org/10.1109/TSP.2009.2020033), [texte des auteurs](https://personal.stevens.edu/~hli/papers/FangLi09a.pdf), §II éqs.1–7 examinées par la contre-expertise indépendante. Leur modèle observation corrélée générale, transmission analogique à gains et bruits indépendants, budget pondéré et minimisation MSE contient exactement la formulation ci-dessous. Leur méthode utilise une approximation de l'objectif ; ne pas confondre équivalence du problème et présence de notre solution fermée dans l'article.
- Chaudhary, Vandendorpe, *Adaptive Power Allocation in Wireless Sensor Networks with Spatially Correlated Data and Analog Modulation: Perfect and Imperfect CSI* (2010), [DOI/document intégral](https://doi.org/10.1155/2010/817961), §§2–3, équations (1–17), théorème 1, allocation/activation. Leur problème de source gaussienne, signaux auxiliaires corrélés, gains d'amplification et récepteurs indépendants contient le nôtre sous substitution décrite en §5. Ils donnent optimisation convexe des puissances et méthodes KKT/approximation ; nous exploitons la structure de covariance particulière. Il serait abusif de présenter le problème d'allocation ou son traitement convexe comme nouveau.

Lecture par passages discriminants disponibles, non lecture exhaustive de chaque publication. Les antériorités expliquent déjà les briques et permettent la prédiction via composition. L'intérêt résiduel est une formule de dimensionnement conditionnelle et des régimes explicites pour ce support physique, à éprouver ci-dessous. Le coût complet reste absent des expériences physiques accessibles ; pas de revendication industrielle.

## 2. Contrat physique et bilan (test de cohérence dimensionnelle)

Modes indépendants, ressorts harmoniques de raideurs $k_i>0$ N/m, frictions $\gamma_i>0$ kg/s, température commune $T>0$ K, taux $\lambda_i=k_i/\gamma_i$ s⁻¹. Entrées scalaires $U_j\sim N(0,1)$ iid (sans dimension), indépendantes de l'état dû aux cycles antérieurs et des fluctuations thermiques. Chaque cycle de durée $\tau=w+h>0$ comprend écriture $w>0$, maintien passif $h\ge0$, puis lecture instantanée de tous les modes. Pendant écriture le centre du piège $i$ est $p_i(t)U_j$, $t\in[0,w]$, avec centres nuls avant et après écriture, autorisant des sauts idéaux de commande aux extrémités. Durant maintien centre nul. Une seule source courante disponible au contrôleur, pas d'échantillon ancien ni de rétroaction par lecture de l'état précédent, pas d'effacement actif, pas de raideur variable ni commande de rétroaction, pas de changement du support entre cycles. Le lecteur connaît les paramètres, seulement l'état présent, et ne conserve pas les lectures précédentes. Il est idéalement non invasif et sans bruit additionnel. Comparateurs de même contrat et mêmes modes : choisir un mode seul, répartir uniformément, optimiser les amplitudes conjointement. Les changements de contrat ne sont pas des comparaisons à coûts égaux.

Overdamped FDT :

```math
dx_i=-\lambda_i[x_i-p_i(t)U_j]dt + \sqrt{2 k_BT/\gamma_i}\,dB_i .
```

$\sigma_i^2=k_BT/k_i$ m². La moyenne due à l'entrée courante est $q_i(t)U_j$, $q_i(0)=0$, $\dot q_i=-\lambda_i(q_i-p_i)$. Avec amplitude d'écriture finale $g_i=q_i(w)$ (m), l'amplitude à la lecture en unités de bruit thermique est $a_i=g_i e^{-\lambda_i h}/\sigma_i$ (sans dimension). Les centres de pièges nuls sont retrouvés avant maintien. L'état antérieur ne disparaît pas : il évolue librement. Conditionner sur l'échantillon courant et moyenner sur les anciens suffit au calcul du travail, car $U_j$ et l'état d'entrée du cycle sont indépendants, et leur covariance est nulle.

Pour potentiel $k_i(x_i-p_i U_j)^2/2$, travail signé d'actionnement moyen sur écriture, sauts compris :

```math
\begin{aligned}
W_i &= k_i\int_0^w(p_i-q_i)\,dp_i
     = k_i\int_0^w p_i\,dq_i\\
    &= \tfrac{k_i}{2} g_i^2 + \gamma_i\int_0^w \dot q_i^2\,dt\\
    &\ge (k_i/2+\gamma_i/w)g_i^2.
\end{aligned}
```

Première égalité : $E[U_j^2]=1$, $\mathbb E[x_iU_j]=q_i$ et les termes des signaux précédents sont nuls. Seconde : intégration de Stieltjes (terme $p_i dp_i$ évalué en moyenne des extrémités aux sauts), $q_i$ continu et $p_i=0$ aux bornes extérieures, $\int p_i dp_i=0$ avec la variation exacte du potentiel aux sauts. Troisième : $p_i=q_i+\dot q_i/\lambda_i$. Dernière : Cauchy–Schwarz sur temps. Égalité par $q_i(t)=g_i t/w$, $p_i=q_i+g_i/(w\lambda_i)$ à l'intérieur et sauts de bord. Sans autorisation de sauts, cette valeur devient une borne ou un infimum approchable avec commande rapide, non forcément atteinte avec force/vitesse bornées. $W_i$ est en J ; aucun terme de contrôle de raideur ou extraction de travail au maintien (centre fixe). À l'état stationnaire cyclique, l'énergie moyenne du mode au même instant du cycle est inchangée et ce travail signé est dissipé en chaleur nette moyenne du modèle. L'énergie stockée excédentaire à lecture $k_i\operatorname{Var}_{signal}(x_i)/2$ n'est pas ce travail.

Donc travail minimal écrit :

```math
E=\sum_i c_i a_i^2,\quad
c_i=k_BT\left(\frac12+\frac{1}{\lambda_i w}\right)e^{2\lambda_i h}.
```

$c_i>0$ en joules ; $a_i^2$ sans dimension. L'actionnement actuel coûte, le code thermique se dégrade pendant maintien sans travail de maintien injecté et le stock antérieur interfère dans le cycle suivant. La température choisie est commune et constante, hypothèse contrôlable expérimentale. Pas de conversion lecture/bit→joule sans modèle.

## 3. Réalisation stationnaire et frontière de restitution du symbole courant

En coordonnées normalisées $Y_j=(x_i/\sigma_i)$ à lecture,

```math
Y_j=R Y_{j-1}+a U_j+\xi_j, \quad
R=\operatorname{diag}(r_i),\ r_i=e^{-\lambda_i\tau},\quad
\xi_j\sim N(0,I-R^2).
```

FDT impose variance thermique stationnaire $I$, indépendante de la contribution du signal. La covariance de « l'ancien » signal est $D_a K D_a$, avec $D_a=\operatorname{diag}(a_i)$ et

```math
K_{ij}=\sum_{k\ge1}(r_i r_j)^k=\frac{r_i r_j}{1-r_i r_j}.
```

La lecture est le canal scalaire gaussien à sortie vectorielle $aU_j+N_j$, où $N_j$ indépendant de $U_j$, covariance $I+D_a K D_a$. Le meilleur estimateur est la moyenne conditionnelle, de MSE $1/(1+SNR)$; information mutuelle $I(U_j;Y_j)=\frac12\ln(1+SNR)$ nats avec

```math
SNR=a^T(I+D_a K D_a)^{-1}a.
```

Pour un seul mode $SNR=a^2/[1+a^2 r^2/(1-r^2)]$. Avec cible $J>0$ nats et $s=e^{2J}-1$, l'effort optimal :

```math
E^*(J)=\frac{c s}{1-s\,r^2/(1-r^2)} \quad \text{si } J<-\ln r,
```

et aucune amplitude finie ne satisfait $J\ge-\ln r$, à paramètres fixes; $J=0$ donne $E=0$. La limite $-\ln r=\lambda\tau$ vient de l'interférence actuelle/passée, pas d'une borne thermodynamique universelle de l'information. Réduire la relaxation augmente la persistance mais, à service de remplacement imposé, conserve un reste qui réduit la précision du symbole courant. Accélérer la relaxation augmente en revanche la dépense d'écriture pour maintenir jusqu'à lecture $(e^{2\lambda h})$. Pour $h=0$, $c/k_BT=1/2+1/(\lambda w)$ décroît et le mode rapide est favorisé aussi à faible budget : le maintien est décisif.

**Contre-exemple au plafond universel :** si le lecteur dispose gratuitement de la lecture précédente $Y_{j-1}$, il peut calculer $Y_j-RY_{j-1}=aU_j+\xi_j$, SNR scalaire $a^2/(1-r^2)$, croissant sans limite. Stockage externe, accès historique, contrôle d'état, feedback ou reset sont d'autres contrats et leurs coûts doivent compter. Le plafond n'est donc ni une loi de Landauer, ni une quantité d'énergie, ni indépendant du contrat.

## 4. Formulation exacte de l'organisation optimale

### Théorème (n modes fixes, budget E strictement positif)

Soient $c_i>0$, $K$ tel que ci-dessus. Pour un budget de travail d'actionnement $E>0$,

```math
V_*(E)=\min_{\mathbf 1^T z=1}\left[z^T K z+
\frac{(\sum_i\sqrt{c_i}|z_i|)^2}{E}\right],
\qquad
I_*(E)=\tfrac12\ln(1+1/V_*(E)).
```

L'allocation qui réalise l'optimum est

```math
a_i^2=\frac{E|z_i|}{\sqrt{c_i}\sum_j\sqrt{c_j}|z_j|}.
```

Les signes des $a_i$ peuvent être fixés positifs par choix d'orientation des modes ; ceux de $z_i$ restent libres et peuvent être négatifs. L'amplification de lecture n'est cependant pas gratuite dans un dispositif complet.

**Preuve.** Pour chaque $a_i\ne0$, on peut diviser la lecture par $a_i$ : mesure $U_j$ plus bruit de covariance $K+\operatorname{diag}(1/a_i^2)$. L'estimateur linéaire non biaisé $z^T\tilde Y$ avec $\sum z_i=1$ a variance conditionnelle $z^T K z+\sum z_i^2/a_i^2$. Son minimum est $1/SNR$, et pour source gaussienne l'information est exactement fonction de ce minimum, même si l'estimateur MMSE applique en outre une contraction bayésienne. Si $a_i=0$, le mode n'informe pas (seule fluctuation thermique indépendante), donc $z_i=0$. Cauchy–Schwarz donne $(\sum\sqrt{c_i}|z_i|)^2\le(\sum c_i a_i^2)(\sum z_i^2/a_i^2)$ avec égalité à l'allocation annoncée, y compris zéros de support. Éliminer les $a_i$ pour chaque $z$ donne le minimum joint global, sans approximation. $K\succeq0$ car Gramien des puissances ; la norme pondérée carrée est convexe. Le minimum existe (fonction coercive pour $E,c_i>0$), et si les $r_i$ sont distincts positifs, $K\succ0$ par Vandermonde ; minimum alors unique en $z$. L'optimisation peut s'écrire comme programme convexe à contraintes linéaires et terme quadratique, en introduisant $t_i\ge\pm z_i$. Aucun avantage asymptotique de calcul n'est revendiqué ; la formulation offre directement le support de modes et les amplitudes physiques.

Si la cible $J>0$ est plutôt imposée, $s=e^{2J}-1$, on obtient aussi

```math
E^*(J)=\min_{\mathbf1^Tz=1\ :\ z^TKz<1/s}
\frac{\left(\sum_i\sqrt{c_i}|z_i|\right)^2}{1/s-z^TKz}
```

et infaisabilité à domaine vide. Cette frontière non universelle incorpore durée d'écriture, durée de maintien, coût moyen et interférence temporelle.

**Limite haute énergie :** avec modes distincts et tous activés, $S=\sum_{j\ge0}R^j aa^T(R^j)^T$ est défini positif ; $G=RSR^T=S-aa^T$. Dans la limite où le signal domine le bruit thermique, $\det S/\det G=1/|\det R|^2=1+a^T G^{-1}a$. Donc $I_*\to-\ln|\det R|=\tau\sum_i\lambda_i$, non atteint à énergie finie avec bruit thermique positif. Avec valeurs propres identiques ou modes non excités, le calcul porte sur le sous-espace atteignable, pas tous les modes : exemple $r_1=r_2=r$, même source, plafond $-\ln r$, non $-2\ln r$. Pour modes sans bruit et stationnaire avec densité et entropies différentielles finies, l'identité est directe même sans hypothèse gaussienne : $h(Y_j|U_j)=h(RY_{j-1})=h(Y_j)+\ln|\det R|$. Avec un bruit indépendant de $(Y_{j-1},U_j)$, et les mêmes hypothèses de densité et d'entropies finies, $h(RY_{j-1}+\xi)\ge h(RY_{j-1}+\xi|\xi)=h(RY_{j-1})$ ; la même borne s'étend donc au cas bruité non gaussien si le système est stationnaire, l'entrée indépendante et $R$ inversible. Ce sont un changement de variable et une monotonie conditionnelle d'entropie connus, non un nouveau théorème général de mémoire.

### Cas de conception à deux modes : quatre régimes

Supposons $1>r_1>r_2>0$, $0<c_1<c_2$, soit un mode plus lent mais moins cher à écrire et maintenir jusqu'au délai choisi. Pour $z=(u,1-u)$ l'objectif est la quadratique par morceaux

```math
V(u)=K_{11}u^2+2K_{12}u(1-u)+K_{22}(1-u)^2+
\frac{(\sqrt{c_1}|u|+\sqrt{c_2}|1-u|)^2}{E}.
```

Sur les trois intervalles $(-\infty,0],[0,1],[1,\infty)$, on minimise la quadratique par sa racine dérivée tronquée à l'intervalle. Comme $K_{11}>K_{12}>K_{22}$, les dérivées unilatérales aux points 0 et 1 donnent, en joules,

```math
E_1=\frac{(\sqrt{c_2}-\sqrt{c_1})\sqrt{c_1}}{K_{11}-K_{12}},\quad
E_2=\frac{(\sqrt{c_2}-\sqrt{c_1})\sqrt{c_2}}{K_{12}-K_{22}},\quad
E_3=\frac{(\sqrt{c_2}+\sqrt{c_1})\sqrt{c_2}}{K_{12}-K_{22}}.
```

$E_1<E_2<E_3$ : $K_{11}-K_{12}>K_{12}-K_{22}$ par $(e_1-e_2)^T K(e_1-e_2)>0$, et $\sqrt{c_1}<\sqrt{c_2}$. Pour $0<E\le E_1$, $u=1$ (lent seul) ; $E_1<E<E_2$, $0<u<1$ (combinaison positive) ; $E_2\le E\le E_3$, $u=0$ (rapide seul) ; $E>E_3$, $u<0$ (le lent est réintroduit à poids de restitution négatif pour annuler partiellement le vieux signal). La dérivée à droite de 1 est positive : $u>1$ ne peut être optimum dans ces hypothèses. Aux frontières les formules coïncident, avec support nul d'un mode. Ce retour non monotone à un mode lent n'est pas une nouvelle physique : c'est une conséquence quantitative de l'interférence corrélée et du coût de traduction du piège. Si $c_1\ge c_2$ ou si les taux sont égaux, ne pas appliquer automatiquement les quatre régimes. 

Exemple adimensionné sur un cycle $w=h=1\,s$, $\lambda_1=.2\,s^{-1},\lambda_2=1.5\,s^{-1}$ ; $c_1/k_BT=8.2050,c_2/k_BT=23.4331$; plafond 3.4 nats, seuils $E_1/k_BT=7.2444, E_2/k_BT=298.5898, E_3/k_BT=1164.1253$. Ce sont valeurs de modèle, pas caractéristiques d'un matériel mesuré.

| Budget $E/k_BT$ | I optimal (nats) | I lent seul | I rapide seul | $z_1$ |
|---:|---:|---:|---:|---:|
| 0.1 | .005998 | .005998 | .002129 | 1 |
| 10 | .243260 | .238450 | .177540 | .811111 |
| 100 | .835386 | .374188 | .826506 | .080701 |
| 1000 | 1.839202 | .397251 | 1.839202 | 0 |
| 100000 | 3.292760 | .399972 | 2.955059 | -.042224 |

Grand budget = grande amplitude potentielle et risque de sortie du régime harmonique ; le dernier exemple illustre le mécanisme mathématique, ne prouve aucune rentabilité physique. Une architecture hybride n'est pas toujours avantageuse : deux plages où un seul mode est optimal.

## 5. Comparaison internationale et portée scientifique exacte

Le problème séparé de lecture est déjà contenu dans la théorie du réservoir bruité. La stationnarité et le changement de variable donnent le plafond sans nouveau principe physique. Le problème joint est exactement un canal AF gaussien : chaque capteur reçoit $U+N_i$ avec bruit corrélé $K$ indépendant de $U$, amplifie par $a_i$, puis subit un bruit indépendant de variance unitaire. L'estimateur LMMSE minimise le MSE selon le même objectif. La réduction exacte au modèle général de Fang & Li 2009 §II, éqs.1–7 : observations $X_{obs}=U\mathbf1+N$, covariance $R_x=\mathbf1\mathbf1^T+K$ ; canal $D_{g\beta} X_{obs}+\eta$, covariance de $\eta$ égale à $I$ ; choisir $g_i^2=(1+K_{ii})/c_i$, $a_i=g_i\beta_i$, donne $\sum_i\beta_i^2(R_x)_{ii}=\sum_i c_i a_i^2$ et la même MSE, donc exactement le même problème d'optimisation. Cette réduction ne dépend pas d'une hypothèse de corrélation géographique. C'est aussi un cas de la formulation en covariance générale de Chaudhary–Vandendorpe 2010 (leur application géographique particulière n'est pas identique à notre covariance de retards). Leur formulation de minimisation en fonction des puissances et la limite de réception idéale couvrent le problème d'estimation ; le coût physique d'actionnement provient de Schmiedl–Seifert/transport optimal. Le raccourci Cauchy–Schwarz est classique. Les régimes fermés calculés utilisent la structure particulière $K$ et le coût fini $c$, mais ne constituent pas une réduction inverse vers un problème physique universel.

Avant : étude du bruit et de la capacité du réservoir, coût optimal de transport en temps fini, allocation de puissance pour signaux corrélés étaient disponibles. Après : instanciation qui permet de calculer, sans simulation lourde, quel mode harmonique écrire ou réintroduire à poids négatif dans le contrat cyclique précis ; formule conditionnelle joindre rétention, interférence, préparation et travail. Sans cette note : la même frontière reste accessible à combinaison et optimisation standard ; aucun principe scientifique inédit indispensable n'a été établi. **Qualification : utile comme conception spécialisée et comparateur, priorité internationale non démontrée, pas de loi originale revendiquée.** Une recherche documentaire plus large qui établirait ou exclurait l'identité exacte des seuils ne suffit pas à rendre substantielle une simple solution par substitution. Pas de manuscrit ni relance automatique.

## 6. Épreuves effectivement réalisées

Fichiers [script](verification-cycle.js), [résultats](resultats-cycle.json). Exécution en moteur JavaScript V8, double précision ; le script autonome ne nécessite pas de dépendance, peut être relancé via `node verification-cycle.js`. 

- 1 944 configurations distinctes de $r_1,r_2,c_1,c_2,E$. Minimum analytique quadratique par morceaux comparé au meilleur de 1 001 répartitions uniformément espacées de budget, soit 1 945 944 points d'allocation. À l'allocation issue du minimum, calcul indépendant de l'information par inversion explicite 2×2 : zéro divergence à tolérance $10^{-8}$ nat. Maximum $I_{grille}-I_{exact}=2.22×10^{-16}$, maximum $I_{exact}-I_{grille}=4.7417×10^{-5}$, ce dernier dû au pas de grille. Ce ne sont pas 1,9 million d'expériences physiques.
- 5 simulations stationnaires à 250 000 cycles enregistrés après 2 000 cycles de chauffe chacune, tirages normaux Box–Muller, LCG entier seed 19990909. On a utilisé la récurrence OU exacte aux instants d'échantillonnage, pas une discrétisation Euler. Les covariances estimées et informations gaussiennes sont dans JSON. Écart max MI observé 0.00147 nat, dû à l'estimation finie (aucun intervalle de confiance ni prétention de précision instrumentale).
- Cas dégénéré $r_1=r_2=.6,c_1=c_2=1$ : $E=10^8$, $I=.510825618$ proche de $-\ln .6=.510825624$, pas double plafond. Les seuils d'exemple, le comparateur mode unique et les amplitudes sont dans JSON.

Le test numérique ne remplace pas la preuve ; il vérifie l'algorithme de deux modes et la moyenne stationnaire. L'optimum global sur modes physiques non harmoniques, sur fréquences, contraintes de masse/volume, sur contrôle feedback ou coûts du lecteur n'est pas démontré. Les modes sont donnés, pas construits sous un budget matière ; la dimension $dim Y=n$ est fixée.

## 7. Coûts omis, protocoles et changements de support

| Nature | Prise en compte et unité |
|---|---|
| Travail signé d'écriture | J par cycle, minimum dans classe de translations; sauts de commande idéaux |
| Énergie stockée à instant de lecture | $\frac{k_BT}{2}\sum a_i^2/(1-r_i^2)$, en J, excès au-dessus de l'équilibre; non additionnée à travail, non borne du maximum (gaussien non borné) |
| Travail injecté pendant maintien | nul pour potentiel fixe; dissipation passive de stock, aucun maintien actif |
| Puissance moyenne actionneur | $E/\tau$ si budgets saturés; pas de limite de puissance instantanée ni rendement moteur |
| Acquisition, déplacement de source, contrôle, lecteur, calcul de combinaison, synchronisation | hors modèle, coûts positifs/non mesurés en pratique; lecture multimode peut annuler le bénéfice |
| Course, force, vitesse, bande passante, fabrication | non bornées ici; une contrainte réelle peut empêcher égalité, limiter amplitude et faire disparaître dernier régime |
| Thermodynamique d'effacement | aucune remise à zéro matérielle ; l'ancien signal se relaxe et interfère. Toute remise à zéro ou mémoire externe est un autre processus à comptabiliser |

Le potentiel harmonique peut modéliser une particule piégée mécaniquement ou une charge/voltage sur circuits RC linéaires à bruit thermique, après identification explicite des variables énergie/temps/bruit; la même récurrence ne donne pas équivalence de coût ou de matière. Les systèmes métastables à état discret, mémoire hystérétique ou systèmes biologiques actifs ne vérifient pas automatiquement ces hypothèses. Un support à barrière activable peut découpler écriture et rétention mais le travail de modulation, les erreurs et la réinitialisation changent le contrat. Comparer honnêtement implique mesures et tâche identique.

Protocole falsifiable si une réalisation devient pertinente : deux pièges indépendants à même bain, taux de relaxation calibrés (temps d'autocorrélation thermique), acquisition d'entrées pseudo-indépendantes gaussiennes, modulation selon trajectoire optimale limitée par bande passante réelle; enregistrer simultanément positions et commandes. Estimer la covariance des états à lecture et la covariance entrée-position à l'aide de séries répétées, bruit du lecteur et erreur de calibration; comparer travail signé cycle et information conditionnelle mesurée; faire varier $w,h,E$ et tester le support optimal près des trois seuils. Contrôles mode unique, amplitudes allouées uniformément et meilleure solution du programme convexe, même horizon et coût actionneur. Vérifier type/distribution des entrées, l'indépendance des sources thermiques et stationnarité; mesurer puissance de lecture, préparation, saturation et contrôleur. Si seuils tombent hors plage de déplacement harmonique ou coût complet rend l'hybride dominé, abandonner l'application plutôt que déformer la revendication. Aucune expérience matérielle ne fut engagée, aucune dépense. La vérification indépendante a confirmé les dérivées unilatérales des trois seuils et le bilan de travail sous les hypothèses précisées ; elle a également identifié Fang & Li 2009 et généralisé la borne par entropie conditionnelle. La qualification est donc volontairement déclassée en exemple spécialisé classique, sans priorité revendiquée.

**Verdict :** résultat conditionnel exact, instrumentation non disponible, antériorités fortes et combinaison directe; référence de conception ouverte à contre-expertise, non théorème universel ni découverte certifiée. Pas de réouverture P1, aucune utilisation artificielle de l'agencité.
