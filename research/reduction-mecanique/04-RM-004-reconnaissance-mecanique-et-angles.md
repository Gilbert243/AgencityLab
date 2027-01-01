# RM-004 — Reconnaissance mécanique et géométrique des groupes
Direction scientifique : Ir Gilbert BEMWIZ. Suite de RM-003 (0efcee76bece408236017e9374912e244c3c89d9).
Objectif : conserver b à gauche, identifier des grandeurs mécaniques et structures géométriques plutôt que seulement remplacer des symboles.

Hypothèses de RM-002/003 : m constant, métrique euclidienne en coordonnées mécaniques réduites, E0=tau Pc, Pc>0, tau>0, signal structural sqrt(W), fenêtre et retard tau. Pas de conservation supposée.

## Quantité de mouvement et force d'échelle
W=(p²+tau²F²)/(2m). Q=sqrt(p²+tau²F²)=sqrt(2mW), de dimension quantité de mouvement (pas la quantité de mouvement physique p). Pour Q>0, Qdot=F(p+tau² Fdot)/Q, de dimension force, projection du vecteur dérivé (F,tau Fdot) sur la direction du vecteur (p,tau F). Wdot=Q Qdot/m. p0=sqrt(2m tau Pc), F0=p0/tau=sqrt(2m Pc/tau). D=(Q/p0)sqrt(1+(Qdot/F0)²) ; si Q=0 utiliser la formule originale D²=W/(tau Pc)+Wdot²/(4Pc²), qui vaut 0 au point pour p,F différentiables.
Le choix du temps et des références reste essentiel. Q n'est pas une nouvelle quantité de mouvement conservée.

## Deux angles
M=corr(Q,Q_-), par échelle positive constante. Sur une fenêtre, Z=(Q-<Q>)/sigma_Q et Z_-=(Q_--<Q_->)/sigma_Q_-; moyennes nulles, normes quadratiques unitaires. M=<Z Z_->=cos(Phi), Phi=arccos(<Z Z_->) dans [0,pi]. Phi est l'angle de deux signaux centrés dans l'espace L², non angle spatial du solide; ne pas tronquer les corrélations négatives. Identité exacte M=1-(1/2)<(Z-Z_-)²> sans égalité préalable des moyennes et variances, pour variances strictement positives.
S=M/cos(Theta), pour cos(Theta)!=0. Donc :
b=Pc exp(iTheta) ln[(e+(Q/p0)sqrt(1+(Qdot/F0)²))/(e+cos(Phi)/cos(Theta))].
Theta est l'orientation de la paire de corrélations (M,O), pas la phase de b si J<0. O=corr(Q,Qdot_-). Si cos(Theta)=0, utiliser O/sin(Theta), si S=0 b=0 par convention. Phi et Theta ne sont pas des angles indépendants libres, ils sont calculés sur l'histoire. Si une variance est nulle appliquer la convention de CRM, et ne pas définir un angle géométrique de vecteur nul.

## Énergie mécanique véritable : cas discriminant
Oscillateur harmonique conservatif F=-kq, k>0, m>0 ; prendre tau=sqrt(m/k)=1/omega (et non la période 2pi/omega). Alors tau²F²/(2m)=kq²/2=Ep, W=Ec+Ep=E mécanique. Wdot=0, Q constant, D=sqrt(E/(tau Pc)). Mais le signal sqrt(W) est constant, et ses deux CRM sont nulles par convention, donc b=0, même pour un mouvement non trivial. Cette perte d'information est propre au choix du signal structural de RM-002. La formulation additive historique sur q,v n'est pas équivalente. Pour une force constante non nulle, le terme tau²F²/(2m) est constant alors que le potentiel varie : l'identification à Ep n'est pas universelle.
Résultats analytiques, sans simulation ni mesure. Pas de revendication de nouvelle énergie, loi ou priorité mondiale. Conserver la factorisation; signaler l'échec de la normification pour un oscillateur conservatif à l'échelle tau=1/omega. Ne pas promouvoir cette variante comme descripteur général sans corriger/qualifier le choix structural.