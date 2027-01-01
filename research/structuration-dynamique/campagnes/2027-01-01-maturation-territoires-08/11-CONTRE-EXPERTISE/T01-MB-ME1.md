# Contre-expertise indépendante — régularisation singulière et intervention magnétique

Sources : `structure-campaign/maturation-integrale-08/root/TRIPLE.md`, section 7 ; T05 `structure-campaign/pass-08/T05/RAPPORT.md`, section 1 ; M3-S et M2-E blob `615536d79a4007972c2a202310626fe4496e61c6`. Aucun original ni ref modifié.

## 1. Verdict sur MB (égalités linéaires)

Le théorème 7 est mathématiquement valide, en dimension finie, avec A(t)=A0+tA1+o(t), t→0+, λt²→γ∈(0,∞). La preuve variationnelle utilise à bon escient ||A(t)x_t||=O(t), puis A0 injective sur K⊥ et compacité. Les tests k'+t h' donnent bien la minimisation par rapport à (k,h), et l'élimination de h donne le quotient Q_c A1|K. Convergence ponctuelle des opérateurs linéaires sur une base finie implique convergence en norme. Cas K={0}, K=F, im A0=V, A1 effectif nul : la formule demeure correcte. γ=0 sous λ→∞ : projection dure sur K; γ=∞ : ordre supérieur requis, témoin diag(1,t²) correct. Si λ ne diverge pas et λ→L fini, la limite est (I+L A0* A0)^−1 et non la projection (hors hypothèse). La formule est attachée à la métrique et à la pondération retenues. Le calcul ne constitue pas en lui-même une loi de compliance ou un opérateur de choc physique.

## 2. Extension analytique véritable : pénalité unilatérale et polarité

**Contrat.** A(t):R^n→R^m, expansion et régime γ comme MB, inégalités orientées A(t)x≤0. Pénalité quadratique de partie positive terme à terme, x_t(v) minimiseur unique de

    ||x−v||² + λ(t)||(A(t)x)_+||².

C={x:A0 x≤0}, cône fermé convexe. Posons I l'ensemble des contraintes **identiquement actives sur C**, c'est-à-dire les indices i pour lesquels (A0 x)_i=0 pour tout x∈C. A0,I, A1,I sont les lignes correspondantes, éventuellement ensemble vide. Posons D=im A0,I + R_-^I, sous-cône polyédral fermé, D°=ker(A0,I*) ∩ R_+^I (polaire pour produit scalaire ≤0). Définissons

    Φ(k)=dist²(A1,I k,D)=||P_(D°)(A1,I k)||².

**Théorème U.** Si λt²→γ∈(0,∞), x_t(v) converge au minimiseur unique

    x_γ(v)=argmin_{k∈C} [||k−v||²+γ Φ(k)].

C'est en général une application non linéaire, pas un projecteur ni un inverse matriciel. Convergence uniforme sur tout compact des v.

**Preuve.** Le test 0 borne le minimum et x_t. Donc ||(A(t)x_t)_+||=O(t). Toute valeur limite k est dans C par continuité. Pour i∈I, A0,I k=0. En écrivant h_t=(x_t−k)/t sans supposer sa bornitude, A(t)_I x_t/t=A0,I h_t+A1,I k+o(1). La partie positive a norme égale à distance à R_-^I; minimiser sur im A0,I donne dist(A1,I k,D), et la distance est 1-Lipschitz. Donc liminf du minimum ≥ ||k−v||²+γ Φ(k).

Pour la borne inverse, tout k∈C, choix h donne la variation x=k+t h. Les lignes strictement inactives en k n'ont pas de pénalité pour t suffisamment petit. Pour les lignes actives en k mais non dans I, il existe z∈C qui les rend toutes strictement négatives (choisir pour chacune un point de C strict pour cette ligne et sommer ces points ; toutes les autres composantes A0 z≤0). Remplacer h par h+M z, M assez grand fixé, neutralise ces lignes à l'ordre premier, sans changer A0,I h puisque A0,I z=0. On peut choisir la marge strictement négative pour éliminer les remainders. Le coût asymptotique est alors ||k−v||²+γ||(A0,I h+A1,I k)_+||². Minimiser sur h donne la distance à D (inf atteinte au niveau de la distance au cône polyédral fermé ; approximation suffisante). Cela prouve la borne de récupération et identifie la limite. Le carré de distance à un convexe est convexe, et la première norme est strictement convexe/coercive sur C : unicité. Chaque x_t est un prox d'une fonction convexe, donc 1-Lipschitz en v (soustraire les conditions d'optimalité et utiliser monotonie), de même x_γ ; convergence uniforme sur compacts par réseau fini. La formule est valide pour I vide, auquel cas Φ=0, donc les contraintes disposant d'une marge simultanée ne laissent pas de pénalité de premier ordre. **Il ne faut pas utiliser seulement les contraintes actives au point k sans permettre un déplacement volontaire vers l'intérieur de C à ordre t.**

Le résultat U prolonge les égalités en une distance au **cône quotient** et non une projection orthogonale sur le complément de l'image. Écrire une égalité comme deux inégalités opposées revient exactement à la pénalité quadratique initiale pour toute t, puisque a_+²+(-a)_+²=a² ; le théorème MB est donc un contrôle de cohérence. Une contrainte unilatérale seule ne peut être assimilée à une contrainte bilatérale.

**Témoin M3-S, régularisé.** A0=[[-1,0],[1,0]], A1=[[0,0],[0,-1]], t>0. C={x=0}. I={1,2}. D° est le rayon généré par (1,1)/√2. Pour k=(0,y), Φ(k)=(-y)_+²/2. Ainsi

    y_γ(v) = v_y si v_y≥0 ; v_y/(1+γ/2) si v_y<0 ; x_γ=0.

Dans l'autre sens de franchissement t<0 (ou A1 inversée), le côté amorti s'inverse. Un opérateur linéaire ne peut donner cette réponse. Si v=(0,1), le point est admissible, donc demeure lui-même exactement pour tout t>0. Si v=(0,-1), les deux pénalités sont actives à l'optimum, et la solution exacte à t fini vérifie

    y_t= -1/[1+λt²(1+λ)/(1+2λ)], x_t=λ t y_t/(1+2λ).

Contrôles effectivement exécutés en JS à t=10^-4 et λ=γ/t² : γ=0,2, 1, 3 donnent y_t=-0,9090909070 ; -0,6666666656 ; -0,3999999996, face aux limites -0,9090909091 ; -2/3 ; -0,4. Pour v=(0,1), y_t=1. L'identification M3-S est donc analytique et le témoin numérique est indépendant de la preuve générale.

**Cas limites.** Si λ→∞ et λt²→0, test P_Cv suffit à récupérer la projection dure sur C. Si λt²→∞, le premier ordre ne suffit pas : une seule ligne A(t)=t² en dimension 1, v>0, donne x_t=v/(1+λt⁴), différentes limites sous λ=t^-3,t^-4,t^-5 ; si v≤0, aucun amortissement. Même phénomène multiscalaires que MB, mais orienté. Les directions déjà admissibles ne doivent pas être artificiellement freinées. L'extension à des cônes non polyédraux, contraintes non linéaires, affine non homogène, ou modèles d'impact dissipatif requiert une qualification supplémentaire ; aucune de celles-ci n'est automatiquement déduite. Pénalité euclidienne mathématique, pas une raideur physique.

Antériorités : [Asymptotic Analysis for Penalty and Barrier Methods in Variational Inequalities](https://epubs.siam.org/doi/abs/10.1137/S0363012996310909), primaire SIAM, analyse asymptotique des méthodes de pénalité ; les outils de cônes et méthodes variationnelles sont classiques. La formule spécifique à l'ordre t sur les lignes identiquement actives et le témoin orienté sont une extension analytique du programme ; priorité mondiale non établie, recherche d'antériorité ciblée non exhaustive. **Conserver comme vrai approfondissement, mais ne pas en faire une loi physique.**

## 3. M2-E confronté au cotangent magnétique ME1 : deux énergies au lieu de trois sous champ non nul

Les conclusions du M2-E ne se transfèrent pas à toute force magnétique en traitant ses chemins comme géodésiques réversibles. En revanche l'asymétrie des chemins **orientés** fournit un discriminant supplémentaire.

Soient deux systèmes naturels magnétiques de dimension n≥2, même espace connexe de configurations, métrique de base G, second Gtilde=αG, α>0, potentiels V,W, deux-formes magnétiques fermées σ,Σ, charges e1,e2 non nulles, constantes et calibrées. Convention : G(Y_σ(u),w)=σ(w,u), ce qui reproduit le signe Lorentz de ME1, et Y est antisymétrique. Comparer les courbes orientées, non horodatées, à mêmes valeurs calibrées E>max(V,W), toutes directions et positions du domaine. Définir u vecteur vitesse unitaire pour G, s longueur G. La vitesse physique est √(2(E−V)) pour 1, √(2(E−W)/α) pour 2. Pour le second, on obtient par projection normale de l'équation du mouvement :

    ∇^G_u u = (1/2) grad_⊥ ln[α(E−W)] + e2/√(2α(E−W)) Y_Σ(u).

Le premier a α=1, W=V, e2=e1, Σ=σ. Vérification : connexion conforme ∇^(αG)_v v=∇^G_v v+(v ln α)v−||v||² grad ln α/2 ; projection normale supprime le premier terme parallèle ; la force potentielle −grad_G W/α donne −grad⊥W/[2(E−W)]. Force magnétique linéaire en v, divisée par carré de la vitesse, donne le facteur e2/√(2α(E−W)). Le terme gradient est pair en u, le terme magnétique impair : l'information de toutes directions est cruciale. À mêmes q,u les deux accélérations normales de courbe doivent coïncider pour équivalence locale orientée, et réciproquement par unicité des équations paramétrées en longueur.

Comparer u et −u sépare les deux termes. Le terme pair implique α(E−W)/(E−V)=c_E constant positif (même argument grad⊥ nul pour toutes directions). Le terme impair impose e2 Σ=√c_E e1 σ. À **deux énergies distinctes**, si e1σ n'est pas identiquement nul, la même forme e2Σ donne c_E1=c_E2. Soustraction des deux équations de couche fournit α=c constant, W=V, e2Σ=√c e1σ. Ces conditions suffisent à toutes énergies communes. Une seule couche admet α(q)=(E−V)c/(E−W) pour W arbitraire compatible et Σ=√c(e1/e2)σ ; choisir W≠V donne un témoin de non-identifiabilité. **Une couche ne suffit pas, deux suffisent pour la famille conforme orientée avec champ non nul**, au facteur global masse/charge/flux près. Trois couches de M2-E étaient nécessaires au pire cas du champ nul. La présence d'une composante impaire observable devient une information structurante indépendante de l'hypothèse V non constant.

**Limites et confrontation avec T05.** Si même charge et même champ magnétique mesuré, non nul, alors c=1; si seul le flux non nul sur un cycle fermé est connu identiquement dans les deux systèmes, il impose également c=1 pour charge connue. La conservation de classe de T05 sous Faraday régulier sur même domaine relie ce cas à une intervention effectivement admissible : une homothétie apparente du champ non exact ne peut pas être produite par une évolution globale régulière de cette classe. Si σ exacte, la cohomologie seule ne fixe rien. Si charges inconnues, seule combinaison eΣ est identifiée à facteur √c; une horloge physique mesurée sur une portion non stationnaire permet d'identifier c puisque les vitesses diffèrent par 1/√c, sous calibration d'énergie commune. Une observation uniquement non orientée, une force électrique non conservative, un champ dépendant de t, une force dissipative, une métrique non conforme, des changements de coordonnées indépendants ou une variation de topologie sortent du contrat. Les modèles de réduction Routh de T05 peuvent avoir un terme magnétique effectif et un potentiel μ²/(2I), donc μ ou I variant entre les couches invalide la supposition du même système V,σ ; on ne confond pas l'analogie de structure avec une réalisation EM.

**Antériorités substantielles — ne pas revendiquer une découverte.** Burns & Matveev, [On the rigidity of magnetic systems with the same magnetic geodesics](https://sites.math.northwestern.edu/~burns/papers/bm/), Proceedings AMS 134(2), 427–434, traitent précisément rigidité des géodésiques magnétiques réparamétrées. Assylbekov & Zhou, [Boundary and scattering rigidity problems in the presence of a magnetic field and a potential](https://doi.org/10.3934/ipi.2015.9.935), 2015, [texte auteur](https://web.math.ucsb.edu/~hzhou/Publication/1.pdf), établissent la réduction MP en système magnétique, insuffisance d'un seul niveau et rigidité sous plusieurs niveaux, dans des problèmes de données de frontière plus délicats. La présente preuve élémentaire locale par parité se rattache directement à cet acquis. **Déclasser l'originalité potentielle du seuil magnétique et garder comme témoin de composition avec M2-E.** Les antériorités montrent une direction pertinente pour qualifier également M2-E sans champ avec données d'origines et de temps réalistes.

## 4. Décision

MB validé dans son contrat ; U apporte un véritable approfondissement non linéaire, avec quotient par cône et lignes identiquement actives. M3-S est un bon discriminant d'une transcription incorrecte de la régularisation bilatérale. La comparaison M2-E/ME1 révèle pourquoi la symétrie ou non des chemins change la quantité minimale d'information, tout en demeurant proche d'antériorités fortes. L'extension magnétique ne constitue donc pas une contribution internationale établie. Distinguer limites d'ensembles, limites de pénalités, et réalisabilité physique de l'évolution. Aucune géométrie d'agencité, aucune théorie imposée, aucune expérience matérielle ni ref déplacée.
