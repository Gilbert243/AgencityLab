# Maturation des structures — territoire 3 : électromagnétisme
Direction scientifique : Ir Gilbert BEMWIZ. AgencityLab, 1er janvier 2027. Travail indépendant.

## 0. Référentiel, interrogation et limites

Campagne 06 : `6e4c3deed81cfb2558954beae31db52e01d16838`, en particulier T03–T05, chapitre EM et contre-lecture. Campagne 07 : `35553a7977c10cb94b429b7f37137ef21aea9064`, particulièrement A (préserver la compatibilité d'interfaces sous quotient) et B (limites singulières d'opérateurs régularisés). Registres D01–26, S01–31, ST01–18, F01–38 du patrimoine structuration dynamique, et méthodologie scientifique transversale Lobi, `9d31182635e413ecb404e4548997ef33a743e8ae`, relus comme instruments de réflexion. On ne cherche pas ici une géométrie d'agencité, ni une loi sur elle, ni une relation entre une nouvelle grandeur et des observables. Les trois structures sont étudiées pour elles-mêmes, au niveau des champs, matériaux et interfaces électromagnétiques.

**Problème fondamental précis :** qu'est-ce qui demeure exactement comparable lorsqu'on réduit une description de champ à ses traces, une réalisation matérielle à des caractéristiques spectrales, ou un assemblage à sa diffusion extérieure? Dans quelles conditions cette réduction est-elle préservée sous une composition, une limite ou un changement de régime?

**Voie A :** approfondir séparément les objets EM1 (relations de traces), EM2 (réalisations dispersives passives), EM3 (interconnexion de diffusion). Pour chaque objet, définir le niveau de description, axiomes/contraintes, opérations, invariants, changement de représentation, contre-exemple et limites. **Voie B :** faire interagir les constructions et rechercher des conséquences non triviales. Les preuves qui suivent sont exactes dans les modèles indiqués; les sources internationales sont utilisées pour contrôler les mécanismes classiques, non pour affirmer leur épuisement. Pas d'expérience matérielle ni qualification internationale exhaustive. La construction et ses conséquences sont prioritaires sur l'invention d'une nouvelle notation.

# Voie A — maturation de trois candidats

## 1. EM1 : géométrie des traces et des données globales du champ

### 1.1. Structure de base et nouvel espace à préciser

Dans un espace-temps orienté, le modèle macroscopique en formes différentielles est dF=0, dG=J, avec F,G de degré 2, J de degré 3 et loi constitutive G=C(F,états matériels). Les représentations spatio-temporelles E,B et D,H sont respectivement extraites de F et G, et les restrictions tangentielles à une interface spatiale-temps jouent un rôle distinct des valeurs point par point des champs. La construction 06 établissait que le recollement par morceaux impose les termes de saut δ(s) ds∧[F] et δ(s) ds∧[G]; leur absence ou égalité à une source singulière prescrite caractérise la compatibilité distributionnelle. Elle ne démontrait pas que les traces restreintes suffisent à reconstruire la solution, ni que les conditions aux limites définissent un problème unique. C'est cette distinction qu'on approfondit.

Objet de maturation A1 : pour un domaine fixe Ω, ensemble (ou espace linéaire dans la classe linéaire) de solutions admissibles, applications de trace et flux, et relations de bord. Les opérations sont restriction, prolongement, jointure sur interface commune, imposition de données électriques globales, puis projection sur les traces conservées. Invariants : lois différentielles, continuité du courant, signes de flux orientés, absence de charge volumique dans un modèle source libre. Il ne faut pas imposer un espace unique : une donnée de bord de type tangentiel ne remplit pas le même rôle qu'une charge nette de conducteur ou qu'une condition initiale.

**Séquence de découverte.** D02 Maxwell (reconstitution des degrés de formes et lois), D04 Einstein (suspendre l'équivalence « même trace tangentielle = même champ »), D10 Poincaré (tester la structure du domaine), D15 Simon (assembler les domaines), D11 Noether et D21 Gibbs/Thom (isolements, noyaux et énergie). S03/S11/S15/S21/S23; ST01/ST04/ST10/ST11/ST16/ST18. F01 (variation des frontières matérielles), F33 (réservoir commun), F35 (directions invisibles) orientent le choix d'une trace insuffisante mais n'établissent aucune équivalence entre ces phénomènes et l'électrostatique.

### 1.2. Théorème dans la classe électrostatique : nombre de modes invisibles aux données tangentielles

Soit Ω⊂R³, borné, connexe, de frontière lisse disjointe en m composantes connexes Γ_i, chaque composante étant une surface parfaitement conductrice. Milieu linéaire, permittivité symétrique uniformément définie positive ε(x), sans charge libre volumique. Restreignons-nous explicitement aux champs électrostatiques globalement potentiels E=−∇φ et à champ magnétique nul. Cela ne suppose pas une équivalence universelle avec tous les champs sans rotationnel sur un domaine non simplement connexe.

Les conditions de conducteur parfait E_t=0 sur chaque Γ_i imposent φ|Γ_i=V_i constant par composante. Sans préciser les constantes relatives, le problème n'est pas fermé. L'équation de Gauss devient div(ε∇φ)=0. Pour chaque vecteur V∈R^m, le problème de Dirichlet elliptique a une solution unique φ_V et dépend linéairement de V. Par le principe variationnel, la différence de solutions de mêmes valeurs au bord a énergie nulle, donc gradient nul et est nulle au bord. L'existence est celle du problème elliptique uniforme avec données lisses par composante, par minimisation de l'énergie de Dirichlet dans H¹.

**Proposition EM1-a.** L'espace des champs électriques statiques, sans charge volumique et de trace tangentielle nulle, dans cette classe globale potentielle, est de dimension exactement m−1. Il est naturellement isomorphe à R^m/R1. En effet, V et V+c1 donnent φ différentes d'une constante et le même champ; si E(V)=E(V'), leur différence de potentiel est constante dans Ω connexe, donc V−V'=c1. L'application est surjective par définition de la classe et unicité elliptique. Un domaine à frontière connexe n'a pas ces modes non nuls; avec plusieurs conducteurs il faut préserver les données de charges ou différences de potentiel. La conclusion n'implique pas que les traces tangentielles complètes de F ET G en espace-temps soient toutes nulles : la trace d'excitation porte notamment les flux normaux électriques. Elle porte sur la donnée E_t seule, B=0.

Définir charge Q_i=∫Γ_i ε∇φ_V·n dS, avec n sortant de Ω, pointant vers le conducteur. Le signe choisi correspond à la charge de la face du conducteur tournée vers Ω. Les charges d'autres faces extérieures ne sont pas incluses. On obtient l'application linéaire Q=C V.

**Proposition EM1-b :** C est symétrique et positive semi-définie, ker C=R1 et im C=1^⊥. Preuve par intégration de Green appliquée aux deux potentiels admissibles :
\[
W^T C V=\int_\Omega \nabla\phi_W^T\varepsilon\nabla\phi_V\,d\mathbf x
\]
La symétrie vient de ε; V^TCV≥0, égalité si ∇φ_V=0, soit V constant par connexité. C1=0 donc 1^TC=0, aussi conséquence directe de la loi de Gauss globale Σ_i Q_i=0. Le rang m−1 rend C bijective sur le quotient des tensions avec valeurs dans la sous-variété des charges à somme nulle. Ce sont des résultats classiques de la matrice de capacité Maxwell; leur reconstruction délimite rigoureusement le noyau de cette observation de bord.

Exemple explicite : coquille sphérique entre deux conducteurs, rayons R_i<R_o. Charge Q_i=Q, Q_o=−Q. Champ E_r=Q/(4πεr²) dans le diélectrique ε constant; E_t=0 sur les deux interfaces, aucun champ magnétique; charge volumique nulle. L'énergie est
\[
\mathcal E=\frac{Q^2}{8\pi\varepsilon}(R_i^{-1}-R_o^{-1})>0
\]
si Q≠0. Ce champ et le champ nul partagent la même donnée tangentielle mais sont physiquement distincts. Aucun paradoxe de conservation : l'énergie a été fournie pour charger les conducteurs; les charges de surface et le flux normal ne sont pas les mêmes. Si l'on fixe aussi les charges Q_i=0, seul le champ nul de cette classe subsiste. Cela démontre une nécessité de données globales de bord, et non une insuffisance de Maxwell.

### 1.3. Composition et élimination d'une interface flottante

Deux régions séparées par un conducteur partagé peuvent être composées dans un espace commun des potentiels des conducteurs, en sommant leurs formes d'énergie (domaines sans double comptage et orientations de charges cohérentes). Le potentiel de l'interface conductrice peut être imposé, ou admis à s'ajuster sous une condition de charge nette. Pour une interface flottante neutre, l'énergie stationnaire par rapport à son potentiel impose somme des charges nulles sur ses faces. Partitionner la matrice globale C en blocs des conducteurs extérieurs e et interfaces libres i. Une référence commune élimine le noyau des constantes; si le bloc C_ii est inversible, l'élimination Q_i=0 donne
\[
C_{comp}=C_{ee}-C_{ei}C_{ii}^{-1}C_{ie}.
\]
La positivité est préservée comme minimum de la forme quadratique. Le changement du contrat « conducteur interne imposé » vers « conducteur interne flottant » n'est pas une transformation de coordonnées : on modifie les conditions aux limites et l'ensemble des perturbations possibles. S'il subsiste un sous-réseau isolé à potentiel constant libre, le bloc peut être singulier; il faut quotient, conditions de charge et existence compatibles, et non employer aveuglément l'inverse.

Témoin deux capacités idéalisées C1,C2>0 : énergie C1(V1−V_i)²/2+C2(V_i−V2)²/2. Neutralité flottante donne V_i=(C1 V1+C2 V2)/(C1+C2), énergie réduite C1C2(V1−V2)²/[2(C1+C2)]. La formule de série est classique. Avec conducteur interne imposé l'énergie et les variations ne correspondent pas à cette réduction. Cette jointure d'interface est un cas physique de la composition A de 07, sous une relation linéaire de bord plutôt que sous une partition ensembliste. Elle montre pourquoi une réduction géométrique admissible doit conserver les bonnes variables normales/charges globales.

**Antériorités vérifiées, portée.** Smolić et Klajn, *Capacitance Matrix Revisited*, Progress in Electromagnetics Research B 92, 1–18 (2021), [DOI 10.2528/PIERB21011501](https://doi.org/10.2528/PIERB21011501), résumé et extraits du texte éditeur sur structure, régularisation et assemblage série/parallel consultés : leur résultat est bien plus général. Hiptmair (2002), [DOI](https://doi.org/10.1017/S0962492902000041), formes différentielles et espaces aux traces déjà identifiés en 06. Ce volet est une maturation exacte, non une découverte. Restent hors de cette preuve les modes magnétiques, la topologie non exacte des champs, les champs variables temporels, régularité faible sur arêtes et sources singulières. Ne pas étendre la dimension m−1 au noyau complet du problème Maxwell dans ces domaines. L'obstacle précis est l'absence d'un certificat d'exhaustivité des données globales de bord pour une réduction choisie; toute qualification ultérieure doit comparer aux opérateurs Dirichlet–Neumann et à la théorie des champs harmoniques.

## 2. EM2 : mesures spectrales positives, identifiabilité et opérations d'interpolation

### 2.1. Objet et invariants

Le candidat EM2 de 06 représentait les milieux linéaires, sans pertes, par oscillateurs de polarisation P_j : ddot P_j+ω_j²P_j=ε0 f_j E, f_j>0. Son bilan de champ et stockage oscillateur est positif et conservatif en l'absence de flux externe. Avec amortissement γ_j≥0 il reste passif et la perte correspond à un réservoir à comptabiliser dans un système complet.

Normaliser par une fréquence Ω>0, poser a_j=ω_j²/Ω², w_j=f_j/Ω², z=ν²/Ω². La susceptibilité idéale loin des résonances est
\[
\chi_\mu(z)=\int_{0}^{\infty}\frac{d\mu(a)}{a-z},\quad\mu=\sum_j w_j\delta_{a_j},\quad a_j>0,w_j>0 .
\]
Carte de la mesure positive vers la réponse dispersive, analytiquement un transformé de Stieltjes (convention a−z). Cette classe est comprise dans le patrimoine des descriptions Herglotz/passives après choix correct de variable fréquentielle et fonction de réponse; ne pas confondre z=ν² avec toute relation de causalité complexe en ν. Les opérations autorisées dans ce modèle sont somme de populations de polarisation indépendantes exposées à un champ commun, dilatation positive des poids, identification de pôles égaux, projection sur moments ou valeurs fréquentielles. Elles préservent la positivité et passivité au niveau du modèle; elles ne certifient pas la fabrication physique ou le coût d'une réalisation donnée. La matrice de moments m_k=∑w_j a_j^k est une réduction. Le moment m_{−1}=χ(0); les moments m_0,m_1,... déterminent les premiers termes de développement à haute fréquence, χ(z)=−∑_{k≥0}m_k z^{−k−1} pour |z| au-delà des pôles. Les mêmes deux moments de 06 ne déterminaient pas la réponse entière.

**Séquence.** D04 (interroger la portée de contraintes statique et asymptotique), D06 (remplacer chaque oscillateur par atome spectral positif), D24 (rationaliser et séparer moments/variables cachées), D25 (problème inverse), D03 (limites de toute famille finie d'observations), D07 (construction par interpolation), D11 (contrôle positif). S01/S03/S11/S18/S27; ST06/ST08/ST09/ST10/ST11/ST13. F06/F30 (mémoire physique), F35 (directions aveugles), F37 (réalisation interne) orientent le problème d'information sur matériau. Le résultat ne dépend pas de ces analogies.

### 2.2. Proposition nouvelle dans notre portefeuille : contre-exemple positif pour une famille arbitraire finie de contraintes

Fixer un entier m≥0, des k fréquences carrées positives distinctes x_l, et une fréquence carrée cible z_* >0 distincte de 0 et des x_l. On cherche deux réalisations passives linéaires finies qui ont simultanément :
- même susceptibilité statique;
- mêmes m_0,...,m_m;
- mêmes χ(x_l) pour chaque calibration;
mais réponses différentes à z_*.

**Théorème EM2-a.** De telles réalisations existent dans la classe à nombre d'oscillateurs non borné a priori. Choisir n=m+k+3 pôles a_i tous distincts positifs, différents de x_l et z_*. On peut tous les placer au-dessus de ces fréquences, donc les mesures et la cible restent en dessous des résonances et aucune divergence n'est utilisée. Poser
\[
P(z)=\prod_{i=1}^n(z-a_i),\quad N(z)=z\prod_{l=1}^k(z-x_l),\quad w_i^\Delta=\frac{N(a_i)}{P'(a_i)} .
\]
L'identité des fractions partielles
\[
\sum_i\frac{w_i^\Delta}{a_i-z}=-\frac{N(z)}{P(z)}
\]
découle de deg N<n et des résidus simples. Le membre de droite s'annule exactement aux points 0,x_l; à l'infini il est O(z^{−m−2}), puisque deg P−deg N=m+2. L'expansion de gauche donne ainsi ∑w_i^Δ a_i^j=0 pour j=0,...,m, et la valeur en zéro donne ∑w_i^Δ/a_i=0. Tous les w_i^Δ sont non nuls; leur somme nulle impose les deux signes. Constituer μ_A avec les poids positifs et μ_B avec les opposés des poids négatifs. Les deux mesures sont positives, chaque réalisation a donc le bilan passif d'EM2. Elles satisfont toutes les contraintes, et χ_A(z_*)−χ_B(z_*)=−N(z_*)/P(z_*) ≠0. Preuve entièrement algébrique. Les pôles de A et B peuvent même être disjoints dans cette construction; on peut ajouter un même fond positif aux deux ou multiplier tous les poids par un scalaire positif sans changer les égalités.

**Exemple exact plus fort que les deux invariants de 06.** Pôles a_i=2,3,4,5,6, m=1, k=1, x_1=1, donc poids signés
\[
(1/12,-1,3,-10/3,5/4).
\]
Ils donnent égalité de m_{−1},m_0,m_1 et de χ(1). À z_*=1/2, χ_A=790/693, χ_B=154/135 et χ_A−χ_B=−8/10395, toutes deux strictement positives. Les deux dispositifs répondent donc différemment **sans traverser aucun pôle** et sans recourir à une permittivité négative ou à une perte non physique. Un spectromètre qui mesure seulement les quatre contraintes ne peut décider laquelle des deux réponses est correcte au point cible.

**Contre-épreuve à une extrapolation abusive.** Si chacune des deux mesures a au plus n_max atomes distincts, alors l'égalité de m_0,...,m_{2n_max−1} implique l'égalité des mesures. La différence est une mesure signée sur au plus 2n_max supports distincts; les premières équations jusqu'à ce cardinal forment une Vandermonde carrée inversible, donc tous les poids sont nuls. De même, l'égalité en 2n_max valeurs distinctes hors pôles d'un transformé rationnel ayant au plus n_max pôles pour chacun force l'identité : le numérateur de leur différence a degré ≤2n_max−1 et possède 2n_max racines. Ces résultats supposent mesures exactes et ordre maximal connu; ils ne fournissent aucune stabilité au bruit, conditionnement ou résolution matérielle, ni une borne universelle pour une distribution continue. Pour une classe fixée connue, les moments peuvent être suffisants; le théorème n'interdit donc pas toute identification.

**Antériorités, différence et décision.** Problèmes de moments de Stieltjes, interpolation rationnelle et sensibilité des réalisations passives sont bien établis. Gustafsson et Sjöberg, *Sum rules and physical bounds on passive metamaterials*, NJP 12, 043046 (2010), [DOI](https://doi.org/10.1088/1367-2630/12/4/043046), résumé éditeur et notice universitaire consultés; Bernland, Luger et Gustafsson, *Sum rules and constraints on passive systems*, J. Phys. A 44, 145205 (2011), [DOI](https://doi.org/10.1088/1751-8113/44/14/145205), résumé primaire consulté : contraintes intégrales et bornes liées aux propriétés statiques/asymptotiques sont connues. Tip, PRA 57, 4818 (1998), [DOI](https://doi.org/10.1103/PhysRevA.57.4818) était le comparateur des réalisations dispersives. Notre construction est une extension exacte du témoin 06 à une famille arbitraire finie de moments et sondes prescrits, pas une prétention d'invention du problème inverse. Elle n'invalide pas ces bornes : elles contraignent les familles sans les identifier. Une qualification internationale devrait comparer précisément aux problèmes rationnels d'interpolation Stieltjes à mesures positives et aux performances d'identification avec bruit. L'intérêt immédiat pour la composition est qu'une réduction nominalement exacte en beaucoup de données peut demeurer non exacte pour un nouveau régime; son effet sur un dispositif interconnecté doit être examiné et non présumé.

## 3. EM3 : interconnexions unitaires, singularités et temps de préparation

### 3.1. L'objet mature : contrat de flux, relation et information de temps

Dans la classe de ports propagatifs et amplitudes normalisées par puissance, le bloc unitaire de diffusion de 06 conserve ||entrée||²=||sortie||² à la fréquence considérée. Pour une fermeture interne par matrice unitaire, on élimine les variables internes de manière relationnelle. Le résultat démontré en 06 établissait existence extérieure et unicité de la sortie même lorsque I−D interne est singulier dans le modèle unitaire fini, mais non unicité interne. La condition de contraction sous pertes change l'objet. Les opérations pertinentes sont interconnexion, changement de phase de référence cohérent, projection sur une sortie, variation du couplage réel et régularisation par pertes. On doit aussi fixer un horizon lors de l'interprétation physique : un problème stationnaire harmonique n'est pas une expérience de durée arbitrairement courte. La composition A de 07 concernait les quotients de témoins; sa composition B concernait la non-commutation de limites d'une pénalisation réelle SPD. Ici, le modèle étudié est diffusion complexe et circulation d'énergie en temps discret, non pénalisation d'un espace linéaire.

**Séquence.** D02 (reconstruire la fermeture de deux ports), D15 (distinguer circulante et extérieure), D11 (flux conservé), D03 (tester singularité sous faible couplage), D10 (changement de régime), D09 (perturbation de phase et de pertes), D24 (modes propres et temps), D07 (réintroduire la durée de préparation). S03/S09/S15/S17/S21/S23/S26; ST04/ST08/ST10/ST11/ST14/ST16/ST18. F11 (verrouillage et couplage), F20 (oscillations et maintien), F35 (directions cachées), F33 (ressource commune) suggèrent la distinction entre modes préparés et observables; le témoin relève de l'électromagnétisme pur.

### 3.2. Limite singulière de la réponse externe, pas seulement de l'état interne

Résonateur idéal à un mode de circulation, couplage passif par
\[
\binom{y}{v}=\begin{pmatrix}r&t\\-t&r\end{pmatrix}\binom{x}{u},
\quad 0\le r<1,\ t=\sqrt{1-r^2},\quad u=\alpha v,\ \alpha=\rho e^{i\phi},\ 0\le\rho\le1.
\]
Le couplage est unitaire, α est l'amplitude effectivement propagée après un tour (phase et atténuation). Pour |rα|<1, l'unique solution interne u=−tαx/(1−rα), réponse extérieure
\[
H(r,\alpha)=\frac{y}{x}=\frac{r-\alpha}{1-r\alpha}.
\]
L'objet est une réduction de type anneau optique/matériau modal et non la totalité des champs Maxwell sur une géométrie; couplage idéal sans réflexions parasites, mode isolé, paramètres fixes sur la durée, fréquence fixée. Les conventions de phase du coupleur peuvent être changées par rephasage cohérent, mais une modification de φ relative à la résonance est une intervention physique. Lorsque ρ≤1, directement
\[
|1-r\alpha|^2-|r-\alpha|^2=(1-r^2)(1-\rho^2)\ge0.
\]
D'où |H|≤1; ρ=1 ⇒ |H|=1 pour tous les r<1. L'énergie retirée au port est bien une perte interne ou un stockage transitoire, pas une énergie libre.

**Proposition EM3-a.** Au point limite r=ρ=1, φ=0, le réseau est découplé t=0; la relation d'interconnexion u=v admet toute circulation interne et y=x. Le résultat de 06 assure l'extérieur unique au point même. Cependant, dans le modèle sans pertes ρ=1 et avec φ=0 fixé, tout r<1 donne H=−1. Pour φ fixé non nul modulo 2π, la limite r→1 est H→1. Ainsi la sortie extérieure unique au point dégénéré ne garantit pas la continuité de la sortie lorsque les réalisations approchent ce point.

Forme plus générale : écrire δ=1−r→0^+, ρ=1−dδ (d≥0 fixé), φ=cδ (c réel). Développement α=1+(−d+ic)δ+O(δ²), numérateur (d−1−ic)δ+O(δ²), dénominateur (1+d−ic)δ+O(δ²); on obtient exactement la limite
\[
\lim H=\frac{d-1-ic}{d+1-ic}.
\]
Pour d=0, l'ensemble des limites en c réel parcourt le cercle unité, sauf le point 1 obtenu en dehors du régime conjoint ou comme c→∞. Pour d=1 et c=0, H→0 (cas d'équilibre perte/couplage). La norme interne vérifie, pour x≠0,
\[
\frac{|u|^2}{|x|^2}=\frac{t^2\rho^2}{|1-r\alpha|^2}
\sim\frac{2}{\delta[(1+d)^2+c^2]}.
\]
La circulation stationnaire nécessaire diverge quand le couplage tend vers zéro. À fréquence fixée et source équilibrée, les phases ou amplitudes externes peuvent donc changer d'ordre un malgré une modification d'interface arbitrairement petite; le bilan de flux passif reste valide.

### 3.3. Qualifier la temporalité : un limiteur de l'apparente singularité

Supposer un tour de durée τ_rt dans la classe du dispositif, excitation constante x admise seulement aux instants successifs et circulation initiale u_0=0. À chaque pas
\[
u_{n+1}=\alpha(-t x+r u_n),\qquad y_n=r x+t u_n.
\]
Pour rα≠1 : u_n=u_∞(1−(rα)^n). Dans le cas sans pertes, la norme conservée à chaque pas impose |x|²+|u_n|²=|y_n|²+|u_{n+1}|² (amplitudes normalisées par énergie par pas, ou puissance avec durée de pas constante), et la somme télescope. Ce bilan ne dit pas que |y_n|=|x| à chaque étape : une partie de l'entrée peut être stockée. Si ρ<1, ajouter la perte de circulation (1−ρ²)|v_n|² au bilan. Rien ne disparaît des bilans.

**Proposition EM3-b.** À résonance φ=0, ρ=1, et x≠0,
\[
\frac{y_n}{x}=r-(1+r)(1-r^n)=-1+(1+r)r^n.
\]
A n fixé, r→1 entraîne y_n/x→1. A r<1 fixé, n→∞ donne −1. Pour r=1−δ et nδ→s≥0, y_n/x→−1+2e^{−s}. En prenant nδ→∞ on retrouve −1. La preuve utilise t²/(1−r)=1+r et ln(1−δ)∼−δ. Ce n'est pas une non-unitarité matérielle mais l'évolution du stockage entre deux lectures. La durée caractéristique de préparation est de l'ordre de τ_rt/δ; la conclusion à l'équilibre ne peut être extrapolée à budget de temps fixe. Le modèle est un automate de tours pour une enveloppe dont les conventions de temps et phase sont vérifiées; pour impulsions plus courtes que le temps de tour, résonances multiples ou dispersion forte, il faut une description dépendant de la fréquence plus complète. Pas de déclaration de temps de propagation nul ou de création de puissance.

**Antériorités et portée.** Redheffer (1962), [DOI](https://doi.org/10.1002/sapm19624111), composition de diffusion déjà établie; Yariv, *Universal relations for coupling of optical power between microresonators and dielectric waveguides*, Electronics Letters 36 (2000), [DOI 10.1049/el:20000340](https://doi.org/10.1049/el:20000340), résumé et notice auteur Caltech consultés : les relations de couplage, all-pass et résonateurs sont bien connues, les temps de buildup aussi. Le travail enchaîne trois limites dans un témoin exact et distinct de la pénalisation SPD de 07. Aucun résultat international original n'est affirmé. L'objet est informatif parce qu'une interface admissible au point singulier ne contient pas l'information sur toutes les limites physiquement préparables. Pour étudier un système de laboratoire, il faut mesurer pertes, temps de groupe et couplages; un résonateur de Q idéal arbitrairement élevé n'est pas une réalisation matérielle gratuite.

# Voie B — compositions et conséquence discriminante

## 4. Composition EM1–EM2 : géométrie capacitive et obstruction d'une interpolation nominale

Une même géométrie de conducteurs homogènement remplie d'un diélectrique linéaire isotrope possède, dans la réduction électroquasistatique en régime harmonique hors résonances (dimensions petites devant longueurs d'onde, courants inductifs/rayonnement négligeables), une matrice de capacité C(ν)=ε0[1+χ(ν)] C_geo où C_geo provient de la solution elliptique à permittivité unitaire. Le potentiel de Dirichlet reste indépendant d'un scalaire ε(ν) spatialement constant non nul; les charges se multiplient par ce facteur. Dans un diélectrique passif non dispersif, l'énergie C(V) positive est établie dans la section 1; pour un ε(ν) dispersif réel, ne pas assimiler C(ν)V²/2 à l'énergie totale instantanée : les oscillateurs de polarisation stockent également. Cette réduction ne vaut pas pour une distribution spatiale non uniforme ni pour propagation significative.

Pour les mesures positives A,B de la section 2, avec tous points testés en dessous des pôles donc ε(ν)>0, les matrices de capacité statique et les matrices aux fréquences x_l sont exactement égales (dans cette approximation). Elles partagent le même noyau des constantes et la même topologie de conducteurs; elles ont néanmoins des matrices différentes à z_*. L'interconnexion flottante neutre préserve le facteur commun si toute la géométrie a le même diélectrique homogène et que le complément de Schur est défini. Le changement de réalisation matérielle peut donc demeurer invisible même après certains recollements et apparaître hors des fréquences calibrées. Ce n'est pas une équivalence universelle entre matériau et géométrie, ni un résultat de Maxwell complet. La construction montre *quel* quotient nominal est préservé sous *quelle* composition. Si les deux matériaux ont exactement la même susceptibilité sur toutes fréquences pertinentes dans la classe prescrite, cette obstruction particulière disparaît; si la composition introduit un autre milieu, des modes propagatifs ou des interfaces réactives, le raisonnement scalaire ne s'applique plus.

## 5. Composition EM2–EM3 : réponse absolue presque identique, différence de diffusion d'ordre un après composition singulière

**Question et critère.** La construction EM2 garantit que beaucoup de contraintes spectrales peuvent rester identiques sans identification complète. Mais si les deux réponses diffèrent très peu au point où elles ne sont pas calibrées, peut-on quand même justifier l'approximation lors d'une composition? La composition B de 07 montre déjà que l'idéalisation de contraintes peut dépendre des chemins de limite dans une matrice réelle SPD. Nous cherchons ici une conséquence différente : **interaction d'une ambiguïté de caractérisation dispersive positive et d'une singularité de traitement de phase**, avec bilan d'énergie, borne de sensibilité et durée nécessaires. Ni une simple répétition du contre-exemple de deux moments, ni une simple répétition de la singularité de fermeture.

**Contrat réduit** : anneau optique mono-mode, section de phase idéale (pas de réflexion additionnelle), à fréquence ν_* et longueur L fixées, μ=μ0, indice n=√(1+χ) réel et positif sous les pôles. La variation de phase par rapport à une référence identique s'écrit (ν_*L/c0)Δn. Le modèle phase seul est exact pour un port idéal approprié, approximatif pour un anneau réel dont impédances, pertes et dispersion du coupleur doivent être caractérisées; aucune construction ou qualification matérielle d'un tel anneau n'est revendiquée.

Prendre les réalisations positives A,B de section 2 (les quatre contraintes exactes) et diminuer simultanément les poids de chaque oscillateur par η>0. La différence de susceptibilité à z_*=1/2 est η(χ_A−χ_B), tendant vers zéro; les quatre égalités exactes demeurent pour tout η. Fixer phase commune de référence telle que le dispositif A soit à résonance au point cible. Pour B, au même point et même réglage,
\[
\Delta\phi_\eta=L\nu_*/c_0
\left(\sqrt{1+\eta\chi_B}-\sqrt{1+\eta\chi_A}\right)
=\eta K+O(\eta^2),
\quad K=\frac{L\nu_*}{2c_0}(\chi_B-\chi_A)>0.
\]
Ici χ_A et χ_B sont les valeurs non redimensionnées au point cible et χ_B−χ_A=8/10395. La section de réglage est la même pour A et B; l'égalité de calibration spectrale signifie que leur dispersion réduite coïncide aux mêmes points testés, pas que tout anneau réel est automatiquement égal en diffusion.

**Proposition EM2–EM3.** Choisir un coupleur commun lossless avec δ=1−r=Kη, donc φ_A=0 et φ_B/δ→1. Alors H_A=−1 pour tout η suffisamment petit, H_B→−i, et |H_A−H_B|→√2, tandis que les deux susceptibilités tendent uniformément l'une vers l'autre sur tout compact fréquentiel en dessous des pôles. Preuve : égalités spectrales démontrées auparavant, Taylor de la racine (ou identité rationalisée), substitution dans EM3-a avec d=0 et c=1. La différence est une différence de **phase** de réponse complexe, pas une différence de puissance absolue en régime stationnaire : |H_A|=|H_B|=1. La détection requiert un observateur de phase ou une interconnexion ultérieure phase-sensible, pas un détecteur de puissance isolé.

**Limite de validité et contre-épreuve.** Pour r fixé strictement inférieur à 1, ρ=1, la dérivée exacte en φ satisfait
\[
\left|\frac{dH}{d\phi}\right|=\frac{1-r^2}{|1-r e^{i\phi}|^2}\le \frac{1+r}{1-r}.
\]
Si r≤r_max<1, cette borne est uniforme; une différence de phase O(η) entraîne une différence de diffusion O(η), donc l'approximation matérielle reste pertinente dans cette classe. Le résultat n'est pas une amplification universelle par composition. Dans notre chemin singulier, δ→0 et ce contrôle uniforme disparaît. L'énergie en circulation et la durée de préparation divergent selon EM3-a,b; à durée réelle fixe avec circulation initiale nulle, les deux réponses tendent au régime découplé. Un amortissement ne tendant pas à zéro avec δ supprime également ce mécanisme singulier. Si les matériaux sont distingués au point cible lui-même et leurs états internes correctement préparés, ce contre-exemple ne fournit pas d'identifiabilité supplémentaire. La propriété nouvelle dans le portefeuille est la **non-uniformité d'une réduction spectralement très proche après interconnexion**, sous un contrat de préparation explicite.

**Sens de cette maturation.** L'exemple combine passivité, identification spectrale finie et limite singulière d'un anneau idéal. Les briques sont classiques et les phénomènes de sensibilité des cavités sont connus. Nous ne proclamons pas que la conséquence soit une découverte internationale. L'intérêt scientifique conditionnel est un instrument de construction de paires passives exactement appariées sur les informations disponibles puis séparées par une composition prescrite. Il faudra le confronter aux méthodes établies d'interpolation Herglotz, bornes de robustesse, analyse de sensibilité en résonateurs et identification expérimentale de phase. La nouveauté éventuelle devrait être recherchée dans un énoncé de robustesse **quantifié avec limites de pertes, bande, temps et énergie**, pas dans la présence d'une résonance connue ou dans l'affirmation d'un gain infini.

Antériorité supplémentaire : Bernland et al., *Physical limitations on the scattering of electromagnetic vector spherical waves*, J. Phys. A 44, 145401 (2011), [DOI](https://doi.org/10.1088/1751-8113/44/14/145401), résumé primaire consulté, associe déjà passivité, relations constitutives convolutives et bornes de diffusion. Elle rappelle qu'une approximation nominale n'est pas un certificat uniforme de diffusion. Notre modèle réduit ne remplace pas ces résultats et ne prétend pas couvrir diffusion à large bande.

## 6. Reproduction, vérification et décisions

Le programme compagnon `verify.py` a réellement été exécuté (SymPy 1.14.0, résultats `verification.json`), sans réseau ni simulation matérielle. Vérification exacte de l'énergie de coquille sphérique, de l'élimination série, du rang de la matrice à trois conducteurs idéalisée; 20 cas de construction spectrale (m=0…4, k=0…3), moments et sondes rationnels vérifiés par calcul symbolique; identité de défaut d'énergie, régime de limite complexe et échantillons Cauchy; trois horizons transitoires et quatre amplitudes de réduction du matériau dans le témoin composé. Les preuves générales précèdent les tests, lesquels ne témoignent pas d'une expérience EM réelle.

| Objet/conséquence | Validité | Limites et décision |
|---|---|---|
| EM1-a,b, charges et capacitance | Théorèmes classiques reconstruits; exemple et Schur contrôlés | Sous-espace électrostatique globalement potentiel, conducteur parfait, domaine connexe; garder comme socle, ne pas revendiquer |
| EM2-a, contraintes finies arbitraires | Déduction constructive exacte, contre-épreuve avec ordre maximal connu | Idéalisation linéaire lossless et données exactes; comparer aux problèmes de moments et interpolation positive, pas de priorité établie |
| EM3-a,b, chemins de limite/temps | Preuves exactes dans le modèle de diffusion à boucle | Résonateur réduit, besoin de stockage et durée, pertes; mécanisme connu, conserver distinction point/limite/préparation |
| EM1–EM2 | Composition en approximation électroquasistatique homogène, condition explicite | Pas une règle universelle Maxwell; préserver trace et source |
| EM2–EM3 | Témoin discriminant construit, limite analytique et vérification numérique cohérentes | Amplification de phase et non de puissance; pas coût nul, robustesse perdue à l'approche de la singularité; poursuivre si une borne avec ressources apporte une conséquence non redondante |

**Monde avant/après/sans.** Avant : capacités, relations de traces, interpolation spectrale positive, passivité et couplage d'anneaux étaient déjà des éléments disponibles de la science. Après : la maturation apporte au programme une construction explicite de paires de milieux passifs qui échappent à une famille finie arbitraire de calibrations, un critère de finitude suffisant, une classification des limites du composé et un témoin qui transfère une petite ambiguïté de matériau à une différence de phase finie, accompagnée des coûts de préparation. Sans ce travail, on risque de déclarer à tort qu'une description exactement appariée à plusieurs sondes ou un assemblage sans pertes est uniformément bien caractérisé, surtout près d'un changement de rang. Aucun résultat international original n'est établi; les constructions classiques ne sont pas rebaptisées. La prochaine question recevable serait une borne robuste sous contraintes explicites (pertes, temps, bande et énergie) et son équivalence ou non avec les meilleurs modèles existants. Si ceux-ci apportent déjà les mêmes réponses à coût et précision comparables, suspendre cette direction. Aucune géométrie agencitique n'a été construite dans cette campagne et aucune fusion main n'est autorisée.
