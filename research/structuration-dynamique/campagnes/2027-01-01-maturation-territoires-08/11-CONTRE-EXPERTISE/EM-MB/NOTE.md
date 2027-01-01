# Contre-expertise transversale : régularisation positive singulière, diffusion de phase et coût de préparation

Direction scientifique : Ir Gilbert BEMWIZ, 1er janvier 2027. Investigation contradictoire distincte du rapport T03, sans modification des carnets originaux. Sources : passage 08 T03 (rapport blob `1eca9236ca6ad2c6820581143ea333114d3045db`), théorème 7/MB du triple (blob `1cae674e083c6abd094d305ccf63a152ae113700`) et ME2, partie C du prolongement T05. Aucun résultat expérimental, aucune nouvelle grandeur physique ni géométrie agencitique.

## 1. Contrats et jugement sur le théorème MB

Le théorème 7 est correct sous ses hypothèses euclidiennes de dimension finie et développement en norme A(t)=A0+t A1+o(t), λt²→γ>0. Son argument variationnel borne les minimisateurs et décompose un vecteur suivant K=ker A0 et H=K^⊥. L'injectivité de A0 sur H donne h_t=O(t); minimiser la limite sur h détermine le résidu effectif E=Q_c A1|K, projection hors de im A0. Le minimiseur unique dans K entraîne bien convergence en norme d'opérateur par vérification sur une base finie. La dépendance aux ordres supérieurs lorsque λt²→∞ est correctement signalée. Aucune continuité uniforme sans hypothèse spectrale ou contrôle uniforme du reste n'en découle.

En T03, la boucle de diffusion est régie par un **opérateur orienté complexe** A_δ=1−rα, r∈[0,1), α=ρ e^{iφ}, ρ≤1. Le coupleur unitaire a t_c²=1−r²; H=(r−α)/(1−rα). Le changement d'échelle δ=1−r, ρ=1−dδ, φ=cδ donne A_δ=δ(1+d−ic)+O(δ²) et H→(d−1−ic)/(d+1−ic). Ici d≥0 et c∈R. Il s'agit d'un problème stationnaire harmonique à port propagatif, non d'une minimisation de pénalité. Peut-on transférer le théorème MB à la sortie de diffusion en ne conservant que la forme A* A ?

## 2. Impossibilité de reconstruire uniformément une réponse complexe à partir du seul opérateur régularisé positif

**Témoin exact.** Pour une boucle sans pertes, comparer à r=1−δ les deux phases φ_±=±cδ, c≠0, mêmes bases de port, même coupleur, et même référence physique de phase. Alors
\[
A_{+}=1-r e^{ic\delta},\qquad A_-=\overline{A_+}.
\]
Pour toute δ et tout λ>0, A_+*A_+=A_-*A_- exactement, donc R_+=(1+λ|A_+|²)^{-1}=R_-; la totalité de cette famille de régularisations positives, et pas seulement son spectre, est identique. Dans le contrat de MB ici A0=0, K=C, E=1∓ic (on peut identifier C à R² euclidien, et la multiplication complexe à un opérateur réel). Pour λδ²→γ,
\[
R_\pm\to [1+\gamma(1+c²)]^{-1}.
\]
Ce résultat correspond exactement à MB appliqué à la forme normale. En revanche,
\[
H_+\to -\frac{1+ic}{1-ic},\qquad
H_-\to -\frac{1-ic}{1+ic}.
\]
La distance limite vaut 4|c|/(1+c²), et atteint 2 pour c=1, où les réponses tendent vers −i et +i. C'est la différence maximale entre deux amplitudes unitaires. Une réorientation de la base **globale** entrée/sortie identique pour les deux modèles ne transforme pas l'une en l'autre; la phase relative est mesurable par référence commune. Sans référence sensible à la phase, les puissances stationnaires sont égales et ce contraste n'est pas observable.

**Impossibilité uniforme déduite.** Toute prédiction de H reposant uniquement sur R(t) ou même sur la famille entière {R_λ(t): λ>0}, sur r et sur ρ, à valeurs identiques dans les deux cas, donne nécessairement la même valeur prédite. Par inégalité triangulaire, son erreur maximale sur les deux réalisations est au moins |H_+−H_-|/2; elle tend donc à au moins 1 pour c=1. L'inversion positive ne garantit pas de modèle réduit fidèle à la diffusion complexe, malgré une convergence de R exacte. L'obstruction est la perte de l'orientation/phase de l'opérateur de fermeture, détruite par son produit de Gram. Ce résultat ne réfute pas MB : le théorème répond correctement à une question de pénalisation positive, distincte d'une question de sortie complexe. Conserver le bloc de projection résiduel orienté E et le raccordement de ports, ou des mesures de phase suffisantes ; ne pas identifier la classe d'équivalence positive à une congruence de diffusion.

**Condition d'uniformité extérieure.** Sur les boucles dont r≤r_max<1 (norme de retour strictement contractante, ρ≤1), l'identité exacte
\[
H(\alpha)-H(\alpha') =
-\frac{(1-r²)(\alpha-\alpha')}{(1-r\alpha)(1-r\alpha')}
\]
donne |ΔH|≤(1+r_max)/(1-r_max)|Δα|. Avec r variable approchant 1 mais ρ,ρ'≤ρ_max<1, on a alternativement |ΔH|≤|Δα|/(1−ρ_max)². Les deux bornes sont uniformes dans ces classes, pas dans la zone jointe rρ→1. La singularité de l'opérateur interne ne peut donc être confondue avec un changement de rang quelconque de contrainte réelle.

## 3. Budget de stockage et de durée : un contraste de phase d'ordre un a des conditions nécessaires

### A. Relation exacte entre amplification stationnaire et circulation

Avec la même normalisation (amplitudes de port normalisées par racine de puissance, entrée x non nulle), la sortie du coupleur vers la boucle vaut v_α=−t_c x/(1−rα) et la circulation après un tour u_α=α v_α. L'identité de la section 2 implique exactement :
\[
|\Delta H|=|\Delta\alpha|\, \frac{|v_\alpha|}{|x|}\frac{|v_{\alpha'}|}{|x|}.
\]
Écrire G_v=|v_α|²/|x|², gain de puissance circulante à cet emplacement, non gain de puissance extérieure. Pour un contraste ≥h>0 avec |Δα|≤ε, il faut √(G_v G_v')≥h/ε. Donc au moins l'une des circulations normalisées atteint h/ε, et si chacune est bornée par M, le contraste est au plus Mε. C'est un critère conditionnel de robustesse stationnaire avec budget de circulation, indépendant de la paramétrisation des deux matériaux. Cas sans pertes : G_u=G_v, H unitaire, aucune amplification de puissance extérieure. L'énergie réellement stockée demande la durée effective du tour et la définition du mode; le rapport de puissance seul n'est pas une énergie. Pour une entrée constante de puissance fixée et tour de durée fixe, une circulation croissante correspond à une énergie interne croissante. Pour une puissance d'entrée qui diminue avec ε, ce coût absolu peut rester fini; ne pas revendiquer une divergence universelle d'énergie consommée.

### B. Impossibilité à horizon court pour toute entrée d'énergie bornée

Écrivons la boucle à n pas, circulation initiale nulle, excitation arbitraire x_0,...,x_{N-1} :
\[
 u_{n+1}=\alpha(-t_c x_n+r u_n),\qquad y_n=r x_n+t_c u_n.
\]
Les amplitudes sont normalisées par racine d'énergie par pas de durée constante. Le noyau d'impulsion extérieur est h_0=r et h_j=−t_c² r^{j-1}α^j pour j≥1. Une autre réalisation α' partage le même r et la préparation initiale. Par identité a^j−a'^j=(a−a') Σ_{k=0}^{j-1} a^k a'^{j-1-k}, |α^j−α'^j|≤j|α−α'| pour |α|,|α'|≤1. La norme induite ℓ²(N) de la différence des opérateurs de sortie est bornée par l'inégalité triangulaire des opérateurs de retard causaux (chacun de norme ≤1) :
\[
\frac{\|y-y'\|_{\ell^2(N)}}{\|x\|_{\ell^2(N)}}\le (1-r²)|\Delta\alpha|\sum_{j=1}^{N-1}j r^{j-1}
\le (1-r²)|\Delta\alpha|\frac{N(N-1)}{2}.
\]
L'autre borne simple issue de la passivité de chacune des boucles, à énergie initiale nulle, est 2. Ainsi si r=1−δ, |Δα|≤Cδ et Nδ→0, le contraste relatif est O((Nδ)²)→0 **uniformément pour toutes les entrées sur cet horizon**, et pas seulement une excitation constante. La singularité stationnaire ne fournit donc pas automatiquement une capacité de distinction à durée fixée même pour une excitation optimisée d'énergie bornée. La borne est une conséquence exacte de causalité, passivité et convolution. Toute préparation initiale différente constitue un autre contrat et doit être comptabilisée.

La preuve de passivité temporelle découle à chaque pas de |x_n|²+|u_n|²=|y_n|²+|v_n|², u_{n+1}=αv_n, donc perte (1−ρ²)|v_n|²≥0. Sommation des pas : énergie de sortie plus stockage final et pertes ne dépassent pas l'entrée plus stockage initial. La norme extérieure ne peut donc pas amplifier l'énergie de l'entrée. La différence de sorties de phase est une quantité de discrimination, non une puissance créée.

### C. Le coût de durée ne force pas un coût d'énergie totale divergent dans le modèle idéal

La borne précédente exige Nδ non négligeable pour un contraste d'ordre un. Mais avec entrée x_n=1/√N et Nδ→τ>0, la somme des énergies entrantes vaut exactement 1, indépendante de δ. Pour φ_±=±cδ, et ρ=1, le rapport de sortie au n-ième pas est
\[
H_n(\alpha)=r-(1-r²)\alpha\frac{1-(r\alpha)^n}{1-r\alpha}.
\]
Lorsque nδ→s∈[0,τ],
\[
H_n\to h_\pm(s)=1-\frac{2(1-e^{-(1\mp ic)s})}{1\mp ic}.
\]
La convergence est uniforme pour s dans tout compact fini, par développement de ln(rα) en δ et stabilité du dénominateur réel normalisé. La distance des deux sorties sur N pas converge donc (somme de Riemann) vers
\[
\|y_+-y_-\|_2²\to \frac1\tau\int_0^\tau|h_+(s)-h_-(s)|²ds>0
\]
si c≠0, puisque près de s=0 la différence est −2ic s²+O(s³). On peut maintenir une discrimination d'énergie intégrée non nulle avec énergie d'entrée totale bornée en **allongeant la durée** et en réduisant la puissance. La circulation normalisée par puissance entrante diverge, mais la circulation absolue rapportée à l'énergie initiale totale n'est pas obligée de diverger. Pas de revendication sur détecteur bruité de durée finie, phase de référence, énergie consommée par la mesure ou réalisation matérielle. Le temps, la puissance, l'énergie totale et le rapport signal/bruit sont des contrats indépendants. Pour convertir la distinction mathématique en avantage de capteur, ces coûts doivent tous être mesurés.

## 4. Transposition ME2 : Schur positif ou négatif et vitesse de préparation sont deux notions

ME2-C relie la rigidité d'une terminaison électrique statique H et les pôles dynamiques d'une classe électromécanique. La preuve de signe du mode réel croissant est correcte pour P,D,R>0 et secteur électrique N>0, absence de couplage gyroscopique ou actif. Attention : **un équilibre dont le Schur est négatif n'a pas une fonction de stockage quadratique positive autour de lui**; les mécanismes de dissipation sont passifs, mais la linéarisation est autour d'un potentiel selle. Ne pas qualifier l'instabilité comme celle d'un système stable passif muni d'un stockage positif au sens usuel.

Considérons le sous-cas scalaire M>0 mécanique, D>0 amortissement, R>0 relaxation électrique, N>0 courbure électrique et couplage C, tous fixés. Posons une famille de rigidité mécanique K(δ)=C²/N+κ δ². Le Schur statique est κδ²; la condition exacte de ME2 reste pour tout δ>0. Le polynôme spectral réduit près de σ=0 est
\[
S(\sigma,\delta)=M\sigma²+D\sigma+\kappa\delta²+
\frac{C²}{N}-\frac{C²}{N+R\sigma}.
\]
Comme S(0,0)=0 et ∂_σ S(0,0)=D+C² R/N²>0, le théorème des fonctions implicites fournit une branche réelle de racines
\[
\sigma(\delta)=-\frac{\kappa}{D+C² R/N²}\delta²+O(\delta^4).
\]
On applique l'IFT à z=δ²; l'analyticité de la fraction près de zéro assure le reste O(z²). Pour κ<0, mode croissant; κ>0, mode décroissant, cohérent avec ME2. À δ=0 il reste un mode de rigidité nulle. Ce résultat est distinct de la durée O(δ^{-1}) du résonateur : ici le taux du mode critique est O(δ²), d'où échelle de durée O(δ^{-2}) sous dissipations maintenues fixes. Des modifications de R, de P ou des conditions aux limites peuvent changer cette échelle. L'ordre statique seul ne fixe donc pas l'échelle temporelle, même dans une classe restreinte.

En particulier, si l'on considère uniquement le mode critique, à horizon T fixé les facteurs de croissance et décroissance pour ±κ tendent tous deux vers 1; à temps Tδ²→s>0 ils tendent vers exp(±|κ|s/(D+C² R/N²)). Il s'agit de préparations modales du modèle linéarisé homogène, non de tout état initial (qui peut exciter d'autres modes). Le rapprochement avec le cas EM résulte de **la non-uniformité sous déroulement d'une durée d'observation**; ce n'est pas une équivalence de géométrie, de stabilité ou de bilan. 
L'effet mémoire et les ressources du relaxateur doivent notamment figurer dans tout contrat de réduction future : l'opérateur MB est un problème statique dont λ est un poids de pénalisation, pas une durée de relaxation ni un paramètre matériel fixé. À forme positive stationnaire identique, modifier arbitrairement le coefficient dissipatif d'un système gradient changerait sa dynamique transitoire sans changer son minimum. L'équivalence stationnaire ne suffit donc pas à identifier le temps.

## 5. Références, vérification et verdict

Comparateurs vérifiés via sources primaires : Michael Stewart (2006), [Perturbation of the SVD in the presence of small singular values](https://doi.org/10.1016/j.laa.2006.04.013), page éditeur avec résumé sur approximations de petites valeurs singulières; Yariv (2000), [Universal relations for coupling of optical power between microresonators and dielectric waveguides](https://doi.org/10.1049/el:20000340), résumé auteur Caltech; [Scattering-theory analysis of waveguide-resonator coupling](https://doi.org/10.1103/PhysRevE.62.7389), Phys Rev E 2000, résumé éditorial sur coefficient de transmission, perte et résonance; Gomez, Moulton, Vella, [Delayed pull-in transitions in overdamped MEMS devices](https://doi.org/10.1088/1361-6439/aa9a70), 2018, résumé primaire sur ralentissement critique. Ce dernier concerne le bottleneck non linéaire du pull-in, ne démontre pas notre exponentielle de mode linéaire ni une loi universelle d'échelle δ^{-2}. Les bornes de convolution et le défaut d'information du Gram sont élémentaires et appartiennent à des cadres classiques; aucune originalité mondiale n'est affirmée.

Contrôles exacts et numériques du script compagnon : identité de différence de diffusion, contre-cas de Gram conjugué et limite MB, borne ℓ² sur matrices causales de durée finie, limite d'énergie intégrée sous excitation normalisée, expansion du mode Schur critique. Le contrôle symbolique remplace e^{±iδ} par les arcs rationnels conjugués (1±iδ/2)/(1∓iδ/2), de même phase au premier ordre; Gram égal exactement et limites −i,+i. Les neuf normes spectrales de matrices causales ont respecté la borne. Pour τ=2 et c=1, l'intégrale limite numérique vaut 1,2693235720; les distances quadratiques avec énergie d'entrée unité et N=200, 2 000, 20 000 valent 1,2716570825, 1,2695594268, 1,2693471825. Pour M=D=N=R=1,C=2,κ=±1 et δ=10^{-3}, les pôles critiques sont environ ±2,00000024×10^{-7} (signe opposé à κ), conformément à ±2×10^{-7}. Les preuves générales sont indépendantes des contrôles élémentaires; aucun appareil matériel n'a été testé.

**Décision :** conserver comme articulation transversale négative mais substantielle : une régularisation positive même parfaitement identique ne peut identifier des phases de sortie opposées; une forte différence stationnaire ne constitue pas une discrimination uniforme à durée fixée, et sa ressource peut être du stockage, du temps, de la précision ou de la puissance de lecture selon le contrat. La parenté des limites singulières préserve la distinction entre opérateur orienté, Gram positif, relation stationnaire, horizon et bilan de ressources. La piste ultérieure recevable est une transposition à des classes de feedback passif et de dispositifs couplés avec contraintes physiques mesurées de durée/stockage, face aux comparateurs de systèmes passifs, robustesse et temps de réponse. Fermer si les méthodes classiques donnent exactement le même critère et la même portée. Aucun rapprochement n'est identifié à une grandeur d'agencité.
