# Séance de recherche effective — seuil biochimique et fidélité thermodynamique des descriptions
Date : 30 décembre 2026. Direction scientifique : Ir Gilbert BEMWIZ. Auteur des calculs et déductions nouveaux : ChatGPT. Mandat : quatre recherches actives indépendantes, priorisation de deux investigations substantielles, sans fusion. Référentiel AgencityLab, branche research/structuration-dynamique ; b réservé à l'agencité.

## Provenance et accès
Documents récupérés effectivement : 00-PROGRAMME-SCIENTIFIQUE.md, 01-REFERENTIEL-METHODOLOGIQUE.md, 02 à 06 REGISTRE.md, portefeuille après C02, C02-RAPPORT, cinq originaux C02 (Meta AI, Grok, DeepSeek, Gemini, Dot), les quatre documents de maturation CHATGPT-REANCRAGE-AGENCITE, CLARIFICATION-CAPACITE-MANIFESTATION, CHATGPT-P04-PERTURBATION-RETARD, CHATGPT-REGIMES-PHYSIQUES-BIOLOGIQUES datés 20261230. Lecture ciblée du portefeuille intégral, des équations canoniques docs/theory/equations.md (main), des extraits pertinents des autres documents ; pas de relecture exhaustive de toutes les archives, ni des volumes PDF originaux dans cette séance (réancrage antérieur les documente). Gilbert : séparation capacité/exercice/manifestation, intersections de grandeurs, comparaison à situations égales. Gemini : rapprochement KPR et changement d'exposant, non reproduit ici ; Meta : insuffisance de b seul et question dissipation/précision ; DeepSeek : relation spectrale et coût d'actualisation, non généralisée ; Grok : contrats et changements de régime ; Dot : transport des bilans physiques et préservation des mémoires. Contributions distinctes : les modèles et calculs ci-dessous ne leur sont pas attribués.

## SD-P04 — Changement d'exposant de l'erreur d'adaptation au seuil de production
Question : prédire quand améliorer la persistance d'une régulation biologique réduit l'erreur et quand cette amélioration cesse de suffire ; distinguer le rôle de la loi constitutive d'action, du flux disponible et de la dilution. Comparateurs : physical constraints on biological integral control (https://pmc.ncbi.nlm.nih.gov/articles/PMC3552268/), realizing integral control under dilution (https://pmc.ncbi.nlm.nih.gov/articles/PMC5832733/), hard limits and performance tradeoffs in antithetic integral feedback networks (https://www.sciencedirect.com/science/article/pii/S2405471219301966), molecular buffering (https://pmc.ncbi.nlm.nih.gov/articles/PMC8905164/). Consultés via extraits web. Saturation et perte d'adaptation par dilution sont connues. Différentiel candidat : exposant fractionnaire et loi de raccordement explicites à la frontière ; antériorité exacte non certifiée, recherche ciblée ne suffit pas à prouver nouveauté.

### Modèle réduit et démonstration
x concentration régulée, x* consigne, z variable de commande effective (zone z>0), V production maximale, K échelle de z, gamma perte de x, kappa gain intégral, delta fuite/dilution. x'=V h(z/K)-gamma x ; z'=kappa(x*-x)-delta z. h(y)=y^n/(1+y^n), n>0. Modèle phénoménologique local ; z n'est pas une concentration positive garantie pour tous les états. Modèle antithétique positif ci-dessous. Les flux ont les unités compatibles avec les concentrations/temps ; y=z/K, r=gamma x*/V (charge adimensionnelle), eps=gamma delta K/(kappa V), E=gamma(x*-x_eq)/V. A l'équilibre : r=h(y)+eps*y, E=eps*y. Fonction strictement croissante de y≥0, racine unique pour r>0 et eps>0.
Cas r<1 fixé : y→(r/(1-r))^(1/n), E~eps*(r/(1-r))^(1/n).
Cas r=1 : E=1/(1+y^n), d'où E^(n+1)=eps^n(1-E) et E~eps^(n/(n+1)).
Cas r>1 fixé : E→r-1, y~(r-1)/eps. L'erreur physique x*-x_eq=(V/gamma)E.
Plus généralement pour h(y) croissante et 1-h(y)~A*y^-n, A>0, le résultat critique E~A^(1/(n+1))*eps^(n/(n+1)) suit du même équilibre. Ce n'est pas universel : autre queue de saturation, autre loi ; par exemple h=1-exp(-y) donne au seuil E exp(E/eps)=1, soit E=eps W(1/eps) ~ eps log(1/eps), et un plafond dur interrompt la singularité.
Crossover Hill : q=eps^(n/(n+1)), r=1+s*q, E=q*phi. Relation exacte phi-1/(phi^n+q)=s, limite phi-phi^-n=s, unique solution positive. largeur de transition O(q), non simple comparaison de 3 points.
Stabilité locale du réduit : trace=-(gamma+delta)<0, det=gamma*delta+(kappa V/K)*h'(y)>0. Au seuil, (kappa V/K)*h'~n gamma delta ; pôle lent ~-(n+1)delta, temps local ~1/((n+1)delta) à paramètres fixes hors delta. Il s'agit du temps de relaxation infinitésimale au voisinage d'un équilibre, pas de durée globale de restauration.
Plafond matériel z≤Zmax : au seuil E≥1/(1+(Zmax/K)^n). Pour modèle réduit à projection du contrôleur au plafond, E_eq=max(E_non_borné,ce plancher). Pour une réalisation biochimique à réserve finie seule la borne issue du flux est affirmée. Le régime idéal requiert z/K~eps^-1/(n+1), donc diverge ; ne pas présenter le changement d'exposant comme économie gratuite ni efficacité énergétique prouvée. V est débit maximal, PAS Pc, ni puissance métabolique ; aucune mesure de consommation, pas de bilan de synthèse/maintenance complet. L'intérêt : prévoir ce que modifier la persistance peut améliorer et à quel moment il faut transformer le mécanisme de production. Même charge r et même V,K, mais n différent n'implique pas coût chimique égal ni architecture matériellement identique.

### Test modèle positif antithétique
x'=V h(z1/K)-gamma x ; z1'=mu-eta z1 z2-delta z1 ; z2'=theta x-eta z1 z2-delta z2 ; x*=mu/theta. Positivité aux frontières. Différence des deux équations : theta(x*-x)=delta(z1-z2). A l'équilibre z2=theta x/(eta z1+delta). Au seuil gamma x*=V, z1→∞ quand delta→0 (sinon x→x* contredirait h<1), z2=O(1/z1), donc le même exposant critique et la même loi dominante avec eps=gamma delta K/(theta V). Pour r<1, erreur génériquement O(delta) ; son premier coefficient peut s'annuler, voire être négatif, si z1-z2 s'annule/change de signe ; ne pas universaliser pente +1. Pour r>1 erreur minimale r-1. Changement de taux de dilution ne constitue pas à lui seul une modification d'agencité. Modèle abstrait antithétique, pas organisme particulier mesuré. Matrice jacobienne : polynôme (s+gamma)(s+delta)(s+delta+eta(z1+z2)) + theta*(V/K)*h'(z1/K)*eta*z1. Vérification Routh-Hurwitz sur les cas numériques uniquement, pas stabilité globale universelle.

### Calcul réellement exécuté
JS bisection 36 équilibres par modèle et comparaison pentes sur eps=10^-6 à 10^-8, 9 raccordements, 12 plafonds, 6 cas P01 (voir données brutes). Paramètres réduits numériques V=K=kappa=x*=1, gamma=r, delta=eps/r ; antithétique V=K=mu=theta=eta=1. Marges Routh-Hurwitz positives sur les 36 équilibres antithétiques testés. Aucun échantillon biologique réel. Réalisations numériques et résultats au bas du fichier. Le candidat n'est pas encore une contribution internationale : chercher calculs asymptotiques équivalents, et données dose-réponse/fuite suffisantes pour estimer n, puis tester la prédiction sans ajuster n sur les erreurs. Si antériorité complète ou plafond rend régime inaccessible dans toute réalisation pertinente, déclasser sans supprimer.

## SD-P01 — Identité complète de la dynamique observable, activité et dissipation interne discordantes
Question : une description qui prédit exactement une trajectoire observable permet-elle de transporter son bilan physique lorsque des taux changent ? Construction explicite, inspirée de l'objection Meta trajectoire/capacité et de la question Dot des bilans ; auteur ChatGPT. Comparateurs : Seifert, Stochastic Thermodynamics ch.17, DOI 10.1017/9781009024358.018 ; Kawaguchi/Nakayama 2013 DOI 10.1103/PhysRevE.88.022147 ; Blom et al. PNAS DOI 10.1073/pnas.2318333121. Limites du coarse-graining connues, antériorité forte : ne pas revendiquer découverte générale.
Chaîne de Markov continue 3 états. 1↔2 aux taux k,k ; 1→3 et 2→3 au taux q ; 3→1 et 3→2 aux taux p/2+c et p/2-c, p,q,k>0, |c|<p/2. Observable Y=1 si état 3 sinon 0. Agrégation forte exacte : Y est une chaîne 2 états taux q,p quel que soit c, état initial microscopique compatible, y compris p(t),q(t),c(t),k(t) déterministes admissibles. Toute statistique de la trace Y est indifférente à c,k si p,q fixés. A Pc,Aref,tau,w fixés, le b canonique calculé sur Y a la même loi ; sur une trace Y couplée identique, même valeur. On ne suppose pas Pc constant dans toutes les réalisations concrètes : si Pc tient compte des ressources cachées, l'identité de b n'est pas déduite. Conclusion sur instrument de mesure, pas classement de capacités.
Stationnaire pi3=q/(p+q), pi1+pi2=p/(p+q), pi1-pi2=2c q/[(p+q)(2k+q)]. Activité totale A=(q+k)p/(p+q)+p q/(p+q), constante en c, y compris les sauts cachés comptés en moyenne. Courant de cycle J=k(pi1-pi2). Entropie produite par unité de temps en unités k_B : sigma=J ln[(p/2+c)/(p/2-c)] si transitions microscopiques thermodynamiquement résolues (détaillées localement). sigma=0 à c=0, tend vers +inf quand c→±p/2 à p,q,k fixés. L'affinité chimique requise diverge alors également, donc non compatible avec budget d'énergie libre fini fixé. Ce n'est pas une création de dissipation à apports identiques ; réalisation énergétique non spécifiée. Même activité moyenne, même loi observable, bilans différents.
Intervention discriminante : remplacer 1→3 par q+h et 2→3 par q-h, |h|<q, en conservant les autres taux à l'instant t0 ; partir de stationnaire. dE[Y]/dt(t0+)=h(pi1-pi2). Si p,q,k,h sont calibrés, pente R révèle c=R(p+q)(2k+q)/(2hq) et donc sigma. Hors famille structurelle ou sans calibration, cela ne suffit pas. Aucun coût de mesure chiffré. Preuve analytique et vérification par intégration de l'équation maîtresse + calcul direct de sigma sur chaque paire, 6 cas p=q=k=1. Limite du b scalaire à documenter et non modifier arbitrairement la formule historique. Cette relation utile de diagnostic appartient au cadre connu des chaînes lumpables et de l'entropie cachée ; exact petit témoin, nouveauté non attestée. Avant/après/sans : pas de perte scientifique majeure si on conserve les méthodes d'inférence existantes ; poursuivre seulement si diagnostic minimal réellement supérieur sous une classe plus large et ressources comparables.

## SD-P03 — Contrôle indépendant : contenu et rétention
Un bit équiprobable dans deux états de même énergie, transitions symétriques de taux k, en contact thermique (modèle effectif), initialisé comme X0. A horizon T, P(X_T=X0)=(1+exp(-2kT))/2 ; I(X0;X_T)=ln2-H2((1-exp(-2kT))/2) (nats, H2 entropie binaire en logarithmes naturels). Marginal stationnaire uniforme pour tous k : mêmes populations, même contenu initial si la référence X0 est conservée, même énergie des états. La capacité opérationnelle de rétention à horizon fixé varie avec k, indépendamment de la valeur de l'état instantané. Une variation de barrière peut modifier k, coût de transformation de la barrière non calculé. Ne pas conclure à effacement sans coût : le bilan marginal d'entropie d'un modèle réversible est nul en régime stationnaire, mais l'entropie conditionnelle au bit initial croît : perte de corrélation égale à ln2-I, EP conditionnelle dans ce modèle de niveaux égaux. Comparateurs : https://pmc.ncbi.nlm.nih.gov/articles/PMC7515351/ ; https://thesis.caltech.edu/7537/ . Résultat classique, contrôle contre confusion capacité/contenu/dissipation ; pas de projet supplémentaire. Quatre calculs exécutés à T=10. Poursuivre P03 sur transformation matérielle et coût de changement de barrière, pas dédoubler cette piste connue.

## SD-P02 — Correction indépendante d'une assertion Meta AI
Meta (rapport fourni par Gilbert, session précédente) : « pour des courants indépendants, les précisions s'additionnent ». Corriger : pour moments finis et v_i>0, mu_i=E[J_i], v_i=Var J_i, précision de la somme non pondérée (sum mu_i)^2/sum v_i ≤ sum mu_i²/v_i, Cauchy-Schwarz ; égalité iff mu_i/v_i constant. Indépendance suffisante pour variance additive, pas précision additive. Ex : moyens (1,3), v=(1,1), précision globale 8 contre somme 10. Moyens opposés (1,-1) donnent somme de précision 2 et précision agrégée 0. Pour une lecture linéaire libre (sans imposer poids positifs ni coût), max_w (w^T mu)^2/(w^T C w)=mu^T C^-1 mu si covariance définie positive ; optimal w proportionnel C^-1 mu, pour mu non nul ; indépendant, optimum égale somme. Ce résultat classique de combinaison optimale n'est pas une découverte. Il précise le rôle de la réalisation de la composition et de l'observable ; ne pas conclure qu'un collectif peut réellement implémenter ces poids sans ressources ni que son agencité est donnée par cette précision. Quatre cas calculés. Poursuivre P02 indépendamment, notamment avec une ressource partagée réellement bornée.

## Reproduction et données
Code JS réellement exécuté avec Function(code)() ; les fonctions contenant return peuvent être enveloppées dans une fonction IIFE ou Function. Les points sont résultats de modèles, pas mesures. 

```js
function root(n,eps,r){let lo=0,hi=r/eps;for(let i=0;i<180;i++){let y=(lo+hi)/2,h=1-1/(1+y**n);if(h+eps*y>r)hi=y;else lo=y;}return (lo+hi)/2;}
const a=[];for(let n of [1,2,4])for(let r of [.75,1,1.25]){let e=[];for(let eps of [1e-2,1e-4,1e-6,1e-8]){let y=root(n,eps,r);let E=eps*y;let g=r,delta=eps/g,hp=n*y**(n-1)/(1+y**n)**2;let det=g*delta+hp,trace=g+delta,disc=trace**2-4*det;let rate=disc>=0?2*det/(trace+Math.sqrt(disc)):trace/2;e.push({eps,E,y,rate});}a.push({n,r,e,slope:Math.log(e[3].E/e[2].E)/Math.log(1e-2)});}
const cross=[];for(let n of [1,2,4])for(let s of [-2,0,2]){let eps=1e-7,q=eps**(n/(n+1));let y=root(n,eps,1+s*q),phi=eps*y/q;cross.push({n,s,phi,residual:phi-phi**(-n)-s});}
const caps=[];for(let n of [1,2,4]){let zmax=10;let cap=1/(1+zmax**n);for(let eps of [1e-2,1e-4,1e-6,1e-8])caps.push({n,eps,err:Math.max(eps*root(n,eps,1),cap),cap});}
const hidden=[];for(let c of [0,.1,.25,.45,.49,.4999]){let p=1,q=1,r=1;
let [x,y,z]=[1/3,1/3,1/3];let dt=.002;for(let i=0;i<20000;i++){let dx=-(q+r)*x+r*y+(p/2+c)*z,dy=r*x-(q+r)*y+(p/2-c)*z,dz=q*(x+y)-p*z;x+=dt*dx;y+=dt*dy;z+=dt*dz;}
let ep=0;for(let [f,j] of [[x*r,y*r],[y*q,z*(p/2-c)],[z*(p/2+c),x*q]])ep+=(f-j)*Math.log(f/j);
let J=2*c*q*r/((p+q)*(2*r+q)),pred=J*Math.log((p/2+c)/(p/2-c));hidden.push({c,pi:[x,y,z],activity:(q+r)*(x+y)+p*z,ep,pred,interventionSlope:.1*(x-y)});}
return {a,cross,caps,hidden};
```
```js
function full(n,delta,r){let lo=0,hi=1/delta;for(let i=0;i<200;i++){let z=(lo+hi)/2,x=(1-1/(1+z**n))/r;let f=1-delta*z-z*x/(z+delta);if(f>0)lo=z;else hi=z;}let z=(lo+hi)/2,x=(1-1/(1+z**n))/r,w=x/(z+delta),E=r*delta*(z-w),H=n*z**(n-1)/(1+z**n)**2,t=z+w;let A=r+2*delta+t,B=r*(2*delta+t)+delta*(delta+t),C=r*delta*(delta+t)+H*z;return {z,w,E,errorCheck:r*(1-x),stationaryResidual:1-delta*z-z*w,routhMargin:A*B-C};}
let out=[];for(let n of [1,2,4])for(let r of [.75,1,1.25]){let rows=[1e-2,1e-4,1e-6,1e-8].map(e=>({eps:e,...full(n,e/r,r)}));out.push({n,r,rows,slope:Math.log(rows[3].E/rows[2].E)/Math.log(.01)});}return out;
```
```js
const p03=[.001,.01,.1,1].map(rate=>{let err=-Math.expm1(-2*rate*10)/2;let H=-(err*Math.log(err)+(1-err)*Math.log1p(-err));return {rate,horizon:10,retention:1-err,I:Math.LN2-H}});const p02=[{mu:[1,1],v:[1,1]},{mu:[1,3],v:[1,1]},{mu:[1,-1],v:[1,1]},{mu:[1,1],v:[1,9]}].map(({mu,v})=>({mu,v,sumPrecision:mu.reduce((s,m,i)=>s+m*m/v[i],0),aggregatePrecision:mu.reduce((s,m)=>s+m,0)**2/v.reduce((s,m)=>s+m,0),weights:mu.map((m,i)=>m/v[i])}));console.log(p03,p02);
```
```json
{
  "reduced": {
    "a": [
      {
        "n": 1,
        "r": 0.75,
        "e": [
          {
            "eps": 0.01,
            "E": 0.026204993518133088,
            "y": 2.620499351813309,
            "rate": 0.13798604371914439
          },
          {
            "eps": 0.0001,
            "E": 0.0002995213393334024,
            "y": 2.9952133933340237,
            "rate": 0.09591589367517908
          },
          {
            "eps": 0.000001,
            "E": 0.000002999952001343953,
            "y": 2.999952001343953,
            "rate": 0.09549574718322706
          },
          {
            "eps": 1e-8,
            "E": 2.999999520000136e-8,
            "y": 2.999999520000136,
            "rate": 0.09549154525628001
          }
        ],
        "slope": 0.9999965604571812
      },
      {
        "n": 1,
        "r": 1,
        "e": [
          {
            "eps": 0.01,
            "E": 0.095124921972504,
            "y": 9.512492197250399,
            "rate": 0.01922613365916333
          },
          {
            "eps": 0.0001,
            "E": 0.009950124999218806,
            "y": 99.50124999218806,
            "rate": 0.00019902469586005343
          },
          {
            "eps": 0.000001,
            "E": 0.0009995001250000526,
            "y": 999.5001250000525,
            "rate": 0.000001999002496883365
          },
          {
            "eps": 1e-8,
            "E": 0.0000999950001250305,
            "y": 9999.50001250305,
            "rate": 1.999900024996266e-8
          }
        ],
        "slope": 0.49990228374603807
      },
      {
        "n": 1,
        "r": 1.25,
        "e": [
          {
            "eps": 0.01,
            "E": 0.2840121946685673,
            "y": 28.40121946685673,
            "rate": 0.00893212418814383
          },
          {
            "eps": 0.0001,
            "E": 0.2503992028671367,
            "y": 2503.992028671367,
            "rate": 0.00008012749851621382
          },
          {
            "eps": 0.000001,
            "E": 0.25000399992000305,
            "y": 250003.99992000306,
            "rate": 8.000127994962153e-7
          },
          {
            "eps": 1e-8,
            "E": 0.2500000399999921,
            "y": 25000003.99999921,
            "rate": 8.000001279999497e-9
          }
        ],
        "slope": 0.0000034395150284192103
      },
      {
        "n": 2,
        "r": 0.75,
        "e": [
          {
            "eps": 0.01,
            "E": 0.016586522730574597,
            "y": 1.6586522730574598,
            "rate": 0.38166666666666665
          },
          {
            "eps": 0.0001,
            "E": 0.0001731251545682452,
            "y": 1.731251545682452,
            "rate": 0.37506666666666666
          },
          {
            "eps": 0.000001,
            "E": 0.0000017320428076427778,
            "y": 1.7320428076427778,
            "rate": 0.37500066666666665
          },
          {
            "eps": 1e-8,
            "E": 1.7320507275688854e-8,
            "y": 1.7320507275688852,
            "rate": 0.37500000666666666
          }
        ],
        "slope": 0.9999990070764053
      },
      {
        "n": 2,
        "r": 1,
        "e": [
          {
            "eps": 0.01,
            "E": 0.04569780162932657,
            "y": 4.569780162932657,
            "rate": 0.029669634851100024
          },
          {
            "eps": 0.0001,
            "E": 0.002152887494020206,
            "y": 21.52887494020206,
            "rate": 0.00029962923725728336
          },
          {
            "eps": 0.000001,
            "E": 0.00009999666666671293,
            "y": 99.99666666671294,
            "rate": 0.000002999806005694032
          },
          {
            "eps": 1e-8,
            "E": 0.00000464158165220208,
            "y": 464.15816522020793,
            "rate": 2.9999907767867684e-8
          }
        ],
        "slope": 0.6666597642726346
      },
      {
        "n": 2,
        "r": 1.25,
        "e": [
          {
            "eps": 0.01,
            "E": 0.2515775050051656,
            "y": 25.157750500516563,
            "rate": 0.00810082238197581
          },
          {
            "eps": 0.0001,
            "E": 0.25000015999976977,
            "y": 2500.0015999976977,
            "rate": 0.00008000010240632462
          },
          {
            "eps": 0.000001,
            "E": 0.2500000000160001,
            "y": 250000.00001600012,
            "rate": 8.000000001024e-7
          },
          {
            "eps": 1e-8,
            "E": 0.2500000000000017,
            "y": 25000000.00000017,
            "rate": 8.000000000000101e-9
          }
        ],
        "slope": 1.3896007009850823e-11
      },
      {
        "n": 4,
        "r": 0.75,
        "e": [
          {
            "eps": 0.01,
            "E": 0.012939333877401302,
            "y": 1.2939333877401302,
            "rate": 0.38166666666666665
          },
          {
            "eps": 0.0001,
            "E": 0.00013158431740922875,
            "y": 1.3158431740922873,
            "rate": 0.37506666666666666
          },
          {
            "eps": 0.000001,
            "E": 0.0000013160717035615468,
            "y": 1.3160717035615468,
            "rate": 0.37500066666666665
          },
          {
            "eps": 1e-8,
            "E": 1.3160739898584826e-8,
            "y": 1.3160739898584826,
            "rate": 0.37500000666666666
          }
        ],
        "slope": 0.9999996227693073
      },
      {
        "n": 4,
        "r": 1,
        "e": [
          {
            "eps": 0.01,
            "E": 0.024992035704409412,
            "y": 2.499203570440941,
            "rate": 0.05110058225618249
          },
          {
            "eps": 0.0001,
            "E": 0.000630877712997302,
            "y": 6.30877712997302,
            "rate": 0.000499947601759025
          },
          {
            "eps": 0.000001,
            "E": 0.0000158488816867408,
            "y": 15.8488816867408,
            "rate": 0.0000049999566040605604
          },
          {
            "eps": 1e-8,
            "E": 3.981071388808192e-7,
            "y": 39.81071388808192,
            "rate": 4.9999986063059154e-8
          }
        ],
        "slope": 0.7999993289624376
      },
      {
        "n": 4,
        "r": 1.25,
        "e": [
          {
            "eps": 0.01,
            "E": 0.25000255988859676,
            "y": 25.000255988859678,
            "rate": 0.008000329772175392
          },
          {
            "eps": 0.0001,
            "E": 0.25000000000002576,
            "y": 2500.0000000002574,
            "rate": 0.00008000000000003276
          },
          {
            "eps": 0.000001,
            "E": 0.25000000000000017,
            "y": 250000.00000000017,
            "rate": 8e-7
          },
          {
            "eps": 1e-8,
            "E": 0.25000000000000017,
            "y": 25000000.000000015,
            "rate": 8e-9
          }
        ],
        "slope": 0
      }
    ],
    "cross": [
      {
        "n": 1,
        "s": -2,
        "phi": 0.41394364951095564,
        "residual": -0.0018441060964260458
      },
      {
        "n": 1,
        "s": 0,
        "phi": 0.9998418986171265,
        "residual": -0.0003162277657469126
      },
      {
        "n": 1,
        "s": 2,
        "phi": 2.4141672563082506,
        "residual": -0.00005425108192169681
      },
      {
        "n": 2,
        "s": -2,
        "phi": 0.6180183989482005,
        "residual": -0.00014767371883017688
      },
      {
        "n": 2,
        "s": 0,
        "phi": 0.9999928185521074,
        "residual": -0.00002154449839886219
      },
      {
        "n": 2,
        "s": 2,
        "phi": 2.205568663013282,
        "residual": -9.10435586032321e-7
      },
      {
        "n": 4,
        "s": -2,
        "phi": 0.7748028512146188,
        "residual": -0.000019340476405282914
      },
      {
        "n": 4,
        "s": 0,
        "phi": 0.9999994976342228,
        "residual": -0.0000025118314097571925
      },
      {
        "n": 4,
        "s": 2,
        "phi": 2.0559673896564314,
        "residual": -7.824741077300246e-9
      }
    ],
    "caps": [
      {
        "n": 1,
        "eps": 0.01,
        "err": 0.095124921972504,
        "cap": 0.09090909090909091
      },
      {
        "n": 1,
        "eps": 0.0001,
        "err": 0.09090909090909091,
        "cap": 0.09090909090909091
      },
      {
        "n": 1,
        "eps": 0.000001,
        "err": 0.09090909090909091,
        "cap": 0.09090909090909091
      },
      {
        "n": 1,
        "eps": 1e-8,
        "err": 0.09090909090909091,
        "cap": 0.09090909090909091
      },
      {
        "n": 2,
        "eps": 0.01,
        "err": 0.04569780162932657,
        "cap": 0.009900990099009901
      },
      {
        "n": 2,
        "eps": 0.0001,
        "err": 0.009900990099009901,
        "cap": 0.009900990099009901
      },
      {
        "n": 2,
        "eps": 0.000001,
        "err": 0.009900990099009901,
        "cap": 0.009900990099009901
      },
      {
        "n": 2,
        "eps": 1e-8,
        "err": 0.009900990099009901,
        "cap": 0.009900990099009901
      },
      {
        "n": 4,
        "eps": 0.01,
        "err": 0.024992035704409412,
        "cap": 0.00009999000099990002
      },
      {
        "n": 4,
        "eps": 0.0001,
        "err": 0.000630877712997302,
        "cap": 0.00009999000099990002
      },
      {
        "n": 4,
        "eps": 0.000001,
        "err": 0.00009999000099990002,
        "cap": 0.00009999000099990002
      },
      {
        "n": 4,
        "eps": 1e-8,
        "err": 0.00009999000099990002,
        "cap": 0.00009999000099990002
      }
    ],
    "hidden": [
      {
        "c": 0,
        "pi": [
          0.25000000000000633,
          0.25000000000000633,
          0.4999999999999988
        ],
        "activity": 1.500000000000024,
        "ep": 3.8518598887744717e-28,
        "pred": 0,
        "interventionSlope": 0
      },
      {
        "c": 0.1,
        "pi": [
          0.26666666666667427,
          0.23333333333333936,
          0.4999999999999998
        ],
        "activity": 1.500000000000027,
        "ep": 0.013515503603605719,
        "pred": 0.013515503603605475,
        "interventionSlope": 0.003333333333333491
      },
      {
        "c": 0.25,
        "pi": [
          0.29166666666667407,
          0.20833333333334003,
          0.5
        ],
        "activity": 1.5000000000000282,
        "ep": 0.09155102405567761,
        "pred": 0.0915510240556758,
        "interventionSlope": 0.008333333333333404
      },
      {
        "c": 0.45,
        "pi": [
          0.32500000000000695,
          0.17500000000000693,
          0.5
        ],
        "activity": 1.5000000000000278,
        "ep": 0.44166584687497695,
        "pred": 0.4416658468749661,
        "interventionSlope": 0.015000000000000003
      },
      {
        "c": 0.49,
        "pi": [
          0.3316666666666738,
          0.16833333333334038,
          0.5
        ],
        "activity": 1.5000000000000284,
        "ep": 0.7505362421886715,
        "pred": 0.7505362421886496,
        "interventionSlope": 0.016333333333333346
      },
      {
        "c": 0.4999,
        "pi": [
          0.3333166666666737,
          0.1666833333333403,
          0.5
        ],
        "activity": 1.500000000000028,
        "ep": 1.5347330531504815,
        "pred": 1.5347330531504273,
        "interventionSlope": 0.016663333333333342
      }
    ]
  },
  "antithetic": [
    {
      "n": 1,
      "r": 0.75,
      "rows": [
        {
          "eps": 0.01,
          "z": 2.6629081117771225,
          "w": 0.3621959594640205,
          "E": 0.02300712152313102,
          "errorCheck": 0.023007121523131252,
          "stationaryResidual": 3.3306690738754696e-16,
          "routhMargin": 8.62676014265174
        },
        {
          "eps": 0.0001,
          "z": 2.99574521575164,
          "w": 0.33367342524613336,
          "E": 0.00026620717905055067,
          "errorCheck": 0.0002662071790505427,
          "stationaryResidual": 0,
          "routhMargin": 10.001896320267317
        },
        {
          "eps": 0.000001,
          "z": 2.9999573345255897,
          "w": 0.3333367406756889,
          "E": 0.0000026666205938499006,
          "errorCheck": 0.000002666620593755331,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 10.020643275491762
        },
        {
          "eps": 1e-8,
          "z": 2.9999995733334526,
          "w": 0.33333336740740094,
          "E": 2.6666662059260517e-8,
          "errorCheck": 2.6666661961938232e-8,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 10.020831432685883
        }
      ],
      "slope": 0.9999962857664092
    },
    {
      "n": 1,
      "r": 1,
      "rows": [
        {
          "eps": 0.01,
          "z": 9.562253987749049,
          "w": 0.09457785384922615,
          "E": 0.09467676133899822,
          "errorCheck": 0.09467676133899827,
          "stationaryResidual": 0,
          "routhMargin": 104.16763632168873
        },
        {
          "eps": 0.0001,
          "z": 99.50624979967529,
          "w": 0.009949620018975565,
          "E": 0.009949630017965632,
          "errorCheck": 0.00994963001796556,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 10004.010652625122
        },
        {
          "eps": 0.000001,
          "z": 999.5006249997621,
          "w": 0.0009994996245002228,
          "E": 0.0009994996255001374,
          "errorCheck": 0.0009994996255001665,
          "stationaryResidual": 0,
          "routhMargin": 1000004.0010064184
        },
        {
          "eps": 1e-8,
          "z": 9999.500062500843,
          "w": 0.00009999499962494156,
          "E": 0.00009999499962505845,
          "errorCheck": 0.00009999499962509706,
          "stationaryResidual": 1.1102230246251565e-16,
          "routhMargin": 100000004.00011693
        }
      ],
      "slope": 0.49990217631246625
    },
    {
      "n": 1,
      "r": 1.25,
      "rows": [
        {
          "eps": 0.01,
          "z": 28.42558293985485,
          "w": 0.027179577569820854,
          "E": 0.2839840336228503,
          "errorCheck": 0.2839840336228504,
          "stationaryResidual": 0,
          "routhMargin": 1064.0196029196861
        },
        {
          "eps": 0.0001,
          "z": 2503.9923475254727,
          "w": 0.00031936224285518795,
          "E": 0.250399202816323,
          "errorCheck": 0.2503992028163231,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 7841889.183164528
        },
        {
          "eps": 0.000001,
          "z": 250003.99992320285,
          "w": 0.0000031999360022526987,
          "E": 0.2500039999200029,
          "errorCheck": 0.25000399992000294,
          "stationaryResidual": 0,
          "routhMargin": 78127940607.85089
        },
        {
          "eps": 1e-8,
          "z": 25000003.999999225,
          "w": 3.199999360000226e-8,
          "E": 0.25000003999999193,
          "errorCheck": 0.250000039999992,
          "stationaryResidual": 0,
          "routhMargin": 781250294062482.5
        }
      ],
      "slope": 0.0000034395150284192103
    },
    {
      "n": 2,
      "r": 0.75,
      "rows": [
        {
          "eps": 0.01,
          "z": 1.6826106061713042,
          "w": 0.5809812373298398,
          "E": 0.011016293688414645,
          "errorCheck": 0.01101629368841453,
          "stationaryResidual": 0,
          "routhMargin": 4.905989831791438
        },
        {
          "eps": 0.0001,
          "z": 1.7315179048565552,
          "w": 0.57739462476355,
          "E": 0.00011541232800930053,
          "errorCheck": 0.0001154123280094066,
          "stationaryResidual": 2.220446049250313e-16,
          "routhMargin": 4.923740266068695
        },
        {
          "eps": 0.000001,
          "z": 1.7320454742786526,
          "w": 0.5773507136251748,
          "E": 0.0000011546947606534779,
          "errorCheck": 0.0000011546947605578506,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 4.92403511421576
        },
        {
          "eps": 1e-8,
          "z": 1.7320507542355483,
          "w": 0.5773502736340693,
          "E": 1.1547004806014792e-8,
          "errorCheck": 1.1547004769019154e-8,
          "stationaryResidual": 0,
          "routhMargin": 4.92403807576074
        }
      ],
      "slope": 0.9999989243323062
    },
    {
      "n": 2,
      "r": 1,
      "rows": [
        {
          "eps": 0.01,
          "z": 4.6414344414773065,
          "w": 0.20545063548968567,
          "E": 0.04435983805987621,
          "errorCheck": 0.04435983805987631,
          "stationaryResidual": 0,
          "routhMargin": 28.705050358732986
        },
        {
          "eps": 0.0001,
          "z": 21.54434682850426,
          "w": 0.0463158884908476,
          "E": 0.002149803094001341,
          "errorCheck": 0.002149803094001479,
          "stationaryResidual": 1.1102230246251565e-16,
          "routhMargin": 487.79854153762096
        },
        {
          "eps": 0.000001,
          "z": 99.99999999993346,
          "w": 0.009999000000006654,
          "E": 0.00009999000099993345,
          "errorCheck": 0.00009999000100002764,
          "stationaryResidual": 0,
          "routhMargin": 10102.02010304682
        },
        {
          "eps": 1e-8,
          "z": 464.15888336186913,
          "w": 0.0021544246900291396,
          "E": 0.000004641567289371791,
          "errorCheck": 0.000004641567289298543,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 215909.63220064022
        }
      ],
      "slope": 0.6666459609339012
    },
    {
      "n": 2,
      "r": 1.25,
      "rows": [
        {
          "eps": 0.01,
          "z": 25.189058988147288,
          "w": 0.03169977602063459,
          "E": 0.25157359212126656,
          "errorCheck": 0.2515735921212667,
          "stationaryResidual": 1.1102230246251565e-16,
          "routhMargin": 840.6403212789677
        },
        {
          "eps": 0.0001,
          "z": 2500.0019199969784,
          "w": 0.00031999969280071936,
          "E": 0.2500001599997286,
          "errorCheck": 0.2500001599997287,
          "stationaryResidual": 0,
          "routhMargin": 7816921.254680068
        },
        {
          "eps": 0.000001,
          "z": 250000.00001919986,
          "w": 0.000003199999999692802,
          "E": 0.25000000001599987,
          "errorCheck": 0.2500000000159999,
          "stationaryResidual": 0,
          "routhMargin": 78125440639.99995
        },
        {
          "eps": 1e-8,
          "z": 25000000.00000018,
          "w": 3.199999999999971e-8,
          "E": 0.25000000000000144,
          "errorCheck": 0.2500000000000016,
          "stationaryResidual": 0,
          "routhMargin": 781250044062514.1
        }
      ],
      "slope": 1.3896055226224153e-11
    },
    {
      "n": 4,
      "r": 0.75,
      "rows": [
        {
          "eps": 0.01,
          "z": 1.3064524218468185,
          "w": 0.7520982914834257,
          "E": 0.005543541303633929,
          "errorCheck": 0.005543541303633742,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 3.7306736400685043
        },
        {
          "eps": 0.0001,
          "z": 1.315976420650229,
          "w": 0.7597587014387612,
          "E": 0.00005562177192114677,
          "errorCheck": 0.00005562177192097728,
          "stationaryResidual": -2.220446049250313e-16,
          "routhMargin": 3.650551946077414
        },
        {
          "eps": 0.000001,
          "z": 1.316073036886197,
          "w": 0.7598349158508158,
          "E": 5.562381210353813e-7,
          "errorCheck": 5.562381208967793e-7,
          "stationaryResidual": -2.220446049250313e-16,
          "routhMargin": 3.649758031623801
        },
        {
          "eps": 1e-8,
          "z": 1.3160740031918152,
          "w": 0.759835677953589,
          "E": 5.562383252382263e-9,
          "errorCheck": 5.562383220691913e-9,
          "stationaryResidual": -1.1102230246251565e-16,
          "routhMargin": 3.6497500932195024
        }
      ],
      "slope": 0.9999999202822055
    },
    {
      "n": 4,
      "r": 1,
      "rows": [
        {
          "eps": 0.01,
          "z": 2.581052498947372,
          "w": 0.37743884535778677,
          "E": 0.022036136535895853,
          "errorCheck": 0.022036136535895978,
          "stationaryResidual": 1.1102230246251565e-16,
          "routhMargin": 11.852116109262617
        },
        {
          "eps": 0.0001,
          "z": 6.340633783365398,
          "w": 0.15761294071950538,
          "E": 0.0006183020842645893,
          "errorCheck": 0.0006183020842646103,
          "stationaryResidual": 0,
          "routhMargin": 48.730007786705634
        },
        {
          "eps": 0.000001,
          "z": 15.86151088042049,
          "w": 0.06304469643705278,
          "E": 0.000015798466183983435,
          "errorCheck": 0.000015798466184047122,
          "stationaryResidual": 1.1102230246251565e-16,
          "routhMargin": 269.51628199416024
        },
        {
          "eps": 1e-8,
          "z": 39.81573829046947,
          "w": 0.025115686529464224,
          "E": 3.979062260394e-7,
          "errorCheck": 3.979062261905142e-7,
          "stationaryResidual": 1.1102230246251565e-16,
          "routhMargin": 1627.1345154884973
        }
      ],
      "slope": 0.7994170951562355
    },
    {
      "n": 4,
      "r": 1.25,
      "rows": [
        {
          "eps": 0.01,
          "z": 25.032203225668646,
          "w": 0.03194854112460125,
          "E": 0.25000254684544043,
          "errorCheck": 0.2500025468454406,
          "stationaryResidual": 0,
          "routhMargin": 830.4857497264367
        },
        {
          "eps": 0.0001,
          "z": 2500.000320000203,
          "w": 0.00031999994879997404,
          "E": 0.2500000000000254,
          "errorCheck": 0.25000000000002565,
          "stationaryResidual": 1.1102230246251565e-16,
          "routhMargin": 7816911.251555748
        },
        {
          "eps": 0.000001,
          "z": 250000.0000031999,
          "w": 0.0000031999999999488014,
          "E": 0.2499999999999999,
          "errorCheck": 0.24999999999999994,
          "stationaryResidual": 0,
          "routhMargin": 78125440629.99997
        },
        {
          "eps": 1e-8,
          "z": 25000000.000000022,
          "w": 3.199999999999996e-8,
          "E": 0.2499999999999999,
          "errorCheck": 0.24999999999999994,
          "stationaryResidual": 0,
          "routhMargin": 781250044062504.4
        }
      ],
      "slope": 0
    }
  ],
  "other": {
    "p03": [
      {
        "rate": 0.001,
        "horizon": 10,
        "retention": 0.9900993366533777,
        "I": 0.6376026100468526
      },
      {
        "rate": 0.01,
        "horizon": 10,
        "retention": 0.909365376538991,
        "I": 0.38914352403950514
      },
      {
        "rate": 0.1,
        "horizon": 10,
        "retention": 0.5676676416183064,
        "I": 0.009185981503185614
      },
      {
        "rate": 1,
        "horizon": 10,
        "retention": 0.5000000010305767,
        "I": 1.1102230246251565e-16
      }
    ],
    "p02": [
      {
        "mu": [
          1,
          1
        ],
        "v": [
          1,
          1
        ],
        "sumPrecision": 2,
        "aggregatePrecision": 2,
        "weights": [
          1,
          1
        ]
      },
      {
        "mu": [
          1,
          3
        ],
        "v": [
          1,
          1
        ],
        "sumPrecision": 10,
        "aggregatePrecision": 8,
        "weights": [
          1,
          3
        ]
      },
      {
        "mu": [
          1,
          -1
        ],
        "v": [
          1,
          1
        ],
        "sumPrecision": 2,
        "aggregatePrecision": 0,
        "weights": [
          1,
          -1
        ]
      },
      {
        "mu": [
          1,
          1
        ],
        "v": [
          1,
          9
        ],
        "sumPrecision": 1.1111111111111112,
        "aggregatePrecision": 0.4,
        "weights": [
          1,
          0.1111111111111111
        ]
      }
    ]
  }
}
```

## Arbitrage
Deux directions à approfondir : P04 seuil biochimique (priorité) ; P01 diagnostic sous agrégation exacte (fortes antériorités, condition de poursuite exigeante). P03 et P02 : corrections/témoins classiques conservés, pas de nouvelle découverte revendiquée. Les quatre recherches restent actives, pas de fusion. Aucune modification de b, Pc, définitions historiques, main ou autres recherches. Aucun coût physique complet, aucune expérience matérielle ni donnée empirique analysée. Aucun résultat d'originalité internationale certifié. La prochaine qualification P04 doit viser une courbe expérimentale de réponse saturante, dilution et réserve moléculaire ; pas de nouvel axiome d'agencité.
