# Campagne 07 — Maturation mathématique et compositions structurelles
Direction scientifique : Ir Gilbert BEMWIZ — 1er janvier 2027.
Branche : research/structuration-dynamique.

## Contrat et continuité
Il ne s'agit PAS de la géométrie de l'agencité. Les structures sont travaillées pour elles-mêmes. Aucun b, aucune agrégation, aucune nouvelle loi physique postulée. La campagne 06 (6e4c3deed81cfb2558954beae31db52e01d16838) est le référentiel des candidats. Rapport, cartographie et quatre rapports de construction consultés ; les contre-expertises précédentes sont prises en compte via leur synthèse. Le mandat 8132c24 et plan 498be5c orientent le travail. Les preuves historiques ne sont pas intégralement reproduites ici : maturation transversale, examen des limites et nouvelles compositions, trois constructions démontrées. Les compositions intellectuelles ci-dessous sont des inspirations méthodologiques, non des attributions de résultats aux scientifiques cités.

## 1. Carte de maturation
Chaque entrée est traitée comme un objet avec son opération, son invariant/condition et sa limite. Il s'agit d'une relecture structurelle des 29 entrées (25 unités provisoires selon regroupements antérieurs), pas de 29 nouvelles démonstrations.

| Candidat | Objet et opération intrinsèque | Distinction à préserver / condition de composition |
|---|---|---|
| M1 | Fibré, transport horizontal, holonomie | Recollement des fibres et connexion; boucle de base != identité dans fibre |
| M2 | Métrique de Jacobi, géodésiques et reparamétrage | Fixer énergie, région admissible, distinguer chemin et horloge |
| M3 | Cônes, intersection, projection | Projection séquentielle != projection conjointe; famille de rang variable |
| T1 | Préordre d'atteignabilité, composition de processus | Réflexivité/transitivité selon contrat; conductances et conditions persistantes |
| T2 | Jets constitutifs et ordre de troncature | Égalité d'ordre k ne garantit pas ordre k+1; constitutions admissibles |
| T3 | Processus marqués, oubli de marques | Loi marginale != dissipation résolue par canal; conserver bilan et réservoirs |
| EM1 | Traces, recollement distributionnel | Compatibilité des interfaces, sources de surface et régularité |
| EM2 | Mesures spectrales, projection sur moments | Moments finis != mesure entière; préciser passivité |
| EM3 | Relations de diffusion, composition | Sortie externe définie != état interne unique; éviter singularités non contrôlées |
| MT1 | Formes différentielles, intégration sur chemin | Fermeture locale != exactitude globale; unités et bilan |
| MT2 | Espaces de distributions, transport | Relaxation géométrique != réalisation sous dynamique admissible |
| MT3 | Majorisation, ordre de transformations | Incomparabilité; même famille de travail que T1 mais pas identité physique |
| ME1 | Cotangent tordu, forme magnétique fermée | Symplecticité locale; topologie globale et charge |
| ME2 | Dualité de frontière, Hessienne réduite | Ensemble imposé et stabilité du secteur éliminé |
| ME3 | Formes quadratiques, image modale conjointe | États purs != mélanges; convexification non automatique |
| E1 | Dualité électrique/thermique, réduction de Hessienne | Même outil que ME2, variables d'ensemble distinctes |
| E2 | Forme bilinéaire de transport symétrique/antisymétrique | Dissipation ne fixe pas partie antisymétrique; Onsager-Casimir sous hypothèses |
| E3 | Ports typés, interconnexion | Bilan global != partition locale; flux de même type seulement |
| T7.1 (+ A triple et A compatibilité) | Relations, jointure, fermeture; Helly sous convexité | Projections compatibles != témoin global; A ci-dessous traite l'interface quotiente |
| T7.2 | Catégorie de chemins avec préparation persistante | Composition seulement sur interfaces et ressources compatibles |
| T7.3 | Quotient comportemental | Préciser famille d'expériences; congruence non automatique sous nouvelle interface |
| T7.4 | Germes et crochets de champs | Groupe local réversible != processus matériel réalisable |
| T7.5 | Hypergraphe des mécanismes suffisants | Monotonie d'activation optionnelle indispensable |
| B triple | Stabilisateurs d'interconnexion | Symétrie de chaque port != symétrie du composé |
| C triple | D(C)=C⊕C° et projection | Rang constant requis dans la classe étudiée; limite singulière B ci-dessous |
| B compatibilité | Transport par bijections, holonomie | Réversibilité des morphismes; non applicable directement à dissipation |
| Cycle | Interconnexion linéaire et invariant de produit | Stabilité dynamique locale != globale; différente de la stabilité statique C |

## 2. Composition A : géométrie combinatoire des interfaces et quotients de compatibilité
Origine : T7.1, T7.2, T7.3, M2, EM1, EM2, T1/MT3. Démarche Shannon + Maxwell + Poincaré + Bohr : abstraire, composer, challenger l'unicité de l'abstraction, reconstruire. Pas de métrique imposée.

Soit X fini non vide, interface de préparation/état partagé, et F famille de sous-ensembles de X (conditions d'admissibilité). Une partition P définit q:X→P. Pour toute sous-famille G de F, la composition concrète est l'intersection des A∈G. La composition sur le quotient est l'intersection des q(A). Convention pour G vide : X ou P. Toujours q(∩G)⊆∩q(G), par existence d'un témoin commun. La réciproque nécessite que les témoins dans une même fibre puissent être choisis simultanément.

**Proposition A1 (exactitude booléenne).** Une partition préserve pour toutes les sous-familles G l'existence d'un témoin si et seulement si toute G dont l'intersection est vide possède, pour chaque bloc B, au moins un A de G tel que A∩B=∅.
Preuve : l'intersection des images est non vide exactement lorsqu'il existe B rencontrant chaque A. Pour les G compatibles, l'inclusion assure la préservation. Plus fortement, l'égalité de l'image de l'intersection et de l'intersection des images équivaut à l'existence d'un témoin commun dans CHAQUE bloc qui rencontre toutes les conditions. Ne pas confondre ces deux notions.

**Proposition A2 (non-unicité de la réduction maximale).** Les partitions préservant l'existence de témoins sont fermées par raffinement, mais n'admettent pas nécessairement de plus grossière partition exacte. En effet, X={a,b,c}, F={{a},{b}}. Les partitions {{a,c},{b}} et {{a},{b,c}} sont exactes et incomparables. Toute partition plus grossière que les deux doit identifier les trois points, rendant la composition de {a} et {b} artificiellement possible. Réfutation de l'hypothèse d'un quotient maximal canonique pour ce contrat. L'exemple est indépendant de toute dynamique.

**Proposition A3 (contrat renforcé canonique).** Si on exige de préserver pour chaque A la compatibilité avec tous les tests singleton extérieurs, alors les points de chaque bloc doivent avoir la même signature (1_{x∈A})_{A∈F}. Réciproquement cette partition rend chaque A saturé et préserve exactement toutes les intersections, y compris avec un sous-ensemble extérieur arbitraire C (une seule condition extérieure, appliquée avec les A). Preuve : si x∈A, y∉A partagent un bloc, le test {y} crée un faux témoin. Si A est saturé, tout témoin de C dans un bloc admissible satisfait A. La partition des signatures est donc l'unique plus grossière pour CE contrat, qui n'exige pas de préserver les intersections entre deux tests extérieurs arbitraires.

Interprétation : une abstraction minimale peut dépendre des contextes autorisés, même avant toute notion de coût. Le modèle de trois préparations est abstrait; aucune prétention que des états physiques particuliers manifestent exactement cette famille. Toute autre interface matérielle doit être modélisée explicitement. Exhaustivité sur X à trois points : 128 familles de sous-ensembles non vides (y compris famille vide), cinq partitions, toutes sous-familles; 10935 tests booléens, 2121 désaccords, 12 familles sans plus grossière partition exacte. Voir programme ci-dessous. Généralité des preuves indépendante de cette énumération.
Antériorités : jointures et dépendances relationnelles (https://www.vldb.org/conf/1984/P063.PDF), Giacobazzi/Ranzato/Scozzari, Making Abstract Interpretations Complete, JACM 47 (2000) 361–416, DOI 10.1145/333979.333989, https://profs.sci.univr.it/~giaco/abstracts/jacm.abstract.html ; contexte de Willems et Rutten déjà dans 06. Résultat interne exact, apparenté à la complétude de l'abstraction; aucune originalité mondiale affirmée. Le critère et témoin rendent plus précis le choix de quotient (booléen vs fibre par fibre vs contexte universel), sans prétendre dépasser ces théories.

## 3. Composition B : géométrie stratifiée des contraintes et limite de régularisation
Origine : M3, C triple, EM3, MT2. Einstein + Planck + Riemann + Faraday : changer de représentation, exploiter singularité, régulariser, renverser l'ordre des limites. Espace euclidien R² après normalisation des coordonnées, deux contraintes linéaires A_e x=0 avec A_e=[[1,0],[1,e]]. C_e=ker A_e. Pour e≠0, C_e={0}; pour e=0, C_0=axe vertical. Les projections dures sont donc discontinues.

Introduisons une famille d'opérateurs réguliers R_{λ,e}=(I+λ A_e^T A_e)^(-1), λ>0. Cet opérateur donne l'unique minimiseur de ||x-v||²+λ||A_e x||². Il est symétrique défini positif, contraction, et tend pour e fixé vers la projection sur C_e lorsque λ→∞. Preuve par diagonalisation de A_e^T A_e ; chaque valeur propre s≥0 reçoit le facteur 1/(1+λs). Il ne s'agit pas d'une nouvelle grandeur physique ; λ est un poids de pénalisation mathématique, pas une raideur matérielle sans modèle et unités.

**Proposition B1.** Les limites ne commutent pas : lim_{e→0} lim_{λ→∞} R=0, tandis que lim_{λ→∞} lim_{e→0} R=diag(0,1). Plus richement, si e→0, λ→∞ et λe²→c∈[0,∞), alors R→diag(0,1/(1+c/2)). Pour λe²→∞ le résultat est 0.
Preuve : matrice à inverser [[1+2λ,λe],[λe,1+λe²]], déterminant 1+2λ+λe²+λ²e². Composante 22 inverse = (1+2λ)/det = 1/[1+λe²(1+λ)/(1+2λ)], d'où la formule. Composante 11 ≤1/(1+λ) et composante hors diagonale tend vers 0 par positivité et Cauchy-Schwarz. Pour e=0 calcul direct.
Le spectre limite inclut tout facteur de 0 à 1 sur la direction singulière. Il ne décrit pas une projection orthogonale sauf aux extrémités ; la régularisation ne se réduit pas à une géométrie dure choisie à la fin. Cela enrichit la carte de 06 au-delà du seul saut de rang. Tests numériques sur e=10^-4, λ=c/e², c=0.01,0.1,1,10,100.

Limites et contre-épreuves : si le rang est constant et les valeurs singulières positives uniformément séparées de zéro, la convergence vers la projection est uniforme (facteur résiduel ≤1/(1+λs_min)). Il n'y a pas de singularité analogue dans ce régime. Le modèle dépend de la pénalité et de la métrique retenues; une relation de Dirac idéale n'est pas identifiée à l'opérateur régularisé et aucun dispositif passif réel n'est certifié. Antériorité : Tikhonov et calcul spectral des problèmes inverses, Hansen & O'Leary, The Use of the L-Curve in the Regularization of Discrete Ill-Posed Problems (1993), https://www.sci.utah.edu/~wolters/LiteraturZurVorlesung/Literatur/D%3A_InverseProblem/B%3A_CurrentDensityReconstructions/B%3A_HansenOLeary_Lcurve_SIAMSISC_1993.pdf . Construction classique dans son mécanisme, preuve explicite et rapprochement de travail; recherche bibliographique non exhaustive.

## 4. Composition C : géométrie des stabilités locales et compatibilité ternaire
Origine : ME2, E1, T2, ME3, B triple, Cycle. Gibbs + Noether + Maxwell + Onsager : reconstruire une forme quadratique, composer les blocs, examiner les invariants de changement de signe et le passage des paires au triple. Modèle statique local, distinct du cycle dynamique de 06.

Soit une forme quadratique normalisée sur trois perturbations indépendantes, H=[[1,a,b],[a,1,c],[b,c,1]]. Les variables sont des coordonnées normalisées et H est supposée être une Hessienne de potentiel approprié à l'ensemble et aux conditions aux limites retenus. Ne pas identifier automatiquement cette Hessienne à une énergie physique totale quelconque. Bornes |a|,|b|,|c|<1 assurent la positivité de chaque sous-bloc de deux variables. La positivité globale demande plus.

**Proposition C1.** Pour |a|,|b|<1, H est définie positive exactement si
(c-ab)^2 < (1-a²)(1-b²).
Preuve : éliminer la première coordonnée par complément de Schur; il reste [[1-a²,c-ab],[c-ab,1-b²]], positif exactement sous cette condition. Équivalent à det H=1+2abc-a²-b²-c²>0 dans ce régime. À l'égalité elle est semi-définie positive, ce qui n'établit pas à lui seul un minimum strict d'un potentiel non quadratique. Le produit abc est invariant par changement de signe de chacune des trois coordonnées. Les signes individuels ne le sont pas.
Témoin : |a|=|b|=|c|=3/4. Tous les sous-blocs binaires ont les mêmes valeurs propres 1/4 et 7/4. Pour a=b=c=3/4, valeurs propres globales 1/4,1/4,5/2. Pour a=b=3/4 et c=-3/4, valeurs propres -1/2,7/4,7/4. La stabilité locale de chaque paire et ses valeurs spectrales ne suffisent pas à la stabilité triple. Pour a=b=3/4, la condition exacte est 1/8<c<1. Vérification de l'identité de déterminant sur 6859 triplets rationnels à pas 0,1 dans [-0,9;0,9], via arithmétique flottante à tolérance 1e-12 : aucun écart.
Cette structure est le domaine ouvert des Hessiennes normalisées positives à trois coordonnées (elliptope intérieur), pas une loi universelle de stabilité des objets hybrides. Les Hessiennes existent mathématiquement comme celles du potentiel quadratique 1/2 xᵀHx. La réalisation mécanique-thermodynamique-électromagnétique concrète et ses contraintes thermodynamiques ne sont pas établies. Ne pas confondre stabilité statique énergétique dans cet ensemble avec stabilité dynamique, ni réduction par minimisation avec un simple oubli de coordonnées. Antériorité : complément de Schur et théorème d'inertie de E. V. Haynsworth (1968), DOI 10.1016/0024-3795(68)90050-5, https://portal.mardi4nfdi.de/wiki/Determination_of_the_inertia_of_a_partitioned_Hermitian_matrix ; géométrie des matrices de corrélation. Résultat classique, utile pour la confrontation.

## 5. Confrontation et décision
A : structure de partitions exactes, ordre par raffinement; contexte d'observation modifie le quotient admissible. B : famille d'opérateurs SPD et espaces stratifiés de contraintes; des limites d'idéalisation ne commutent pas. C : région de formes quadratiques stables et action de symétrie; données spectrales locales insuffisantes. Ne PAS fusionner ces trois objets : leurs opérations et notions de compatibilité diffèrent. Un lien méthodologique, non une équivalence : la réduction, l'idéalisation ou la composition peuvent perdre une propriété globale. Le résultat A2 est un témoin combinatoire exact, B1 une famille de limites, C1 une frontière classique exacte; trois types distincts.

| Construction | Validité | Originalité internationale | Portée/robustesse | Décision |
|---|---|---|---|---|
| A | Preuves ensemblistes générales, énumération finie | Non établie, proches abstraction complète/jointures | Toute interface ensembliste pour contrat A1; contre-exemple A2 minimal à trois points (à deux points ordre des partitions total) | Conserver pour maturation; distinguer contrats |
| B | Algèbre exacte, contrôles numériques | Mécanisme classique | Famille d'interfaces linéaires; dépend de métrique/pénalité | Conserver comme modèle de stratification régularisée |
| C | Schur exact, contrôle numérique | Classique | Hessiennes positives à trois coordonnées, pas stabilité physique universelle | Conserver comme structure de compatibilité statique |

Monde avant : jointures, abstraction, régularisation spectrale, compléments de Schur connus. Après : portefeuille de structures enrichi, critères explicites, distinctions qui évitent des compositions erronées, exemples reproductibles. Sans le présent travail, aucune loi physique internationale démontrée ne serait perdue; le programme perdrait ces articulations et contre-exemples explicites. Fécondité potentielle : comparer les représentations selon les contextes, considérer géométrie régularisée plutôt que seulement rang, distinguer composition de spectres et composition de formes. Aucun résultat n'est attribué à l'agencité. Pas de qualification expérimentale, d'exhaustivité bibliographique ni de revalidation indépendante de chaque candidat de 06. Coût calculatoire faible; aucune dépense, aucun matériel. Les 25 unités restent distinctes; trois compositions supplémentaires sont des approfondissements, non trois théories indépendantes. Les autres familles (transport, holonomie, canaux dissipatifs) sont conservées; leur composition analytique détaillée reste à approfondir.

## 6. Reproductibilité
Le script JavaScript suivant a été exécuté dans un environnement JS isolé. Pour reproduction locale, enregistrer le bloc dans verify.js et exécuter node verify.js. Les énumérations testent les cas discrets/finitude et les identités numériques, pas les preuves générales.

```javascript
console.log(JSON.stringify((function(){

const subsets=n=>Array.from({length:1<<n},(_,i)=>i);
function partitions(n){let p=[];function f(i,blocks){if(i===n){p.push(blocks);return} for(let j=0;j<blocks.length;j++){let q=[...blocks];q[j]|=1<<i;f(i+1,q)}f(i+1,[...blocks,1<<i])}f(0,[]);return p}
const P=partitions(3),F=subsets(7);let checks=0,fail=0,noGreatest=0,examples=[];
function image(s,p){return p.reduce((a,B,i)=>a|((s&B)?1<<i:0),0)}
function refines(p,q){return p.every(B=>q.some(C=>(B&C)===B))}
for(const family of F){let A=[1,2,3,4,5,6,7].filter((_,i)=>family&(1<<i));let exact=P.filter(p=>{let ok=true;for(const s of subsets(A.length)){let T=A.filter((_,i)=>s&(1<<i));let concrete=T.reduce((a,B)=>a&B,7),abstract=T.reduce((a,B)=>a&image(B,p),(1<<p.length)-1);checks++;if(Boolean(concrete)!==Boolean(abstract)){ok=false;fail++}}return ok});if(!exact.some(q=>exact.every(p=>refines(p,q)))){noGreatest++;if(examples.length<3)examples.push({A,exact})}}
const limits=[0.01,0.1,1,10,100].map(c=>{let eps=1e-4,l=c/eps**2;let a=1+2*l,d=1+l*eps**2,o=l*eps;let det=a*d-o*o;return {c,y:a/det,expected:1/(1+c/2)}})
let hessianChecks=0,hessianFails=0;for(let i=-9;i<=9;i++)for(let j=-9;j<=9;j++)for(let k=-9;k<=9;k++){let a=i/10,b=j/10,c=k/10,det=1+2*a*b*c-a*a-b*b-c*c,delta=(1-a*a)*(1-b*b)-(c-a*b)**2;hessianChecks++;if(Math.abs(det-delta)>1e-12)hessianFails++}
return {checks,fail,noGreatest,examples,limits,hessianChecks,hessianFails}

})(),null,2));
```

Résultats effectivement obtenus :
```json
{
  "checks": 10935,
  "fail": 2121,
  "noGreatest": 12,
  "examples": [
    {
      "A": [
        1,
        2
      ],
      "exact": [
        [
          5,
          2
        ],
        [
          1,
          6
        ],
        [
          1,
          2,
          4
        ]
      ]
    },
    {
      "A": [
        1,
        2,
        3
      ],
      "exact": [
        [
          5,
          2
        ],
        [
          1,
          6
        ],
        [
          1,
          2,
          4
        ]
      ]
    },
    {
      "A": [
        1,
        4
      ],
      "exact": [
        [
          3,
          4
        ],
        [
          1,
          6
        ],
        [
          1,
          2,
          4
        ]
      ]
    }
  ],
  "limits": [
    {
      "c": 0.01,
      "y": 0.9950248731467055,
      "expected": 0.9950248756218907
    },
    {
      "c": 0.1,
      "y": 0.9523809501133788,
      "expected": 0.9523809523809523
    },
    {
      "c": 1,
      "y": 0.6666666655555555,
      "expected": 0.6666666666666666
    },
    {
      "c": 10,
      "y": 0.16666666659722223,
      "expected": 0.16666666666666666
    },
    {
      "c": 100,
      "y": 0.019607843136293733,
      "expected": 0.0196078431372549
    }
  ],
  "hessianChecks": 6859,
  "hessianFails": 0
}
```
