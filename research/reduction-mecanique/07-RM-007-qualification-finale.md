# RM-007 — Qualification finale de la campagne de réduction mécanique
Direction scientifique : Ir Gilbert BEMWIZ ; suite de RM-001 à RM-006 (dernier commit d2ac36b71d79d9c07ca7d3bac4f65c3127dd0537). Statut : clôture d'une courte campagne analytique, pas validation d'une loi physique. Main inchangée.

## Contrat
m>0, tau>0, Pc>0 constants, E0=tau Pc, métrique de RM-002, signal Q=sqrt(p²+tau²F²), W=Q²/(2m), P=Fv, Wdot=P+tau² F Fdot/m. CRM sur deux fenêtres adjacentes de longueur tau. D²=W/E0+Wdot²/(4Pc²), S=hypot(M,O), Theta=atan2(O,M), J=b exp(-iTheta)/Pc réel signé. Sur S>0, D=(e+S) exp(J)-e>=0 et E_b=E0 D². S=cos(Phi)/cos(Theta) uniquement si cos(Theta)!=0 ; autrement utiliser S. Pour S=0, b=0 par convention et inversion non valable.

## A. Résultats des transformations RM-005/006
E_b=Ec+tau² F²/(2m)+tau Wdot²/(4Pc). Bornes Ec<=E_b, |v|<=sqrt(2 E_b/m), |p|<=sqrt(2m E_b), |F|<=sqrt(2m E_b)/tau, |Wdot|<=2sqrt(Pc E_b/tau), contrainte jointe mv²+tau²F²/m+tau Wdot²/(2Pc)=2E_b.
Si F!=0, Q discriminant énergétique E_b-Ec-tau²F²/(2m)>=0 : Fdot=m/(tau²F)*(±2sqrt((Pc/tau)*Q)-P). Deux branches; pas d'identification indépendante si E_b est calculé avec Fdot.
Si Fdot=0 : (1+Ec/E0)(1+F²/F0²)=1+E_b/E0, F0²=2mPc/tau. 
Facteurs de dimension puissance R±Wdot/2, R=Pc D : leur produit Pc W/tau. Ce ne sont pas des flux entrants/sortants démontrés.
Additions à b (P,Pc M, Ec/tau,F0 v,v0 F), puissances 2,3,4 et décompositions du module conservées dans RM-006. Identités algébriques sans gain d'information indépendant. 
Pour des observables différentiables, bdot=Pc exp(iTheta)(Jdot+i J Thetadot), d'où |bdot|²=Pc²(Jdot²+J² Thetadot²). Jdot=Ddot/(e+D)-Sdot/(e+S). Pour J!=0, constance de b iff Jdot=Thetadot=0 (localement, phase continue). Sur une portion adaptant E_b constant et Wdot!=0, Wdot²=(4Pc/tau)(E_b-W) implique Wddot=-2Pc/tau, W=E_b-(Pc/tau)(t-t*)², sur sous-intervalle W>=0. Les plateaux W=E_b sont possibles pour l'identité différentielle seule; CRM doit encore être cohérente et l'équation n'est pas une loi de mouvement autonome.

## B. Contrainte structurelle plus forte que S<=sqrt(2)
Sur I=[t-tau,t], soient a,b1,c les versions centrées normalisées à norme L² moyenne 1 de Q(s), Q(s-tau), Qdot(s-tau). Poser r=<b1 c>. Alors M=<a b1>, O=<a c>. La matrice de Gram G=[[1,M,O],[M,1,r],[O,r,1]] est PSD; det G>=0 implique M²-2r M O+O²<=1-r². En coordonnées polaires : S²(1-r sin(2Theta))<=1-r². Si |r|<1, S<=sqrt((1-r²)/(1-r sin(2Theta))) ; en particulier S²<=1+|r|. Pour |r|=1, O=r M, S<=sqrt(2). Les corrélations doivent être calculées sur le même ensemble d'échantillons et les variances positives. Lorsque r=0, M²+O²<=1. 
Sur la fenêtre passée [t-2tau,t-tau], Cov(Q,Qdot)=((Q_fin-mean_Q)²-(Q_debut-mean_Q)²)/(2tau) par intégration de (Q-mean_Q)*Qdot. Donc r=0 si Q_fin=Q_debut (avec écarts types strictement positifs); plus généralement r=0 si les écarts centrés aux extrémités ont même carré. Si Q(t) est périodique non constante de période tau et Qdot régulière, M=1, O=0, S=1 et b=Pc ln((e+D)/(e+1)) réel. La périodicité de Q ne suffit pas à déterminer toute la trajectoire q.
Antériorité ciblée consultée : Deltares, Correlation matrix, https://deltares.github.io/ProbabilisticLibrary/_examples/correlations.html ; document Positive Definiteness, eq 3.1, https://psych.wisc.edu/Brauer/BrauerLab/wp-content/uploads/2014/04/Positive-Definiteness1.pdf ; Watkins, A determinantal inequality for correlation matrices, 1988, DOI 10.1016/0024-3795(88)90306-0 (résumé consulté, résultat distinct). La PSD et l'inégalité de Gram sont des mathématiques connues, aucune priorité revendiquée. L'application à ce descripteur est dérivée ici.

## C. Bornes utilisant le module de b sans connaître S
Pour b!=0, S>0 nécessaire, 0<S<=sqrt(2), K=|b|/Pc. D<=(e+sqrt(2))*exp(K)-e. Cette borne donne une borne sur E_b et donc vitesse, force, quantité de mouvement et Wdot via A, sans connaître S exactement. J>=-ln(1+sqrt(2)/e). Si K>ln(1+sqrt(2)/e) (environ 0.419), J>0, et e*(exp(K)-1)<D<=(e+sqrt(2))*exp(K)-e. Le seuil signifie qu'un contraste négatif ne peut atteindre une telle amplitude pour S borné. Si b=0 mais S=0, D peut être arbitrairement grand (mouvement uniforme avec norme Q constante, Pc et paramètres de référence fixés). Pas de borne universelle déduite de b=0. Les bornes sont sur les observables constitutives, non une preuve de capacité mécanique externe.

## D. Seuil de changement de contraste par amplitude
Multiplier une trajectoire q par lambda>0 à m,tau,Pc fixes, avec mêmes fenêtres et signal Q : Q->lambda Q, M,O,S,Theta restent inchangés (variances non nulles). D_lambda²=a lambda²+c lambda⁴, a=W/E0>=0, c=Wdot²/(4Pc²)>=0. Pour a>0 et S>0, D_lambda croît strictement. Le seuil unique D_lambda=S est lambda_*²=2 S²/(a+sqrt(a²+4cS²)), y compris c=0. b(lambda*)=0; le contraste réel change de signe. Aucune transformation temporelle requise. Ce seuil est dépendant des références (Pc non recalibré) et ne prouve pas un changement de régime physique. 
Symétrie exacte : q->-q+C entraîne p,F,Fdot->-p,-F,-Fdot, W,Q,Qdot et b inchangés ; pas d'identification du sens absolu du mouvement. Un signal Q constant dans les deux fenêtres donne b=0 même à énergie élevée. Pour F!=0 sur un intervalle, Wdot=0 implique p+tau² Fdot=0 donc p''+p/tau²=0 et F=-mq/tau²+C ; cas de force restauratrice affine. Si toute la fenêtre a W constant, b=0 par convention.
Un historique jusqu'à t0 ne détermine pas le futur de systèmes forcés arbitrairement : q1 et q2=q1+epsilon(max(t-t0,0))^4 sont C³, identiques jusqu'à t0 (y compris dérivées requises), donc même b au départ, mais évolutions futures différentes. Avec loi de force déterministe connue, prédiction classique possible : b n'est pas un substitut universel aux lois de mouvement.

## E. Vérification numérique des identités
Exécution réelle Python/NumPy 2.3.5, 1000 trajectoires synthétiques, graine 20270101. Chaque trajectoire est somme de 5 sinus lisses; 1024 échantillons sur [-2tau,0), deux fenêtres de 512, m=1.7, tau=.8, Pc=2.3. Newton est satisfait en définissant F=m q'' (force imposée), aucune mesure matérielle. Tests : inversion, Gram, borne polaire, seuil d'amplitude, identité conditionnelle Fdot=0. Les résultats ne constituent pas validation du modèle physique.

  inversion : erreur absolue maximale 7.294007450524368e-12 ;
  Gram : minimum 9.605683600933781e-05 ;
  borne polaire moins S : minimum 4.802578019891257e-05 ;
  seuil amplitude : erreur absolue max 3.3306690738754696e-16 ;
  produit énergie-force : erreur absolue max 2.9103830456733704e-11.

Code de reproduction (Python 3, numpy 2.3.5) :
```python
import numpy as np
rng=np.random.default_rng(20270101)
n=1000; tau=.8; m=1.7; pc=2.3; e=np.e
s=np.linspace(-2*tau,0,1024,endpoint=False)
maxerr=0.; grammin=1.; bndmin=100.; scalemax=0.; constFmax=0.
for k in range(n):
    w=rng.uniform(.2,6,5); a=rng.normal(size=5); phi=rng.uniform(-np.pi,np.pi,5)
    f=lambda t,j: np.sum((a*w**j)[:,None]*np.sin(w[:,None]*np.atleast_1d(t)+phi[:,None]+j*np.pi/2),axis=0)
    p=m*f(s,1); F=m*f(s,2); Fd=m*f(s,3)
    qnorm=np.hypot(p,tau*F); qd=(p*F+tau*tau*F*Fd)/qnorm
    corr=lambda x,y: np.corrcoef(x,y)[0,1]
    A=qnorm[512:]; B=qnorm[:512]; C=qd[:512]
    M,O,r=corr(A,B),corr(A,C),corr(B,C)
    S=np.hypot(M,O); th=np.arctan2(O,M)
    pt,ft,fdt=(m*f(0,j)[0] for j in (1,2,3))
    W=(pt*pt+tau*tau*ft*ft)/(2*m); wd=(pt*ft+tau*tau*ft*fdt)/m
    d=np.sqrt(W/(tau*pc)+wd*wd/(4*pc*pc))
    bg=pc*np.exp(1j*th)*np.log((e+d)/(e+S))
    reconstructed=(e+S)*np.exp(bg*np.exp(-1j*th)/pc)-e
    maxerr=max(maxerr,abs(reconstructed-d))
    grammin=min(grammin,1+2*M*O*r-M*M-O*O-r*r)
    bound=np.sqrt((1-r*r)/(1-r*np.sin(2*th)))
    bndmin=min(bndmin,bound-S)
    aa=W/(tau*pc); cc=wd*wd/(4*pc*pc)
    l2=2*S*S/(aa+np.sqrt(aa*aa+4*cc*S*S))
    scalemax=max(scalemax,abs(np.sqrt(aa*l2+cc*l2*l2)-S))
    x=pt*pt/(2*m*tau*pc); y=tau*ft*ft/(2*m*pc)
    H=x+y+(ft*pt/(2*m*pc))**2
    constFmax=max(constFmax,abs(H-(1+x)*(1+y)+1))
print(np.__version__, n, maxerr, grammin, bndmin, scalemax, constFmax)
```

## F. Verdict final
Conserver : relation conjointe énergie/force/puissance, inversion conditionnelle, produit Fdot=0, borne géométrique de corrélations et conséquence sur b, seuil d'amplitude et symétries, décomposition différentielle. 
Déclasser (sans supprimer) : additions arbitraires et puissances 2,3,4 purement algébriques; ne pas les traiter comme nouveaux couplages physiques.
Résultats négatifs : b=0 peut correspondre à une dynamique non triviale; dépendance au référentiel (RM-001, variante additive), perte de direction dans la variante Q, perte d'identifiabilité du futur hors loi de force connue. W n'est pas une énergie universelle; W=Ec+Ep seulement dans le cas harmonique qualifié. La métrique Q est une variante, non équivalente à l'addition multivariée historique.
Pas de preuve de nouveauté mondiale ni de gain prédictif indépendant. Aucun coût matériel mesuré. L'intérêt de cette campagne est la clarification des contraintes et des limites du descripteur. Clôturer la phase de transformations ; rouvrir sur un problème physique discriminant, comparateur classique compétitif et critère externe à b.