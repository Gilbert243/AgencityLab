# Référentiel mathématique vérifié
Source principale : [qualification 33847a6](https://github.com/Gilbert243/AgencityLab/tree/33847a6f231605d2244bc24c24c1241f7630b5f4/research/systems-hybrids/requalification-phenomenes-fondamentaux/recherche-contributions-originales/qualification-m-slab/), documents 02, 03, 05 et 07. Relus sur la version consolidée 5e9534d; la preuve est contrôlée analytiquement, distinctement des vérifications historiques.

## Contrat, signification et preuve
T≥1, N=2T, un algorithme uniforme à une passe, famille et horizon connus, histoire s∈{0,1}^T et indice final i inconnus. Toutes les instances, préfixes compris, sont réalisables ; seule une sortie finale quelconque est exigée. Pas de relecture gratuite. Comptabiliser tous les états persistants, dont paramètres, cache, historique relisible et supports reconfigurés; les constantes publiques n'encodent pas s.

Points p_k=(k,k²). Pour j : a_j=2j−1, c_j=2j, m_j=(a_j+c_j)/2 et σ_j=(-1)^{s_j}. Q_j(x,y)=y−(a_j+c_j)x+a_jc_j. F_j=4Q_j−4σ_j(x−m_j)−1. Le point choisi p_{a_j+s_j} donne F_j=1, son opposé −3. Hors paire, Q_j(p_k)=(k−m_j)²−1/4 ; |k−m_j|≥3/2 et Q−|k−m_j|≥1/2 donc F≥1. Chaque histoire conserve les T points sélectionnés.

M=40N²+4N+4. La contrainte de tolérance un |2F_j/M−1|≤1 équivaut à 0≤F_j≤M. Dans B=[0,N]×[0,N²], |Q|≤2N² et |F|≤8N²+4N+1<M, donc elle équivaut à F≥0 seulement dans B. Hors de B seule l'implication est nécessaire. Le suffixe |8Q_i|≤1 conserve le point choisi, et toute solution vérifie Q_i≤1/8, Q_i≥σ_i(x−m_i)+1/4; donc σ_i(x−m_i)≤−1/8. Les deux bits imposent des demi-plans disjoints globalement. Deux histoires distinctes ayant même état après le préfixe reçoivent le même suffixe au premier indice de différence; sortie commune impossible.

Il faut 2^T états, soit M_total(T)≥T bits. Grille G={1,…,N}×{1,…,N²}, |G|=8T³, témoin codable en O(log T) bits. Sous alphabet paramètre fini G et mémoire auxiliaire à capacité fixe, M_aux≥max(0,ceil(T−log₂(8T³))). Ce n'est pas une borne en nombre de scalaires réels ni un résultat de précision fixe. Toutes les contraintes rationnelles sont représentables en O(log T) bits.

## Randomisation
S uniforme, J uniforme indépendant et R coins publics indépendants. Z état persistant ; une sortie valide décode S_J. Même succès moyen ≥1−δ suffit. Estimateur bayésien de chaque bit à partir de Z,R; sous-additivité et Fano binaire puis concavité : H(S|Z,R)≤Σ h₂(e_i)≤T h₂(δ), δ<1/2. I(S;Z|R)≥T[1−h₂(δ)]. H(Z|R)≤M pour capacité fixe ou code préfixe à longueur moyenne M. Longueur maximale observable librement : log₂(2^{M+1}−1)≥T[1−h₂δ], pas la constante fixe sans correction. Longueur moyenne non préfixe μ : H≤μ+log₂(e(μ+1)). Pour paramètre G, retrancher log₂|G| de la borne totale (arrondir si entier).

## Variantes et frontières
Normaliser u=x/N, v=y/N²; double suffixe |2(1±8Q_i)/L−1|≤1, L=64N²+16. T+2 contraintes, normes <1, labels bornés, précision O(log T). Les normales ne sont pas toutes unitaires. Variante dyadique N puissance de deux ≥2T, M=L=128N²; seuils recalculés, pas identiques par définition.

Relaxation uniforme 1+η : initial F≥−ηM/2. Suffixe simple impose σ_i(x−m_i)≤−1/8+η(M+1)/8 ; double impose ≤−1/8+η(2M+L)/16. Frontières exactes pour cette famille η₁=1/(M+1), η₂=2/(2M+L), continus, et η_G=6/M sur grille. Sous seuil séparation; au seuil, x=m_i, y=(a_i²+c_i²)/2+q, q=(1+η₁)/8 ou (1+η₂L/2)/8. F_i=4q−1=−ηM/2, toutes autres satisfaites par affinité et déplacement vertical positif, point dans boîte. Sur grille Q_i entier : sous 6/M, suffixe impose Q_i=0; |x−m_i|≥1/2 rend un signe impossible. À 6/M, extrémité fixe suffit. Avant requête, témoin indépendant possible au seuil sur famille. État O(log T), seuils Θ(T⁻²) pour constantes historiques. Il ne s'agit pas d'une transition universelle.

## Tableau de limites
| Contrat modifié | Effet démontré ou borne |
|---|---|
| Indice final connu avant lecture | Un bit historique pertinent suffit sur cette famille |
| Relecture sélective/seconde passe | Récupération du bit ; coût d'accès/archives distinct |
| Une ancienne violation tolérée | Séparation neutralisée sur la construction |
| Relaxation au seuil | Témoin indépendant de s, pas de loi universelle |
| Précision fixe ou alphabet fini | Plafond du domaine ; pas de croissance illimitée |
| Dimension 1 / boîtes alignées | Projections réalisables sous promesse, pas la même séparation |
| Temps de calcul illimité sans accès à l'histoire | Ne restitue pas l'information absente |
| Support physique, énergie | Aucune mesure ni borne énergétique |

Les preuves détaillées historiques sont référencées, non dupliquées. Aucune nouvelle découverte annoncée. Réserver b à l'agencité.
