# RM-011 — Cinq planètes, trajectoires orbitales et témoins radiaux
Direction scientifique : Ir Gilbert BEMWIZ. Suite de RM-010 (d3f542d85897017c35a8e4306ec015fc7e92afcc). Simulation numérique, pas observation d'éphémérides ni mesure de b.

## Sources physiques et contrat
- NASA planetary factsheet https://nssdc.gsfc.nasa.gov/planetary/factsheet/ : demi-grand axe (arrondi), excentricité.
- JPL https://ssd.jpl.nasa.gov/planets/phys_par.html : masses et rayons moyens.
- JPL https://ssd.jpl.nasa.gov/astro_par.html : GM solaire = 1.32712440041279419e20 m³/s².
Modèle newtonien Soleil fixe, planète ponctuelle, perturbations ignorées (Jupiter m/Msoleil ~0.001), plan orbital 2D, périhélie initial, orbites périodiques idéalisées. Pas une trajectoire datée. R est le demi-grand axe et non le rayon matériel Rp. Densité m/(4πRp³/3). 
Calibration RM-008 : tau=sqrt(R³/mu), v0=sqrt(mu/R), Pc=m v0²/(2 tau). Fenêtre et retard tau. État (q,dq/dt), métrique euclidienne en (q/R,v/v0). Extension vectorielle explicite de RM-002 : W=m(||v||²+tau²||a||²)/2 ; Wdot=m(v·a+tau² a·j). Structure CRM sur sqrt(W), la phase est relative à cette convention et non une phase orbitale. 
Poser x=r/R, y=v_radial/v0, z=||v||²/v0². w=W/(tau Pc)=z+x^-4 ; dw/d(t/tau)=-2y x^-2(1+2x^-3). D²=w+y² x^-4(1+2x^-3)². La forme forte historique est strictement radiale z=y². Pour orbites elliptiques, la forme forte vectorielle emploie y (pas norme de v) dans le terme mixte ; la forme faible z+x^-4 est identique à RM-009, dérivée ici pour les orbites non radiales.
M et O sont corrélations Pearson entre sqrt(w) courant et sqrt(w) passé / dérivée passée, deux fenêtres adjacentes égales : quadrature points milieux. b=Pc*(M+iO)/hypot(M,O)*ln((e+D)/(e+hypot(M,O))) si S>0, sinon b=0. 
Les deux bornes RM-009 s'appliquent seulement b!=0 ; à b=0, ne pas conclure. Orbite circulaire exacte : w=2 constant, S=0, b=0 malgré vitesse non nulle ; résultat analytique, non un calcul robuste de corrélations flottantes sur constante. 
Orbites : 513 instants (512 intervalles, 1 cycle), préhistoire analytique périodique sur 2tau, 512 échantillons par fenêtre. Convergence : refaire avec 1024 points par fenêtre. Radial : cinq mêmes masses et R, trajectoires contrefactuelles identiques en unités réduites (pas cinq planètes réelles sur trajectoire radiale), départ r=R vitesse radiale sortante v0, apocentre 2R, retour jusqu'à 0.7R, fenêtre valide après 2tau. Solution radiale dégénérée de Kepler : E-sin(E)=t/tau+π/2-1. Solveur initial Newton depuis M échouait pour e=1 ; correction par départ E=π et contrôle du résidu <1e-12, résultats antérieurs écartés. Aucun calcul de dérivées par différence finie.

## Résultats
| Planète | m kg | Rp km | R km | e | rho kg/m³ | P jours | Pc W | Re b0 | Im b0 | moyenne module b | min | max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Mercure | 3.3010299999999994e+23 | 2439.4 | 57900000 | 0.206 | 5428.899518106714 | 87.94844281528044 | 3.1281712301672614e+26 | 3.1090978894049295e+25 | 3.1743128216722545e+25 | 2.93010424423138e+25 | 3.7350599690909505e+21 | 1.227635073474553e+26 |
| Vénus | 4.867309999999999e+24 | 6051.8 | 108200000 | 0.007 | 5242.599685078518 | 224.67316326506827 | 9.66180595682101e+26 | 1.1106497992701507e+26 | -8.803973076031241e+24 | 4.973307607455371e+25 | 6.219888436581953e+23 | 3.354469644975603e+26 |
| Terre | 5.97217e+24 | 6371.0084 | 149600000 | 0.017 | 5513.393872146103 | 365.26469667634507 | 5.274006167465015e+26 | 5.880902489817138e+25 | 1.3739918756435129e+25 | 2.7293811497432095e+25 | 8.729383610961475e+21 | 1.8242002674868987e+26 |
| Mars | 6.41691e+23 | 3389.5 | 228000000 | 0.094 | 3933.964387539546 | 687.2465673349878 | 1.9761790286832015e+25 | 8.248226555275238e+23 | 8.453168608084991e+23 | 1.0734765265751377e+24 | 5.127272037920425e+21 | 6.675243476836279e+24 |
| Jupiter | 1.898125e+27 | 69911 | 778500000 | 0.049 | 1326.171398083712 | 4336.089463916607 | 2.713411882805645e+27 | 1.1205992979789534e+26 | 9.914912946119947e+25 | 1.4344098313957567e+26 | 5.074695407904368e+23 | 9.336816425365812e+26 |
## Tests
5*513=2565 points par famille, 5130 total, 5120 variations adjacentes. Aucun b exactement nul parmi ces points ; ne pas conclure entre points. Identité Gb/c^5=(Gm²/(hbar c))*(hbar b/(m²c^4)) et module : résidu composante par composante maximal 3.078595242997388e-16; variations max 3.332266828229616e-16. 
Borne forte : RHS U=((e+sqrt(2))*exp(|b|/Pc)-e)^2. Borne faible : U>=w. Borne inversée : |b|/Pc>=ln((e+sqrt(w))/(e+sqrt(2))). Les violations sont comptées sans tolérance. 
| Planète | min U-D² orbite | min U-w orbite | min marge borne inverse orbite | min U-D² radial | violations orbitales / radiales |
|---|---:|---:|---:|---:|---:|
| Mercure | 0.01256326592049195 | 0.13066176276043162 | 0.006809796236699361 | 0.032499831768948884 | 0 / 0 |
| Vénus | 0.03329858337410618 | 0.03353812280942137 | 0.0028256541564869284 | 0.032499831768948884 | 0 / 0 |
| Terre | 0.031142243165774186 | 0.032591694498029344 | 0.002706081269082436 | 0.032499831768948884 | 0 / 0 |
| Mars | 0.02073674180394658 | 0.051872285770968585 | 0.003626022150577432 | 0.032499831768948884 | 0 / 0 |
| Jupiter | 0.02560985788307324 | 0.03763986080351689 | 0.002941911891822996 | 0.032499831768948884 | 0 / 0 |
Témoins radiaux : marge faible minimale 1.0220936993080212, marge inverse minimale 0.10782832145364839. Tous ont même profil réduit. Au dernier instant x=0.700000000000001, y=-1.3627702877384924, w=6.022074135776733, D²=366.94086134503345, U=374.631124640363, |b|/Pc=1.6755041460214595, borne inférieure réduite=0.22443086611385182. La borne faible est donc non triviale à cet instant. 
Convergence du module moyen orbital 512 vers 1024 : erreur relative maximale 0.000004870365647463765; radial Mercure 6.262619076531537e-7. Fermeture de cycle complexe max |b(fin)-b(début)|/Pc=3.1754443728527864e-16, conséquence de la périodicité de ce modèle et de la mémoire périodique, pas loi de conservation.
Densité calculée mais non utilisée dans la dynamique ponctuelle ; ne pas en déduire une relation densité-agencité. Moyenne normalisée |b|/Pc par planète : Mercure 0.09366828183745904; Vénus 0.05147389245531609; Terre 0.05175157296137756; Mars 0.05432081360009337; Jupiter 0.05286369682705852. Valeurs physiques de b dépendent de calibration ; aucune puissance dissipée/rayonnée déduite.
## Décision
Identité et contraintes analytiques reproduites numériquement, non découvertes physiques indépendantes. Borne radiale vérifiée sur cinq copies à échelle différente d'une même forme de trajectoire ; extension vectorielle vérifiée sur cinq orbites d'excentricités distinctes. Pas de validation matérielle, pas de nouveau pouvoir prédictif établi ; conserver comme contrôle de cohérence. La densité ne figure pas dans les deux formules retenues. Main non modifiée.

## Code de calcul (JavaScript, float64)
Le solveur corrigé reproduit les sorties ; toutes les données d'entrée y sont incluses. Pour retrouver les observations point par point, appeler calc(t,fn,n) sur la grille définie dans summarize. Le script a été exécuté sous V8 en deux passes (orbites puis radial corrigé) ; les sorties imprimées sont résumées ci-dessus.
```javascript

const G=6.67430e-11,c=299792458,h=1.054571817e-34,mu=1.32712440041279419e20;
const planets=[["Mercure",.330103,2439.4,57.9,.206],["Vénus",4.86731,6051.8,108.2,.007],["Terre",5.97217,6371.0084,149.6,.017],["Mars",.641691,3389.50,228,.094],["Jupiter",1898.125,69911,778.5,.049]];
const solve=(M,e)=>{let E=e===1?Math.PI:M;for(let i=0;i<18;i++)E-=(E-e*Math.sin(E)-M)/(1-e*Math.cos(E));if(Math.abs(E-e*Math.sin(E)-M)>1e-12)throw Error("Kepler residual");return E};
function orbit(t,e){let E=solve(t,e),r=1-e*Math.cos(E),vr=e*Math.sin(E)/r,v2=2/r-1;return [r,vr,v2]}
function radial(t){let E=solve(t+Math.PI/2-1,1),r=1-Math.cos(E),vr=Math.sin(E)/r;return [r,vr,vr*vr]}
function dyn(t,fn){let [r,vr,v2]=fn(t),w=v2+r**(-4),wd=-2*vr/r**2*(1+2/r**3);return {r,vr,v2,Q:Math.sqrt(w),Qd:wd/(2*Math.sqrt(w)),D2:w+wd*wd/4,w}}
function calc(t,fn,n){let a=[],z=[],d=[];for(let i=0;i<n;i++){let s=t-1+(i+.5)/n,now=dyn(s,fn),past=dyn(s-1,fn);a.push(now.Q);z.push(past.Q);d.push(past.Qd)}const corr=(x,y)=>{let mx=x.reduce((s,v)=>s+v,0)/n,my=y.reduce((s,v)=>s+v,0)/n,xx=0,yy=0,xy=0;for(let i=0;i<n;i++){let X=x[i]-mx,Y=y[i]-my;xx+=X*X;yy+=Y*Y;xy+=X*Y}return xx&&yy?xy/Math.sqrt(xx*yy):0};let M=corr(a,z),O=corr(a,d),S=Math.hypot(M,O),q=dyn(t,fn),D=Math.sqrt(q.D2),J=Math.log1p((D-S)/(Math.E+S)),re=S?J*M/S:0,im=S?J*O/S:0,B=Math.hypot(re,im),U=((Math.E+Math.SQRT2)*Math.exp(B)-Math.E)**2,lower=Math.log((Math.E+Math.sqrt(q.w))/(Math.E+Math.SQRT2));return {...q,M,O,S,J,re,im,B,U,lower,slack:U-q.D2,weakSlack:U-q.w,lbSlack:B-lower}}
function summarize(p,mode,n=512,N=512){let [name,mm,rad,aa,e]=p,m=mm*1e24,R=aa*1e9,tau=Math.sqrt(R**3/mu),v0=Math.sqrt(mu/R),pc=m*v0*v0/(2*tau),fn=mode==="radial"?radial:t=>orbit(t,e),t0=mode==="radial"?2:0,t1=mode==="radial"?2*Math.PI-Math.acos(.3)+Math.sqrt(1-.3**2)-(Math.PI/2-1):2*Math.PI,rs=[];for(let i=0;i<=N;i++){let t=t0+(t1-t0)*i/N;rs.push(calc(t,fn,n))}const err=(x,y)=>Math.abs(x-y)/Math.max(Math.abs(x),Math.abs(y),Number.MIN_VALUE);let alpha=G*m*m/(h*c),k=h/(m*m*c**4),f=G/c**5;let ers=[],eds=[];for(let i=0;i<rs.length;i++){let x=rs[i];for(let v of [x.re*pc,x.im*pc,x.B*pc])ers.push(err(f*v,alpha*(k*v)));if(i){let y=rs[i-1];for(let v of [(x.re-y.re)*pc,(x.im-y.im)*pc,Math.hypot(x.re-y.re,x.im-y.im)*pc])eds.push(err(f*v,alpha*(k*v)))}}let a=rs[0],b=rs.at(-1);return {name,mode,m,R,rad,e,rho:m/(4*Math.PI/3*(rad*1000)**3),tau,v0,pc,period:2*Math.PI*tau/86400,r0:fn(0)[0]*R/1000,vInit:Math.sqrt(fn(0)[2])*v0/1000,mean:rs.slice(0,-1).reduce((s,x)=>s+x.B,0)/N*pc,min:Math.min(...rs.map(x=>x.B))*pc,max:Math.max(...rs.map(x=>x.B))*pc,b0:[a.re*pc,a.im*pc],beta0:[a.re,a.im],bEnd:[b.re*pc,b.im*pc],dbCycle:Math.hypot(b.re-a.re,b.im-a.im)*pc,maxErr:Math.max(...ers),maxDeltaErr:Math.max(...eds),viol:rs.filter(x=>x.slack<0).length,weakViol:rs.filter(x=>x.weakSlack<0).length,lbViol:rs.filter(x=>x.lbSlack<0).length,minSlack:Math.min(...rs.map(x=>x.slack)),minWeak:Math.min(...rs.map(x=>x.weakSlack)),minLB:Math.min(...rs.map(x=>x.lbSlack)),minB:Math.min(...rs.map(x=>x.B)),maxB:Math.max(...rs.map(x=>x.B)),minS:Math.min(...rs.map(x=>x.S)),sample:{t:t0,...a},n,N}}

const results=planets.map(p=>summarize(p,"orbit"));
const radials=planets.map(p=>summarize(p,"radial"));
const refined=planets.map(p=>summarize(p,"orbit",1024));
const radialRef=summarize(planets[0],"radial",1024);
console.log(JSON.stringify({results,radials,refined,radialRef},null,2));
```
