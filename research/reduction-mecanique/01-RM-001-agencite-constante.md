# Réduction mécanique du formalisme historique à agencité constante

- ID : RM-001 ; 1 janvier 2027 ; direction scientifique Ir Gilbert BEMWIZ.
- Dépôt maître : AgencityLab ; branche research/reduction-mecanique.
- Statut : dérivations algébriques sous hypothèses, non qualification physique ni revendication d'originalité.
- Sources projet : Agencity_theory(11).pdf, chap. 16 et 20 ; Agencity_theory_advanced(1).pdf, §2.1, 3.2.1, 12.1.4, 12.2 ; agencity_paper_1.pdf, eq. 1–7. Référentiel méthodologique et fiche d'étude main consultés ; référentiel JERPAT-9 consulté, non nécessaire à ce cas isolé.

## Question et contrat
Réduire toute la formule (y compris CRM, contraste, orientation, composition et Pc) en grandeurs de mécanique classique, et examiner ce qu'impose b=b0. Aucun manque international n'est établi ; cette courte étude algébrique ne revendique aucune priorité et ne justifie pas encore une campagne longue. Comparateur : mécanique newtonienne, bilan énergétique et statistiques de séries temporelles. Système : masse constante m>0, un degré de liberté cartésien, référentiel fixé, q de classe C^3, F résultante, tau>0, q0>0. Choix explicite d'échelles cohérentes q0, v0=q0/tau, F0=mv0/tau, E0=mv0²/2; temps réduit s=t/tau. Fenêtre CRM w>0 (éventuellement tau), paramètres fixes. Les choix de références ne sont pas universels.

## 1. Intensités et identités
u=(q,v), v=dq/dt, p=mv, F=dp/dt, P=Fv=dEc/dt. Pour chaque canal scalaire du vol. II :
Xq=v/v0, Aq=F/F0, Xv=F/F0, Av=tau*dF/dt/F0.
D_i=|X_i| sqrt(1+A_i²), D_i²=X_i²+(1/4)(d(X_i²)/ds)².
Dq²=Ec/E0+tau² P²/(4E0²).
Dv²=F²/F0²+tau²(F dF/dt)²/F0⁴.
Dq²=(Ec/E0)(1+F²/F0²). Dv²=(F²/F0²)(1+tau²(dF/dt)²/F0²).
These are identical reductions, not new mechanical laws.

## 2. Mémoire et organisation
Sur I=[t-w,t], f_+(r)=f(r), g_-(r)=g(r-w). Cov Cfg=< (f_+-mean f_+)(g_--mean g_-) >, σf+ et σg- écarts types sur les deux fenêtres. rho(f,g)=Cfg/(σf+ σg-) ; 0 en cas de variance nulle, conformément au vol. II.
Mq=rho(q,q), Oq=rho(q,p), Mv=rho(p,p), Ov=rho(p,F), par invariance sous multiplication positive. Cela élimine les accélérations dans les CRM sans abandonner leur caractère retardé. C_pF/m=<v(r)F(r-w)>-<v(r)><F(r-w)> : covariance de vitesse et force retardée, non puissance instantanée ni nécessairement travail. Mv est autocorrélation du moment cinétique linéaire (quantité de mouvement).
Pour f=q ou p, g=f, intégration par parties :
C_f,df/dt + C_df/dt,f = [(f_+-mean f_+)(f_--mean f_-)]_{t-w}^t /w.
Les moyennes sont constantes relativement à la variable d'intégration. En général le terme frontière ne disparaît pas. Les quatre CRM restent des fonctionnelles de trajectoire, pas des fonctions de l'état instantané seul.

## 3. Réinjection complète et élimination
Pour i=q,v, z_i=M_i+i O_i, S_i=|z_i|, U_i=z_i/S_i (S_i>0), J_i=ln((e+D_i)/(e+S_i)). Formulation multivariée historique (vol. II, §12.1.4) : b0=Pc,q Jq Uq+Pc,v Jv Uv, chaque terme nul si S_i=0. Les poids Pc,i sont positifs et spécifiés séparément (pas de double comptage physique automatique). Pc,total=Pc,q+Pc,v. Pour un système passif historique Pc=mu E_ref/tau=m v_ref²/(2 tau), soit énergie cinétique caractéristique/temps; pour actif Pc=Pnom. Ne pas substituer la puissance instantanée P à Pc.

Poser b0=B_R+i B_I, Δ=Mq Ov-Oq Mv. Si Δ≠0 (deux orientations indépendantes) :
Jq=S_q(B_R Ov - B_I Mv)/(Pc,q Δ),
Jv=S_v(Mq B_I - Oq B_R)/(Pc,v Δ).
Donc L_i=(e+S_i)exp(J_i)-e doit être ≥0 et D_i=L_i.
Substitution finale :
Ec+tau² P²/(4 E0)=E0 Lq²,
F²+tau²(F dF/dt)²/F0²=F0² Lv².
Il faut conserver la contrainte de signe L_i≥0 ; les équations au carré seules ne sont pas équivalentes. Chaque R.H.S. dépend de l'histoire via M,O. Si Δ=0, orientations colinéaires : b0 doit appartenir à leur droite réelle ; aucune séparation unique des deux contrastes. Si un canal S=0, son flux nul laisse l'autre seul ; si les deux S=0, b0=0. Constante totale n'implique pas les constantes individuelles. Si Uq=Uv=U et Pc,q=Pc,v=P*, b0/P*U=Jq+Jv=ln(((e+Dq)(e+Dv))/((e+Sq)(e+Sv))). Le produit quotient est alors constant si U est aussi fixe (ou sur un intervalle continu non nul avec b0 fixe).

Canal unique ou constance individuelle, Pc>0 constant, b_i≠0, S_i>0 : J_i=epsilon |b_i|/Pc, epsilon=±1 fixe par continuité, U_i=epsilon b_i/|b_i|. D_i=(e+S_i)exp(epsilon |b_i|/Pc)-e. Pour q :
P²=(4E0²/tau²)([(e+Sq)exp(epsilon |b_q|/Pc,q)-e]²-Ec/E0).
Cela donne l'inégalité Ec/E0≤Dq² et une contrainte sur le module de la puissance, mais pas son signe, ni une loi de Newton indépendante. Si b_i=0 et S_i>0, J_i=0 et D_i=S_i; si S_i=0 D_i est libre sous la convention historique.

## 4. Variante métrique exploratoire (distincte de la somme historique)
Le §12.2 du vol. II permet D²=||X||²+<A,X>². Choisir précisément la métrique euclidienne dans les coordonnées réduites (q/q0,v/v0); avec s=t/tau, X*=(v/v0,F/F0), A*=(F/F0,tau Fdot/F0).
Poser W=Ec+tau² F²/(2m) (dimension énergie, second terme énergie d'échelle dérivée, pas une nouvelle énergie stockée attribuée au système).
||X*||²=W/E0, <A*,X*>=tau/(2E0) Wdot ; Wdot=P+tau² F Fdot/m.
D²=W/E0+tau² Wdot²/(4E0²).
Si une CRM scalaire est spécifiée séparément, p.ex. signal ||X*|| conformément à §12.2, et Pc fixé, b0≠0 implique D=(e+S) exp(epsilon |b0|/Pc)-e et W+tau² Wdot²/(4E0)=E0 D². Cette contraction n'est pas équivalente à bq+bv ; ne pas fusionner les deux définitions. Elle dépend de la métrique, des références, et du choix de signal CRM.

## 5. Contre-exemples analytiques
Oscillateur harmonique conservatif q=Q cos(ωt), Q>0, ω>0, fenêtre w=tau=2π/ω. Les fenêtres adjacentes couvrent des périodes intégrales. Mq=Mv=1; Oq=Ov=0 (corrélations cos/sin sur période). Uq=Uv=1, S=1. Alors b(t)=Pc,q ln((e+Dq)/(e+1))+Pc,v ln((e+Dv)/(e+1)). À t=0, Dq=0 et Dv>0. Dq(t) a un point anguleux strict (|v(t)| proportionnel à |t|, facteur sqrt(1+Aq²)>0), Dv(t) est lisse au voisinage. Pour Pc,q>0, Pc,v fixe et fini, b n'est donc pas constant, bien que Ec+Ep=mω²Q²/2 soit constant. Conservation de l'énergie n'implique pas conservation de b.
Mouvement rectiligne uniforme non nul : Mq=1, Oq=0, Dq=|v|/v0; le canal vitesse constant a S_v=0. b est constant mais dépend de la vitesse relative au référentiel et des échelles. Un changement galiléen à référentiel comobile rend les deux signaux constants, donc b=0. Pas d'invariance galiléenne universelle du descripteur avec ces conventions.

## Qualification et décision
Calculs analytiques effectués ; pas de simulation ni mesure, pas de revue internationale exhaustive. Validité : identités démontrées sous les conventions explicitement adoptées. Originalité et intérêt prédictif non qualifiés. Contre-exemple analytique à la conservation universelle, pas à la définition même. Le problème restant est de tester si les contraintes à b constant sont physiquement justifiées pour une classe de systèmes indépendamment du calcul de b lui-même ; sinon ce ne sont que des réécritures conditionnelles des observables mécaniques. Les échelles doivent être fixées avant le test ; Pc ne doit pas être ajusté pour rendre b constant. Coût expérimental non évalué. Décision : conserver la réduction, ne pas proclamer une loi de conservation ni une nouvelle énergie ; approfondir seulement sur un contrat prédictif discriminant. Aucun changement de main.
