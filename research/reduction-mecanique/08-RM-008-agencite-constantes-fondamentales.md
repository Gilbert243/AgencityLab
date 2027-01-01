# RM-008 — Relations de b avec les constantes fondamentales
Direction scientifique : Ir Gilbert BEMWIZ. Suite de RM-007 (9c46b226bca74b6979e5ff6993f540e707e067fd). Priorité aux relations où b, |b|, Delta b ou bdot apparaissent ; les quantités auxiliaires ne constituent pas des résultats physiques autonomes. 
Sources externes consultées : OpenStax University Physics 1 §13.1 https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation ; University Physics 3 §5.9 https://openstax.org/books/university-physics-volume-3/pages/5-9-relativistic-energy ; NIST CODATA 2022 https://physics.nist.gov/cuu/pdf/all.pdf. Constantes c, hbar=h/(2pi), G ; k_B réservé à thermodynamique ; J, si unité joule, n'est pas une constante universelle ; le J historique est le contraste.

## 1. Relation directe mécanique
Pour m,tau,Pc>0 constants, E0=tau Pc, métrique RM-002, signal sqrt(W) ou Q ; S=|M+iO|>0, Theta=arg(M+iO), S=cos(Phi)/cos(Theta) hors cos(Theta)=0. Pour S=0, b=0 par convention et l'inversion est impossible.
tau Pc [(e+S)exp(b exp(-iTheta)/Pc)-e]^2 = mv²/2+tau² F²/(2m)+tau/(4Pc)*(Fv+tau² F Fdot/m)^2, avec le membre avant carré >=0.
Pour b!=0, |b| seul donne une borne : Ec <= tau Pc [(e+sqrt(2)) exp(|b|/Pc)-e]^2 ; F <= en module sqrt(2mPc/tau) fois le même crochet. Aucun gain prédictif indépendant démontré.

## 2. G introduit par une loi physique
Masse test m en mouvement radial r>0, v=rdot, masse centrale fixe Mstar (approximation m négligeable devant Mstar), regime newtonien. Poser mu=G Mstar. F=-mu*m/r², Fdot=2mu*m*v/r³. Alors :
W=m/2*(v²+tau² mu²/r⁴),
Wdot=-mu*m*v/r²*(1+2tau² mu/r³).
b=Pc e^(iTheta) ln[(e+sqrt(m/(2tau Pc)*(v²+tau²mu²/r⁴)+(mu*m*v/(2Pc*r²)*(1+2tau² mu/r³))²))/(e+S)].
Choix optionnel r0>0, tau=sqrt(r0³/mu), v0=sqrt(mu/r0), Pc=m v0²/(2tau)=m mu^(3/2)/(2r0^(5/2)). Alors D²=(v/v0)²+(r0/r)^4+(v/v0)²*(r0/r)^4*(1+2(r0/r)^3)^2. Ce choix de Pc est calibration, pas conséquence de Newton. Histoires structurelles à calculer séparément; pas de loi gravitationnelle nouvelle.

## 3. c par cinématique relativiste exacte dans un référentiel choisi
En dimension 1 et relativité restreinte, p=gamma m v, gamma=sqrt(1+(p/(mc))²), F=dp/dt, P=Fv, a=F/(m gamma³), gamma_dot=P/(mc²). On garde exactement les coordonnées réduites (q,v) et temps du référentiel, mais on ne doit plus remplacer mv²/2 par l'énergie cinétique relativiste gamma-1 fois mc² : ce ne sont pas les mêmes.
Pour cette métrique, W_k=m(v²+tau² a²)/2 = p²/(2m gamma²)+tau² F²/(2m gamma^6).
Wkdot=P/gamma³ + tau² F Fdot/(m gamma^6) - 3tau² F² P/(m² c² gamma^7).
b=Pc e^(iTheta) ln[(e+sqrt(W_k/(tau Pc)+Wkdot²/(4Pc²)))/(e+S)] ; S,Theta calculés sur Q_k=sqrt(2m W_k). Limite c->infini restitue formule de RM-002. Formule cinématique exacte dans le référentiel choisi, non covariante ; généralisation lorentzienne exige observable et horloge propres, métrique et Pc définis, et qualification nouvelle.

## 4. hbar, c, G comme échelles (PAS loi quantique)
Echelle temporelle réduite de Compton tau_C=hbar/(mc²), échelle énergétique E_C=mc², puissance P_C=E_C/tau_C=m²c^4/hbar. Avec calibration explicite Pc=P_C, relation de forme hbar b/(m²c^4)=exp(iTheta) ln[(e+D)/(e+S)] ; elle ne quantifie pas une opération quantique ni ne démontre une loi de la nature. Ce choix est formel; ne pas extrapoler l'ancienne mécanique classique à l'échelle Compton.
Temps de Planck t_P=sqrt(hbar G/c^5), puissance P_P=hbar/t_P²=c^5/G. Pour toute puissance b, Gb/c^5=b/P_P est adimensionnel. Rapport P_C/P_P=Gm²/(hbar c)=(m/m_P)², m_P=sqrt(hbar c/G). Donc sous calibration Compton Gb/c^5=(Gm²/(hbar c))*exp(iTheta)*ln[(e+D)/(e+S)]. Identités dimensionnelles; aucune borne universelle |b|<=P_P ou quantification de b, aucune unification gravité-quantique. Une autre combinaison sans calibration Pc est b*tau²/hbar (sans dimension). En général b*tau a dimension énergie, b*tau² action, mais ce n'est pas l'action physique d'un lagrangien. 
## 5. Relations directement en Delta b, bdot
Pc constant, S>0, phases définies ; poser D=sqrt(W/(tau Pc)+Wdot²/(4Pc²)).
e^(-iTheta2)b2-e^(-iTheta1)b1 = Pc ln[((e+D2)(e+S1))/((e+D1)(e+S2))]. 
Delta b = b2-b1 ; |Delta b|²=|b2|²+|b1|²-2 Re(b2 conjugate(b1)).
bdot-i b Thetadot = Pc e^(iTheta)*(Ddot/(e+D)-Sdot/(e+S)).
Il est possible de choisir les échelles dimensionnelles tau² Delta b/hbar et G Delta b/c^5, sans prétendre à une loi physique. 
## 6. Contrôle numérique exécuté
1000 jeux de paramètres synthétiques aléatoires, NumPy, seed 20270101, c=3 en unités illustratives; m uniforme .5..5, tau .2..2, p,F,Fdot uniformes -2..2. Dérivée centrale Wk(p±Fh+Fdot h²/2,F±Fdot h), h=1e-5, vs formule analytique : erreur absolue max 2.046216973639048e-09. Pour gravitation radiale, r uniforme .5..5, mu .2..3, v -2..2 sur mêmes 1000 valeurs m, tau : erreur absolue max 6.821210263296962e-13 entre Wdot développé et factorisé. Contrôle de calcul, aucune mesure ni validation de b.
## Décision
Conserver en premier rang les relations avec b, |b|, Delta b, bdot. G intervient réellement par la loi newtonienne ; c par la cinématique relativiste dans un référentiel ; hbar et l'échelle de Planck restent des normalisations. Ne pas forcer k_B, charge élémentaire ou d'autres constantes en mécanique isolée. Pas de nouvelle loi de la nature établie, originalité internationale non qualifiée. Main inchangée.