# Confrontation complémentaire et arbitrage — 30 décembre 2026
Direction scientifique : Ir Gilbert BEMWIZ. Auteur de la confrontation et nouveaux calculs : ChatGPT. Base : BILAN-QUATRE-PROJETS-20261230.md ; CHATGPT-SEUIL-BIOCHIMIQUE-ENTROPIE-CACHEE-20261230.md (ac796ba) ; CHATGPT-REANCRAGE-AGENCITE-20261230.md ; portefeuille après C02 ; docs/theory/equations.md sur main. Rapports récents DeepSeek et Meta AI transmis en texte par Gilbert et rapport Gemini joint lu intégralement et conservé sans réécriture dans ORIGINAUX/GEMINI-RAPPORT-AGENCITE.md (670b8e3). Les textes complets DeepSeek et Meta de ce tour sont dans la conversation de provenance, non recopiés intégralement dans GitHub dans cette séance ; leurs propositions sont référencées ci-dessous. Les contributions anciennes de Grok et Dot restent dans C02 et le bilan des quatre projets ; aucune nouvelle contribution de ceux-ci n'a été fournie dans ce tour. Aucun nouveau fichier historique modifié, aucune convergence imposée.

## Décisions transversales
La clarification de Gilbert demeure fondatrice : capacité disponible, exercice, manifestation observée et transformation de capacité doivent rester distincts. Les candidats sont des directions de recherche, pas des lois validées. Réserver b à l'agencité, b=Pc beta. Corriger DeepSeek B.1 : canon J=ln((e+D)/(e+S)), e=Euler, pas (1+D)/(1+S). Beta sans dimension, b dimension W selon la convention SI. Une ancienne unité W·nat peut être examinée historiquement, non adoptée ici ; la borne Landauer citée n'est pas démontrée par la définition canonique, ne pas réaffirmer comme acquise. Gemini confirme numériquement l'analyse de ChatGPT de mise à l'échelle d'un oscillateur à mécanisme fixe : intéressant comme réplication. Toutefois son texte décrit CRM lag-1 et D_rms agrégé, alors que le pipeline canonique est CRM à fenêtres causales adjacentes et D(t) ponctuel avant logarithme ; ce résultat ne constitue pas une vérification intégrale du pipeline faute de code joint. Le script et JSON annoncés ne sont pas dans la pièce jointe. L'invariance d'échelle positive demeure analytiquement établie dans le contrat de référence. La non-monotonie de |b| n'est pas une perte de capacité nécessaire.

## SD-P04 — Candidat principal : sensibilité, persistance et saturation de la régulation
Genèse : Meta (pentes et saturation), Gemini (KPR et régimes), ChatGPT (loi critique biochimique ac796ba), Gilbert (capacité par comparaison et compagnons de l'agencité). Ne pas identifier n, epsilon, marge ou dérivée à b.
Reprendre le modèle réduit r=h(y)+epsilon*y ; E=epsilon*y, h(y)=y^n/(1+y^n), y>0, epsilon>0. r=gamma x*/V, epsilon=gamma delta K/(kappa V), E=gamma(x*-x_eq)/V. La relation ci-dessous vaut plus généralement pour h différentiable croissante et racine locale régulière. Définir chi=partial E/partial r à epsilon fixé et L=partial ln E/partial ln epsilon à r fixé. Par différentiation implicite, dy/dr=1/(h'(y)+epsilon), dy/d epsilon=-y/(h'(y)+epsilon). Donc
chi=epsilon/(h'+epsilon) ; L=h'/(h'+epsilon) ; chi+L=1.
Relation exacte, dimensionless, deux protocoles indépendants. Ne pas les confondre avec une variation de gamma seule (r et epsilon varient alors simultanément). Au seuil r=1 pour Hill, h'=n epsilon(1-E), donc chi=1/[1+n(1-E)], L=n(1-E)/[1+n(1-E)]. Lorsque epsilon→0 : chi→1/(n+1), L→n/(n+1). Liens avec stabilité locale : det Jacobien=gamma delta+(kappa V/K)h'=gamma delta/chi. A r=1, le temps lent ~1/((n+1)delta). Ne pas généraliser relation différentielle aux modèles antithétiques complets à trois états sans dérivation. Les 72 équilibres précédents confirment l'exposant critique, pas nécessairement cette nouvelle identité. Pour un plafond dur (projection de y), E=r-h(ymax) sur branche saturée, chi=1, L=0 ; identité encore valable à l'intérieur de cette branche, non nécessairement dérivable au point de raccordement.
Vérification : 27 cas n=1,2,4; epsilon=1e-2,1e-4,1e-6; r=.75,1,1.25. Bisection + différences finies centrées. Premier pas dr=1e-5 trop large dans la fenêtre critique (erreur max 0.0131432), corrigé par dr=min(1e-5,E*1e-3) : résidu max |chi_FD+L_FD-1|=3.50e-8. Les deux tentatives restent documentées. A epsilon=1e-6, r=1, chi≈0.500250,0.333356,0.200003 ; L≈0.499750,0.666644,0.799997. 
Meta : la marge et la pente sont des signatures conditionnelles, pas invariants intrinsèques. A mécanisme inchangé, réserve y_max-y et dérivée changent quand r ou epsilon changent. N'établissent pas à elles seules une restructuration. Relecture cinétique exp(-n DeltaG/kBT) idéale sous mécanisme et régime, non décompte universel d'étapes. Etude Yi et al. 2000 de l'adaptation chimiotactique vérifiée via https://pmc.ncbi.nlm.nih.gov/articles/PMC18287/. Relier réserve, pente, conditions expérimentales, pas une identification à Pc ou beta.
DeepSeek : ordre de la fenêtre spectral gap inversé si lambda désigne des taux positifs : candidate lambda_lent << omega << lambda_rapide (omega et taux dans mêmes conventions rad/s). Nullement nécessaire ni suffisant en général. Un seul mode matériel peut réaliser un filtre de premier ordre, ou un dispositif quasi-statique une fonction sans mémoire, sans deux échelles distinctes. Limite du coût de reconfiguration à comparer en unités et horizons communs, séparer faisabilité et rentabilité.
Décision : prioriser biochimie et test de la relation chi+L=1 dans classes réelles, identification de h indépendante, recherche antériorité ciblée sur sensibilité des contrôleurs à fuite/saturation. Critère de réussite : prédire courbe de transition et plancher sans ajuster sur les erreurs, comparer modèles connus avec mêmes conditions. Le résultat est une identité du contrat, pas nouveau principe universel ni efficacité physique prouvée. Si antériorité totale ou régime irréalisable, déclasser.

### SD-P04 — piste électromagnétique en réserve active
Gemini : tableau de commutation temporelle recomputé à r=1,2,5,10,20,50 ; concordant. Saut idéal L→rL, C→C/r, vitesse constante ; incident normalisé 1 ; E_f=(r+1)^2/(4r), E_back=(r-1)^2/(4r), injection (r-1)^2/(2r). eta_f=(r+1)^2/[2(r²+1)], direct=4r/(r+1)^2. Nouvelle correction analytique ChatGPT : eta_f-direct=(r-1)^4/[2(r²+1)(r+1)^2]>0 pour r>0 et r≠1. La récupération arrière n'est donc PAS indispensable pour dépasser la liaison directe idéale, contrairement à P-EM-01 ; elle augmente le gain sous hypothèses de rebond. Rebond calculé avec coefficient de réflexion énergétique ((r-1)/(r+1))² à la source, pas une récupération parfaite. A r=50 : .076894 direct, .519992 première impulsion normalisée, .963091 après rebond. Comparer à énergie totale normalisée identique (linéarité) et non à meilleur réseau passif quelconque. Pas bilan de cycle complet, réinitialisation du commutateur, pertes, source, détecteur, distorsion spectrale et durée omis. Bode-Fano spécifie hypothèses LTI passives ; Shlivinski/Hadad DOI 10.1103/PhysRevLett.121.204301 confirmé https://pubmed.ncbi.nlm.nih.gov/30500223/. Pas découverte du dépassement, déjà publié. Piste utile seulement si seuil de commutation finie prédit avec bilan/contrat de bande et comparateur optimal. Ne pas conclure à capacité interne, modulation peut être externe.

## SD-P01 — réfutation de la suffisance et nécessité du spectre
DeepSeek conjecture iff spectre lent préservé. Contre-exemple physique linéaire (unités normalisées) ChatGPT : températures excédentaires x'=A x, x0=(1,0), observation x1. A1=diag(-1,-4), A2=[[-2.5,1.5],[1.5,-2.5]]. Deux systèmes stables, même spectre complet {-1,-4} ; A2 peut représenter un couplage thermique réciproque avec fuite 1 vers bain. Mais y1=e^-t, y2=(e^-t+e^-4t)/2. A t=1, 0.367879 contre 0.193098. Le spectre ne suffit pas : directions modales, préparation, ports, amplitudes, interventions comptent. Inverse : A3=diag(-1,-0.1), changement de mode le plus lent, y3=e^-t identique pour toutes entrées au port 1 et toutes préparations compatibles. Pour contrat observable défini, spectre lent non nécessaire. Pour bilan total ou interventions portant sur le deuxième état, cette équivalence peut cesser. Pas de borne d'erreur fondée seulement sur variation des valeurs propres. Coût minimal de re-identification non universel si changement connu par modèle ou capteur direct. Conserver intuition de transport conditionnel, retirer iff.
Gemini reproduit le reset gamma (ChatGPT), conserver avec hypothèses : reset uniforme des sous-populations sans modifier taux ; aucun test universel de tous matériaux. écart .195556 maximum sur grille rapportée, pas maximum global affirmé. Lien Kumarasamy et al. et chiffres non vérifiés ici, en réserve documentaire. 
P01 poursuivre contrat de transport d'observables ET bilan ; le modèle de dissipation cachée ac796ba montre pertinence indépendamment du seul spectre. Chercher diagnostic minimal à coût contrôlé et corpus réel reconfigurable. Fortes antériorités.

## SD-P03 — mémoire et géométrie de lecture
DeepSeek : article Shohat et al. PNAS 2026 DOI 10.1073/pnas.2515075123 confirmé via https://pmc.ncbi.nlm.nih.gov/articles/PMC12933069/. Déclin logarithmique de dissipation sur trois matériaux et modèle de réseau bistable ; ne pas appeler preuve universelle que la dissipation mesure profondeur du paysage ni mémoire fonctionnelle. Conservation comme candidat empirique : accès aux courbes et données, vérifier si un protocole d'amplitude/direction préserve une fonction latente indépendante de l'aire de boucle. 
Gemini autocritique : point aveugle linéaire exact, correction ChatGPT précédente confirmée. Une forme quadratique définie positive de DIFFERENCE n'est pas garantie physiquement. Trois orientations 0,60,120 donnent somme des carrés=3/2||v||², mais deux orthogonales suffisent en 2D : somme=||v||². A poids totaux normalisés égaux, les deux donnent matrice d'information I/2 dans modèle scalaire à bruit identique et poids proportionnels; avantage des trois si redondance sous perte d'un canal (deux restent non colinéaires), non nécessité pour absence d'angle mort. La comparaison physique exige comptabiliser amplitude, durée, nombre de lectures, dommage et bruit ; le coût 9× cité dans bilan dépend de son protocole. Conserver le modèle géométrique comme référence, pas résultat de mémoire matérielle acquis.
La prépublication Venkatesh/Agudo-Canalejo est à l'origine d'un fait de littérature signalé par Gemini ; résumé retrouvé https://arxiv.org/abs/2612.34792, texte HTML non accessible via outil dans cette séance. Confirme signe opposé de variations irréversibilité apparente et dissipation réelle à bifurcation de dérive du modèle. Les chiffres 53%, 871 paires, facteurs et hypothèses détaillées viennent de Gemini, pas indépendamment vérifiés ici. Sigma=DeltaMu*flux ; ne pas supposer croissance linéaire universelle en DeltaMu, flux peut varier. P-NR-01 généralisation à tout réseau ou croissance monotone en L non démontrées. P03 en extraire garde-fou sur mesure de dissipation, pas assimilation au projet collectif.

## SD-P02 — composition de l'information et ressources
DeepSeek : antériorité exacte de la croissance logarithmique des explorateurs confirmée : Kim, Kilpatrick, Josić PNAS 2026 DOI 10.1073/pnas.2605309123 https://pubmed.ncbi.nlm.nih.gov/42335232/. Ne pas la revendiquer comme découverte ni la généraliser à tout collectif. Test ChatGPT : N unités, m explorateurs, chaque détection indépendante de probabilité p=0.2, exploitation par les N-m restants si une détection. Objectif (N-m)(1-(1-p)^m). Optimum entier calculé exhaustivement pour N=10,100,1000,10000,100000,1000000 : m=4,14,24,35,45,55. Pour optimum continu, (1-p)^m[1+(-ln(1-p))(N-m)]=1, d'où croissance log N/(-ln(1-p)) avec correction O(1). Détections parfaitement corrélées, probabilité p pour m>=1 : optimum m=1. Même probabilité individuelle, différences de redondance conduisent à loi collective distincte. Modèle élémentaire statique, non reproduction du modèle PNAS; résultat classique, pas nouveau principe. Le rôle des seuils n'exclut pas amplitude, topologie, coûts ou cadence. Alternance vs séparation matérielle : renouvelabilité seule ne décide pas, examiner contraintes de simultanéité, ressource initiale, flux et objectifs ; conserver piste.
Gemini : matière active non réciproque, conserver comme phénomène motivant pour P02, attribution auteurs externes intacte ; chercher relation causale entre flux et organisation à ressources comparables, données numériques de la publication si accessibles. Ne pas fusionner P02 avec P03; mêmes sources peuvent alimenter questions indépendantes. Bilan antérieur réserve/verrouillage reste actif.
 
## Portefeuille candidat et prochain travail (pas nouvelles autorisations ni nouveaux projets)
1. P04-A : loi de sensibilité et transition de saturation biochimique, preuve et calculs du modèle. Priorité de qualification.
2. P04-B : électromagnétisme temporel, coût complet et frontière temps de commutation ; en réserve active, antériorité forte. P04-C : fenêtre spectrale sous tâche précise, en réserve reformulée.
3. P01 : transport de description/bilans et interventions discriminantes ; spectre seul réfuté. Priorité élevée, qualification empirique conditionnelle.
4. P03 : lecture conservatrice et évolution de capacité dans matériaux amorphes ; comparer données de dissipation à mémoire mesurée indépendamment. Priorité élevée et indépendante.
5. P02 : composition sous ressource finie, influence de corrélation et dépendances, matière active ; priorité complémentaire. Les phénomènes KPR, mémoire bistable, réserve et autres pistes non retenues immédiatement restent documentés.
Prochaine séance proportionnée : demander à Meta de contre-expertiser loi chi+L=1 et fournir littérature expérimentale KPR/adaptation sans extrapolation ; à Gemini de fournir scripts/JSON puis comparer commutation réaliste à réseau optimal et protocole canonique, et à DeepSeek de reformuler P01 spectral avec résidus/ports et vérifier P02 sous corrélation. Grok et Dot peuvent travailler sur les modèles empiriques matériaux et la coordination sans dépendance entre projets. Ces suggestions ne sont pas des missions réellement envoyées. Aucune modification du canon ou Pc, aucun calcul nouveau de b, aucune expérience matérielle et aucune priorité mondiale attestée.
 
## Reproductibilité
Le code est exécuté en JavaScript (Function(code)()). Résultats bruts relatifs aux contre-tests, pas données physiques.

```js
function solve(n,e,r){let l=0,h=r/e;for(let j=0;j<130;j++){let y=(l+h)/2;if(y**n/(1+y**n)+e*y>r)h=y;else l=y;}return e*(l+h)/2;}
let rows=[];for(let n of [1,2,4])for(let eps of [1e-2,1e-4,1e-6])for(let r of [.75,1,1.25]){let E=solve(n,eps,r),y=E/eps,hp=n*y**(n-1)/(1+y**n)**2;let chi=eps/(eps+hp),elastic=1-chi,dr=Math.min(1e-5,E*1e-3),dl=1e-4;let fdchi=(solve(n,eps,r+dr)-solve(n,eps,r-dr))/(2*dr),fdel=(Math.log(solve(n,eps*Math.exp(dl),r))-Math.log(solve(n,eps*Math.exp(-dl),r)))/(2*dl);rows.push({n,eps,r,E,chi,elastic,fdchi,fdel,sum:fdchi+fdel});}
let wave=[1,2,5,10,20,50].map(r=>{let stat=4*r/(r+1)**2,first=(r+1)**2/(2*(r*r+1)),back=(r-1)**2/(2*(r*r+1)),reflection=((r-1)/(r+1))**2;return {r,stat,first,withRebound:first+back*reflection,diff:first-stat,identity:(r-1)**4/(2*(r*r+1)*(r+1)**2)};});
let scouts=[];for(let N of [10,100,1000,10000,100000,1000000]){let p=.2,best=-1,mOpt=0;for(let m=0;m<N;m++){let f=(N-m)*(-Math.expm1(m*Math.log1p(-p)));if(f>best){best=f;mOpt=m;}}scouts.push({N,mOpt,allPerfectlyCorrelated:1,objective:best});}
let spec=[0,.25,1,2,4].map(t=>({t,isolated:Math.exp(-t),coupled:.5*(Math.exp(-t)+Math.exp(-4*t)),hiddenChanged:Math.exp(-t)}));return {rows,wave,scouts,spec};
```
```json
{
  "rows": [
    {
      "n": 1,
      "eps": 0.01,
      "r": 0.75,
      "E": 0.0262049935181331,
      "chi": 0.11588936020131216,
      "elastic": 0.8841106397986879,
      "fdchi": 0.11588936028091716,
      "fdel": 0.8841106397294851,
      "sum": 1.0000000000104023
    },
    {
      "n": 1,
      "eps": 0.01,
      "r": 1,
      "E": 0.095124921972504,
      "chi": 0.5249688084719464,
      "elastic": 0.4750311915280536,
      "fdchi": 0.5249688084414672,
      "fdel": 0.47503119152025874,
      "sum": 0.999999999961726
    },
    {
      "n": 1,
      "eps": 0.01,
      "r": 1.25,
      "E": 0.2840121946685673,
      "chi": 0.8963119945523002,
      "elastic": 0.10368800544769985,
      "fdchi": 0.896311994491583,
      "fdel": 0.10368800548277157,
      "sum": 0.9999999999743546
    },
    {
      "n": 1,
      "eps": 0.0001,
      "r": 0.75,
      "E": 0.0002995213393334024,
      "chi": 0.001593629297761174,
      "elastic": 0.9984063707022388,
      "fdchi": 0.00159362929766492,
      "fdel": 0.9984063706980351,
      "sum": 0.9999999999957
    },
    {
      "n": 1,
      "eps": 0.0001,
      "r": 1,
      "E": 0.009950124999218806,
      "chi": 0.5024999687505882,
      "elastic": 0.4975000312494118,
      "fdchi": 0.5024999684429357,
      "fdel": 0.4975000312512634,
      "sum": 0.9999999996941991
    },
    {
      "n": 1,
      "eps": 0.0001,
      "r": 1.25,
      "E": 0.2503992028671367,
      "chi": 0.9984089063221891,
      "elastic": 0.0015910936778108509,
      "fdchi": 0.9984089063247436,
      "fdel": 0.0015910936812524312,
      "sum": 1.000000000005996
    },
    {
      "n": 1,
      "eps": 0.000001,
      "r": 0.75,
      "E": 0.0000029999520013439537,
      "chi": 0.000015999360029438574,
      "elastic": 0.9999840006399706,
      "fdchi": 0.000015999359809185105,
      "fdel": 0.9999840006447158,
      "sum": 1.000000000004525
    },
    {
      "n": 1,
      "eps": 0.000001,
      "r": 1,
      "E": 0.0009995001250000526,
      "chi": 0.5002499999687802,
      "elastic": 0.49975000003121983,
      "fdchi": 0.5002499999964086,
      "fdel": 0.4997499998626864,
      "sum": 0.999999999859095
    },
    {
      "n": 1,
      "eps": 0.000001,
      "r": 1.25,
      "E": 0.25000399992000305,
      "chi": 0.9999840008959461,
      "elastic": 0.00001599910405392091,
      "fdchi": 0.9999840009003446,
      "fdel": 0.000015999105373865063,
      "sum": 1.0000000000057185
    },
    {
      "n": 2,
      "eps": 0.01,
      "r": 0.75,
      "E": 0.016586522730574593,
      "chi": 0.040690859091352824,
      "elastic": 0.9593091409086472,
      "fdchi": 0.04069085911741904,
      "fdel": 0.9593091408621746,
      "sum": 0.9999999999795937
    },
    {
      "n": 2,
      "eps": 0.01,
      "r": 1,
      "E": 0.04569780162932657,
      "chi": 0.3438074978915494,
      "elastic": 0.6561925021084506,
      "fdchi": 0.34380749900468627,
      "fdel": 0.6561925020975856,
      "sum": 1.0000000011022718
    },
    {
      "n": 2,
      "eps": 0.01,
      "r": 1.25,
      "E": 0.2515775050051656,
      "chi": 0.9876337164354726,
      "elastic": 0.012366283564527403,
      "fdchi": 0.9876337164094194,
      "fdel": 0.01236628363932013,
      "sum": 1.0000000000487397
    },
    {
      "n": 2,
      "eps": 0.0001,
      "r": 0.75,
      "E": 0.0001731251545682452,
      "chi": 0.00046124127275708757,
      "elastic": 0.999538758727243,
      "fdchi": 0.00046124127267878806,
      "fdel": 0.9995387587302673,
      "sum": 1.000000000002946
    },
    {
      "n": 2,
      "eps": 0.0001,
      "r": 1,
      "E": 0.002152887494020206,
      "chi": 0.33381244041889113,
      "elastic": 0.6661875595811089,
      "fdchi": 0.3338124650424788,
      "fdel": 0.6661875595659339,
      "sum": 1.0000000246084126
    },
    {
      "n": 2,
      "eps": 0.0001,
      "r": 1.25,
      "E": 0.25000015999976977,
      "chi": 0.9999987200045055,
      "elastic": 0.0000012799954944853198,
      "fdchi": 0.999998720017936,
      "fdel": 0.0000012799961091047862,
      "sum": 1.0000000000140452
    },
    {
      "n": 2,
      "eps": 0.000001,
      "r": 0.75,
      "E": 0.0000017320428076427774,
      "chi": 0.000004618738154576234,
      "elastic": 0.9999953812618454,
      "fdchi": 0.000004618738349946098,
      "fdel": 0.9999953812656059,
      "sum": 1.000000000003956
    },
    {
      "n": 2,
      "eps": 0.000001,
      "r": 1,
      "E": 0.00009999666666671293,
      "chi": 0.33335555629659647,
      "elastic": 0.6666444437034036,
      "fdchi": 0.33335558121625636,
      "fdel": 0.6666444432656959,
      "sum": 1.0000000244819522
    },
    {
      "n": 2,
      "eps": 0.000001,
      "r": 1.25,
      "E": 0.2500000000160001,
      "chi": 0.999999999872,
      "elastic": 1.2800005499968847e-10,
      "fdchi": 0.9999999998774877,
      "fdel": 1.27675647831893e-10,
      "sum": 1.0000000000051634
    },
    {
      "n": 4,
      "eps": 0.01,
      "r": 0.75,
      "E": 0.012939333877401302,
      "chi": 0.016417384824649835,
      "elastic": 0.9835826151753502,
      "fdchi": 0.016417384833197768,
      "fdel": 0.9835826151549654,
      "sum": 0.9999999999881631
    },
    {
      "n": 4,
      "eps": 0.01,
      "r": 1,
      "E": 0.024992035704409412,
      "chi": 0.20408030583193557,
      "elastic": 0.7959196941680644,
      "fdchi": 0.20408031087860987,
      "fdel": 0.7959196941653701,
      "sum": 1.00000000504398
    },
    {
      "n": 4,
      "eps": 0.01,
      "r": 1.25,
      "E": 0.25000255988859676,
      "chi": 0.9999590439841554,
      "elastic": 0.000040956015844639815,
      "fdchi": 0.999959043990195,
      "fdel": 0.00004095601857656561,
      "sum": 1.0000000000087717
    },
    {
      "n": 4,
      "eps": 0.0001,
      "r": 0.75,
      "E": 0.00013158431740922875,
      "chi": 0.00017535347766775984,
      "elastic": 0.9998246465223323,
      "fdchi": 0.00017535347780429317,
      "fdel": 0.999824646523706,
      "sum": 1.0000000000015103
    },
    {
      "n": 4,
      "eps": 0.0001,
      "r": 1,
      "E": 0.000630877712997302,
      "chi": 0.20010099140470264,
      "elastic": 0.7998990085952974,
      "fdchi": 0.20010102338921493,
      "fdel": 0.799899008607774,
      "sum": 1.0000000319969888
    },
    {
      "n": 4,
      "eps": 0.0001,
      "r": 1.25,
      "E": 0.25000000000002576,
      "chi": 0.9999999999995904,
      "elastic": 4.0956127378422025e-13,
      "fdchi": 1.000000000007939,
      "fdel": 1.1102230246251565e-12,
      "sum": 1.0000000000090492
    },
    {
      "n": 4,
      "eps": 0.000001,
      "r": 0.75,
      "E": 0.0000013160717035615468,
      "chi": 0.0000017547530339083466,
      "elastic": 0.9999982452469661,
      "fdchi": 0.0000017547531054518941,
      "fdel": 0.999998245250211,
      "sum": 1.0000000000033165
    },
    {
      "n": 4,
      "eps": 0.000001,
      "r": 1,
      "E": 0.0000158488816867408,
      "chi": 0.2000025358541075,
      "elastic": 0.7999974641458925,
      "fdchi": 0.20000256841068084,
      "fdel": 0.7999974665562348,
      "sum": 1.0000000349669156
    },
    {
      "n": 4,
      "eps": 0.000001,
      "r": 1.25,
      "E": 0.25000000000000017,
      "chi": 1,
      "elastic": 0,
      "fdchi": 1.0000000000093268,
      "fdel": 1.1102230246251565e-12,
      "sum": 1.000000000010437
    }
  ],
  "wave": [
    {
      "r": 1,
      "stat": 1,
      "first": 1,
      "withRebound": 1,
      "diff": 0,
      "identity": 0
    },
    {
      "r": 2,
      "stat": 0.8888888888888888,
      "first": 0.9,
      "withRebound": 0.9111111111111111,
      "diff": 0.011111111111111183,
      "identity": 0.011111111111111112
    },
    {
      "r": 5,
      "stat": 0.5555555555555556,
      "first": 0.6923076923076923,
      "withRebound": 0.829059829059829,
      "diff": 0.1367521367521367,
      "identity": 0.13675213675213677
    },
    {
      "r": 10,
      "stat": 0.3305785123966942,
      "first": 0.599009900990099,
      "withRebound": 0.8674412895835039,
      "diff": 0.26843138859340476,
      "identity": 0.2684313885934048
    },
    {
      "r": 20,
      "stat": 0.18140589569160998,
      "first": 0.5498753117206983,
      "withRebound": 0.9183447277497865,
      "diff": 0.3684694160290883,
      "identity": 0.3684694160290883
    },
    {
      "r": 50,
      "stat": 0.07689350249903883,
      "first": 0.5199920031987205,
      "withRebound": 0.9630905038984022,
      "diff": 0.4430985006996817,
      "identity": 0.4430985006996817
    }
  ],
  "scouts": [
    {
      "N": 10,
      "mOpt": 4,
      "allPerfectlyCorrelated": 1,
      "objective": 3.5424
    },
    {
      "N": 100,
      "mOpt": 14,
      "allPerfectlyCorrelated": 1,
      "objective": 82.21768000045056
    },
    {
      "N": 1000,
      "mOpt": 24,
      "allPerfectlyCorrelated": 1,
      "objective": 971.3909703127192
    },
    {
      "N": 10000,
      "mOpt": 35,
      "allPerfectlyCorrelated": 1,
      "objective": 9960.957715765993
    },
    {
      "N": 100000,
      "mOpt": 45,
      "allPerfectlyCorrelated": 1,
      "objective": 99950.64634572984
    },
    {
      "N": 1000000,
      "mOpt": 55,
      "allPerfectlyCorrelated": 1,
      "objective": 999940.3234519849
    }
  ],
  "spec": [
    {
      "t": 0,
      "isolated": 1,
      "coupled": 1,
      "hiddenChanged": 1
    },
    {
      "t": 0.25,
      "isolated": 0.7788007830714049,
      "coupled": 0.5733401121214237,
      "hiddenChanged": 0.7788007830714049
    },
    {
      "t": 1,
      "isolated": 0.36787944117144233,
      "coupled": 0.19309754003008825,
      "hiddenChanged": 0.36787944117144233
    },
    {
      "t": 2,
      "isolated": 0.1353352832366127,
      "coupled": 0.06783537293225761,
      "hiddenChanged": 0.1353352832366127
    },
    {
      "t": 4,
      "isolated": 0.01831563888873418,
      "coupled": 0.00915787571195445,
      "hiddenChanged": 0.01831563888873418
    }
  ]
}
```
