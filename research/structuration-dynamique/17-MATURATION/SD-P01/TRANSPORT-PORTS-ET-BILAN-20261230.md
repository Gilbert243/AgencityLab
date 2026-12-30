# SD-P01 — Transport d'une description dynamique et bilan physique lors d'un changement de port

Direction scientifique : Ir Gilbert BEMWIZ. Séance du 30 décembre 2026. Point de reprise : `b761d4b1f838ceebd7ed82b0c88c6d5d95d193ef`, [portefeuille C02](../../10-PORTEFEUILLE-DE-PROJETS/PORTEFEUILLE-APRES-C02.md), [contre-expertise](../CONTRE-EXPERTISE-INDEPENDANTE-20261230.md), [frontières temporelles](../CHATGPT-FRONTIERES-TEMPORELLES-20261230.md). P01 uniquement. Le mandat privilégie les relations entre la capacité à structurer sa dynamique et les grandeurs qui la gouvernent, pas l'organisation en soi. Un changement externe est admissible ; le modèle ne présuppose ni intention ni autonomie. Aucune définition nouvelle de l'agencité (lettre b réservée).

## 1. Maturation : dépasser le contre-exemple spectral

Les séances antérieures ont établi que le spectre conservé ne garantit même pas la fidélité stationnaire d'une projection et qu'une relaxation algébrique n'identifie pas à elle seule un mécanisme variable. Ici on impose une indistinguabilité plus forte : **même fonction de transfert complète, même spectre, même stockage, même taux de dissipation libre** pour chaque régime examiné isolément. La question porte sur la possibilité de transporter une description lorsque le port effectivement mobilisé change, sans refaire tout le modèle. Un écart après changement vient-il de la matière ou de l'information oubliée par la projection ?

## 2. Modèle et bilan

Deux coordonnées de stockage énergétique x dans R², chacune de dimension sqrt(J), taux a>0 en s⁻¹. Une direction de port v de norme 1, commande u en sqrt(J)/s, observable y=vᵀx en sqrt(J). Modèle passif linéaire :
```
x' = -a x + v u
y = vᵀ x
E = xᵀx/2
E' = uy - a xᵀx
```
Le port peut être interprété comme un couplage idéal réciproque à deux stores identiques, par exemple deux condensateurs normalisés en énergie et une interface idéale sans stockage. Ce n'est pas une réalisation matérielle testée, et l'effort de reconfiguration du port doit être inclus si non idéal. La commutation conserve x et E. Modifier B et C dans une même direction conserve la réciprocité de puissance. Ce n'est pas une modification de coordonnées : le port physique est modifié relativement au même x.

Depuis x=0, tout v fixé donne h(t)=exp(-at) ; la description scalaire z=y et z'=-az+u est exacte et E=z²/2 pour cette préparation (x reste parallèle à v). Préparer sur v0=e1, pendant t_p avec u=U constant, donne x_s=Xv0 avec X=U(1-exp(-a t_p))/a. Puis réorienter v1 et poser ρ=v1ᵀv0. L'état est continu ; y(0+)=ρX. En absence d'entrée y(t)=ρX exp(-at), tandis que E(t)=X² exp(-2at)/2 est indépendant de ρ. Même G(s)=1/(s+a) mesuré à froid dans les deux modes ne suffit pas à prédire la réponse sous intervention.

## 3. Relations exactes et conséquence discriminante

| Objet | Relation et interprétation |
|---|---|
| Énergie restante invisible au port après changement | E_h=(1−ρ²)E_s ; il ne s'agit pas d'une perte physique à l'instant du changement. |
| Dissipation libre sur τ | Q=E_s(1−exp(-2aτ)), indépendante de ρ, même si nouvelle réponse nulle. |
| Réouverture du port initial sans nouvelle entrée | y_return=X exp(-aτ), même lorsque ρ=0. L'état masqué était encore présent. |
| Noyau causal traversant la transition | v1ᵀexp(-a(t-s))v0=ρ exp(-a(t-s)) pour s avant et t après le changement. |
| Travail signé des deux sondes opposées ±V, préparations identiques | W_+−W_−=2 V X ρ (1−exp(-aτ))/a. |

Dérivation du travail : poser d=(1−exp(-aτ))/a. Pour une entrée constante u après commutation, y(t)=ρX exp(-at)+u(1−exp(-at))/a. Intégrer uy : W=uρXd+u²(τ−d)/a. Le différentiel ±V annule le terme quadratique et identifie le produit ρX ; pour X connu et non nul, identifie ρ. La seule énergie latente ne distingue pas ρ de −ρ ; la direction du travail signé le fait. Des sondes distinctes supposent chaque fois même état et même port, pas une lecture unique préservant nécessairement l'état. Coûts supplémentaires (préparation, mesure, commutation, commande) non comptés. Pour u=0, le retour au premier port est une autre vérification discriminante peu coûteuse *dans le modèle*. Si la commutation transforme réellement le stockage, le bilan doit inclure saut et travail/dissipation correspondants ; ces relations ne s'appliquent plus sans corrections.

La scalarisation peut être **exacte en entrée-sortie** après la commutation si l'on réinitialise z=ρX, tout en sous-estimant l'énergie E de E_h. Si l'on souhaite aussi la continuité du bilan, conserver au moins une variable supplémentaire adaptée, ici H=E_h obéissant à H'=-2aH pendant ce mode fixe. Cependant H ne conserve pas le signe ou toutes les projections sous une troisième direction ; pour des commutations ultérieures arbitraires, il faut conserver l'état utile à leurs ports. La suffisance dépend du contrat d'interventions, du coût mesuré et de l'horizon. Pour plusieurs ports orthonormaux regroupés en colonnes de V1, le manque énergétique instantané est ||(I−V1V1ᵀ)x_s||²/2 ; une projection mathématique n'est pas une transformation physique.

## 4. Vérification computationnelle effectuée

`verification.js` a été exécuté dans un moteur JavaScript V8. Propagateur analytique et RK4 indépendant intègrent état, travail et dissipation, 4000 pas par trajectoire. a=1,2 s⁻¹, t_p=1 s, τ=0,7 s, U=1,5 sqrt(J)/s, V=0,8 sqrt(J)/s. Préparation X=0,8735072351 sqrt(J), E_s=0,3815074449 J. 15 trajectoires (5 rotations, 3 entrées), ni coût ajouté ni essai matériel. Résidu maximal entre deux méthodes et bilan intégré : 2,776×10⁻¹⁵ en unités respectives. Données brutes numériques [resultats.json](resultats.json), programme [verification.js](verification.js). Les valeurs de 90° quasi nulles relèvent de l'arrondi.

| Angle | y(0+) sqrt(J) | E_h J | Q libre J | W_+−W_− J | y retour sqrt(J) |
|---:|---:|---:|---:|---:|---:|
|0°|0,873507|0|0,310404|0,661873|0,377102|
|45°|0,617663|0,190754|0,310404|0,468015|0,377102|
|90°|0|0,381507|0,310404|0|0,377102|
|135°|−0,617663|0,190754|0,310404|−0,468015|0,377102|
|180°|−0,873507|0|0,310404|−0,661873|0,377102|

Contre-exemple décisif au raccourci « un changement de description sans coût apparent signifie un changement physique d'énergie », mais pas une preuve d'un gain dans une machine réelle.

## 5. Qualification internationale

- Petreczky, M., *Realization theory for linear and bilinear switched systems: A formal power series approach, Part I*, ESAIM COCV 17 (2011), 410–445, [DOI](https://doi.org/10.1051/cocv/2010014), [texte primaire](https://www.numdam.org/item/COCV_2011__17_2_410_0.pdf). Introduction et déf. 3.3 consultées : représentation des noyaux généralisés et morphisme commun à tous les modes. Le noyau croisé précédent en est un cas élémentaire ; ne pas le présenter comme théorème original.
- Hossain, M. S. et Trenn, S., *Minimal realization for linear switched systems with a single switch*, [préprint auteurs](https://stephantrenn.net/wp-content/uploads/2021/04/Preprint-HT210406.pdf), sections I–II et ex. 4 consultés. L'effet d'un état préparé dans un mode sur l'observabilité dans le suivant, et l'échec de réduire chaque mode séparément, y sont déjà explicitement traités. Notre exemple ajoute une comptabilité physique simple à ce diagnostic classique, pas une priorité internationale.
- Bencherki, F., Türkay, S., Akçay, H., *Realization of multi-input/multi-output switched linear systems from Markov parameters*, [arXiv:2106.10942](https://arxiv.org/abs/2106.10942), abstract et §7–8 consultés. L'identification de réalisations de modes à transformations de base distinctes, puis leur réalignement, est déjà un objet algorithmique. Le produit ρ joue ici précisément un rôle d'alignement de base physique. Une procédure d'identification générique ne serait pas une contribution nouvelle.

## 6. Verdict et suite

**Déduction conditionnelle vérifiée ; originalité internationale non établie, cœur mathématique classique.** L'intérêt propre pour P01 est de distinguer trois exigences qui peuvent se séparer même pour une matière passive, connue et sans perte à la commutation : exactitude des lois stationnaires, exactitude interventionnelle et fermeture du bilan physique réduit. Le contre-exemple spectral antérieur est donc renforcé par une indistinguabilité stationnaire complète. L'information supplémentaire nécessaire ici est l'orientation relative projetée et la part du stockage invisible ; elle ne constitue ni une nouvelle grandeur fondamentale ni une mesure de b.

Monde avant : la réalisation commutée reconnaît déjà les noyaux croisés et la nécessité de transporter les conditions initiales ; la passivité utilise une fonction de stockage. Après cette séance : test conceptuel et numérique d'une perte d'information de description que l'énergie dissipée ne révèle pas, et protocole discriminant signé préenregistré pour une éventuelle classe civile comparable. Sans notre exemple, les méthodes existantes demeurent suffisantes pour le modèle ; aucune annonce de découverte.

Question encore féconde : dans un corpus matériel à ports reconfigurables, déterminer quelles quantités *mesurables sans réidentifier le système entier* garantissent simultanément transports dynamique et énergétique sous une classe fixée d'interventions, et comparer à un modèle commuté et énergétique optimal. Les données doivent contenir historique de préparation, interventions et bilan, pas seulement réponses stationnaires. Si elles ne sont pas accessibles, suspendre la validation empirique plutôt que simuler une application réelle. Notre test distingue orientation, stockage latent et mécanisme modifié sous hypothèses déclarées ; une nouvelle relation empirique ou une borne utile n'est pas encore acquise. Pas d'engagement de dépenses ni de matériel.
