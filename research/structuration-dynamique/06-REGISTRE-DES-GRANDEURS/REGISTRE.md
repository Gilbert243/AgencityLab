# Registre des grandeurs scientifiques pour la structuration dynamique
Direction scientifique : Ir Gilbert BEMWIZ. Document de référence, non théorie nouvelle.

## 1. Principe et conventions

Le système est défini par sa frontière, ses états, son environnement, ses échanges, son histoire et les mécanismes internes/externes qui gouvernent ses transformations. Une structuration dynamique n'est pas supposée intelligente, intentionnelle, autonome, ni même biologique. La même description physique peut être insuffisante à prédire une trajectoire si elle omet un état interne ou un couplage pertinent. L'incomplétude de la description ne constitue pas une violation des lois physiques.

On ne choisit pas une grandeur universelle de structuration : les grandeurs ci-dessous sont établies, associées à des modèles distincts. La lettre b reste réservée à l'agencité, dont aucune nouvelle définition n'est proposée ici. Dimensions : M masse, L longueur, T temps, Θ température, I courant électrique, N quantité de matière ; 1 dimension propre nulle. Bit/nat/octet/opération sont des unités de comptage ou conventions d'échelle, pas des dimensions physiques supplémentaires. Un radian est dimension 1. Même dimension n'est pas même nature scientifique (couple et énergie, par exemple). Références métrologiques [1,2].

Statuts : O observable physique mesurable, E grandeur estimée à partir d'observations et d'un modèle, C quantité comptable ou calculable dans un contrat, P indicateur indirect qui n'est pas une mesure de la grandeur visée. Une même quantité peut être O dans une expérience et E dans une autre. Une variable d'état cachée n'est pas automatiquement une observation. Mesurande, unité, protocole, position/cadence d'acquisition, incertitude et étalonnage doivent être enregistrés.

## 2. Grandeurs mécaniques et physiques

| Grandeur | Définition ou relation | Unité SI ; dimension | Statut et conditions |
|---|---|---|---|
| Position r, déplacement Δr | Coordonnées dans un référentiel | m ; L | O ; référentiel spécifié |
| Temps t, durée Δt | Horodatage ou intervalle | s ; T | O ; synchronisation des horloges |
| Vitesse v | dr/dt | m/s ; LT⁻¹ | O/E ; dérivation numérique sensible au bruit |
| Accélération a | dv/dt | m/s² ; LT⁻² | O/E ; mesurer dans référentiel défini |
| Masse m | Inertie translationnelle classique | kg ; M | O ; système et variation de masse définis |
| Quantité de mouvement p | mv, régime non relativiste | kg m/s ; MLT⁻¹ | E ; dépend du référentiel |
| Force F | dp/dt, système fermé à masse constante : ma | N ; MLT⁻² | O/E ; somme des forces externes |
| Impulsion mécanique | ∫F dt | N s ; MLT⁻¹ | E ; ne mesure ni contrôle ni info |
| Moment d'inertie J_m | ∫ r_perp² dm | kg m² ; ML² | E ; axe fixé |
| Vitesse angulaire ω | dφ/dt | rad/s ; T⁻¹ | O/E |
| Moment cinétique L_m | r×p ; solide rigide autour axe principal J_m ω | kg m²/s ; ML²T⁻¹ | E ; point/axe spécifié |
| Couple τ | r×F | N m ; ML²T⁻² | O/E ; distinct de l'énergie |
| Travail W | ∫ F·dr ; rotation ∫τ·dφ | J ; ML²T⁻² | E ; transfert par action mécanique, dépend du chemin |
| Énergie cinétique E_c | mv²/2 ; rotation J_m ω²/2 dans modèle précisé | J ; ML²T⁻² | E ; classique |
| Énergie potentielle E_p | F_conservative=−∇E_p | J ; ML²T⁻² | E ; référence arbitraire, champ conservatif |
| Puissance P | dW/dt=F·v pour transfert mécanique | W ; ML²T⁻³ | O/E ; distinguer absorbée/utile/dissipée |
| Raideur K_s | F=−K_s x | N/m ; MT⁻² | E ; loi linéaire petite déformation |
| Amortissement visqueux γ | F_d=−γv | N s/m ; MT⁻¹ | E ; loi phénoménologique spécifique |
| Fréquence f et période | f=1/période | Hz ; T⁻¹ | O/E ; ne présume pas périodicité exacte |
| Pression p_f, volume V | normale F/A ; volume | Pa, m³ ; ML⁻¹T⁻², L³ | O/E ; fluides, contraintes |
| Flux de masse | dm/dt | kg/s ; MT⁻¹ | O/E ; frontière ouverte |
| Intensité, tension électriques | dQ_el/dt ; énergie par charge | A, V ; I, ML²T⁻³I⁻¹ | O ; puissance VI pour régime continu ou instantané adéquat |

Relations : théorème de l'énergie cinétique ΔE_c=W_total pour point matériel classique, avec système cohérent ; bilan d'impulsion pour système fermé ou avec flux de masse explicites. Pour force visqueuse, puissance dissipée γ|v|² ≥0. Le changement de trajectoire ne mesure pas la quantité d'information utilisée pour le provoquer : le même changement peut résulter d'un apport mécanique direct ou d'une modification de commande alimentée séparément.

## 3. Thermodynamique et systèmes hors équilibre

Convention : Q>0 chaleur reçue par système, W>0 travail reçu. Pour système fermé ΔU=Q+W lorsqu'U représente l'énergie pertinente en l'absence de variation macroscopique cinétique/potentielle; sinon bilan en ΔE_tot. Pour systèmes ouverts ajouter les échanges matériels et leur énergie.

| Grandeur | Définition | Unité ; dimension | Statut/limites |
|---|---|---|---|
| Température absolue T_abs | Température thermodynamique | K ; Θ | O/E ; équilibre local nécessaire pour champ de température |
| Énergie interne U | Énergie microscopique du système, fonction d'état | J ; ML²T⁻² | E ; modèle et référence |
| Chaleur Q | Transfert énergétique thermique | J ; ML²T⁻² | O/E ; n'est pas contenu d'état |
| Capacité thermique C_th | ∂Q_rev/∂T_abs selon contrainte (p ou V fixés) | J/K ; ML²T⁻²Θ⁻¹ | E |
| Flux thermique j_q | Puissance par surface orientée | W/m² ; MT⁻³ | O/E ; surface |
| Conductivité thermique κ | j_q=−κ∇T_abs, Fourier isotrope | W/(m K) ; MLT⁻³Θ⁻¹ | E ; régime constitutif approprié |
| Entropie thermodynamique S_th | dS_th=δQ_rev/T_abs pour chemin réversible | J/K ; ML²T⁻²Θ⁻¹ | E ; état et modèle |
| Entropie statistique S_G | −k_B∑ p_i ln p_i | J/K ; idem | E ; ensemble physique défini |
| Entropie produite Δ_i S | bilan ΔS−∑Q_r/T_r sous réservoirs isothermes et aucun flux matériel | J/K ; idem | E ; moyenne ≥0 sous hypothèses |
| Taux de production σ | d_iS/dt | W/K ; ML²T⁻³Θ⁻¹ | E ; signe moyen |
| Énergie libre F_H | U−T_abs S_th | J ; ML²T⁻² | E ; isotherme, équilibre ou définition statistique explicitée |
| Énergie libre G | U+p_f V−T_abs S_th | J ; idem | E ; pertinence sous contraintes T,p |
| Potentiel chimique μ_i | ∂G/∂n_i à T,p et autres n fixés | J/mol ; ML²T⁻²N⁻¹ | E ; mélange et état |
| Affinité chimique A_r | −∑ν_ir μ_i | J/mol ; idem | E ; convention stœchiométrique |
| Vitesse de réaction v_r | dξ_r/dt | mol/s ; NT⁻¹ | O/E ; contribution σ_r=A_r v_r/T_abs en équilibre local |
| Exergie | travail utile maximal relatif à environnement de référence | J ; ML²T⁻² | E ; environnement (T,p,composition) indispensable |
| Rendement η | sortie utile/entrée énergétique | 1 | C/E ; frontières et fonction utiles définies |
| Constante Boltzmann k_B | 1,380649×10⁻²³ J/K (exact SI) | J/K | constante |
| Temps de relaxation τ_rel | durée caractéristique du retour selon modèle | s ; T | E ; plusieurs modes possibles |
| Taux de transition λ | probabilité instantanée conditionnelle par temps | s⁻¹ ; T⁻¹ | E ; modèle stochastique, censure et nonstationnarité |
| Barrière ΔE | différence d'énergie caractérisant transition | J | E ; Arrhenius λ≈ν exp(−ΔE/(k_B T_abs)) hypothèses activées ; préférer énergie libre d'activation adaptée |

Second principe statistique : une trajectoire individuelle peut présenter production négative, tandis que la moyenne totale est ≥0. Sous dynamique stochastique appropriée, réservoirs identifiés et distribution inverse correctement définie, ΔS_tot/k_B=ln(P[traj]/P_R[traj inverse]), ce qui implique ⟨exp(−ΔS_tot/k_B)⟩=1 en l'absence de singularités de support ; c'est une relation de fluctuation, pas une mesure directe d'ordre structurel [3]. À T_abs constant et Hamiltonien fixé, F_H(p)−F_H(p_eq)=k_B T_abs D_KL(p||p_eq) (nats), sous ensemble canonique. La conversion entre information statistique et énergie exige ce contrat physique.
Dans un état stationnaire hors équilibre, état moyen stable ne signifie pas σ=0. Échanges et dissipation peuvent continuer. Relation d'incertitude thermodynamique [4] dans son régime classique (courant intégré stationnaire de processus de Markov en temps continu, conditions appropriées et régime asymptotique) : Var(J_t)/⟨J_t⟩² × ⟨ΔS_tot⟩/k_B ≥2 ; ⟨J_t⟩≠0. Ne pas appliquer à tout signal, tout temps fini, contrôle arbitraire ou tout bruit.

## 4. Information, représentation et mémoire

| Grandeur | Définition/contrat | Unité/dimension | Statut et limite |
|---|---|---|---|
| Cardinalité de l'espace d'états | nombre de configurations distinctes accessibles | compte ; 1 | C ; accessibilité physique à préciser |
| Information de Hartley | log₂ N pour N possibilités | bit ; 1 | C ; pas probabilité ni sémantique |
| Surprise | −log₂ p(x) | bit ; 1 | E ; dépend de loi choisie |
| Entropie H(X) | −∑p(x)log₂p(x) | bit ; 1 | E ; source discrète, pas taille fichier systématique |
| Entropie conditionnelle H(X\|Y) | moyenne H(X\|Y=y) | bit ; 1 | E ; dépend de l'information latérale |
| Information mutuelle I(X;Y) | H(X)−H(X\|Y) | bit ; 1 | E ; association, pas causalité |
| Divergence KL | ∑p log(p/q) | nat ou bit ; 1 | E ; absolue continuité, pas métrique symétrique |
| Entropie de taux h | lim H(X₁,...,X_n)/n | bit/symbole ; 1 | E ; processus stationnaire sous existence |
| Capacité du canal C_ch | max_{p(x)} I(X;Y), canal discret sans mémoire | bit/usage ; 1 | C/E ; contraintes d'entrée et canal |
| Débit effectif | bits utiles transférés/temps | bit/s ; T⁻¹ | O/C ; distinguer débit brut, débit utile, latence |
| Distorsion d(X, X̂) | coût d'écart défini par tâche | unité de d | C/E ; pas métrique universelle |
| Fonction débit-distorsion R(D) | inf I(X;X̂) sous E[d]≤D | bit/symbole ; 1 | C ; théorie asymptotique, source et distorsion données |
| Capacité mémoire C_mem | bits adressables ou log₂ nombre états distincts utilisables selon contrat | bit ; 1 | C/O ; physique, logique et libre disponibles distinctes |
| Empreinte mémoire | max occupation pendant intervalle, ou instantanée | byte ; 1 | O/C ; inclure métadonnées, allocation, scratch |
| Rétention R_mem(t) | Pr(décodage correct à t sans réécriture, protocole fixé) | 1 | E ; condition initiale, température, environnement, code |
| Erreur BER | bits erronés/bits évalués | 1 | O/E ; préciser lot et intervalles ; dépendances possibles |
| Temps de rétention/écriture/lecture | durée ou quantile sous protocole | s ; T | O/E ; pas unique par support |
| Endurance | nombre cycles avant critère d'échec | cycles ; 1 | E ; distribution, température et workload |
| Information accessible | I(X;Y) ou capacité de distinguer sous bibliothèque de lectures donnée | bit ou compte ; 1 | E/C ; pas identité générale entre entropie et accès algorithmique |
| Information nécessaire à finalité | H(F(X)\|Y) information résiduelle moyenne ; ou log₂ χ d'un graphe de confusion pour contrat zéro-erreur approprié | bit ; 1 | C/E ; modèles différents, ne pas interchanger |
| Taux de transfert entropique | I(X_passé;Y_futur\|Y_passé) | bit/pas ; 1 | E ; décalages, variables conditionnées, biais ; pas preuve causale [5] |

Shannon [6] : H(X)≤log₂|X|, traitement des données I(X;Z)≤I(X;Y) si chaîne de Markov X→Y→Z ; codage source et canal sous hypothèses appropriées. Un bit matériel peut coder une variable déterministe (H=0). Deux stockages de même volume peuvent permettre des finalités distinctes. Les entropies différentielles dépendent de l'échelle des coordonnées, contrairement à l'information mutuelle bien définie. L'information de Shannon ne mesure pas directement l'interprétation, la valeur, le sens ou l'intention.

Landauer [7,8] : remise à zéro d'un bit initialement équiprobable, états logiques symétriques, fonctionnement isotherme et protocole idéal, transfert moyen minimal de chaleur vers bain Q_env≥k_B T_abs ln2. Ne pas multiplier une quantité de bits lus/stockés/transmis par cette borne pour obtenir consommation réelle. Effacement conditionnel, distributions non uniformes, états physiques asymétriques, corrélations et cycles de récupération exigent bilan spécifique. L'irréversibilité logique n'est pas interchangeable avec production thermodynamique. La réversibilité logique ne garantit pas l'absence de pertes à vitesse finie.
Feedback [9] : dans le protocole classique de mesure et contrôle à température fixée de Sagawa–Ueda, E[W]≥E[ΔF]−k_B T_abs I (I en nats et W reçu). Travail récupérable dépend de l'efficacité de feedback ; comptabiliser mesure, traitement, mémoire et réinitialisation pour dispositif complet. Pas d'énergie créée par information.

## 5. Contrôle, dynamique, observation et causalité

| Grandeur/objet quantifié | Définition | Unité/dimension | Statut/contrat |
|---|---|---|---|
| État x(t), entrée u(t), observation y(t) | ẋ=f(x,u,t), y=g(x,t)+bruit | composante par composante | O/E/C ; ajouter états internes significatifs, pas vecteur homogène par défaut |
| Erreur e(t) | consigne−sortie | unité de sortie | O/E ; écart vectoriel avec métrique définie |
| Erreur quadratique | E[(Y−Ŷ)²] | unité sortie² | E ; distribution/jeu de test |
| Covariance P_x | E[(x−x̂)(x−x̂)^T] | produit unités des composantes | E ; estimation Kalman [10] sous modèle linéaire et bruit précisé |
| Gain K | loi u=Kx (ou u=−Kx) | unité u/unité x | C/E ; convention signe ; pas rendement |
| Matrice de transition Φ(t,s) | propagateur d'état linéaire | rapport unités de composantes | C/E ; modèle local |
| Valeurs propres λ(A) | modes de ẋ=Ax | s⁻¹ en continu ; 1 en discret | C/E ; stable si partie réelle<0 (continu LTI) ou module<1 (discret LTI) |
| Exposant de Lyapunov | lim (1/t)ln(∥δx(t)∥/∥δx(0)∥) | s⁻¹ | E ; trajectoire et limite ; norme, régimes non stationnaires |
| Temps de réponse, établissement, délai | durée à critère fixé | s | O/E ; seuil, consigne, perturbations |
| Erreur stationnaire, dépassement | écart permanent, pic relatif | unité de sortie, ou 1 | O/E ; normalisation spécifiée |
| Observabilité | rang de [C;CA;...;CA^(n−1)] pour LTI fini | rang ; 1 | C ; ce n'est pas l'entropie ; distingue états par sorties |
| Commandabilité | rang de [B,AB,...,A^(n−1)B] pour LTI fini | rang ; 1 | C ; B matrice d'entrée, pas mémoire ; contraintes d'actuation changent le problème |
| Gramien commandabilité W_c | ∫₀^T Φ(T,s)BB^TΦ^T ds | composantes impliquant temps, unités x/u | C ; dépend du modèle d'entrée et normalisation |
| Énergie de commande quadratique | ∫u^T R u dt | unités de u^T R u × s | C ; n'est en J que si R porte les unités physiques et modèle approprié |
| Gain induit/norme H∞ | rapport normes entrée-sortie, sup fréquences pour LTI stable | unité sortie/unité entrée | C ; dépend pondérations ; résilience réelle non déduite seule |
| Sensibilité | ∂y/∂θ | unité y/unité θ | E/C ; locale, ne mesure pas causalité globale |
| Effet causal moyen | E[Y\|do(X=x₁)]−E[Y\|do(X=x₀)] | unité Y | E ; identifié seulement avec interventions ou hypothèses d'identification [11] |
| Effet distributionnel | distance entre P(Y\|do(x₁)) et P(Y\|do(x₀)) | 1 ou unité de métrique | E ; distribution, intervention et environnement explicites |
| Effet contrefactuel | comparaison Y_{x₁}(u) et Y_{x₀}(u) à mêmes causes exogènes | unité Y | E/modèle ; non observable simultanément pour même sujet |
| Résilience opérationnelle | temps de récupération ; perte intégrée ∫(q_ref−q)dt ; disponibilité | s, unité q × s, 1 | O/E ; plusieurs grandeurs distinctes, seuils et conditions |

Pour LTI commandable avec entrée libre et coût ∫∥u∥²dt, déplacement final d=x(T)−e^(AT)x(0) a coût optimal d^T W_c⁻¹ d (unités du coût, pas nécessairement énergie physique), avec Gramien sur horizon fini. Sous contraintes de saturation, bruits, délais, coûts réels, causalité des observations, optimisation différente. Observabilité complète sans bruit ne présume ni précision finie ni accès immédiat ni coût réduit.

Causalité : une dépendance statistique, une information mutuelle élevée, une corrélation décalée, ou une bonne prédiction ne suffisent pas à isoler mécanisme causal. Le modèle structurel [11] distingue observation et intervention. L'action d'une source externe peut structurer le devenir d'un système sans intelligence ni intention ; qualifier mécanisme, conditions de manipulation et chemins causaux, pas un indice unique.

## 6. Computation et ressources techniques

| Grandeur | Définition | Unité/dimension | Statut/limites |
|---|---|---|---|
| Nombre opérations N_op | opérations dans modèle explicite (bits, RAM, FLOP, portes...) | compte ; 1 | C/O ; les compteurs ne sont pas comparables sans contrat |
| Travail algorithmique | somme opérations exécutées (inclure recomputations) | compte ; 1 | C ; pas W mécanique |
| Profondeur critique | longueur/poids du plus long chemin dépendance DAG donné | pas ou s | C ; modèle d'exécution |
| Parallélisme moyen | travail/profondeur, unités homogènes de pas | 1 | C ; ne garantit pas speedup matériel |
| Lectures/écritures N_r,N_w | accès selon bibliothèque et niveau mémoire | compte ; 1 | C/O ; granularité |
| Volume transféré V_IO | octets entre niveaux spécifiés | byte ; 1 | C/O ; ne double-compter pas bus et mêmes échanges dans total |
| Débit mémoire ou réseau | V_IO/durée | byte/s ; T⁻¹ | O ; avec charge et congestion |
| Intensité arithmétique | N_op/V_IO | op/byte ; 1 | C ; dépend du niveau mémoire et algorithme |
| Latence | durée entre demande et réponse | s | O ; distribution, médiane, p95/p99 |
| Débit de tâches | tâches terminées/durée | s⁻¹ | O ; critères corrects mêmes |
| Empreinte RAM/VRAM/stockage | max occupation du niveau concerné | byte ; 1 | O ; capacité et occupation distinctes |
| Énergie totale E_tot | ∫P(t)dt sur frontière sélectionnée | J | O/E ; instrument et fenêtre |
| Énergie par résultat correct | E_tot/N_correct | J/résultat | O/E ; inclure échecs et répétitions |
| Coût marginal d'accès | énergie/temps additionnels d'un accès selon contexte | J ou s/accès | E ; pas invariant universel |
| Recalcul | N_op des états reconstruits au lieu de conservés | compte | C ; coûts d'accès externes et restauration séparés |
| Occupation de ressources | temps cumulés CPU, GPU, mémoire | core·s, device·s, byte·s | O/C ; pas homogènes au temps mur |
| Probabilité réussite | Pr(finalité satisfait garantie) | 1 | E ; distribution, adversaire, horizon |
| Précision numérique | bits significande ou erreur | bit ou unité de sortie | C/E ; différence précision arithmétique et exactitude mesure |
| Coût monétaire | prix ressource facturée, amortissement, énergie | devise | O/E ; prix et date, pas dimension SI |
| Émissions | kgCO₂e selon facteur et périmètre | kgCO₂e ; M | E ; facteur dynamique, pas une mesure de consommation |

Le modèle Hong–Kung [12] relie espace mémoire rapide, transferts et DAG ; sa borne ne donne pas une énergie en joules sans modèle d'implémentation. Une borne de lectures ne vaut ni borne de FLOP ni de temps ou d'énergie universels. Si N_op opérations utilisent un débit plafond P_op et V_IO données utilisent un débit plafond B_IO, un temps d'exécution ≥max(N_op/P_op,V_IO/B_IO) dans le contrat de débits pertinents ; égalité non garantie, dépendances et autres ressources peuvent augmenter le coût.
Évaluer ressources par vecteur (secondes, joules, octets, sondes, qualité, etc.), pas somme arbitraire. Un optimum pondéré exige une fonction de coût et coefficients justifiés avec unités. Une baisse locale peut déplacer coûts sur apprentissage, stockage, préparation, transport ou récupération.

## 7. Ensembles liés de grandeurs pour étudier un phénomène

Les ensembles suivants sont des choix de description, non définitions nouvelles d'agencité ou de structuration dynamique.

| Ensemble | Grandeurs primaires | Relation connue / question descriptive | Conditions, limites et mesure |
|---|---|---|---|
| Dynamique mécanique et échange | r,v,p,F,W,P, énergie | lois de Newton, bilan d'énergie et impulsion | même référentiel, masse et frontière ; trajectoire vidéo étalonnée, force, puissance |
| État interne et comportement | x,u,y,e, Φ, observabilité, commandabilité, τ_rel | modèle d'état ; distinction entre états et sorties | état complet non garanti ; instrumentation/capteurs ou estimation |
| Structuration soutenue hors équilibre | flux entrants/sortants, U,Q,W,T_abs,S_th,σ | premier/second principe ; dissipation stationnaire | mesurer bilan énergétique, température, matière ; σ souvent estimée |
| Rétention physique et restitution logique | λ, T_abs, ΔE, R_mem, BER, capacité, lectures, E_tot | transitions activées et erreurs de rétention ; Landauer pour effacement | corrélations, température et cycles ; données logiques≠états microscopiques |
| Information et contrôle | H(X\|Y), I(X;Y), erreurs, latence, W, ΔF | estimation, feedback, inégalité Sagawa–Ueda dans son contrat | pas de conversion universelle bit→joule ; mesure incluse dans cycle complet |
| Information et causalité | I, transfert entropique, sensibilité, effet do, délai | distinguer influence prédictive et intervention | confusion, causes communes, modèle causal explicite |
| Organisation de calcul et mémoire | N_op,N_r,N_w, V_IO, capacité, profondeur, rétention, énergie, temps | compromis stockage/recalcul/I/O | même finalité, charge, précision, garantie, coûts complets |
| Garantie et temporalité | probabilité succès, précision, latence, τ_rel, débit, pertes, σ | contraintes de décision et coût de précision (TUR si applicable) | pas de relation universelle ; préciser type de bruit/garantie |
| Adaptation et reconfiguration | état interne et configuration, coût de transition, mémoire, durée, performance avant/après | systèmes hybrides et changement de régime | distinguer changement d'état et de lois/règles ; seuils, événements, hystérésis |
| Structuration et observation | sortie réelle et sortie contrefactuelle, paramètres, coûts, mémoire, flux | décrire ce qui est modifié et par quel mécanisme | absence de mesure directe de « structuration » générale ; garder observables distinctes |

## 8. Contrat de mesure minimal

1. Identifiant de grandeur, définition opérationnelle, unité, dimension, type O/E/C/P.
2. Système, frontière, référentiel, horizon, états initiaux, environnement, hypothèses.
3. Instrument, résolution, calibration, horodatage, cadence, latence, procédure.
4. Données brutes, transformations, modèles, estimateur, incertitude, sources d'erreur et corrélations.
5. Quantité réellement observée versus cible scientifique. Maximum théorique≠mesure ; wattage nominal≠intégrale de puissance ; lectures logiques≠transferts physiques ; entropy proxy≠entropie thermodynamique ; nombre de paramètres≠coût réel.
6. Comparaison à finalité, qualité, charge et environnement identiques. Un mécanisme externe de soutien fait partie du bilan complet.
7. Un résultat manquant est noté non mesuré/non identifié, jamais zéro par défaut. Une quantité dérivée porte les hypothèses de dérivation.

## 9. Sources consultées et statut

Sources d'autorité ou publications originales identifiées et vérifiées par accès web à leur notice, extrait ou PDF ; pas de revendication de lecture intégrale lorsque seuls des passages étaient accessibles.

1. BIPM, *Brochure sur le SI*, 9e édition, dimensions et unités, [site officiel](https://www.bipm.org/fr/publications/si-brochure/) et [PDF](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf).
2. JCGM 200:2012, VIM, [BIPM](https://www.bipm.org/en/doi/10.59161/jcgm200-2012), [PDF bilingue](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf) ; concepts de mesure, incertitude, traçabilité.
3. U. Seifert, *Stochastic thermodynamics, fluctuation theorems and molecular machines*, Rep. Prog. Phys. 75, 126001 (2012), [texte auteur](https://arxiv.org/pdf/1205.4176), DOI [10.1088/0034-4885/75/12/126001](https://doi.org/10.1088/0034-4885/75/12/126001), synthèse de l'auteur sur les conditions de thermodynamique stochastique.
4. A. C. Barato, U. Seifert, *Thermodynamic uncertainty relation for biomolecular processes*, PRL 114, 158101 (2015), [article original](https://doi.org/10.1103/PhysRevLett.114.158101).
5. T. Schreiber, *Measuring Information Transfer*, PRL 85, 461 (2000), [article original](https://doi.org/10.1103/PhysRevLett.85.461).
6. C. E. Shannon, *A Mathematical Theory of Communication*, BSTJ 27 (1948), [texte original](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf).
7. R. Landauer, *Irreversibility and Heat Generation in the Computing Process*, IBM JRD 5 (1961), [texte original](https://www.cpt.univ-mrs.fr/~verga/pdfs/Landauer-1961uq.pdf).
8. C. H. Bennett, *The thermodynamics of computation—a review*, Int. J. Theor. Phys. 21 (1982), [texte original](https://www.cpt.univ-mrs.fr/~verga/pdfs/Bennett-1982fk.pdf).
9. T. Sagawa, M. Ueda, *Generalized Jarzynski Equality under Nonequilibrium Feedback Control*, PRL 104, 090602 (2010), [texte auteur](https://arxiv.org/abs/0907.4914), [article original](https://doi.org/10.1103/PhysRevLett.104.090602).
10. R. E. Kalman, *A New Approach to Linear Filtering and Prediction Problems*, ASME 82 (1960), [texte original](https://cs-www.cs.yale.edu/homes/yry/readings/general/Kalman1960.pdf).
11. J. Pearl, *Causal inference in statistics: An overview*, Statistics Surveys 3 (2009), [texte auteur](https://escholarship.org/uc/item/36w8n7pg), [PDF](https://www.cs.columbia.edu/~blei/fogm/2022F/readings/Pearl2009a.pdf).
12. J.-W. Hong, H. T. Kung, *I/O Complexity: The Red-Blue Pebble Game*, STOC 1981, [texte original](https://perso.ens-lyon.fr/loris.marchal/docs-data-aware/hong_kung_red_blue_pebble_game_STOC81.pdf).

**Clôture :** ce registre rassemble des choix de description et relations scientifiques établies. Les regroupements sont un instrument de travail, sans nouvelle grandeur, loi, expérimentation, validation d'agencité ou unification imposée.



## 10. Complément consolidé inter-contributions — phénomènes F21–F33

Ce complément préserve le registre initial. Il ne crée ni grandeur de structuration ni loi nouvelle. Les codes F renvoient aux nouvelles fiches du corpus. Statuts O/E/C/P définis en section 1. Les sources expérimentales sont répertoriées dans chaque fiche ; les calculs et relations familières ci-dessous sont des définitions ou régimes connus, pas des résultats de notre programme.

### 10.1 Grandeurs effectivement pertinentes

| Identifiant/objet | Définition et nature | Unité SI / dimension | Statut ; condition et limite | Phénomènes |
|---|---|---|---|---|
| Amplitude de forçage A_f | excursion maximale autour d'une référence | m ou unité du forçage | O ; ne pas confondre avec amplitude de réponse | F21 F22 |
| Pulsation Ω | fréquence angulaire 2πf | rad/s ; T⁻¹ | O/C ; signal périodique | F21 F24 F29 F33 |
| Rapport de temps ε | τ_rapide/τ_lent | 1 | E/C ; préciser les deux échelles, séparation seulement si ε petit | F21 F29 F30 F37 |
| Paramètre de forçage Π_K | A_f²Ω²/(gℓ) pour pendule vertical idéal | 1 | C ; approximation de moyennage sous conditions, pas mesure de structuration | F21 |
| Taux de dilatation linéaire α_L | (1/ℓ)(∂ℓ/∂T_abs) sous contraintes précisées | K⁻¹ ; Θ⁻¹ | E/O ; dépend de direction, matériau et température | F22 |
| Courbure κ_g | inverse du rayon de courbure local | m⁻¹ ; L⁻¹ | O/E ; géométrie et signe précisés | F22 F32 |
| Contrainte mécanique σ_m | force surfacique (tenseur en général) | Pa ; ML⁻¹T⁻² | E/O ; référentiel, surface, état local | F24 F30 |
| Déformation ε_m | allongement relatif dans modèle uniaxial, tenseur au général | 1 | O/E ; convention petite/grande déformation | F22 F24 F30 |
| Taux de déformation | dε_m/dt | s⁻¹ ; T⁻¹ | E ; série temporelle et bruit | F24 |
| Module tangent E_t | ∂σ_m/∂ε_m sur branche donnée | Pa ; ML⁻¹T⁻² | E ; non constant en hystérésis | F22 F24 F30 |
| Nombre de cycles | compte d'expositions définies | 1 | C ; fréquence, amplitude, durée et interruptions non équivalentes | F24 F30 |
| Densité massique ρ | m/V | kg/m³ ; ML⁻³ | O/E ; masse minérale osseuse et volume au protocole, pas densité de matière unique | F24 F30 |
| Densité surfacique minérale | masse minérale/aire projetée | kg/m² ; ML⁻² | E ; différente densité volumique, pas interchangeable | F24 |
| Fraction de volume | V_phase/V_total | 1 | O/E ; segmentation, porosité ou composition, pas mesure de capacité | F24 F27 F30 |
| Pas moléculaire Δx | différence de positions successives détectées dans trajectoire | m ; L | O/E ; résolution instrumentale et charge | F23 |
| Fréquence de pas k_step | événements détectés par durée | s⁻¹ ; T⁻¹ | O/E ; distribution d'attente non déterminée par moyenne | F23 |
| Flux chimique j_ATP | quantité ATP consommée par temps | mol/s ; NT⁻¹ | O/E ; biochimie et frontière ; compte molécules/s équivalent via N_A | F23 F28 |
| Ratio de couplage n_ATP | ATP consommée par pas (nombres, ou rapport taux) | 1 | E ; condition charge et état, pas universalité | F23 |
| Travail par pas w_step | intégrale force·déplacement ; FΔx pour force constante colinéaire | J ; ML²T⁻² | E ; sous charge réelle, signe direction | F23 |
| Rapport mécanicochimique η_m | travail utile par consommation d'énergie libre chimique | 1 | E ; mêmes fenêtres, autres échanges comptés | F23 |
| Débit volumique Q_v | volume traversant surface par durée | m³/s ; L³T⁻¹ | O/E ; direction et débit moyen/instantané | F26 F27 |
| Viscosité dynamique μ_f | contrainte de cisaillement/taux dans fluide newtonien | Pa s ; ML⁻¹T⁻¹ | O/E ; température et rhéologie | F26 F27 |
| Résistance hydraulique R_h | Δp/Q_v | Pa s/m³ ; ML⁻⁴T⁻¹ | E ; linéarité non garantie hors régime | F26 F27 |
| Conductance hydraulique G_h | Q_v/Δp, inverse de R_h au point pertinent | m³/(Pa s) ; M⁻¹L⁴T | E ; non confondre avec conductance électrique | F26 F27 |
| Puissance hydraulique P_h | Δp Q_v lorsque flux unique et bilan approprié | W ; ML²T⁻³ | E ; pompage, pertes, pression dynamique selon frontière | F26 F27 |
| Nombre de Reynolds Re | ρ v ℓ/μ_f | 1 | C ; inertie/viscosité dans écoulement défini | F26 F27 |
| Nombre capillaire Ca | μ_f v/γ | 1 | C ; contrainte visqueuse/tension superficielle | F26 F32 |
| Rapport rectification D_r | rapport débit direct/inverse à même module de Δp, ou pression inverse/directe à même module de Q | 1 | E ; protocoles distincts, divergence si dénominateur zéro ; pas rendement | F26 |
| Tension superficielle γ | énergie d'interface par aire, ou force par longueur | N/m=J/m² ; MT⁻² | O/E ; composition, température, interface | F26 F32 |
| Concentration c_i | quantité matière par volume | mol/m³ ; NL⁻³ | O/E ; état chimique, quantité libre et totale distinctes | F23 F25 F28 F31 F33 |
| Flux molaire j_i | quantité de matière par surface et temps | mol/(m² s) ; NL⁻²T⁻¹ | O/E ; surface, signe, diffusion et advection | F23 F28 |
| Débit molaire ṅ_i | quantité de matière traversant frontière par temps | mol/s ; NT⁻¹ | O/E ; ne pas additionner avec débit énergétique sans bilan | F23 F28 |
| Flux de production de biomasse | masse produite par durée | kg/s ; MT⁻¹ | O/E ; masse humide/sèche, dilution, mortalité | F28 |
| Taux spécifique de croissance | (1/m)dm/dt | s⁻¹ | E ; choisir population, biomasse et fenêtre | F28 |
| Abondance cellulaire | compte de cellules d'une population | 1 | O/E ; échantillonnage, méthode, identité de population | F25 |
| Diversité clonale | entropie statistique des fréquences des clonotypes ou indice choisi | bit/nat ou 1 selon indice | E ; pas mesure directe de mémoire immunitaire fonctionnelle | F25 |
| Affinité biochimique K_D | constante de dissociation à l'équilibre | mol/m³ ; NL⁻³ | E ; modélisation, ne pas confondre avec affinité chimique A_r en J/mol | F25 |
| Amplitude de signal bioluminescent | puissance ou photons détectés par temps selon instrument | W ou s⁻¹ ; ML²T⁻³ ou T⁻¹ | O/P ; proxy d'expression de gène, pas énergie totale de l'horloge | F29 |
| Phase relative Δφ | différence de phase entre oscillateurs définis | rad ; 1 | E ; modulo 2π ; phase bien définie seulement pour signal adapté | F29 F33 |
| Temps de réentraînement | délai pour atteindre phase/régime cible à tolérance fixée | s ; T | E/O ; référence, tolérance, changement d'environnement | F29 |
| Temps d'attente t_w | durée depuis préparation ou changement de régime | s ; T | O ; vieillissement/nonstationnarité, ne pas confondre avec temps de mesure | F30 |
| Volume spécifique v_sp | V/m | m³/kg ; L³M⁻¹ | O/E ; volume thermodynamique selon conditions | F30 |
| Indice de réfraction n_opt | rapport vitesse lumière vide/milieu (modèle pertinent) | 1 | O/P ; proxy de volume via relation/calibration appropriée, pas mesure directe universelle | F30 |
| Fréquence Raman décalée | différence de fréquence diffusée et incidente | Hz ; T⁻¹, ou nombre d'onde m⁻¹ | O/E ; spectre, résolution, calibrage, interprétation structurale indirecte | F30 |
| Profil d'expression | compte normalisé, intensité de marquage, concentration selon mesure | compte / 1 / mol m⁻³ | O/P/E ; comparer même plateforme, réplicats et normalisation ; distances sans signification SI générale | F31 |
| Distance entre profils | métrique choisie appliquée à profils comparables | unité de coordonnées ou 1 normalisée | C/E ; géométrie dépend normalisation et variables | F31 |
| Temps de convergence observé | durée jusqu'à voisinage de référence selon tolérance | s ; T | E ; pas preuve formelle d'attracteur global | F31 |
| Longueur totale d'un réseau L_total | somme de longueurs d'arêtes présentes | m ; L | C/O ; représentation, résolution et seuils | F27 F32 |
| Longueur de plus court chemin | somme des poids le long du meilleur chemin selon graphe | m ou unité des poids | C ; dépend poids et réseau, distinct de débit/latence | F27 F32 |
| Fraction de nœuds restant connectés | nombre restant relié après perturbation / effectif initial selon contrat | 1 | C/E ; choix des pannes et source de mesure | F27 |
| Aire d'interface A_s | aire géométrique d'une interface | m² ; L² | O/E ; multiplicité interfaces, épaisseur | F32 |
| Taux service μ_s | unités de tâche traitées par temps | tâche/s ; T⁻¹ | E/O ; dépend charge, service, tâche définie | F33 |
| Intensité d'utilisation ρ_q | λ_arrivée/μ_s dans modèle simple un serveur | 1 | E ; ne suffit pas à toute distribution de délais | F33 |
| Occupation/file N_q | nombre d'éléments présents ou en attente | compte ; 1 | O/E ; scope (en service inclus ?), moyenne vs instantané | F33 |
| Temps de séjour W_q | durée arrivée–départ selon scope | s ; T | O/E ; stationnarité/stabilité et moyenne finie pour relations de flux | F33 |
| Prix dual λ_dual | multiplicateur associé à contrainte de capacité | unité objectif / unité capacité | C ; pas nécessairement prix monétaire ni puissance physique | F33 |

### 10.2 Relations établies sous conditions (ne pas composer par analogie seule)

| Relation | Domaine de validité et interprétation | Piège à éviter |
|---|---|---|
| Π_K=A_f²Ω²/(gℓ) | Pendule idéal forcé verticalement et séparation des temps ; dans approximation classique le seuil simple de stabilisation inversée correspond à Π_K>2. Longueur, excitation et gravité conjointement pertinentes. | Seuil non universel à tout pendule réel ni tout mouvement entretenu ; ne pas confondre énergie instantanée et stabilité. |
| Δℓ/ℓ≈α_L ΔT | Dilatation uniaxiale petite perturbation, conditions mécaniques/thermiques explicites ; courbure du bilame dépend aussi épaisseurs et modules. | Une déformation thermique ne constitue pas un thermostat régulé en boucle fermée sans autres éléments. |
| σ_m≈E_t ε_m | Relation uniaxiale linéarisée autour d'un état et pour branche locale | Remodelage osseux, fatigue et hystérésis ne se déduisent pas de Hooke seul. |
| W_m≈FΔx ; ΔG_mol=Δμ ; w_chim≈n_ATP Δμ/N_A | Moteur à étapes, travail mécanique sous force définie, potentiel chimique exprimé en J/mol et nombre de molécules converti avec N_A. | ATP consommé par pas n'est pas un invariant universel ni un coût égal à k_BT. |
| Δp=R_h Q_v, P_h=Δp Q_v | Régime hydraulique décrit, unité et signe cohérents, Q_v volume/time ; si conduit cylindrique rigide, écoulement stationnaire, laminaire, incompressible, newtonien, R_h=8 μ_fℓ/(πr⁴). | Ne pas appliquer à toutes valves, bulles ou tubes biologiques élastiques ; les non-linéarités font précisément partie du phénomène. |
| ṅ_i = ∫ j_i·dA | Flux molaire intégré à frontière définie, compléter production interne et accumulation | La croissance de l'organisme n'est pas égale à un seul nutriment ; symbiose change bilan et frontière. |
| R=module(Σ_j exp(iφ_j)/N) | Paramètre d'ordre de phases ; N et phase bien définis | R=1 ne démontre pas mécanisme unique, stabilité future ni absence de couplage externe. |
| E_γ≈2γA_s ; Δp=γ(1/R₁+1/R₂) pour une interface à courbures définies | Tension superficielle uniforme, équilibre capillaire ; facteur deux pour deux interfaces du film de savon selon géométrie. | Minimum local ≠ global ; gravité, mouillage et pinning peuvent modifier équilibre. |
| L̄=λ W̄ | Loi de Little pour système stable, mêmes conventions pour population, flux d'entrée et séjour, moyennes bien définies ; Little 1961. | N'apporte pas de loi sur l'énergie ni une preuve de synchronisation ; pour file seule, W_q et L_q avec conventions cohérentes. |
| ∂objectif/∂capacité comme prix marginal | Optimisation avec dualité forte et régularité appropriées ; le multiplicateur peut fournir borne/sensibilité sous les hypothèses | Pas une monnaie universelle de ressources, ne pas additionner prix dual calculé et énergie sans relation de coût. |

### 10.3 Compléments transversaux proposés par DeepSeek/Grok

Ces définitions peuvent être utiles aux fiches confiées à l'autre agent, sans prétendre valider ces fiches :

- Conductance électrique G=I/V en siemens (M⁻¹L⁻²T³I²), et résistance V/I en ohms (ML²T⁻³I⁻²) sous régime ohmique. Dans une matrice idéale de conductances, une somme de courants exprime un produit matriciel analogue ; précision, non-linéarité, conversion et lecture ont des coûts distincts.
- Potentiel membranaire V_mem = potentiel interne − externe, V (ML²T⁻³I⁻¹) ; gradient spatial V/m. Une image de fluorescence est souvent un proxy de potentiel et doit être calibrée.
- Sensibilité de carte de réponse J_{ij}=∂y_i/∂θ_j (unités y_i/θ_j), rang/nullité (1). Une direction noyau ∂y=0 n'est pas une invariance finie, ni une preuve d'inaccessibilité sous toute observation. Dans une matrice de mesures bruitées, seuil de rang numérique dépend tolérance et normalisation.
- Information effective : dans le contrat discret de Hoel et al., I(intervention;effet), intervention uniformisée sur répertoire spécifié ; bit/nat (1). Comparaison entre niveaux change le répertoire d'interventions. Une mesure d'efficacité informationnelle ne prouve pas d'irréductibilité physique.
- Empowerment (mesure existante) : capacité du canal des actes vers observations futures sous état, horizon, distribution et bibliothèque d'actions définis, généralement max_{p(A)} I(A;O_futur) ; bit/nat (1). C/E, pas agencité b, pas pouvoir causal absolu ni capacité physique mesurée directement. Source primaire à consulter : [Klyubin, Polani, Nehaniv, *Empowerment: a universal agent-centric measure of control*, IEEE CEC 2005](https://doi.org/10.1109/CEC.2005.1554676) (A, [texte auteur](https://uhra.herts.ac.uk/id/eprint/282/1/901241.pdf)). Pas qualification de priorité ni calcul.
- Masse/densité de population, vitesse, fraction agrégée, temps de collision et taille de groupes peuvent décrire un collectif civil ; ils sont des mesures d'organisation locale, pas une unité nouvelle d'intelligence collective. Aucune conception de véhicule ou stratégie de commande proposée.

### 10.4 Articulation registre/corpus

| Famille documentaire | Grandeurs observées ou estimées à garder ensemble | Coûts et variables latentes à ne pas oublier |
|---|---|---|
| F21, F22 | forçage, vitesse/phase, température, déformation, gain, temps de réponse | source externe d'énergie, frontière mécanisme de régulation, dissipation |
| F23 | pas, force, flux ATP, travail par pas, température | fluctuations, charge, état moléculaire, bilan libre-énergie |
| F24 | contraintes, taux/cycles, masse et géométrie osseuse | état biologique, nutritif, durée/voies cellulaires, mesure minérale proxy |
| F25, F31 | populations, diversité/profils, affinité, délai, sortie | échantillonnage, histoire latente et coût de maintien ; pas identification par une seule observable |
| F26, F27 | pression, débit, conductance, géométrie, longueur réseau, temps | alimentation, pertes, modèles non linéaires, environnement/instrumentation |
| F28 | flux matière, métabolisme, croissance, seuils nutritionnels | frontière hôte/symbionte et coûts séparés, dépendance/complémentarité |
| F29, F30 | phase, température, indice/signal proxy, temps d'attente et réentraînement | état latent, vieillissement et nonstationnarité ; pas mélange des mécanismes biologiques/physiques |
| F32 | aire, tension, frontière, temps de relaxation, longueur réseau | coût de préparation/lecture et minima locaux ; pas optimalité garantie |
| F33 | taux de service, demande, capacité, file, séjour, multiplicateur | concurrence implicite, délais, contraintes et échelles ; stabilité conditionnelle |

Sources nouvelles de relations : [Little, *A Proof for the Queuing Formula: L=λW*, Operations Research 9 (1961)](https://doi.org/10.1287/opre.9.3.383) (T, [article original accessible](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/9/2055/files/2020/05/ContentServer.pdf)), [Kelly et al. 1998](https://doi.org/10.1057/palgrave.jors.2600523) (A/T), [source Kapitza 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6117283/) (T), [méthodes de Timoshenko](https://doi.org/10.1364/JOSA.11.000233) (A/T), autres sources liées dans les fiches F21–F33. La réserve de b demeure, aucune nouvelle mesure ou hypothèse quantitative de structuration n'a été ajoutée.

## Complément de rattachement aux fiches F34–F38

| Fiche | Observable/quantité existants (voir tableaux de conventions) | Relation ou limite à conserver |
|---|---|---|
| F34 | Potentiel membranaire (V), concentrations ioniques (mol m⁻³), distribution des formes et temps de régénération (s) | Mesures du support versus forme restaurée ; statut de mémoire physique à préciser, pas une mesure universelle en bits. |
| F35 | Nombre d'états/nœuds (comptage), conductance (S), rang/noyau d'une carte de réponse selon dimensions entrée/sortie | Directions invisibles au premier ordre ≠ invariance globale ; borne prépubliée dépend du graphe et des poids, ne pas confondre avec nombre de forêts. |
| F36 | Concentration ionique/nutriment, potentiel membranaire, temps, vitesse de propagation et flux | Couplage métabolique/électrique sous environnement et conditions spécifiques, mesures/proxy séparés. |
| F37 | Conductance (S), tension (V), courant (A), précision numérique, nombre d'opérations, durée, énergie instrumentée (J) | Conversion et lecture non gratuites ; calcul analogique approximatif, coût total et erreurs, pas d'économie universelle. |
| F38 | Paramètres estimés, erreur d'estimation et de sortie, variance dans unité de sortie au carré, cadence (s⁻¹), coût calcul/mesure | Convergence et contrôle de variance sous hypothèses d'identification ; stabilité/temps de mise à jour distincts. |
| RDG1/RDG2 | Efficacité informationnelle selon métrique et interventions ; règles/indicateurs de décisions collectives | Mesures conditionnelles et analogies, pas d'une grandeur d'agencité imposée ni d'une équivalence physique. |

Les 56 nouvelles entrées et neuf relations conditionnelles de la section 10 complètent les 10 ensembles initiaux ; le tableau de rattachement ci-dessus précise des usages, sans postuler de nouvelle grandeur ni relation fondamentale.
