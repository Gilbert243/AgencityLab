# Confrontation indépendante E2 × MB × ME2
Direction scientifique Ir Gilbert BEMWIZ — 1er janvier 2027. Comparaison des résultats déjà produits en territoire 6 (rapport blob fbb77796884b33aa2a706633898b448e3da94e52), MB théorème 7 (blob 1cae674e083c6abd094d305ccf63a152ae113700) et ME2 §2.C (blob 4f9b0d38e3e78d9bf322b32a49d9530ed7838a18), relus aux passages correspondants. Aucune géométrie de l'agencité postulée. Deux rapprochements effectivement démontrés, non de simples analogies.

## 1. MB est une résolvante de fermeture passive E2 ; limite et fermeture ne commutent pas

**Objet composé.** En coordonnées normalisées, F et V sont euclidiens finis. Soit L₀:F→F accrétif au sens Sym L₀≥0, sans hypothèse de symétrie. Soit A(t):F→V, A(t)=A₀+tA₁+o(t), t→0⁺, et λ(t)>0, λ(t)t²→γ∈(0,∞). Pour chaque t>0, posons l'application effort–flux

    L(t) = [[L₀, A(t)^*], [−A(t), λ(t)^−1 I_V]].

Sa partie symétrique est diag(Sym L₀,λ⁻¹I_V)≥0 ; le couplage croisé est antisymétrique. La fermeture du port interne J₂=0 impose y=λ A(t)x et donne exactement

    T(t) = L₀+λ A(t)^*A(t).

C'est l'identité de E2 régulier : la réduction du symétrique seul vaut Sym L₀, la correction Δ^* S₂₂ Δ vaut λ A^*A. La résolvante R(t)=(I+T(t))⁻¹ correspond à une condition externe supplémentaire v=x+j en unités normalisées ; dans des unités physiques différentes, il faut une application de Riesz avec coefficients d'impédance appropriés. Le cas L₀=0 est précisément MB théorème 7, désormais réalisé comme objet de composition algébrique passif à ports couplés. λ est une échelle de terminaison interne, pas automatiquement un paramètre de matériau.

**Généralisation exacte du théorème 7.** Écrivons K=ker A₀, H=K^⊥, Q_c la projection sur (im A₀)^⊥, E=Q_c A₁|K. Alors

    R(t) → i_K (I_K + P_K L₀ i_K + γ E^*E)^−1 P_K

en norme d'opérateur, même avec L₀ non symétrique.

Preuve directe (pas une minimisation si L₀ n'est pas symétrique). Pour v fixé, x_t=R(t)v. En multipliant l'équation par x_t,
||x_t||²+⟨x_t,Sym L₀ x_t⟩+λ||A(t)x_t||²=⟨x_t,v⟩. Donc ||x_t||≤||v||, A(t)x_t=O(t), A₀x_t=O(t). Écrire x_t=k_t+h_t avec k_t∈K,h_t∈H ; injectivité de A₀ sur H donne h_t=O(t). Sur toute sous-suite convergente, k_t→k, h_t/t→h, donc A(t)x_t/t→r=A₀h+A₁k. Multiplier l'équation initiale par t : la limite du terme de pénalisation vaut γ A₀^*r, tandis que le reste tend à zéro. Ainsi A₀^*r=0, r=E k. Projeter maintenant l'équation initiale sur K : P_K A(t)^*=t P_K A₁^*+o(t), ce qui donne à la limite
(I_K+P_K L₀ i_K+γ E^*E)k=P_Kv.
Cet opérateur est inversible par son symétrique ≥I_K. Toute sous-suite a donc cette même limite, et la convergence sur une base entraîne la convergence en norme. Le cas H nul est couvert sans correction h.

**Obstruction.** L(t) converge vers L_*=[[L₀,A₀^*],[-A₀,0]], indépendamment de γ. Fermer directement ce dernier opérateur, selon E2 singulière, impose x∈K ; les flux forment L₀x+im A₀^*. La relation limite de la famille fermée avant passage à la limite est pourtant

    R_γ = {(x, j): x∈K, P_K j = P_K L₀x + γ E^*E x}.

Attention : R_γ désigne ici une relation effort–flux, non la résolvante R(t). Pour la preuve de convergence des graphes, prendre une suite de couples bornés (x_t,j_t), poser v_t=x_t+j_t ; la convergence en norme des résolvantes donne la condition limite. Réciproquement pour tout (x,j) de R_γ, choisir v=x+j et x_t=R(t)v, j_t=v−x_t, qui convergent vers le couple. R_γ est maximalement monotone (compression accrétive sur K, plus annulateur K^⊥ comme dans E2). La fermeture de L_* correspond à γ E^*E=0. Les deux opérations ne commutent donc pas si E≠0. On démontre même qu'une seule matrice limite L_* est compatible avec une famille de relations externes distinctes : la pente effective E de MB et le chemin de régularisation sont des données nécessaires. Aucun défaut de conservation n'est introduit.

Témoin MB historique A₀=[[1,0],[1,0]], A₁=[[0,0],[0,1]], E^*E=1/2 sur l'axe vertical. Si L₀=0, fermeture directe : x₁=0, j₂=0 et j₁ libre ; fermeture puis limite : x₁=0, j₂=γx₂/2, j₁ libre. C'est une perte structurelle au port, pas uniquement une valeur propre d'un projecteur. Elle n'affirme pas la réalisation de tout γ en un matériau. Si E=0 ou γ=0 avec les hypothèses de MB, cet excès disparaît. Le cas λt²→∞ doit conserver la réserve sur ordres supérieurs du théorème 7.

**Test numérique exécuté.** 36 combinaisons de matrices rectangulaires (dimensions extérieures 3/5, internes 3/4, rangs de A₀=0/1/2, γ=0,2/1/3), L₀=A^TA+W−W^T non symétrique, graine 1701. Résolution du système bloc mis à l'échelle avec inconnu interne t y ; comparaison de la résolvante et de la forme éliminée. Erreurs maximales de norme pour t=10⁻²,10⁻³,10⁻⁴ : 0,0318225 ; 0,00310309 ; 0,000309411. Pas une preuve numérique du passage à la limite ; la preuve est ci-dessus.

**Antériorité.** Pennanen/Rockafellar/Théra, [Graphical convergence of sums of monotone mappings](https://sites.math.washington.edu/~rtr/papers/rtr181-GraphConvergence.pdf), théorème 3.2 et intro consultés : convergence des relations maximales monotones et résolvantes est classique (Attouch), comme les pénalités d'interface. Baez/Fong (2018) et Stewart (2006) sont antériorités MB déjà documentées, pas de nouvelle relecture intégrale ici. La composition spécifique, son extension accrétive et son obstruction sont exactes, mais l'originalité internationale n'est pas établie. Le gain immédiat est de rendre explicite la nature de la limite et les données à préserver dans une réduction.

## 2. E2 × ME2 : conserver le critère de stabilité, réfuter le mode réel sous résistance antisymétrique

Prenons le modèle ME2.C : P q̈+D q̇+K q+C Q=0, R Q̇+NQ+C^Tq=0, P,D,N SPD, K symétrique. L'extension E2 envisage R=S+J avec S SPD, J antisymétrique. Ce choix exige que R soit bien une impedance reliant une vitesse de charge et un effort conjugué dans un modèle physique ; un coefficient Onsager générique ne peut pas être substitué avec la même unité sans construction. Nous étudions la classe algébrique accrétive ainsi obtenue.

L'énergie E=½ q̇^T P q̇+½(q,Q)^T [[K,C],[C^T,N]](q,Q) vérifie Ė=−q̇^TDq̇−Q̇^T S Q̇≤0. La partie J n'apparaît pas dans le bilan. On conserve la preuve de stabilité asymptotique lorsque K−CN⁻¹ C^T>0 (coercivité et LaSalle, comme ME2), sans faire de R une Hessienne symétrique. Si le Schur est singulier, il existe un mode d'équilibre non unique. Si le Schur a une valeur négative **et est non singulier** (hypothèse ajoutée), H_stockage est non singulière et indéfinie. Il existe une condition initiale d'énergie négative qui ne peut converger vers 0 puisque l'énergie est décroissante. Aucun mode de l'axe imaginaire n'est possible : pour un mode de croissance s, l'identité hermitienne du bilan donne 2 Re(s) E_complexe=−q̇* Dq̇−Q̇* S Q̇. Si Re(s)=0, les deux vitesses s'annulent ; pour s≠0 cela force q=Q=0, contradiction. Pour s=0, la non-singularité de H_stockage exclut un mode non trivial. Donc au moins une valeur propre a Re(s)>0.

**Contre-exemple décisif au transfert du résultat plus fort de ME2.** Ce qui cesse d'être vrai sans symétrie de R est l'existence assurée d'un mode **réel** croissant. Choisissons q,Q∈R², P=D=N=K=I₂, C=2I₂, R=I₂+kJ₀, avec J₀=[[0,−1],[1,0]], k>0. La rigidité de Schur vaut −3I₂. Si s>0 est réel, l'élimination de Q conduit à

    S(s)=(s²+s+1)I₂−4[(1+s)I₂+ksJ₀]⁻¹ = a(s)I₂+d(s)J₀,

où d(s)=4ks/[(1+s)²+k²s²]>0. Son déterminant a(s)²+d(s)² est strictement positif. Aucun s réel strictement positif ne peut être un mode, bien que l'instabilité spectrale soit démontrée ci-dessus. Le Schur statique ne suffit donc pas à prédire **la nature** de l'instabilité après composition de terminaisons non symétriques. Numériquement k=1 donne la paire croissante 0,65217220±0,20971191i ; k=0,0,5,1,2,10 ont été testés, les quatre valeurs positives de k sans mode réel croissant et avec un mode de partie réelle positive. Cela ne réfute pas ME2 dans son contrat R symétrique positif, et ne prétend pas établir le cas H_stockage singulier indéfini. Aucun contrôleur ni circuit réel qualifié.

**Antériorité et arrêt.** Bloch/Krishnaprasad/Marsden/Ratiu, [Dissipation Induced Instabilities](https://ems.press/journals/aihpc/articles/4077230), 1994, DOI 10.1016/S0294-1449(16)30196-2, résumé primaire consulté : passage de l'énergie indéfinie aux instabilités spectrales avec dissipation relève d'une littérature mature. Le contre-exemple est une illustration exacte de la frontière précise du théorème ME2, et non une revendication de nouveauté scientifique. L'intérêt de la composition est la distinction entre statut de stabilité et géométrie spectrale, que la seule rigidité réduite ne contient pas. 

**Décision.** Prioriser le premier rapprochement, qui relie effectivement une correction dissipative, une limite singulière et un graphe de ports sans les identifier universellement. Le second établit le domaine de validité de la conclusion ME2. Les deux ont un intérêt de qualification interne, pas de nouvelle loi. Reproductibilité : Python 3 avec NumPy 2.3.5, `python verify.py > resultats.json`. Aucune expérience matérielle, aucune priorité revendiquée, lettre b réservée.
