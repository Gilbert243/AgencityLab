# Campagne 16 — Géométries induites, invariants et magnitudes candidates des trois agencités

Direction scientifique : Ir Gilbert BEMWIZ. 2 janvier 2027. Continuité directe de 15, commit 113e76e24602b55203beaa98fa81d972ceca19ed ; campagnes 09–14 conservées. La construction ci-dessous ne redéfinit pas le b historique, ne part pas de mesures effectives et ne revendique pas de nouvelle loi physique. Elle examine comment une structure intrinsèque d'opérations peut recevoir des caractères métriques physiquement déterminés.

## 1. Principe de construction : transporter la géométrie physique vers le contenu

Le niveau structurel contient les moyens matériels ; le niveau agencitique articule les informations Iint, Ipot, Icaus ; les mécanismes particularisent les dynamiques sous les lois ; le niveau effectif manifeste les transformations. La capacité ne se confond ni avec un mécanisme exercé, ni avec la mesure d'une trajectoire. Les rôles sont relatifs à la frontière et ne sont pas des substances. Aucune conscience ni intention n'est exigée. b précède conceptuellement Ieff.

La campagne 15 a construit une famille d'opérations relatives Δ_m=T_m−T_0, ses trois restrictions et leur quotient conjoint. Or une algèbre d'opérateurs ne porte pas par elle-même une unique magnitude. Sous la symétrie de tous les changements linéaires inversibles, une norme homogène invariante serait nulle. Il faut chercher quelles structures supplémentaires sont **imposées par le conteneur et la physique**, non choisir un poids par convenance statistique.

Dans une classe lisse déterministe, soit a une coordonnée locale des organisations admissibles (pas un état effectif ; un changement naturel ou artificiel de mécanisme, de mémoire ou de consigne peut être décrit ainsi). Les paramètres réellement accessibles, coûts, informations disponibles, conditions externes et préparation doivent être fixés. Pour un horizon H et un état initial commun, les opérateurs de 15 donnent une application de réalisation théorique F_j(a) pour le substrat j. F_j est calculée *en avant* par les lois : aucune trajectoire mesurée et aucun b historique ne servent d'entrée. Référence a0 matériellement disponible, pas nécessairement un zéro d'agencité.

Dans chaque substrat, une fonction d'énergie disponible ou de stockage physiquement justifiée peut, dans des classes stables, fournir une forme semi-définie positive. Posons une fonction de contraste D_j(y,y0)≥0, nulle et de différentielle nulle à y=y0. Exemple : divergence de Bregman d'une énergie convexe dans des variables physiques affines précisées :

    D_j(y,y0)=φ_j(y)−φ_j(y0)−dφ_j(y0)(y−y0).

Avec y0=F_j(a0), J_j=dF_j(a0) et H_j=d²φ_j(y0), le développement sur l'espace des mécanismes est

    D_j(F_j(a0+δa),F_j(a0))
        = (1/2) δa^T G_j δa + o(||δa||²),
    G_j = J_j^T H_j J_j.

**Déduction 16.1 :** cette forme est le Hessien de la fonction de contraste sur l'espace agencitique au point où sa différentielle est nulle. Par règle de chaîne le terme avec seconde dérivée de F_j s'annule. Sous reparamétrage a=a(ã) de jacobien inversible A, G̃_j=A^T G_j A : c'est une forme bilinéaire intrinsèque au contrat, non au choix des coordonnées du mécanisme. Pour des transformations non linéaires des coordonnées *physiques*, transporter le contraste D_j entier, ne pas recalculer naïvement un Bregman dans de nouvelles coordonnées. Les éventuels noyaux sont physiques/contractuels : aucun contraste au premier ordre dans la lecture et la structure métrique retenues.

L'objet candidat est la **géométrie simultanée de trois formes** (G_mec,G_th,G_em) sur le même espace tangent au contenu, prolongée par les contrastes finis lorsque le rang baisse. Elle n'est pas un produit arbitraire des formes, ni un espace de trois nombres. Il faut garder l'opérateur, les domaines, les orientations, les continuations, la contenance et la capacité à exercer les mécanismes (15). Les trois formes sont des restrictions physiquement pondérées de leurs effets calculés ; elles ne sont pas universelles.

## 2. Magnitudes possibles : ce qui est justifié et ce qui reste à démontrer

Exemples où les contrastes ont dimension énergie :

- Mécanique, translation libre de masse m, contraste cinétique D_mec=m(v−v0)²/2 ; pour ressort linéaire stable, ajouter k(q−q0)²/2 si cette énergie appartient au même stockage et si le référentiel mécanique est déclaré. Une translation à vitesse inchangée est invisible au contraste cinétique seul.
- Électromagnétisme linéaire passif : contraste de champ quadratique intégrant ε|E−E0|²/2+|B−B0|²/(2μ), pour milieu linéaire non dispersif, coefficients positifs, domaine et frontières fixés ; circuit inductif L(i−i0)²/2 comme modèle réduit. Réseau à condensateurs : contribution capacitive appropriée, non déjà comptée. Un champ électrique imposé ou un port externe n'est pas nécessairement un stockage.
- Thermodynamique de volume et composition fixes, capacité C constante, U=C(T−Ta), disponibilité φ(U)=U−Ta C ln(1+U/(C Ta)), dérivée seconde Ta C/(C Ta+U)² ; positive pour T>0. Au repos thermique U0=0 c'est l'exergie par rapport au bain Ta dans ce modèle ; à U0≠0 le contraste décalé D_th soustrait la tangente, ce n'est pas l'exergie classique relative au même bain. Rien n'impose cette formule à des systèmes à V,n variables, réactifs ou hors équilibre local. Choisir un potentiel adapté, distinguer les coûts de maintien et les flux d'exergie.

Un candidat conditionnel à unité de puissance est D_j(F_j(a),F_j(a0))/H ; pour des contrastes infinitésimaux, on obtient (δa^T G_j δa)/(2H). H est une durée du contrat, non un paramètre optimisé sur observations ni la fenêtre historique w ; aucune modification de τ,w,E0,Pc. **Ce sont des magnitudes de contraste physique, pas des b validés.** Elles sont calculables en amont si lois et mécanismes sont connus ; elles dépendent de la géométrie des effets *prévus*, donc pas de l'algèbre nue. Leur dimension de puissance ne suffit pas à faire une grandeur d'agencité, elles ne sont ni le travail dépensé ni une puissance effectivement injectée.

Pour caractériser une capacité, conserver la famille des mécanismes admissibles K et l'ensemble conjoint des trois contrastes à travers K, plutôt que le contraste d'une réalisation isolée. Un supremum par projection peut servir à une question de capacité maximale sous contrainte, mais les trois maxima peuvent être incompatibles ; pas de somme ni de scalaire obligatoire.

## 3. Invariants de la structure triple et impossibilité d'une séparation automatique

Dans un secteur tangent fini, où les trois formes sont semi-définies positives et de même dimension physique, introduire pour cette analyse G=G_m+G_th+G_em (somme mathématique de formes ; **ni somme des b, ni affirmation d'additivité énergétique physique**). Noyau commun = intersection des noyaux, par positivité. Sur le quotient correspondant G est définie positive. Définissons les endomorphismes relatifs

    P_j = G^(-1) G_j.

Ils sont auto-adjoints pour G, positifs, satisfont ΣP_j=Id ; leurs valeurs propres sont dans [0,1]. Sous changement de coordonnées A, P̃_j=A^(-1)P_j A : spectres, rangs, traces, déterminants des commutateurs sont invariants. Les rapports directionnels

    ρ_j(z) = (z^T G_j z)/(z^T G z)

définissent une représentation de la distribution relative de sensibilité physique. Les trois ratios ont pour somme 1 par construction et ne constituent pas une identité de conservation ni une loi de compensation entre b.

**Déduction 16.2 :** il existe une base G-orthonormale qui diagonalise simultanément les trois P_j exactement si ces opérateurs commutent deux à deux. Nécessité évidente pour des diagonales ; suffisance par décomposition en espaces propres d'un auto-adjoint, invariants pour les autres, puis diagonalisation dans ces espaces. Autrement dit, les directions principales propres à chaque substrat ne sont pas nécessairement compatibles. Un commutateur non nul est une obstruction intrinsèque à cette séparation dans le modèle. Aucune conclusion de causalité ne découle du commutateur seul.

**Déduction 16.3 : orientation et reconstruction.** Pour un espace tangent réel à deux dimensions, si les trois formes G_j engendrent Sym(2), l'application z↦(z^T G_j z)_j détermine exactement zz^T, donc z à son signe près. Preuve : les trois expressions sont des lectures linéaires indépendantes du tenseur de rang un zz^T ; l'égalité de leurs lectures impose égalité des tenseurs ; si z≠0 les droites images coïncident et les normes sont égales. Pour des formes de rang un, trois directions génératrices distinctes modulo proportionnalité suffisent : une forme quadratique homogène binaire non nulle ne s'annule pas sur trois droites projectives distinctes. La reconstruction est une instance de récupération de phase réelle classique ; le signe n'est jamais distingué par une forme quadratique. Dans des dimensions plus élevées, trois valeurs ne suffisent pas en général, et la stabilité dépend du conditionnement. Conserver l'orientation de l'opérateur, non une phase arbitrairement ajoutée à une magnitude.

## 4. Épreuve : deux commandes successives, même constitution et même état initial

On reprend l'actionneur mécanique–thermique–EM de 14–15 : m=L=R=k=d_v=C=h=1 dans les unités SI définies en 14 ; Ta=300 K ; charge externe nulle ; q=v=i=U=0 à l'origine ; pas de métabolisme. Les mécanismes sont deux consignes apprêtées a=(r1,r2) en ampères, chacune durant une seconde, avec u=Rr+kv, donc

    q'=v, v'=i−v, i'=r−i, U'=i²+v²−U.

Les règles de choix peuvent être naturelles, artificielles ou externes dans la définition générale ; ici consignes artificiellement prescrites. Horizon 2 s, commandes constantes par intervalle. Toutes les évolutions et géométries ont été calculées par les lois avant d'appliquer les contrastes. Aucun ajustement sur observations.

Posons z=e^(-1). Pour t=2 secondes et paramètres en unités du modèle, la linearité i,v,q et la quadrature thermique donnent exactement

    v = a_v · a,  a_v=(2z−3z², 1−2z),
    i = a_i · a,  a_i=(z−z², 1−z),
    q = a_q · a,  a_q=(1−3z+4z², −1+3z),
    U = a^T Q a,
    Q = ∫_0^2 e^{−(2−s)} [a_i(s)a_i(s)^T + a_v(s)a_v(s)^T] ds.

Les vecteurs a_i(s),a_v(s) sont les réponses à chacun des deux créneaux ; a_i(s)=(1−e^(−s),0) jusqu'à 1, puis ((1−z)e^{−(s−1)},1−e^{−(s−1)}) ; pour a_v(s), les réponses de créneau sont obtenues par différence de la réponse indicielle 1−(1+s)e^(−s), décalée d'une seconde, nulle à temps négatif. Q est définie positive : si l'intégrale carrée pondérée nulle, i(s)=v(s)=0 tout le long, d'où r1=r2=0. De plus det(a_v,a_i)=z(1−z)²>0 (vecteurs écrits comme lignes). La mécanique cinétique et le stockage magnétique ont ici des directions indépendantes, sans hypothèse de métrique arbitraire. Le bilan de la campagne 15 demeure H_tot'=ui−U dans les unités normalisées.

Au pas RK4 0,005 s (trois résolutions testées), Q≈[[0,2180040131,0,1130998889],[0,1130998889,0,1434324432]].

### I. Singularité thermique au repos : un effet réel peut être invisible à toute métrique de premier ordre

Au point a0=0, J_U=0 ; G_th=0 identiquement. Pourtant, pour toute direction d non nulle et a=ε d,

    D_th = (ε^4/(2 C Ta)) (d^T Q d)^2 + O(ε^6).

Preuve : U=ε² d^T Q d et ln(1+x)=x−x²/2+O(x³). Les contrastes mécanique et magnétique commencent au deuxième degré (sauf dans leurs directions de noyau), le thermique au quatrième. Il ne faut pas conclure G_th=0 ⇒ absence de structuration thermique. La structure de plusieurs ordres (jets) doit être conservée. Pour d=(1,0), D_th/2/ε^4 tend numériquement vers 3,9604788×10^−5 en unités SI du modèle. Les magnitudes proposées n'ont pas toutes la même homogénéité. Ce résultat est conditionnel au choix d'exergie, au repos et à la dissipation quadratique ; le contraste thermique U lui-même serait d'ordre deux, mais ne serait pas un contraste exergétique.

### II. Géométrie locale au point actif a0=(1,1)

    G_m=a_v a_v^T, G_em=a_i a_i^T,
    G_th= [300/(300+a0^T Q a0)^2] (2 Q a0)(2 Q a0)^T.

Les trois formes sont de rang un dans ce modèle terminal. Les valeurs propres non nulles des P_j sont approximativement 0,986423145 (mécanique), 0,013581950 (thermique), 0,999994905 (magnétique) ; valeurs nulles en complément. Leurs sommes de traces donnent 2, dimension du tangent, **pas une somme de b**. Le déterminant du commutateur [P_m,P_th] vaut environ 6,8238765×10^−8, non nul numériquement et convergent sur les trois pas. La non-commutation est qualifiée numériquement pour ce choix, sans certificat d'erreur d'intégration ; le théorème conditionnel 16.2 est exact. Transformation non orthogonale de coordonnées [[2,1],[1,1]] : écart maximal des spectres 3,6×10^−14 au pas fin. Cette vérification ne constitue pas un nouveau principe physique.

Les trois formes locales permettent numériquement de reconstruire zz^T à partir de leurs trois valeurs. La matrice en coordonnées (z1²,z1z2,z2²) a déterminant ≈−1,6938311×10^−6. 81 directions vérifiées sur une grille, erreur absolue maximale des coefficients 2,31×10^−14 en arithmétique flottante sur le modèle numérique. Le signe reste perdu. Erreur relative de seulement 0,1% sur la seule lecture thermique pour z=(1,−0,5) : erreur euclidienne ≈0,02163 sur les coefficients du tenseur. Le faible déterminant et le rapprochement des directions mécaniques et thermiques témoignent d'une inversion fragile. Aucune supériorité métrologique revendiquée. Le théorème 16.3 est général sous son hypothèse ; l'indépendance des trois formes calculées ici est numériquement vérifiée, pas certifiée par arithmétique d'intervalles.

### III. Une compensation terminale qui ne supprime pas l'exercice

Choisir a=(a_i2,−a_i1) dans les unités normalisées : i(2)=0 exactement par construction. Le modèle donne q≈0,25258 m, v≈0,146996 m/s, U≈0,0616152 J. Le contraste magnétique terminal est nul ; pourtant le courant a été non nul sur le premier intervalle, et la configuration électromagnétique finale en tant que (E,B) n'est pas nécessairement nulle (tension encore imposée). Seule la lecture d'énergie magnétique terminale est annulée. Cela exclut cette magnitude comme b_em universel. De même la géométrie cinétique ne suffit pas à représenter une translation contrôlée revenant à sa vitesse initiale. Une géométrie des histoires calculées (plutôt que leur seule extrémité) peut lever ces ambiguïtés, mais exige un contrat temporel et une mesure d'histoire justifiés. Le maintien actif doit être comparé à une référence dans le même contexte et les mêmes conditions, non à un état initial sans perturbations.

Valeurs indicatives Econtrast/H [W], référence au repos, pas fin, **pas b calculé** :

| Consignes (A) | Mécanique | Magnétique | Thermique |
|---|---:|---:|---:|
| (1,1) |0,08820726|0,18691127|0,0002873884|
| (1,−1) |0,00107295|0,03991533|0,0000152362|
| (1,0) |0,02718427|0,01351920|0,0000395856|
| (0,1) |0,01745584|0,09989410|0,0000171386|
| annulation magnétique |0,00540195|0|0,00000316326|

Ces écarts reflètent la géométrie matérielle et le contrat, pas une moindre valeur intrinsèque universelle du thermique. Son exergie est ici très petite car l'écart à 300 K est petit. À ne pas convertir en classement agencitique sans critère de capacité. Le calcul n'inclut pas les coûts complets de capteurs, sélection et alimentation.

## 5. Contrôles exécutés et reproductibilité

Le script controles.js a simulé les deux créneaux pour quatre paires supplémentaires (tests de reconstruction v,i,q,U à partir de la carte linéaire/quadratique), aux pas 0,02 ; 0,01 ; 0,005 s ; il a vérifié la positivité de Q, les formes, les spectres sous changement de base, la partition des opérateurs relatifs, l'annulation de courant terminale et les développements thermiques pour quatre amplitudes. Reconstruction de 81 tenseurs et perturbation relative thermique de 0,1 %. Erreur maximale de la reconstruction de la carte du modèle à pas fin 2,22×10^−16 (cohérence de deux calculs avec le même schéma RK4, pas erreur absolue physique). Les résultats à tous les pas sont conservés dans resultats.json. Calculs mathématiques et simulations synthétiques, pas de mesure matérielle.

## 6. Qualification internationale et place dans le programme

Avant construction, recherche sur les géométries d'énergie et sensibilités :
- N. Monshizadeh, P. Monshizadeh, R. Ortega, A. van der Schaft, Conditions on shifted passivity of port-Hamiltonian systems, Systems & Control Letters 2019, DOI 10.1016/j.sysconle.2018.10.010, https://www.sciencedirect.com/science/article/pii/S0167691118301907 ; énergie décalée, systèmes hamiltoniens ouverts, lien avec Bregman et disponibilité. Résumé et introduction consultés.
- L'exergie et la disponibilité de Gibbs sont classiques ; Exergy Dynamics of Systems in Thermal or Concentration Non-Equilibrium, Entropy 2017, https://www.mdpi.com/1099-4300/19/6/263 ; extrait consulté, la non-additivité générale de la disponibilité est explicitement traitée.
- Sensibilités et identifiabilité des systèmes dynamiques : https://www.math.colostate.edu/~tavener/manuscripts/gavaghan/DGCT-identifiability-2018.pdf ; extrait consulté ; les formes J^T H J sont un transport métrique classique, analogue aux géométries de sensibilité ; ne pas les appeler information de Fisher sans modèle probabiliste.
- R. Balan, P. Casazza, D. Edidin, On signal reconstruction without phase, Applied and Computational Harmonic Analysis 2006, DOI 10.1016/j.acha.2005.07.001 ; https://arxiv.org/abs/math/0412411 ; antériorité directe de la récupération à partir de magnitudes de formes de rang un ; résumé et extrait consultés.
- Algèbre spectrale : diagonalisation simultanée d'auto-adjoints commutants et invariance par similitude sont des connaissances classiques. Les utiliser, ne pas revendiquer leur découverte.

Démarches composées : Gibbs/Prigogine (disponibilité, dissipation), Einstein/Riemann (métrique induite et covariance, sans prétendre utiliser la relativité), Maxwell (trois substrats, pas de force nouvelle), Noether (invariants de représentation, pas son théorème de conservation dans un système ouvert), Poincaré (singularité et ordres supérieurs), Feynman/Faraday (contre-épreuve par reconfiguration). FA01–32 de 09 : préserver rôles, constitution, contraintes, échelles, mécanisme et manifestation ; pas de loi de conservation universelle, pas de métrique unique postulée, pas d'agrégation b.

Verdict : les constructions mathématiques sont démontrées sous leurs prémisses ; la configuration physique est simulée. Aucune priorité mondiale ni avantage sur les méthodes classiques de contrôle ou d'identification n'est établi. La nouveauté interne est l'architecture articulée à l'espace des mécanismes, la comparaison simultanée des trois géométries, et la qualification explicite des pertes (signe, ordre, historique, maintien).

Avant : trois projections opératorielles et absence de magnitude intrinsèque donnée par l'algèbre seule. Après : formes physiques transportées vers le niveau agencitique, invariants conjoints, obstruction à la séparation, magnitudes dimensionnelles candidates et impossibilités d'identification. Ce passage évite d'assimiler automatiquement une puissance ou un contraste d'état à b. Le monde scientifique possède les mathématiques constituantes ; aucun effet général supplémentaire n'a encore été démontré. Coût de calcul faible, préparation et coûts physiques complets non évalués.

## 7. Décisions

Conserver le triplet de formes et la structure d'ordres supérieurs comme **candidats conditionnels**. Conserver les opérateurs et rôles informationnels amont. Déclasser la magnitude terminale brute comme prétendant représenter toute l'agencité (contre-exemples exacts). Les trois valeurs numériques et leur unité de puissance ne suffisent pas à les identifier à b_mec,b_th,b_em. Ne pas imposer une équivalence avec b historique ou changer ses paramètres. À approfondir : structure temporelle invariante des contrastes, prise en compte des capacités et du coût des opérations plutôt que seule énergie stockée ; comparaison à des systèmes qui maintiennent une manifestation ; recherche d'une fonctionnelle physiquement contrainte, orientée et non ambiguë, ou preuve qu'aucune telle fonctionnelle scalaire ne peut représenter la propriété générale. La voie géométrique reste retenue, mais aucune géométrie universelle n'est établie.
