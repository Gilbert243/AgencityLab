# RM-006 — Exploration multi-voies des transformations mécaniques
Direction scientifique : Ir Gilbert BEMWIZ ; suite de RM-005 (bf13b5402c92a24a9a006b00382982ae50aca1bb).
But : explorer et conserver les relations dérivées de toutes les familles d'opérations, sans supposer une conservation de b.

## Domaine
Masse constante m>0, tau>0, Pc>0, E0=tau Pc, p0=sqrt(2m E0), v0=p0/m, F0=p0/tau (donc F0 v0=2Pc), formulation métrique RM-002. W=Ec+tau² F²/(2m), Wdot=P+tau² F Fdot/m, P=Fv. S>0, Theta=arg(M+iO), S=cos(Phi)/cos(Theta) seulement lorsque cos(Theta)!=0. Le contraste J=b exp(-iTheta)/Pc est réel signé, et D=(e+S) exp(J)-e>=0. Si S=0, la convention historique b=0 ne permet plus d'inverser D.

## A. Énergie et puissance : équations exactes
R=Pc[(e+S) exp(J)-e]; E_b=tau R²/Pc=E0 D².
E_b=Ec+tau²F²/(2m)+tau Wdot²/(4Pc).
Donc Ec<=E_b, |F|<=sqrt(2m E_b)/tau, |Wdot|<=2sqrt(Pc E_b/tau). En particulier, la contrainte conjointe est plus forte :
(v/v0)²+(F/F0)²+(Wdot/(2Pc))²=E_b/E0.
Pour Wdot fixé, section elliptique en vitesse/force; dans les trois variables réduites, sphère algébrique de rayon sqrt(E_b/E0). Ne pas interpréter comme espace d'états libre : Wdot dépend de v,F,Fdot, et E_b de l'histoire. E_b ne constitue pas une énergie mécanique indépendante ni nécessairement stockée.
R²-(Wdot/2)²=Pc W/tau ; (R-Wdot/2)(R+Wdot/2)=Pc W/tau ; R>=|Wdot|/2.
Si F!=0 et E_b,Ec,F sont connus, Wdot=±2sqrt((Pc/tau)(E_b-Ec-tau²F²/(2m))), puis Fdot=(m/(tau²F))(Wdot-P). Les deux branches sont nécessaires, et la racine doit être réelle. Cette inversion n'établit pas une prédiction indépendante si b est calculé à partir de Fdot.
Pour F!=0 sur un intervalle, Wdot=0 iff p+tau² Fdot=0, d'où p''+p/tau²=0 : force affine restauratrice F=-mq/tau²+C sur cet intervalle. Cas F=0 sur un intervalle : vitesse constante. Si W est constant sur les deux fenêtres, le signal structurel sqrt(W) est constant et les CRM sont nulles ; b=0 par convention, ce qui rend l'inversion inapplicable.

## B. Force constante et produit énergétique
À un instant où Fdot=0, Wdot=P=Fv. Poser x=Ec/E0=(v/v0)², y=(F/F0)². Alors P/(2Pc)=(F/F0)(v/v0) et
E_b/E0=x+y+xy=(1+x)(1+y)-1.
D'où (1+Ec/E0)(1+F²/F0²)=1+E_b/E0 ; Ec=E0*(E_b/E0-y)/(1+y) ; F²=F0²*(E_b/E0-x)/(1+x).
Les termes et la condition E_b>=E0*x,E0*y sont exacts. Force constante non nulle sur un intervalle implique Fdot=0; pas de loi invariante universelle. Le produit énergie-force est une réécriture, pas une énergie nouvelle.

## C. Famille exhaustive des additions à des grandeurs réelles citées
Pour un x réel dimensionless et c=Pc*x, b+c=Pc(J exp(iTheta)+x).
|b+c|²=Pc² J²+c²+2 Pc J c cos(Theta). |b+c|²-|b-c|²=4c Re(b). |b+i c|²-|b-i c|²=4c Im(b).
Les choix c=P, Pc M, Ec/tau, F0 v, v0 F donnent respectivement b+P, b+Pc M, tau b+Ec (multiplication par tau), b/F0+v (division par F0), b/v0+F (division par v0).
Pour chacune, multiplier/diviser l'égalité du carré du module par le facteur dimensionnel correspondant au carré. Exemples : |tau b+Ec|²=tau²|b|²+Ec²+2tau Ec Re(b); |b/F0+v|²=|b|²/F0²+v²+2v Re(b)/F0 ; |b/v0+F|²=|b|²/v0²+F²+2F Re(b)/v0. Ce sont des identités complexes, pas des additions de flux physiques effectifs; aucune relation indépendante n'est créée.

## D. Puissances 2,3,4 et sommes de carrés
b^n=Pc^n J^n exp(i n Theta) pour n=2,3,4. |b|^n=Pc^n |J|^n. Si Theta est connue, cube de la composante démultipliée réelle signé préserve J; carré et puissance 4 en perdent le signe si signe non mémorisé; sans Theta l'élévation complexe à n>=2 perd aussi l'identification de phase modulo 2pi/n. Exemples b²+P²=Pc² J² exp(2iTheta)+P² ; tau² b²+Ec²=E0² J² exp(2iTheta)+Ec². Pour comparer grandeurs réelles positives utiliser |b|² plutôt que b². Cas général : (b+c)^n=Σ_{k=0}^n binom(n,k) b^k c^{n-k}; aucune énergie, force ou puissance nouvelle reconnue par les polynômes de degré supérieur eux-mêmes.

## E. Variation du contraste et compensation
H=E_b/E0=D². J=ln((e+sqrt(H))/(e+S)). À S fixé, H>0, dJ/dH=1/[2sqrt(H)(e+sqrt(H))]>0. À H fixé, dJ/dS=-1/(e+S)<0 ; ce sont sensibilités conditionnelles, pas réponse causale. Pour D,S differentiables et Pc constant, bdot=Pc exp(iTheta)[Ddot/(e+D)-Sdot/(e+S)+i J Thetadot]. En séparant variations, seul Sdot/(e+S) compense exactement Ddot/(e+D) dans le contraste réel. La rotation de la phase reste indépendante algébriquement. Cette analyse est locale hors points dégénérés.
## Verdict
Toutes les familles conservées, A et B prioritaires pour leur lisibilité physique, D déclassée comme réécriture sans information nouvelle, C utile pour décomposition relative aux axes complexes, E pour analyse des variations. Les identités sont démontrées par calcul, aucun test physique, revendication de priorité ou conservation. L'utilité prédictive doit être testée indépendamment; la métrique et le signal choisis dans RM-002 restent conditionnels et présentent le cas dégénéré RM-004.