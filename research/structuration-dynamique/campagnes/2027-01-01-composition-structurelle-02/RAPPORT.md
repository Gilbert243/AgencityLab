# Composition structurelle 02 — Cycles d'interconnexion et information perdue

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** 1 janvier 2027. Investigation analytique et vérification computationnelle exacte, non expérience matérielle. Continuation de la campagne [593c95b](https://github.com/Gilbert243/AgencityLab/blob/593c95b1e4f89110a7817680477e3d2625b0a4d8/research/structuration-dynamique/campagnes/2027-01-01-composition-substrats/RAPPORT.md), avec [référentiel conceptuel](https://github.com/Gilbert243/AgencityLab/blob/593c95b1e4f89110a7817680477e3d2625b0a4d8/research/structuration-dynamique/campagnes/2027-01-01-composition-substrats/REFERENTIEL-CONCEPTUEL.md). Les rapports A–D ont été récupérés ; aucun agent indépendant supplémentaire ni mesure physique n'est revendiqué. Les travaux C1–C3 et 02–06 ne sont pas réexécutés.

## 1. Question et méthode
COM-01/03/04 : quelles propriétés de l'organisation des interactions doivent être conservées lorsqu'on compose des descriptions ? Le problème est de prédire une réponse collective à partir d'essais locaux dont les références d'orientation ne sont pas partagées. La relation recherchée découle de la structure complète des couplages, et non d'un ajustement entre b et une quantité classique. D02 Maxwell (composition), D04 Einstein (réexaminer les conventions), D11 Noether (invariance), D26 Onsager (couplages), S09/S10/S14/S21, ST04/ST09/ST12/ST13/ST18. Budget : modèle fini, preuve élémentaire, déterminants entiers, revue ciblée d'antériorités. Critère : produire une conséquence collective distincte malgré l'équivalence des sous-descriptions, puis comparer aux théories connues ; déclasser la nouveauté si déjà expliquée.

L'information est la configuration d'un substrat. Is porte et contraint l'articulation Iint–Ipot–Icaus ; l'agencité caractérise cette articulation, n'est pas Icaus, et précède conceptuellement Ieff. L'ordre de mesure est inverse. Les manifestations retenues restent (q, q̇), (U,V,n), (E,B), et b_mec, b_th, b_em séparés. La présente construction porte sur la constitution des interfaces, donc sur une partie de ce que l'on cherche à caractériser en amont. Elle ne définit ni un nouveau b ni une loi de composition des b.

## 2. Construction commune à trois ports
En régime linéaire réciproque proche de l'équilibre, prendre trois flux conjugués à trois affinités (par exemple écoulement sous gradient de pression, transport thermique, courant électrique). Après mise à l'échelle cohérente des paires flux-force, poser j=Lx et production d'entropie sigma = sigma0 x^T L x (sigma0>0). Les x,j sont normalisés ; ce ne sont pas des nouvelles grandeurs physiques, ni les Ieff complets. Une matrice L symétrique définie positive est un modèle constitutif dissipatif admissible au niveau de ces bilans ; cela ne garantit pas que toute matrice soit réalisable par un matériau microscopique. Le port électrique correspond à une réduction électrostatique/électrocinétique, non aux champs E,B complets. Les conditions de réciprocité (parités compatibles, absence de brisure pertinente de la réversibilité microscopique) sont supposées.

Deux systèmes ont L+ et L− de diagonale 1, coefficients L12=L23=r, L13=+r ou −r, 0<r<1/2. Les deux sont strictement diagonalement dominants et définis positifs. Changer simultanément le signe de la coordonnée de flux et de sa force ne change ni la production entropique ni la description physique : L devient DLD, D diagonale de ±1. Toutes les sous-matrices propres des deux systèmes sont équivalentes par une telle transformation (pour une paire, inverser un des deux axes). Les trois coefficients diagonaux et les trois mineurs 2×2, 1−r², sont donc identiques. Les essais scalarisés qui ne conservent pas une référence commune de signe ne les distinguent pas. MAIS la boucle entière a un produit de signes différent. Ce produit est invariant sous DLD, car chaque sommet apparaît deux fois. Les matrices complètes ne sont pas équivalentes par ce changement de convention.

**Épreuve conjointe.** Maintenir x1 imposée et bloquer les autres flux j2=j3=0 ; il s'agit d'une condition de frontière hypothétique (pas de simple mise à zéro des autres affinités). Résoudre les deux autres affinités, puis mesurer j1/x1. Par complément de Schur, g=det(L)/det(L_{2,3}). Les deux valeurs sont g+=1−2r²/(1+r) et g−=1−2r²/(1−r). À r=.49 : .6777181208 et .05843137255 (rapport 11.5985). À r=.499 : .6677771848 et .005984031936 (rapport 111.5932). La première tend vers 2/3 et la seconde vers zéro lorsque r tend vers 1/2 par valeurs inférieures. Aucun conflit avec le second principe : sigma est toujours non négative. La réponse est normalisée, pas une mesure en SI.

### Généralisation à magnitudes différentes
Pour les trois magnitudes positives a=|L12|, c=|L23|, d=|L13| et diagonale 1, le déterminant vaut 1−a²−c²−d² ±2acd. Si les deux branches sont SPD (notamment si 1−a²−c²−d²>2acd et a,c,d<1), alors
g+−g−=4acd/(1−c²).
Les essais à un/deux ports invariants par orientations locales ne peuvent identifier le choix. Tout estimateur déterministe de g ne disposant que de ces données doit avoir une erreur absolue d'au moins 2acd/(1−c²) dans l'une des deux réalisations (inégalité triangulaire). Une mesure conjointe de g avec erreur absolue strictement inférieure à la moitié de l'écart, magnitudes supposées connues exactement, distingue les deux branches via un seuil au milieu. Si les signes croisés sont mesurés dans un référentiel commun, la difficulté disparaît ; ce comparateur classique est suffisant. Ce n'est pas une nouvelle information cachée en dehors de L.

## 3. Extension structurale : cycles de taille arbitraire
Pour N≥3, matrice diagonale 1, graphe cycle simple C_N, voisinages de magnitude r∈(0,1/2), une arête de signe + ou − et les autres positives. Tout sous-graphe induit propre est une forêt. Sur chaque arbre, choisir la valeur de D à une racine puis successivement aux voisins permet de rendre toutes les arêtes positives. Ainsi toutes les sous-matrices principales propres sont équivalentes à orientation locale près ; leurs spectres et déterminants coïncident. Le seul produit de signes sur le cycle distingue les deux classes complètes. Pour un graphe arbitraire, les signes sur les cycles fondamentaux d'un arbre couvrant suffisent à classer les orientations : rendre les arêtes de l'arbre positives fixe les signes des arêtes restantes, à une inversion simultanée globale près par composante connexe. Ce résultat de graphes signés est classique.

**Preuve de l'écart de réponse.** Dans le développement du déterminant, les permutations contribuant à une dépendance du signe sont seulement les deux permutations orientées autour du cycle complet. Les transpositions utilisent le carré du coefficient, et les autres termes sont identiques. Ainsi det(L+)−det(L−)=4(−1)^(N−1)r^N. Avec j2=...=jN=0, g=det(L)/det(L_restante). L'équation récurrente du déterminant du chemin est D_0=D_1=1, D_k=D_(k−1)−r²D_(k−2). Par conséquent |g+−g−|=4r^N/D_(N−1). Pour r→1/2, D_k=(k+1)/2^k, l'écart tend vers 2/N. Une classe devient singulière à cette limite : le vecteur alterné de signes peut être choisi tel que les interactions de chaque paire annulent la contribution diagonale dans chaque ligne, exactement lorsque le produit des signes vaut (−1)^N. L'autre demeure définie positive à r=1/2 (la forme quadratique est une somme de carrés, dont le noyau ne peut être non trivial sans ce produit). La réponse de la classe singulière tend vers zéro, le rapport des réponses diverge. Les cas exactement singuliers sont exclus du modèle strict.

## 4. Vérification effective et écarts numériques
Exécution JavaScript (V8, BigInt, élimination de Bareiss), sans dépendance. Les matrices sont multipliées par le dénominateur rationnel de r ; les déterminants et égalités sont vérifiés exactement. Les valeurs décimales de réponse sont uniquement des conversions pour affichage. Résultats : 32 cas (N=3..10, quatre valeurs de r), 8096 comparaisons de mineurs principaux propres identiques et positifs, 64 déterminants complets strictement positifs, 32 égalités exactes du terme de cycle, sans échec. Le code original exécuté est ci-dessous. Aucun bruit expérimental mesuré ; pas de coûts instrumentaux inventés.

```json
{
  "cases": 32,
  "proper": 8096,
  "positivity": 64,
  "exactGap": 32,
  "examples": [
    {
      "n": 3,
      "r": 0.1,
      "g_plus": 0.9818181818181818,
      "g_minus": 0.9777777777777777,
      "ratio": 1.0041322314049588
    },
    {
      "n": 3,
      "r": 0.25,
      "g_plus": 0.9,
      "g_minus": 0.8333333333333334,
      "ratio": 1.08
    },
    {
      "n": 3,
      "r": 0.49,
      "g_plus": 0.6777181208053691,
      "g_minus": 0.05843137254901961,
      "ratio": 11.598531597675779
    },
    {
      "n": 3,
      "r": 0.499,
      "g_plus": 0.6677771847898599,
      "g_minus": 0.005984031936127745,
      "ratio": 111.59318531678446
    },
    {
      "n": 4,
      "r": 0.499,
      "g_plus": 0.007960191076458472,
      "g_minus": 0.501998,
      "ratio": 63.06356156256257
    },
    {
      "n": 5,
      "r": 0.499,
      "g_plus": 0.4027955238364191,
      "g_minus": 0.009920666351850602,
      "ratio": 40.60166016582964
    },
    {
      "n": 6,
      "r": 0.499,
      "g_plus": 0.011861769127697167,
      "g_minus": 0.3368806083629938,
      "ratio": 28.400536609364572
    },
    {
      "n": 7,
      "r": 0.499,
      "g_plus": 0.2899863286731269,
      "g_minus": 0.01377995996667932,
      "ratio": 21.04406176609579
    },
    {
      "n": 8,
      "r": 0.499,
      "g_plus": 0.015671872988508882,
      "g_minus": 0.25497909553822923,
      "ratio": 16.269854645018373
    },
    {
      "n": 9,
      "r": 0.499,
      "g_plus": 0.22789569326328873,
      "g_minus": 0.017534337497915796,
      "ratio": 12.997108860849597
    },
    {
      "n": 10,
      "r": 0.499,
      "g_plus": 0.019364396624116615,
      "g_minus": 0.20635809509413486,
      "ratio": 10.656572425145145
    }
  ]
}
```

```javascript
// Node.js >=18, no dependencies. Exact integer determinants, matrices scaled by denominator.
function det(M) {
  let A=M.map(r=>r.map(BigInt)), n=A.length, prev=1n;
  if(!n)return 1n;
  for(let k=0;k<n-1;k++){
    let p=A[k][k]; if(!p)throw Error("pivot zero");
    for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
      let z=A[i][j]*p-A[i][k]*A[k][j];
      if(z%prev)throw Error("non-exact division");
      A[i][j]=z/prev;
    }
    for(let i=k+1;i<n;i++)A[i][k]=0n;
    prev=p;
  }
  return A[n-1][n-1];
}
function matrix(n,a,d,sign){
  let A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?d:0));
  for(let i=0;i<n-1;i++)A[i][i+1]=A[i+1][i]=a;
  A[0][n-1]=A[n-1][0]=a*sign; return A;
}
function minor(A,I){return I.map(i=>I.map(j=>A[i][j]));}
function run(){
  let cases=0, proper=0, positivity=0, exactGap=0, examples=[];
  for(let n=3;n<=10;n++)for(let [a,d] of [[1,10],[1,4],[49,100],[499,1000]]){
    let A=matrix(n,a,d,1), B=matrix(n,a,d,-1);
    for(let mask=1;mask<(1<<n)-1;mask++){
      let I=Array.from({length:n},(_,i)=>i).filter(i=>mask&(1<<i));
      let p=det(minor(A,I)),q=det(minor(B,I)); if(p!==q||p<=0n)throw Error("proper minor");proper++;
    }
    let p=det(A),q=det(B);
    if(p<=0n||q<=0n)throw Error("positivity");positivity+=2;
    let gap=4n*BigInt(a)**BigInt(n)*(n%2?1n:-1n);
    if(p-q!==gap)throw Error("gap");exactGap++;
    let den=BigInt(d)*det(minor(A,Array.from({length:n-1},(_,i)=>i+1)));
    let gp=Number(p)/Number(den),gm=Number(q)/Number(den);
    if(n===3 || (a===499&&d===1000))examples.push({n,r:a/d,g_plus:gp,g_minus:gm,ratio:Math.max(gp,gm)/Math.min(gp,gm)});
    cases++;
  }
  return {cases,proper,positivity,exactGap,examples};
}

console.log(JSON.stringify(run(),null,2));
```

## 5. Qualification et antériorités
- L. Onsager, *Reciprocal Relations in Irreversible Processes*, I & II (1931), [I](https://doi.org/10.1103/PhysRev.37.405), [II](https://doi.org/10.1103/PhysRev.38.2265), cadre flux-forces et réciprocité. Sources éditeur, résumés et passage initial accessibles.
- V.-E. Brunel, *Learning Signed Determinantal Point Processes through the Principal Minor Assignment Problem*, NeurIPS 2018, [article, §3.1](https://proceedings.neurips.cc/paper_files/paper/2018/file/e1228be46de6a0234ac22ded31417bc7-Paper.pdf). Faits 1–3 : les mineurs de rang 1–2 déterminent diagonale et magnitudes, les produits sur cycles déterminent les termes manquants. Antériorité directe de la structure mathématique ; ne pas revendiquer son originalité.
- J. Urschel, V.-E. Brunel, A. Moitra, P. Rigollet, *Learning Determinantal Point Processes with Moments and Cycles* (2017), [PMLR 70](https://proceedings.mlr.press/v70/urschel17a.html). Identification classique par cycles ; résumé et métadonnées accessibles.
- J. Rising, A. Kulesza, B. Taskar, *An efficient algorithm for the symmetric principal minor assignment problem* (2015), [DOI](https://doi.org/10.1016/j.laa.2014.04.019). Reconstruction des matrices symétriques par mineurs ; résumé accessible.
- F. Dörfler, F. Bullo, *Kron Reduction of Graphs With Applications to Electrical Networks* (2013), [DOI](https://doi.org/10.1109/TCSI.2012.2215780). Réduction par complément de Schur, analogue mathématique ; matrices ici non nécessairement laplaciennes, ne pas prétendre que tous les théorèmes de réduction de Kron s'appliquent.
- *Thermoelectric effect and temperature-gradient-driven electrokinetic flow of electrolyte solutions in charged nanocapillaries* (2019), [DOI](https://doi.org/10.1016/j.ijheatmasstransfer.2019.118569). Exemple publié de compétition/coopération entre couplages mécanique (écoulement), thermique et électrique. Résumé accessible. Ne démontre ni réalisation des deux matrices construites ni les rapports numériques prédits ici.

**Monde avant :** transport couplé, cycles signés, identifiabilité par mineurs et réponses réduites étaient connus. **Après ce travail :** un témoin exact à trois domaines et son extension, des rapports quantifiés et un test minimal sont explicitement disponibles pour COM-01/04 et pour la future qualification d'une caractérisation structurante. **Sans lui :** on manquerait de ce banc de référence spécifique, non d'une loi fondamentale inconnue. Aucune originalité internationale majeure revendiquée. La transposition est féconde pour la conception d'un test, mais la solution classique complète existe. Ne pas engager une campagne expérimentale coûteuse pour retrouver le signe d'un cycle par b si la mesure des coefficients signés est suffisante.

## 6. Conséquence pour les recherches sur l'agencité
Is comprend la constitution des interfaces ; Iint comprend leur configuration actuelle, Ipot les sollicitations admissibles, Icaus les mécanismes effectivement engagés par les conditions aux limites. Ieff contient les manifestations, dont ici seuls les flux réduits ont été modélisés. Le cycle de couplage est une propriété de l'organisation des transformations et n'est pas l'agencité. Des données locales invariantes sous inversions d'axes peuvent perdre la propriété de composition ; une caractérisation fondée exclusivement sur ces données subit la même impossibilité. Cela ne prouve pas que les trois b réels de deux dispositifs soient égaux : aucune histoire q,q̇,U,V,n,E,B complète ni aucun calcul des trois b n'a été produit. Il ne faut ni assigner les mêmes b aux deux modèles ni assimiler l'identité des mineurs à l'identité des Ieff.

COM-01/04 : **témoin qualifié dans un contrat, résultat classique transposé**. COM-03 : **ouverte** ; il faut caractériser la participation à la réalisation et non le nombre de possibilités ou le seul produit de signes. Une prochaine construction doit mettre deux réalisations ayant des mécanismes différents dans un contrat physique commun et documenter leurs histoires effectives dans les trois substrats, comparer les b séparés, les mesures classiques de port et les réponses à des interventions. Si le meilleur modèle classique est aussi économique et précis, ne pas déclarer un avantage de b. Ne pas modifier le référentiel conceptuel, la formule ou les paramètres pour provoquer une différence. Aucune fusion dans main. Aucune expérience matérielle ou simulation des champs de Maxwell revendiquée.

**Décision :** conserver le témoin, clore sa revendication de nouveauté fondamentale. Ne pas relancer l'ensemble des précédentes campagnes. Revenir au phénomène de structuration (COM-03) en distinguant la configuration du réseau et l'actualisation de ses couplages, sans confondre propriété et estimateur. La campagne n'a pas établi de nouvelle loi ni l'utilité indépendante de l'agencité.
