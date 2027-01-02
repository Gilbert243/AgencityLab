# 08 — Démonstrations et contre-expertises transversales : géométrie des continuations

Direction scientifique : Ir Gilbert BEMWIZ. Campagne 17, suite directe de 15 (modules de continuations) et 16 (formes induites), SHA de référence 27b2ba5e64b60d583aea484d6d1e26303a10c4c7. Les résultats qui suivent portent sur des structures et ne constituent pas une loi physique nouvelle ni la définition d'une grandeur b.

## 1. Objet commun : un espace de lectures transportées, et non une norme globale

Soit un espace complet X de configurations admissibles sous un contrat de conteneur S et de contexte. Chaque mot w d'opérations matériellement réalisables a une transformation Φ_w (sur son domaine). Les opérations sont étiquetées avec leur disponibilité et leur histoire ; une opération modifiant les possibilités ultérieures modifie également les mots admissibles. Pour j = mec, th, em, F_j lit une manifestation ou une fonction effective déclarée. Cette lecture n'est pas l'origine du contenu agencitique. On distingue le système complet X, le mécanisme mobilisé (Iint, Ipot, Icaus sous Is) et le calcul des manifestations, comme dans 13–16.

Pour un point x où les applications sont différentiables et les mots admis sur un voisinage, définissons

    K_{j,h}(x) = ∩_{w,|w|≤h, admissibles} ker d(F_j ∘ Φ_w)(x).

Le mot vide est inclus. Si la métrisation H_{j,w} est positive définie sur les directions lues, ce noyau égale l'intersection des noyaux de

    G_{j,w}(x) = d(F_j ∘ Φ_w)(x)^T H_{j,w} d(F_j ∘ Φ_w)(x).

En cas de forme semi-définie, la version métrique utilise la lecture pondérée H^{1/2} dF et peut être plus grossière. On garde les noyaux par territoire, leurs intersections binaires/triple et les contrats de mesure. On n'additionne pas les magnitudes physiques de dimensions distinctes ni les trois agencités. Le passage aux mots admissibles prolonge la fermeture fonctionnelle W_j de 15 au niveau des différentielles et des formes de 16. Lorsque le modèle n'est pas linéaire ou lorsque la garde d'un mot change, le profil d'ordre de contact et les relations de continuations gardées des autres lots restent nécessaires ; cette filtration ne les remplace pas.

## 2. Déduction A : transport de l'invisibilité

Si α:x→y est une opération admissible sur un voisinage et pour toute continuation w admise à y il existe le mot composé w∘α admis sur ce voisinage de x, alors, pour l'horizon illimité (intersection sur tous les mots) :

    dΦ_α(x) K_{j,∞}(x) ⊂ K_{j,∞}(y).

Preuve : pour v dans le noyau au départ, d(F_j∘Φ_w)(y)dΦ_α(x)v = d(F_j∘Φ_w∘Φ_α)(x)v = 0 par définition. L'inclusion vaut aussi à horizon h+|α| vers h ; elle est covariante par changement différentiable bijectif de représentation. Si l'inverse de α est lui-même une opération admissible avec les mêmes garanties de continuation locale, l'inclusion inverse donne égalité. Une inverse mathématique non réalisable ne suffit pas. La contrainte de disposition des opérations est donc essentielle à la composition du noyau. Ce résultat est une spécialisation classique du transport des codistributions d'observabilité, articulée ici aux contrats S/A/E ; pas une preuve que ce noyau mesure l'agencité.

En régime lisse régulier et si F est une submersion, une distribution constamment verticale ker dF est intégrable : pour deux champs X,Y constamment verticaux, [X,Y]F=X(YF)−Y(XF)=0. En revanche, la verticalité au seul point initial n'implique pas celle du crochet. Exemple mathématique local : F(x,y)=y, X=∂x, Y=x∂y à (0,0). Les deux lectures instantanées sont nulles et [X,Y]F=1. Il s'agit d'un témoin de géométrie du contrôle, non d'un mécanisme matériel démontré. Une modulation expérimentale doit respecter les lois et admissibilités avant d'en tirer une conclusion physique.

## 3. Déduction B : certificat d'arrêt fini dans la classe linéaire totalement admissible

Hypothèses : X=R^d, toutes les transformations T_g sont linéaires, totales, et tous les mots dans un alphabet fini Γ sont admissibles ; lectures linéaires R_j, éventuellement normalisées dans des unités explicites. Posons V_0=span des lignes sélectionnées, et

    V_{h+1} = V_h + Σ_{g∈Γ} V_h T_g,
    K_h = annihilateur(V_h).

Par induction V_h contient exactement la portée des lectures R_j T_w, |w|≤h. Si V_{h+1}=V_h, V_h est invariant par multiplication à droite par chaque T_g. D'où V_{h+k}=V_h pour tout k≥0. Si r_0=dim V_0, il y a au plus d-r_0 accroissements stricts, et V_{d-r_0}=V_∞. À l'inverse, un horizon inférieur peut omettre des directions. Deuxième résultat exact : T_g K_{h+1} ⊂ K_h. Pour des changements d'état x=S x̃, R̃=RS, T̃=S⁻¹TS, Ṽ_h=V_h S, et les rangs sont invariants, même si S n'est pas orthogonale. Pour un ensemble fini de lignes L_h, rank(L_hᵀL_h)=rank(L_h) (positivité en coordonnées normalisées), sans interprétation de cette somme de carrés comme énergie ou b universel.

Pour des gardes ou contextes non universels, ne pas itérer simplement les lignes au-delà des mots admissibles. Exemple : un acte C disponible uniquement après une préparation invisible de longueur k. Un plateau des lectures au premier horizon n'exclut pas l'apparition à l'horizon k+1. Le certificat de stabilisation repose explicitement sur la fermeture de l'alphabet total linéaire. En milieu non linéaire, les noyaux pointwise et rangs variables ne donnent pas la même garantie ; une courbe plate peut aussi produire un effet au-delà de tout ordre de Taylor. Les approches relationnelles et les tests de domaine du lot D sont indispensables.

## 4. Contre-épreuve algébrique : ordre, directions cachées et profondeur

Dans R^5 aux coordonnées abstraites normalisées, R=(e_1^T,e_2^T,e_3^T)^T (trois lectures distinctes, non identification à des magnitudes physiques). T_A=I+E_{1,4}, T_C=I+E_{4,5}. Le rang de la filtration vaut 3,4,5,5,… : le mode e_5 est invisible à la lecture et à chacun des actes isolés sur e_5. Mais T_A T_C − T_C T_A=E_{1,5}. Sur x=e_5 :

    R T_A x = R T_C x = 0,
    R T_A T_C x = e_1 (dans R^3),
    R T_C T_A x = 0.

Deux transformations composables, mêmes constituants, même état initial et deux ordres : un ordre rend manifeste un mode initialement invisible, l'autre ne le fait pas dans le contrat courant. La lecture du commutateur est ici exactement non nulle. Ceci n'implique pas que T_A,T_C modélisent un dispositif physique réel, que leur composition soit autorisée dans n'importe quel conteneur, ni que le résultat encode une grandeur b. C'est un discriminant algébrique des structures : l'invisibilité à horizon 0 ou 1 ne se transporte pas comme une indiscernabilité stable.

## 5. Contrôle reproductible et portée

`controle_filtration.py`, Python 3 standard (fractions rationnelles exactes, graine 17, n=2…6, 30 familles par dimension), sortie `resultats_filtration.json` réellement exécutée : 150 familles, 122 contrôles de transport de noyau, 593 plateaux, 595 équivalences de rang Gram et 891 covariances par cisaillement non orthogonal. Tous valides, plus témoin déterministe 3→4→5. Ce sont des vérifications complémentaires, pas la preuve générale ni une expérimentation matérielle. SHA256 script `afdda5fffe4db488f1f0d1605c6812cf43ccdaeb217b11a3c08c5f868bfe932c`, sortie `462585c2f21165deb53b673c27ec93940b25e55872d73fcfeb0562d81f126aae`. Aucun résultat b calculé.

Antériorités : Hermann & Krener, *Nonlinear controllability and observability* (1977), DOI 10.1109/TAC.1977.1101601, [article hébergé par l'auteur](https://www.math.ucdavis.edu/~krener/1-25/11.AMES77.pdf) (PDF vérifié, extraction indisponible ; continuité du résultat C15) ; Krener, *Invariant distributions, foliations and nonlinear control* (1985), [article](https://www.math.ucdavis.edu/~krener/26-50/35.SICON85b.pdf) (PDF vérifié, extrait indexé) ; Agrachev & Gamkrelidze, *Local Controllability and Semigroups of Diffeomorphisms*, Acta Applicandae Mathematicae 32 (1993), [texte primaire consulté, §§1–5](https://www.people.sissa.it/~agrachev/agrachev_files/semigroup.pdf), traite opérations chronologiques, commutateurs, germes et admissibilité positive. Le certificat linéaire est un résultat élémentaire de sous-espace invariant/observabilité par mots. Il n'est pas revendiqué comme nouveau théorème international. L'apport interne est le raccord explicite entre le transport des formes C16, les continuations C15, les mécanismes gardés C13–14 et la profondeur minimale nécessaire à un contrat de lecture. Il évite la répétition aveugle des continuations sur une classe linéaire fermée, mais ne promet aucun avantage universel sur les techniques classiques d'identification.

Démarches composées : D06 (abstraction des supports) + D11 (invariance) + D07 (construction) + D03/D10 (obstruction au niveau de la composition), ST04/ST09/ST10/ST08/ST18 ; S02/S09/S15, phénomènes F06/F13/F14/F35 relatifs à mémoire, reconfiguration et directions invisibles. Qualification : démontré sous hypothèses, contrôles exacts dans une classe abstraite, aucune validation physique de la construction matricielle. À conserver comme pont entre structures, sans imposer une métrisation commune.

### Contre-expertise indépendante : un plateau ponctuel non linéaire ne constitue pas un arrêt

L'agent A/B a vérifié la preuve de transport et le certificat linéaire. Contre-exemple supplémentaire exact : X=R, Φ(x)=x+1, lecture F(x)=x³/3−x²/2. À x=0, F'(0)=F'(1)=0, donc K_0(0)=K_1(0)=R ; mais F'(2)=2, K_2(0)={0}. Ainsi même une application totale lisse et une lecture polynomiale ne permettent pas de généraliser le certificat d'arrêt linéaire à un plateau de noyaux en un seul point. La condition de compatibilité réciproque des continuations sur des voisinages est nécessaire à l'égalité du transport réversible ; l'inverse numérique d'un champ ou d'une lecture ne suffit pas. Les corrections n'affectent pas les contrôles rationnels précédents.

## 6. Contre-expertise de la structure orientée issue des trois formes : repondération positive

Sur le quotient commun de trois formes PSD G_1,G_2,G_3, G=ΣG_j définie positive et P_j=G⁻¹G_j. Les sommes sont ici des constructions mathématiques sur des formes rendues comparables par le contrat, pas l'addition de trois b. Comme ΣP_j=I, [P_1,P_2]=[P_2,P_3]=[P_3,P_1]=K. G K est une forme antisymétrique. L'axe F construit J=K(−K²)^−1/2 sur im K : J²=−I, G-orthogonalité, pas de J canonique sur ker K, pas de phase absolue. En dimension deux, non-commutation équivaut à ce que les trois opérateurs symétriques engendrent linéairement Sym_G(2), non comme algèbre associative (ils engendrent alors M_2(R)). Transposer deux labels renverse K ; un rang variable interdit de présupposer une structure complexe lisse de rang constant. Une dégénérescence peut mais ne doit pas inverser le signe.

**Proposition de contre-expertise (agent A/B, re-vérifiée par le coordinateur).** Toute repondération λ_j>0 des trois formes préserve le rang du commutateur normalisé dans toute dimension. Dans une carte G-orthonormale, écrire A=P_1, C=P_2, D=I−A−C et H=λ_1A+λ_2C+λ_3D=γI+αA+βC, γ=λ_3>0. H est définie positive. Alors

    A H⁻¹ C − C H⁻¹ A = γ H⁻¹[A,C] H⁻¹.

Preuve : multiplier la première différence par α, substituer α A=H−γI−βC, obtenir γ(CH⁻¹−H⁻¹C)=γ H⁻¹[H,C]H⁻¹ ; [H,C]=α[A,C]. Le cas α=0 suit par continuité sur le cône strictement positif. Pour K'=[λ_1H⁻¹A,λ_2H⁻¹C], on déduit H K'=λ_1λ_2λ_3 H⁻¹ K H⁻¹. En coordonnées quelconques, H=G⁻¹G' est G-auto-adjoint, d'où l'identité covariante

    G'K' = λ_1λ_2λ_3 H^{-T} (G K) H^{-1}.

C'est une congruence inversible de formes antisymétriques ; le rang et la non-nullité sont préservés, et dans le cas symplectique non dégénéré de dimension paire, l'orientation donnée par la puissance extérieure supérieure est conservée. En dimension deux, le signe relatif à une orientation de référence est donc stable. Le noyau est transporté, pas nécessairement identique comme sous-espace ; l'endomorphisme J, les magnitudes et le conditionnement ne sont pas invariants. Aux frontières où un poids tend vers zéro, ou lorsque les formes changent autrement que par repondération positive, l'obstruction peut disparaître. Aucune structure complexe universelle, phase historique ou somme de b ne s'en déduit.

`controle_reponderation.py` réutilise les fonctions de calcul rationnel de `controle_filtration.py` ; 75 familles PSD en dimensions 2 à 6 (dont trois familles commutantes en dimension 2), 300 repondérations exactes, identité de congruence et rang vérifiés sans approximation. Sortie `resultats_reponderation.json`; SHA256 script `71ea3392c5690644f3ab3e517c39a0c49f1845b666abc6abd06e57f5e87bf71d`, sortie `09fc08405ed4f984a7f5e281c999a14c998effdb1920bf282e8abe1d035ece94`. Preuve algébrique conditionnelle indépendante des contrôles numériques ; pas de mesure physique. Recherche de priorité proportionnée : l'identité découle d'algèbre d'inversion, de congruence des formes bilinéaires et de ΣP=I ; aucun théorème nouveau à l'échelle internationale revendiqué. Son intérêt pour le programme est une obstruction structurelle plus robuste que l'intensité d'un commutateur dépendante du choix des poids. Il reste nécessaire de qualifier physiquement les formes et la pertinence de cette obstruction.
