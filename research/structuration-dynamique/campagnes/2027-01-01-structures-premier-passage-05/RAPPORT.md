# Premier passage — Structures des substrats et composition
Direction scientifique : Ir Gilbert BEMWIZ — 2027-01-01.
Référence : 498be5ccfdd4da5e7b48625150eff49fd6037798, PLAN-STRUCTURES-PARTICULARISATION-20270101.md. Ce premier passage est une construction de socle et une séance de découverte; pas une recherche de corrélation b/grandeurs ni une revendication de priorité internationale. Trois agents indépendants ont exploré les substrats, leur composition et les démarches D/S/ST; coordination et vérification symbolique supplémentaire. Les campagnes 03/04 antérieures restent acquises dans leur contrat.

## 1. Deux voies simultanées
Voie structurelle : inventorier les objets mathématiques et physiques vrais à chaque niveau, reconstruire les trois substrats, les trois couples, puis le triple, sans imposer une géométrie unique. Voie découverte : sélectionner des compositions D/S/ST du registre selon le phénomène, reconstruire, suspendre une représentation, chercher des correspondances et les challenger. Les deux voies se confrontent sans convergence exigée.
Le premier passage peut produire des structures déjà connues et des déductions valides. L'originalité éventuelle vient ultérieurement des conséquences. Aucune formulation de b n'est imposée. Le patrimoine Is,Iint,Ipot,Icaus,Ieff est conservé: b exprime la capacité à participer à sa structuration, résulte de Iint,Ipot,Icaus sous Is, précède conceptuellement Ieff; pas une force ni une cause supplémentaire. Le retour d'Ieff alimente le cycle suivant. Les 3 manifestations b_mec,b_th,b_em ne sont pas agrégées.

## 2. Structures isolées : état, géométrie, générateur, particularisation
| Substrat | Structure établie et niveau | Conditions / limite |
|---|---|---|
| Mécanique | Configuration Q; TQ pour positions et vitesses, T*Q pour positions et moments; forme symplectique canonique ω=−dθ, θ=p_i dq^i; champ hamiltonien produit par H via i_X ω=dH | Modèle hamiltonien régulier; transformation de Legendre sous hypothèses. Forces non conservatives, non-holonomiques et contraintes requièrent extension. |
| Thermodynamique | Équilibre : espace de contact en représentation énergie α=dU−T dS+p dV−Σμ_i dn_i; variété legendrienne j¹U d'une relation fondamentale | L'équilibre ne donne pas à lui seul les cinétiques de transformation. U,V,n peuvent servir de coordonnées d'équilibre simple; des variables supplémentaires sont nécessaires hors équilibre, en phase multiple ou dans des matériaux structurés. |
| Électromagnétisme | E et B sont composantes de la 2-forme F sur espace-temps; localement F=dA; équations dF=0, d★F=J avec J courant 3-forme, unités normalisées; jauge A→A+dχ | Métrique, sources, constitution et conditions aux limites nécessaires; champs complets et non simples scalaires. F n'est pas automatiquement une forme symplectique d'espace des phases. |

### Fermeture dynamique
La structure géométrique ne choisit pas seule une évolution. Trois témoins:
- m q''=f(t) : q(0),v(0) donnés; fonctions q de classe C² ayant ces conditions sont solutions pour l'entrée admissible correspondante f=m q''. Si f=F(q,v,t) convenablement régulière est fixée, unicité locale.
- Deux corps isolés de capacités thermiques constantes C1,C2, échange k(T1−T2) avec k≥0. Conservation de U1+U2 et production d'entropie k(T1−T2)²/(T1 T2)≥0; le gradient décroît selon exp[−k(1/C1+1/C2)t]. Même bilan et même état initial, mais k=0 et k>0 donnent des futurs différents; la loi cinétique et la connexion importent.
- Maxwell, unités normalisées, milieu périodique: potentiel A_y=a(t)cos(kx), E_y=−a'cos(kx), B_z=−ka sin(kx), ρ=0, j_y=(a''+k²a)cos(kx). a=0 et a=t³ ont mêmes champs initiaux et source initiale, sources ultérieures distinctes; Maxwell et conservation de charge respectées. Source prescrite complètement, cet indéterminisme disparaît.
Ces illustrations distinguent lois, données, mécanismes et réalisation, sans identifier une grandeur b nouvelle.

## 3. Trois compositions et structure triple
### Mécanique + thermodynamique
Le pont géométrique est exact : la symplectisation d'une variété de contact (M,α) est ((0,∞)×M,Ω=d(rα)) ; pour une sous-variété legendrienne L, (0,∞)×L est lagrangienne, car restriction de Ω nulle et dimension moitié. Construction classique de van der Schaft et Maschke (2018). Ce n'est pas une assimilation de tout processus irréversible à un mouvement mécanique, ni un paramètre physique additionnel r de l'objet. Physiquement thermoélasticité, frottement et transfert thermique lient états, forces, température et entropy.

### Mécanique + électromagnétisme
Les principes variationnels peuvent composer l'action de la matière chargée et du champ par couplage jauge; les ports échangent la puissance. Dans un modèle concentré, l'énergie électrique d'une capacité dépendant de la configuration q, Q²/(2C(q)), est un potentiel commun: sa dérivation par Q ou q produit tension et force respectivement (force −∂q H). L'énergie du champ ne constitue pas une structure mécanique indépendante du support.

### Thermodynamique + électromagnétisme
Dissipation électrique et transferts thermiques: le champ peut fournir travail ou chaleur, la température peut modifier la conductivité; les échanges ont une structure de bilan énergétique et de production d'entropie. Le simple transfert énergétique ne présuppose pas une rétroaction. Les structures de ports, la thermodynamique irréversible et la géométrie de contact fournissent des cadres déjà reconnus.

### Triple, modèle structurel réduit
État z=(q,p,Q,φ,S), q déplacement d'une structure solide, p moment, Q charge, φ flux canonique, S entropie. C(q)=C0 exp(cq)>0, U(S,q)=Cth T0 exp((S−a q)/Cth)>0, T=∂S U>0; V et n ne sont pas ajoutés comme degrés libres (corps thermique réduit, déformation représentée par q). H=p²/(2m)+kq²/2+Q²/(2C(q))+φ²/(2L)+U(S,q), hamiltonien total d'un modèle fermé. J=diag(J2,J2,0), J2=[[0,1],[-1,0]]. Dissipation M=Tγ d_m d_mᵀ+TR(T)d_e d_eᵀ, d_m=e_p−(p/mT)e_S et d_e=e_φ−(φ/LT)e_S, R(T)=R0(1+rT)>0. Toutes les constantes positives, sauf limites explicites. Notation J,M de GENERIC, pas variables historiques d'agencité. Le modèle est illustratif, pas une certification de matériau ou de géométrie réelle; charge/flux sont états d'un circuit réduit et non les champs Maxwell complets.

La structure GENERIC donne z'=J∇H+M∇S. J est Poisson constant, antisymétrique, M symétrique positive semi-définie; J∇S=0 et M∇H=0. Ces propriétés entraînent exactement H'=0 et S'=(γ v²+R i²)/T≥0 (v=p/m, i=φ/L). Le script vérifie les identités symboliquement. Les échanges réversibles et irréversibles compatibles sont des conséquences de l'architecture géométrique. Aucune grandeur b intégrée à la loi physique.

## 4. Conséquence : fermeture et projection d'une structure composée
Soit π:X→Y une submersion surjective et F un champ vectoriel lisse. Il existe un champ autonome f sur Y tel que dπ F=f∘π si et seulement si dπ F est constant sur chaque fibre. Nécessité immédiate. Suffisance : définir f(y)=dπ_xF(x) pour un x de la fibre; indépendance du choix, lissité via sections locales. Pour un homéomorphisme/une transformation discrète, même critère d'existence g : π∘G=g∘π iff π(x)=π(x') entraîne π(Gx)=π(Gx'). Toute composition de transformations qui descendent descend elle-même. Seulement un critère classique de projectabilité/lumping, pas un axiome de b.

Vérification sur le triple ci-dessus dans deux représentations: entropie S et énergie interne U. Le changement U(S,q) est invertible en S à q fixé. En coordonnées (q,p,Q,φ,U), T=U/Cth, v=p/m, i=φ/L; p'=−kq+aT+cQ²/(2C(q))−γv; Q'=i; φ'=−Q/C(q)−R(T)i; U'=−aTv+γv²+R(T)i². q'=v. En particulier, l'énergie thermique est la véritable coordonnée testée dans la seconde représentation, pas un simple renommage de S.
| Projection | Témoin de non-fermeture générique |
|---|---|
| mécanique | ∂_Q p' non nul, ∂_U p' non nul |
| thermique | ∂_p U', ∂_φ U' généralement non nuls |
| électromagnétique | ∂_q φ', ∂_U φ' non nuls |
| mécanique + thermique | ∂_Q p', ∂_φ U' |
| mécanique + EM | ∂_U p', ∂_U φ' |
| thermique + EM | ∂_p U', ∂_q φ' |

La dynamique complète est déterministe (champ lisse et conditions initiales complètes) alors que les six projections ne sont pas des champs autonomes universels sur leurs espaces respectifs. Exceptions ponctuelles ou sous-variétés possibles; un état/historique enrichi peut fermer la description. Contre-épreuve positive : si a=r=0, γ,R0>0, mécanique+EM devient autonome, alors que U'=γv²+R0 i² continue de dépendre des deux domaines. Vérifié dans le script. Donc échange énergétique ≠ rétroaction structurelle nécessaire; la composition n'impose pas une dépendance bidirectionnelle universelle. Ce résultat est classique, utile pour la particularisation et les frontières, pas une capacité nouvelle démontrée.

## 5. Voie découverte D/S/ST : trois compositions effectuées
### D04 Einstein + D10 Poincaré + D11 Noether + D02 Maxwell (S10,S24,S26; ST03,ST05,ST11,ST18)
Oscillateur H=p²/(2m)+mω²q²/2. L'action d'un quart de période est Rω(q,p)=(p/(mω),−mωq), transformation symplectique. Deux régimes m=1, ω=1 et 2, mêmes durées de chacun, état (1,0). R2R1 donne (−1/2,0); R1R2 donne (−2,0). Transposition à circuit LC idéal par Q,φ, L fixe et capacité ajustable. La structure est la composition non commutative des transformations, non une relation recherchée entre deux grandeurs. La variation de raideur/capacité requiert éventuellement du travail; aucune équivalence de coût revendiquée.

### D03 Planck + D08 Prigogine + D09 Faraday (S24,S26,S28; ST08,ST11,ST15,ST18)
Trois corps thermiques isolés ensemble, capacités égales constantes, état (400,300,300) K. A équilibre 1–2, B équilibre 2–3. BA donne (350,325,325), AB (350,350,300); énergie identique, entropies différentes, ΔS_BA−ΔS_AB=C ln(169/168)>0. A et B sont projections non inversibles, et non symplectiques; elles conservent somme et augmentent entropie. Durée idéalisée suffisante pour équilibre, coût de commutation négligé ; pas d'égalité de coût/régime temporel avec oscillateur. Le phénomène commun est la sensibilité à l'ordre; la structure de réversibilité est différente. Pas d'unification forcée.

### D06 Shannon + D22 Landau/Wilson + D02 Maxwell (S03,S15,S18; ST09,ST12,ST16)
Le critère de descente de la section 4 montre que changer de niveau exige préserver les effets des transformations, pas seulement une grandeur. Deux corps de même capacité (350,300) et (300,350) ont même U total; si le premier porte une résistance R(T1) et tension fixée, les courants diffèrent pour R strictement monotone. Le quotient par U total reste exact comme conservation isolée, mais ne descend pas pour les sorties électriques couplées. Un changement de substrat peut ainsi rendre nécessaire une distinction jusqu'alors invisible. Lumping connu.

### Challenge transversal : compatibilité des structures
Sur un même espace abstrait de coordonnées x,y,z, trois bivecteurs P1=x∂x∧∂y, P2=y∂y∧∂z, P3=z∂z∧∂x sont chacun Poisson. Toute dynamique construite par leur somme antisymétrique conserve H, mais le jacobiateur de la somme sur (x,y,z) vaut x+y+z et n'est pas nul. Calcul exact par SymPy. Donc la conservation de l'énergie et la validité de chaque bivecteur ne garantissent pas une structure Poisson composée; il faut une compatibilité (crochets de Schouten). Contre-exemple mathématique abstrait, pas trois modèles physiques réalisables associés aux substrats, pas une découverte de géométrie de Poisson. Il interdit de présupposer une unification par simple somme. En revanche, une interconnexion de Dirac appropriée peut préserver la structure port-Hamiltonienne; ses conditions sont connues.

## 6. Autre rapprochement local/global
Mécanique : graphe d'une 1-forme η sur Q dans T*Q lagrangien iff dη=0, car restriction de ω=-dη; sur cercle η=c dφ peut ne pas être exacte globalement. Thermodynamique : intégrabilité locale de la forme des variables conjuguées et existence globale d'une fonction fondamentale distinctes. EM : fermeture dF=0 implique existence locale d'un potentiel; sur R×T³, F=B dx∧dy de flux non nul sur un tore 2D ne peut être dérivée d'un potentiel global. Ces obstructions topologiques connues rapprochent trois questions géométriques sans assimiler les degrés des formes, ni leurs interprétations physiques.

## 7. Antériorités et statut
- Grmela & Öttinger, Dynamics and thermodynamics of complex fluids I/II (1997), Phys Rev E 56, 6620/6633, DOI 10.1103/PhysRevE.56.6620 et 10.1103/PhysRevE.56.6633; notices/résumés consultés. Structure GENERIC et dissipations déjà établies.
- van der Schaft & Maschke, Geometry of Thermodynamic Processes (2018), Entropy 20:925, DOI 10.3390/e20120925, https://pmc.ncbi.nlm.nih.gov/articles/PMC7512512/ ; résumé et texte introductif disponibles. Contact/symplectisation, ports thermo.
- Cervera, van der Schaft, Baños, Interconnection of port-Hamiltonian systems and composition of Dirac structures (2007), Automatica 43, 212–225, DOI 10.1016/j.automatica.2006.08.014; résumé et introduction consultés, conditions d'interconnexion et régularité.
- Li, Rabitz, Tóth (1994), A general analysis of exact nonlinear lumping in chemical kinetics, DOI 10.1016/0009-2509(94)87006-3; résumé consulté. Réductions exactes et critères de fermeture.
- Lieb & Yngvason (1999), The physics and mathematics of the second law, DOI 10.1016/S0370-1573(98)00082-9; notice et table consultées. Accessibilité adiabatique et entropie.
- David Tong, General Relativity, §§2.4.2 et 3, https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S2.html ; https://www.davidtong.org/teaching/general-relativity/grhtml/S3 ; formes de Maxwell et action. Notes de cours consultées.
- Introduction to Poisson Geometry, notes Winter 2017, §1.8–1.10, https://www.math.utoronto.ca/mein/teaching/MAT1341_PoissonGeometry/Poisson7.pdf ; passage sur identité de Jacobi et crochet de Schouten consulté.
- Hairer, Lubich, Wanner, Geometric Numerical Integration (2002), DOI 10.1007/978-3-662-05018-7, référence complémentaire proposée par agent, notice vérifiée par lui; non auditée en texte complet.

Validité : déductions exactes sous hypothèses, vérification algébrique exécutée avec SymPy 1.14.0; exemples physiques réduits, sans expérience. Pas d'originalité revendiquée, ni d'étude exhaustive d'antériorité. Ces résultats sont le socle du premier passage. Monde avant/après : les structures et propriétés générales sont connues; leur reconstruction et confrontation explicites rendent notre programme mieux ancré et empêchent de confondre géométrie, loi, fermeture, projection, b et manifestation. Sans ce travail, risque de mauvaise unification interne; aucune perte de loi nouvelle pour le monde.

## 8. Suite ouverte, sans formule imposée
La suite peut chercher des conséquences nouvelles des transformations de structures et de leur composition, notamment lorsqu'une loi physique subsiste mais les mécanismes/contraintes changent. Examiner le niveau où une configuration constituée structure la famille des dynamiques, pas seulement les trajectoires. Une loi locale peut être vraie alors que sa fermeture projetée échoue; une interconnexion peut changer les invariants ou leur portée. Chercher s'il existe une construction qui respecte ces faits et à partir de laquelle des conséquences scientifiques substantielles émergent. Ne pas identifier dès maintenant cette construction à b, à une commande, une métrique ou un ensemble accessible. Garder les trois manifestations séparées. Qualification ultérieure seulement pour énoncés qui le justifient.
Reproduction : python verify.py. Aucun calcul statistique ou nouvelle mesure de b. Le plan et campagnes antérieures demeurent intacts; aucune fusion main.
