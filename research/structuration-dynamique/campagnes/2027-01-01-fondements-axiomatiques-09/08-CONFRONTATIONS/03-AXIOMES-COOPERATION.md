# 03 — Contre-expertise croisée des fondements, invariants, rôles et coopération

Campagne 09, AgencityLab. Direction scientifique Ir Gilbert BEMWIZ. Lecture indépendante de `01-REFERENTIEL-AXIOMATIQUE-SCIENTIFIQUE.md`, `02-QUALIFICATION-DES-FONDEMENTS.md`, `06-CONSTRUCTIONS-ISSUES-DES-FONDEMENTS/09-INVARIANTS-ET-ROLES.md` (coordination), et confrontation avec `08-TRANSVERSALE.md`. Vérification directe du texte historique extrait de V1 §8.7, §10.3, annexe G.3–4. Pas de géométrie de l'agencité ni modification historique.

## 1. Verdict sur le théorème historique et les statuts

L'énoncé V1 §8.7, théorème 8.2, juxtapose deux niveaux : une invariance « par toute transformation » puis une exception formulée à propos de la bijectivité de F. Il est faux littéralement (les constantes sont invariantes pour toute application), et le passage de sa preuve d'une collision de deux points à l'absence d'invariant non trivial est faux même si l'on exclut les constantes. Relecture de l'annexe G.3 (p.175) : elle choisit l'effacement *complet*, une application constante. Cette partie de la preuve est correcte sous une hypothèse précise : si la famille étudiée contient une transformation envoyant tout état admissible sur un même état, tout invariant commun est constant. Mais l'annexe passe ensuite à une généralisation à toute transformation non injective, qui ne suit pas. Si l'on ne retient que des transformations physiquement admissibles pour un domaine concret, il faut établir qu'une application constante globale est réellement admissible sur ce domaine; l'effacement logique d'un registre n'est pas nécessairement effacement de l'état physique complet d'un système. Le critère par composantes de 09-A1 résout exactement le problème dans la classe finie, et montre que l'application constante n'est qu'une condition suffisante. Le cycle bijectif transitif n'a également que des invariants constants. Ne pas opposer une conservation matérielle (énergie/charge sous contrat) à cette preuve sur un modèle réduit.

Annexe G.4 : le résultat d'impossibilité général de reconstruction de l'interne à partir de l'effectif est défendable par des systèmes indiscernables sous observation (campagnes précédentes), mais la preuve historique fournie glisse d'une coïncidence de position à un instant vers une même trajectoire passée entière. Cette seule coïncidence ne démontre pas l'identité sur tout historique. Réserve à ajouter, et non rejet de tout le lemme : un contremodèle suffisant doit conserver tout le passé observé (et les sollicitations autorisées) tout en différant par des états internes; le témoin 09 de deux mécanismes inactifs jusqu'à une sollicitation future le permet sous contrat.

Les qualifications FA01–32 sont globalement cohérentes si l'on respecte leur classification D/V/E/H/C plutôt que leur conférer le statut d'axiomes naturels. FA07 (naturel/artificiel/hybride) est distinct de FA16 (interne/externe/couplé) : provenance de construction n'est pas provenance d'intervention. FA17/18/19 sont distincts : propriété contrefactuelle, possibilité de la transformer, restrictions de réalisation. FA22 n'est pas conséquence de FA23 ni contradictoire : le second suppose un état complet et l'unicité. FA21 ne donne pas invariance sous déplacement de frontière. Les rôles FA08–13 ne sont pas une partition d'atomes et FA11 fonctionnelle n'est pas l'ensemble des possibles. FA12 (cause) ne peut pas se réduire à une différence instantanée de Ieff; FA26 causal et FA27 épistémique demeurent séparés. Les deux constructions effectivement employées sont des choix de langage locaux, pas des conséquences imposées par ces principes seuls.

A1–A6 : A1 relation admissible, A2 description partielle, A3 composition conditionnelle, A4 mesure additive sur supports, A5 primitives probabilistes, A6 régularité sont bien distingués. **Réserve sur A3** : accord des interfaces et unités suffit à définir une composition relationnelle abstraite, mais non à déclarer un processus matériel à horizon/budget fixe. Il faut conserver les états/histoires intermédiaires, ressources persistantes, concaténation temporelle et conditions de réalisation. Une identité de relation n'est pas une opération matérielle gratuite. Deux relations dont chaque transition prend 1 unité de temps peuvent être concaténées en horizon 2 mais pas sous horizon initial 1, même si elles ont mêmes unités et interfaces. Pour A2 une observation partielle (undefined) demande une convention : le 09-A1 suppose explicitement π totale sur C et surjective sur son image; aucune identification des états « non observés » automatiquement. A4 n'est utilisable pour coûts avec termes croisés qu'après une décomposition physique justifiée, même si l'on dispose d'une matrice d'incidence formelle. Ces deux réserves sont déjà largement anticipées dans les textes, à garder dans tout usage.

## 2. Algèbre d'invariants : contrôle de preuve et nouvelle confrontation au support d'intervention

Preuve 09-A1 correcte : l'égalité imposée sur les transitions orientées entraîne l'égalité symétrique sur les valeurs, mais non la réversibilité matérielle des transitions. Une affectation par composante faible est exactement un invariant, avec algèbre isomorphe à un produit réel. Ajouter les arêtes de fibres observées impose exactement la factorisation. La matrice d'incidence, avec différences des valeurs, satisfait xᵀDᵀWDx=Σ poids×différence²; poids >0 donnent le noyau attendu. Une arête de poids nul ne doit pas être comptée dans cette preuve. Les invariants se tirent en arrière le long d'une application qui transporte les transitions, mais descente et visibilité requièrent d'autres hypothèses.

L'ordre des supports d'intervention permet une confrontation nouvelle : pour J, soit R_J l'ensemble des transitions physiquement autorisées utilisant des canaux dans J, sous contrat constant (état/horizon/ressources). Un invariant commun de R_J peut **certifier une impossibilité** de transformation exclusivement dans J si la cible a une valeur différente de celle du départ pour cet invariant. Par composition, chaque chemin admissible dans R_J préserve aussi la valeur. Plus formellement, si la relation cible T(h) de configurations satisfaisant D est disjointe de la composante faible G_RJ(h), aucune trajectoire interne ne l'atteint. Si l'invariant est visible, l'observation donnée peut suffire à justifier ce refus; sinon il faut d'autres données. Ce certificat est une condition nécessaire, pas une réciproque.

**Contremodèle minimal au diagnostic inverse.** Configurations 0,1,2. Transitions internes 1→0 et 1→2, transition externe autorisée 0→1. Cible : aller de 0 à 2, budget autorisant deux étapes, aucune autre transition. Le graphe faible interne est connexe : tous ses invariants réels sont constants, donc aucun invariant interne ne sépare 0/2. Pourtant aucune intervention interne depuis 0 ne permet la cible. Le seul chemin utilise externe, puis interne; une coopération des canaux est nécessaire. Ainsi l'absence d'invariant séparateur ne certifie ni atteinte ni autonomie. Même l'ajout des informations observées ne crée pas des chemins. Dans le cas où R_J est symétrique et les concaténations permises sous les ressources/horizons annoncés, la connexité est suffisante pour l'atteignabilité par chaîne; sans réciprocité ou budget extensible, ce n'est plus vrai.

**Contremodèle à l'invariance visible** : internes 0↔1, état 2 isolé, observation π(0)=π(2) et π(1) distincte. Une fonction constante sur {0,1} et différente sur {2} certifie l'interdiction d'atteindre 2 par l'interne. L'observation fusionne justement les composantes et rend l'algèbre visible constante; elle peut donc effacer un certificat d'impossibilité sans changer les interventions réelles. Ce résultat concrétise FA22 et distingue la perte d'un certificat observable, la nécessité d'une intervention extérieure et le profil informationnel robuste de 08. Le profil robuste dépend en plus de l'identité exacte des protocoles réussis dans plusieurs contextes. Même l'algèbre interne complète ne contient ni les ensembles S_p ni le choix uniforme de protocole.

Vérification indépendante exhaustive : les 512 relations orientées sur trois configurations (boucles incluses), et les neuf couples ordonnés par relation, soit 4 608 vérifications finies. 3 456 couples atteignables (chemin vide admis), 816 couples non atteignables dans la même composante faible. Script exact en fin; vérification combinatoire et non expérience physique.

## 3. Cône des rôles : validité et extension aux contraintes physiques

09-B1 est valide pour toutes les configurations q dans le cône orthant non négatif, H fixé : le certificat Hᵀ y=1 suffit. Si absent, choisir v dans le noyau non orthogonal à 1, décomposer en parties positives/négatives; l'ajout d'une même configuration strictement positive préserve égalité observée et différence totale. 09-B2 : sans colonne nulle, chaque q_i est borné par un z_j non négatif, la fibre non vide est fermée compacte; le total linéaire atteint ses bornes et prend un intervalle entier par convexité. Les deux certificats duaux LP ont bien les sens d'inégalités écrits et y libre de signe. Une colonne nulle permet un total maximal infini sur cette seule fibre, mais peut être bornée par **d'autres** contraintes physiques, et le minimum peut encore rester fini.

**Extension affine :** la physique impose souvent des relations de constitution au domaine de q. Pour un domaine convexe non vide Q⊆R^n_+, d'espace affine engendré q₀+L, le total ℓ(q)=1ᵀq est identifiable à partir de Hq *pour toutes les configurations dans Q* si et seulement si

    1 ∈ row(H)+L^⊥.

Preuve : si deux q,q' de Q ont même observation, v=q−q'∈L∩ker H; le certificat ci-dessus force 1ᵀv=0. Réciproquement, si un v∈L∩ker H vérifie 1ᵀv≠0, choisir q* dans l'intérieur relatif non vide de Q. Pour t>0 assez petit q*±tv restent dans Q, ont même Hq, et des totaux différents. En dimension finie (L∩ker H)^⊥=L^⊥+row(H), d'où le critère. Une forme de restitution est ℓ(q)=yᵀ Hq + zᵀ q₀ si 1=Hᵀy+z et z∈L^⊥. L'offset q₀ doit être physiquement connu; une contrainte inconnue de l'observateur ne donne pas une méthode calculable. Pour Q non convexe, le critère reste suffisant mais la nécessité ne suit pas; il faut les différences effectives des configurations ayant même Hq.

Témoin : H=[[1,0,1],[0,1,1]], z=(1,1). Sur l'orthant, q=(1,1,0) et q'=(0,0,1) donnent total 2 ou 1. Si une loi constitutive indépendante impose q₂=q₃ (deuxième atome et intersection égaux), q₂=q₃=z₂/2 et le total vaut z₁+z₂/2=3/2. Le critère B1 global échoue dans l'orthant mais le total est déterminé exactement sur le domaine physique sous contrat. L'exemple n'impose aucune relation matérielle universelle. Il justifie pourquoi FA01 et FA03 sont constructifs dans cette extension (la contrainte change le problème inverse). Les chiffres sont rationnels exacts, pas une estimation d'un système matériel.

**Raccord à la conservation :** dans deux frontières, avant/après, les matrices H₀,H₁ et contraintes admissibles peuvent différer. Soient les ensembles de totaux compatibles I₀,I₁ (intervalles fermés dans le cas fibres compactes convexes). I₀∩I₁=∅ réfute la conservation du total sous ces observations et contraintes, sans impliquer une violation d'une loi du réel : une frontière ouverte, un bilan incomplet ou une observation erronée peut expliquer l'écart. Si I₀∩I₁≠∅, il existe des réalisations *séparées* donnant un total commun; cela ne prouve pas l'existence d'une transition admissible entre elles. Exemple les deux observations z=(1,1) ci-dessus admettent [1,2] avant et après, alors que le mécanisme peut autoriser uniquement q=(0,0,1)→q'=(1,1,0) (transformation ouverte avec apport, ou une variable additive non conservée); le seul trajet a 1→2. L'intersection ne suffit pas. Pour conclure sur une transition de conservation il faut le recollement dans la relation admissible, et un certificat d'observation peut n'être qu'une possibilité. La conservation vraie de l'énergie totale d'un système fermé n'est pas contestée.

Antériorité : algèbre de graphes et LP déjà cités par la coordination; l'extension affine relève de la dualité de sous-espaces et de l'intérieur relatif des convexes (Boyd & Vandenberghe, [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/), §2 sur affine/convexe et §5 dualité). Profils d'intervention conditionnelle, Property B, planification sous observation partielle déjà traités dans 08; aucune priorité internationale revendiquée. Le raccord entre ces objets est une qualification interne particulièrement utile, pas une unification physique.

## 4. Non-redondance et décision

09-A : algèbre des grandeurs constantes sur relations et fibres; 09-B : cône (ou image de domaine contraint) d'une quantité additive répartie sur les rôles; 08 : antichaîne des supports et des garanties de transformation sous observation. Aucun équivalent automatique des deux autres. Deux graphes avec mêmes composantes et directions différentes donnent même algèbre mais profils d'atteinte différents. Deux constitutions avec mêmes Hq peuvent avoir totaux et interventions différentes. Deux politiques donnant toutes les mêmes possibilités contextuelles peuvent demander des supports robustes différents selon l'observation. Conserver les trois objets, leurs ordres distincts et les liaisons partielles : un invariant séparateur réfute une réalisation ; un label partagé n'est pas une quantité additive ; une observation affinée sans coût conserve les politiques, mais pas nécessairement si elle change leurs contraintes physiques.

Conclusion : preuves racines validées dans les contrats écrits, avec réserves historiques G.3/G.4, A2/A3 et extension affine d'identification. Les contre-exemples démontrent pourquoi le patrimoine ne doit pas être réduit à une seule géométrie ou à un nouveau descripteur. Aucune loi nouvelle, aucun b, aucune expérience matérielle ni modification des volumes historiques.

## Annexe — vérification indépendante

Code réellement exécuté en Python standard, fractions rationnelles exactes :

```python
from itertools import product
from collections import Counter
import json
n=3
arcs=list(product(range(n),repeat=2))
counts=Counter()
for mask in range(1<<len(arcs)):
    E={e for k,e in enumerate(arcs) if mask & (1<<k)}
    reach={(i,i) for i in range(n)}|E
    weak=reach|{(j,i) for (i,j) in reach}
    for k in range(n):
        for i,j in arcs:
            if (i,k) in reach and (k,j) in reach:reach.add((i,j))
            if (i,k) in weak and (k,j) in weak:weak.add((i,j))
    assert reach <= weak
    for i,j in arcs:
        counts['checks']+=1
        counts['unreachable_same_component']+=((i,j) in weak and (i,j) not in reach)
        counts['reachable']+=((i,j) in reach)
# Exact affine example Hq=(1,1), q_d=q_c, q=(1/2,1/2,1/2) unique
from fractions import Fraction as F
def H(q):return (q[0]+q[2],q[1]+q[2])
q=(F(1,2),F(1,2),F(1,2))
assert H(q)==(1,1) and q[1]==q[2] and sum(q)==F(3,2)
w=(1,1,0);v=(0,0,1)
assert H(w)==H(v)==(1,1) and sum(w)==2 and sum(v)==1
counts['affine_witness_total']='3/2'
print(json.dumps(counts,sort_keys=True))

```

Sortie : `{"affine_witness_total": "3/2", "checks": 4608, "reachable": 3456, "unreachable_same_component": 816}`. 
