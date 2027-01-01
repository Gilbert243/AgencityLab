# C/F — Architecture de l'effectif couplé : critère de projection et terme constitutif mixte
Direction scientifique : Ir Gilbert BEMWIZ. Campagne 13. Statut : synthèse conditionnelle, deux résultats démontrés et vérifiés, sans revendication de nouvelle loi physique. Aucune modification du formalisme historique de b.

## 1. Question et acquis

La campagne 10 fournit sept architectures physiques distinctes (T01–T07), la 11 sépare articulation A, recollement G, géométrie B, capacités C, réponses D, ressources E et mesure F, et la 12 examine les coûts, corrélations, contraintes de relaxation et cycles. Il ne faut ni remplacer cette diversité par le produit cartésien des trois manifestations, ni recopier la construction de recollement G comme nouvelle découverte. La présente tranche cherche *ce que le raccordement change* et *les conditions de récupération d'un territoire à partir d'une architecture plus riche*.

Distinguer deux niveaux :
- articulation causale/configurante d'un support et possibilité d'exercer une structuration. Les rôles Is, Iint, Ipot et Icaus sont des rôles d'information contextualisés ; ce ne sont ni des forces supplémentaires, ni des variables indépendantes a priori ;
- effectif : l'ensemble des processus physiques conjointement admissibles, dont une histoire réalisée peut donner Ieff mécanique, thermodynamique, électromagnétique et autres observations. Une projection, même calculée à chaque instant, peut oublier des contraintes nécessaires à la continuation. La densité agencitique historique n'est pas identifiée à cet ensemble.

## 2. Architecture non-produit, composition à interfaces déclarées

Pour un contrat physique K (constitution, frontière, préparation, échelles, ressources, horloge, conditions initiales), écrire pour chaque composant i un espace de traces typé X_i et une relation de comportements admissibles R_i(K_i) ⊂ X_i. Une trace peut contenir état, jets dérivés si la régularité le permet, variables internes, ports, et résultats d'interventions. Ne pas imposer une fonction de transition déterministe, convexité, conservation, dimension finie, ni même une trajectoire différentiable hors de son domaine.

Pour un ensemble de composants :

    R_eff(K) = { (x_i) ∈ ∏ R_i(K_i) :
                     H((trace_port_i)) est satisfaite,
                     prép. et contraintes d'interface sont compatibles,
                     contraintes communes de ressources satisfaites }.

C'est une jointure/fibre de relations, non le produit libre. H contient des équations, inégalités ou relations d'interface physiquement attestées. Elle peut inclure la continuité du déplacement, de flux, des conditions de frontière ou des transitions de modes, et les bilans pertinents quand les mécanismes les imposent. La composition d'un sous-système n'est licite que si l'interface pertinente reste disponible : le port omis n'est pas automatiquement déconnecté. Associer une horloge commune ou une correspondance temporelle déclarée. L'élimination existentielle de variables privées n'autorise pas à substituer une solution sous une préparation différente.

Lorsque deux raccordements portent sur deux ensembles de variables internes, que les traces partagées et ressources globales sont conservées jusqu'au bon niveau, l'associativité est l'identité logique d'élimination existentielle sur les mêmes contraintes : ∃u ∃v F ⇔ ∃(u,v)F. Ne pas remplacer une relation par ses deux projections avant une étape qui a besoin de leur dépendance. Un optimum local n'est pas substituable à une relation admissible. Une sortie globale admissible n'affirme ni unicité du relèvement ni existence d'une politique causale qui le réalise avec l'information accessible.

**Cas particulier puissance/Dirac.** Lorsque les flux f et efforts e sont conjugués, avec convention de puissance entrant dans un sous-système p=e·f, une interface idéale de même type lie e₁=e₂, f₁+f₂=0. Transformer les unités et orientations des ports par des applications préservant leur dualité. Échange réversible entre domaines différents exige une loi de transduction explicite, pas une identification de grandeurs de dimensions différentes. Une structure de Dirac linéaire est isotrope maximale pour la forme symétrique ⟨(f,e),(f',e')⟩=e·f'+e'·f ; elle implique p=0 pour l'interconnexion seule. La composition des structures de Dirac est un résultat classique qualifié par Cervera et al. 2007, pas nouveauté ici ; en dimension variable il faut établir régularité et nature de la relation. Ne pas confondre Dirac (forme de puissance) et relation lagrangienne symplectique des réseaux linéaires passifs, ni une équation d'état et une structure de Dirac.

Si chaque sous-système a stockage U_i avec dU_i/dt ≤ somme des puissances entrantes moins ses pertes explicites, alors la somme des inégalités annule les ports internes conservatifs ; on obtient le bilan externe pour ΣU_i si tous les stockages ont été assignés **exactement une fois**, notamment stockage de couplage. Démonstration : substitution ponctuelle e₁·f₁+e₂·f₂=0 et sommation, puis intégration sur l'intervalle admissible. Cette conservation ne détermine pas les trajectoires, leurs coûts d'actionnement, l'admissibilité d'un état après transformation, ni les variables d'information. La conduction thermique directe produit de l'entropie (relation dissipative) ; le flux de chaleur et la température ne sont pas conjugués en puissance, à la différence de température et flux d'entropie quand le bilan adéquat les justifie. Pour une interconnexion dissipative ou conductrice, comptabiliser explicitement pertes, entropie et réservoirs, sans les annuler par convention.

## 3. Résultat C13.1 : obstruction exacte au raccordement après projection

Formulation linéaire finie, applicable à des contraintes linéaires de traces, ou à une linéarisation locale **qualifiée** sous rang constant. Soit S un sous-espace des traces constitutives indépendamment admissibles (éventuellement espace produit). Une interconnexion impose Lx=0, avec L:S→W ; P:S→Y projette vers l'observation effective retenue. Ne supposer P ni L injectifs. L'image sans raccordement est Y₀=P(S) ; celle des traces physiquement raccordées est Y₁=P(S∩ker L).

Définir H=L(S∩ker P) ⊂ L(S), et pour y=Px :

    Φ : Y₀ → L(S)/H,     Φ(y) = Lx + H.

**Théorème.** Φ est bien définie, linéaire et surjective. Y₁=ker Φ. Par conséquent :

    codim_{Y₀} Y₁ = rank(L|S) - rank(L|S∩ker P)
                    = rank(P|S) + rank(L|S) - rank([P;L]|S).

Preuve : deux représentants x,x' de y diffèrent d'un élément de S∩ker P, donc Lx−Lx' appartient à H ; la définition ne dépend pas du représentant. Chaque classe de L(S)/H possède au moins un x dans S, qui donne y=Px. La classe est nulle exactement si Lx=Lh avec h∈S∩ker P ; x−h reste dans S, a même image P et satisfait L(x−h)=0. Rang-nullité donne la première expression ; la seconde suit de rank([P;L]|S)=rank(P|S)+rank(L|S∩ker P), en considérant l'application induite sur le noyau de P. En coordonnées, cette codimension est aussi la dimension de l'intersection des espaces-lignes de P et L restreints à une base de S. On peut calculer une base d'équations exactes pour Y₁ sans construire ou énumérer toutes les trajectoires discrètes candidates.

Interprétation précise :
- Le produit libre projeté est complet **relativement à la seule existence de traces raccordées** si et seulement si L(S)=L(S∩ker P). Tout résidu de raccordement peut alors être compensé par les variables masquées.
- Si la codimension vaut r>0, r contraintes linéaires indépendantes au moins sont nécessaires pour ramener Y₀ à Y₁, et suffisent sur Y₀. Ce n'est ni le rang de P seul ni le nombre de ports.
- Le critère de reconstruction unique est différent : pour y∈Y₁, la fibre admissible est affine de direction S∩ker P∩ker L ; elle est singleton si cette intersection vaut zéro. Même en codimension nulle, la structure ou les ressources internes peuvent rester indéterminées.
- Pour raccordement affine Lx=ℓ, si ℓ∉L(S) aucune solution. Sinon remplacer noyau de Φ par classe Φ(y)=ℓ+H ; même codimension et mêmes dimensions de fibres. Des inégalités, contraintes de ressource, modes et une déformation de S imposent d'autres critères, ne pas extrapoler cette égalité de rang.
- Une réduction qui prétend prédire tout couplage futur doit transporter toute la famille des relations L accessibles (et les changements réalisables de S, P). Un seul test de rang au contrat arrêté n'est pas une garantie sous transformation. Ni la dimension r ni le rang ne sont une agencité.

**Témoin discriminant minimal.** Sur S=R³, coordonnées x=(a,c,h), a,c deux lectures normalisées et h une variable non observée, P(a,c,h)=(a,c).
- L₁=a−c−h : pour tout (a,c) on peut poser h=a−c ; codimension zéro, fibre singleton dans R³.
- L₂=a−c : l'oubli de h ne peut compenser aucune incompatibilité ; codimension un, seules lectures a=c relèvent de la jonction, et le h restant est libre.
- L₃=(a−c,h) : même image effective a=c que L₂, mais h doit être zéro et fibre singleton. Les mêmes manifestations raccordées ne suffisent donc pas à établir la liberté de configuration restante.

Ces trois témoins illustrent une distinction sans analogie forcée : interface d'un déplacement absorbable par une compliance ou un degré de liberté interne dans des modèles à une relation statique, fermeture rigide, puis fixation de ce degré. Leur relation d'équations n'affirme pas la réalisabilité matérielle de h pour toute valeur (capacité, course, force, temps et coût à ajouter). Le résultat est de l'élimination linéaire classique, mais sa décomposition obstruction observable / compensation cachée / fibre restante clarifie les récupérations de territoire dans un modèle couplé.

## 4. Résultat C13.2 : un terme mixte d'ordre triple dans une constitution réciproque

Pour éviter une synthèse purement formelle, considérons un voisinage d'équilibre stable d'un support thermo-électro-mécanique réversible dans lequel une énergie incrémentale normalisée possède le jet quadratique

    Ψ(x,s,z)/E_ref = 1/2 (x,s,z) K (x,s,z)^T,
    K = [[3, α, β], [α, 3, γ], [β, γ, 3]],   α,β,γ ∈ {−1,+1}.

Variables dimensionnelles de départ : déplacement généralisé q, entropie S (écart au point de référence) et charge électrique Q. On pose x=Δq/q_ref, s=ΔS/S_ref, z=ΔQ/Q_ref ; E_ref>0 et les trois références positives sont fixées avant comparaisons, identiques entre systèmes. Les dérivées conjuguées physiques sont énergie par unité de déplacement (force généralisée), d'entropie (écart de température) et de charge (écart de potentiel). Ψ est l'énergie interne avec termes linéaires au point de référence soustraits pour établir le jet incrémental sous conjugates de référence ; pas une énergie absolue thermodynamique ni un potentiel supposé positif sans hypothèses. Si les autres variables (volume, composition, etc.) sont fixées, la réduction est un modèle spécialisé. Une Hessienne symétrique implique réciprocité des dérivées croisées pour ce potentiel et SPD stabilité statique locale, pas réciprocité de toute dynamique Maxwell ou loi constitutive d'un matériau précis.

Mineurs principaux d'ordre deux égaux à 8, déterminant 27−3(α²+β²+γ²)+2αβγ=18+2αβγ, strictement positif. Donc K SPD dans les huit cas. Changer le signe d'une coordonnée change les signes de ses deux couplages ; le produit αβγ est invariant sous ces changements de convention. Il est aussi invariant sous permutation des trois coordonnées (munies d'étalons transportés). Les matrices locales 1D ont rigidité normalisée 3. Les trois blocs 2×2 ont chacun valeurs propres 2 et 4, mêmes modules de couplage, et même raideur monoport 3−1/3=8/3 quand l'autre variable est relaxée à conjugate incrémentale nulle et le troisième secteur bloqué. Ce catalogue binaire de valeurs invariantes n'identifie pas le signe du produit.

Fixer x, maintenir à référence température et potentiel extérieurs, donc minimiser Ψ sur (s,z) dans ce modèle quadratique sans bornes actives. Les conjugates incrémentales ∂Ψ/∂s et ∂Ψ/∂z valent zéro. Par stricte positivité, le minimiseur unique est
     
    (s*,z*) = -[[3,γ],[γ,3]]^{-1} (α,β)^T x.

La force incrémentale après relaxation est F=(E_ref/q_ref) k_eff x, avec

    k_eff = 3 - (3α² + 3β² - 2αβγ)/(9−γ²).

Le résultat est exact par substitution de l'équilibre, ou complément de Schur de la Hessienne. Pour |α|=|β|=|γ|=1 :
- cycle de signes αβγ=+1 : k_eff=5/2 ;
- cycle de signes αβγ=−1 : k_eff=2.

Le maintien des deux autres secteurs à leurs références (x=1), par exemple α=β=+1, conduit à s*=z*=−1/4 pour γ=+1 ou s*=z*=−1/2 pour γ=−1. Les énergies incrémentales stockées à l'équilibre sont respectivement 5E_ref/4 et E_ref ; même rigidité isolée, mêmes résultats scalaires de relaxation par paires, mais résultat strictement différent lorsque les trois secteurs sont actifs. Différence de force pour Δq=q_ref : E_ref/(2q_ref), différence d'énergie incrémentale E_ref/4. Ces écarts sont des prédictions conditionnelles d'un modèle, non des mesures ni des économies nettes de commande.

**Limite essentielle.** Les matrices binaires **complètes signées** dans des repères communs identifient α,β,γ et calculent entièrement le résultat. Seules les *descriptions réduites* par rigidité, norme ou spectre perdent l'information de boucle ; le témoin ne réfute pas l'assemblage des lois locales complètes. L'existence du terme croisé mixte est du calcul matriciel classique. Aucune nouvelle énergie ni loi universelle ; aucun matériau réel homologué dont les coefficients correspondraient à cette matrice. Dans une réalisation matérielle, les variables conjuguées, la compatibilité locale, l'échange de chaleur et les conditions aux limites devraient être mesurés, le point de linéarisation déclaré et la séquence d'expériences contrôlée. Un contrôle hors équilibre, avec cinétique, dissipation, ressources d'entretien ou changement de constitution, demanderait un nouveau modèle. Ni la formule ni le cycle ne constituent une définition de b.

## 5. Récupération des sept territoires : conditions et limites
Ces récupérations sont des *restrictions de contrat*, pas des isomorphismes a priori ni une somme de manifestations.

| Territoire | Restriction et ports à préserver | Condition/obstruction et conséquence |
|---|---|---|
| Mécanique | T01 : configuration et vitesse, modes/contact/contraintes, effort conjugué et conditions de frontière. Fixer ou éliminer variables internes uniquement sous loi justifiée. | Récupérer trajectoires admissibles via restriction/lift ; conserver fibres et interventions. C13.1 pour contraintes linéaires ou linéarisation qualifiée. Une même histoire mécanique n'identifie pas le mécanisme caché. |
| Thermodynamique | T02 : états U,V,n et constitution, contacts de durée finie, réservoirs/frontières, chaleur, travail et effet entropie. | Raccordements compatibles ne suffisent pas à bilan d'entropie ; dynamique des échanges et constitution comptent. Ne pas transformer flux de chaleur en port Dirac sans bilan adéquat. |
| EM | T03 : champs E,B, constitutions, traces aux frontières, conditions interface (sources ou discontinuités autorisées explicites), énergie de champ et flux de Poynting dans son modèle. | Continuité tracée et loi de transfert peuvent composer, mais égalité de spectres réduits ne garantit ni réponse directionnelle ni champs internes. Les champs continus ne sont pas les réseaux finis; C13.1 exige espace linéaire fini ou discrétisation attestée, pas preuve de convergence. |
| MT | T04 : thermoélasticité, géométrie mécanique et stock thermique ; paramètre thermique entier/conditions aux limites. Dans C13.2, fixer z=0 (charge bloquée) pour retrouver bloc x,s de ce modèle. | Croisements réciproques, raideur relaxée et temps de relaxation distincts ; différent contrat si z libre. Stockage/relaxation ne doivent pas être fusionnés. |
| ME | T05 : port mécanique et circuit, impédance, état magnétique/électrique; fixer s=0 (entropie incrémentale bloquée) dans C13.2. | Schur sous régime réguliers et réciprocité déclarée ; sur le bloc x,z, raideur après relaxation 8/3. Un circuit réel avec inductance, fugue ou inertie n'est pas un jet quadratique. |
| TE | T06 : transport de charge et chaleur, différences thermiques, réseau et cycles, frontière électrique. Dans C13.2, x=0 fixe le déplacement. | Bloc s,z est une constitutive énergétique statique locale, **pas** loi de transport Seebeck/Joule ; conserver les lois T06 séparées. Les corrections de conduction et les cycles peuvent rester invisibles aux ports. |
| Triple | T07 : tous ports, états physiques internes, ressources partagées, bilans énergie/entropie et observations. | C13.2 démontre insuffisance des propriétés scalaires des trois paires à prédire une relaxation simultanée ; C13.1 dit exactement quand une projection linéaire garde la compatibilité. Aucun des blocs ni leur somme ne remplace le modèle triple. |

En particulier, retrouver un territoire autonome à partir de R_eff exige préciser le contrat de frontière des secteurs retirés (bloqués, isolés, relaxés, contrôlés, ou couplés à un réservoir), puis prouver que la relation projetée est la relation autonome revendiquée. Supprimer les termes croisés n'est pas une récupération physique. Dans un modèle non linéaire, l'équivalence doit tenir pour les branches et opérations pertinentes, pas seulement le jet d'un point.

## 6. Qualification, antériorités, décision
Sources internes mobilisées : T01–07 de 10, cartographie 10/02 ; FA01–32 de 09 ; A/C/E/F/G, architecture 11/02 ; lot2 et lot6 de 12. Les dimensions et mécanismes restent les mêmes que dans le patrimoine, pas une nouvelle taxonomie universelle.

Sources primaires vérifiées (métadonnées et résumés/textes indexés accessibles ; pas de prétention à lecture intégrale systématique) :
1. J. C. Willems, *The Behavioral Approach to Open and Interconnected Systems*, IEEE Control Systems Magazine 27(6), 46–99, 2007, [DOI 10.1109/MCS.2007.906923](https://doi.org/10.1109/MCS.2007.906923), [texte auteur](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf). Passages introductifs consultés : comportements comme ensembles de trajectoires et interconnexion comme partage de variables. Recouvrement **direct** de l'architecture relationnelle ; aucune originalité par simple extension de la notion de trace.
2. J. Cervera, A. J. van der Schaft, A. Baños, *Interconnection of port-Hamiltonian systems and composition of Dirac structures*, Automatica 43(2), 212–225, 2007, [DOI 10.1016/j.automatica.2006.08.014](https://doi.org/10.1016/j.automatica.2006.08.014), [texte institutionnel](https://pure.rug.nl/ws/files/2818803/2007AutomaticaCervera.pdf). Résumé et passages sur composition, équations d'interface, caractérisation des contraintes/Casimirs : recouvrement direct des relations Dirac et de la distinction intérieur/extérieur. C13.1 est un critère concret d'élimination de contraintes linéaires, non nouveau résultat sur la composition Dirac.
3. A. J. van der Schaft, B. M. Maschke, *Port-Hamiltonian Systems on Graphs*, SIAM J. Control Optim. 51(2), 906–937, 2013, [DOI 10.1137/110840091](https://doi.org/10.1137/110840091), [prépublication auteur](https://arxiv.org/abs/1107.2006). Texte introductif et caractérisation linéaire accessibles ; topologie des graphes, ports de bord/stockages/dissipation déjà articulés. Ne pas confondre cette structure et le graphe de l'information constitutive.
4. J. C. Baez, B. Fong, *A Compositional Framework for Passive Linear Networks*, Theory and Applications of Categories 33(38), 1158–1222, 2018, [source revue](https://tac.mta.ca/tac/volumes/33/38/33-38abs.html), [texte auteur arXiv:1504.05625](https://arxiv.org/abs/1504.05625). Résumé et introduction consultés : le black-box functor conserve le comportement externe comme relation linéaire et respecte les compositions de réseau pour interfaces définies. Antériorité très proche pour oublier des mécanismes sans altérer les connexions permises, contredisant prétention de découverte de la composition non-produit.
5. Biot (1956) et couplages thermodynamiques/électriques déjà qualifiés 10/T04, T05, T06 ; le potentiel local quadratique de C13.2 est un témoin de Hessienne SPD et complément de Schur, non une mesure tirée de ces publications ni une nouvelle relation de constitution. Les preuves de la présente note ne dépendent pas d'un article externe non vérifié.

Calculs rationnels dans verify.py : 19 683 choix de lignes P,L à trois inconnues, confrontation indépendante rang et images des noyaux formés par Gauss exact; distribution codimension 0: 15 059, codimension 1: 4 624. Ces exemples vérifient le théorème sans prétendre le démontrer par énumération : preuve analytique §3. Huit combinaisons de signes de la Hessienne, vérification déterminant positif, conditions d'équilibre, énergie et rigidité exactes indépendamment du complément de Schur. resultats.json et execution.log conservés. Aucune simulation de matériau, mesure ou expérience réelle.

Verdicts :
- **Conserver** la construction relationnelle comme architecture correcte du niveau effectif sous contrats explicités, puisqu'elle encode des configurations et propriétés qui ne survivent pas au produit de projections. Elle récupère les sept terrains comme restrictions et non identité physique.
- **Conserver** C13.1 comme coefficient de perte de compatibilité relatif à une projection linéaire choisie, calculable et utilisable pour décider des variables/interface manquantes ; résultat classique d'élimination, non une contribution fondamentale inédite.
- **Conserver comme contre-exemple spécialisé** C13.2 qui montre une conséquence mesurable des dépendances triples non transmise par des indicateurs binaires réduits. Les matrices signées et modèles classiques suffisants donnent déjà la réponse. Sans la présente construction, le monde ne perd pas une loi nouvelle ; la valeur est de clarifier le niveau de description requis dans le programme.
- Aucune nouvelle définition de l'agencité, relation constitutive de b, identification de la structure causale par Ieff seul, ni loi universelle indépendante de la constitution. La prochaine épreuve scientifique serait une hypothèse prédictive discriminante, avec même information, comparateur classique, ressources et préparation, et non un enrichissement formel sans nouvelle capacité.
