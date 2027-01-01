# Confrontation 03 — électromécanique et système triple : quotient, impédance, frontière thermique

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab, campagne 10. Relecture croisée des rapports [T05](../T05/RAPPORT.md) (§3 P, §4 O) et [T07](../T07/RAPPORT.md) (§2 bilan, §§3–6 fermeture des modes cachés). Vérification analytique des deux structures, puis contre-témoins conditionnels de composition. Aucune modification des carnets originaux ; aucune expérience matérielle, loi nouvelle ou agrégation agencitique.

## 1. Contrôle de T05 : quotient et impédance

Dans T05-P, le stockage H_e=Q_e²(d−x)/(2a) donne u_c=∂_{Q_e}H_e et F_c=−∂_xH_e ; avec Q̇_e=i, le couplage réciproque annule exactement les échanges énergétiques internes. La dérivée Ḣ=Fv+V_s i−ηv²−Ri² est correcte. Elle décrit un bilan électromécanique, pas l'énergie totale d'un corps qui garderait la chaleur. Le cas L=0,R>0 est un changement de classe vers le RC algébrique/résistif, et le modèle à inductance finie ne doit pas être évalué naïvement en L=0.

Pour la perturbation mécanique de pulsation ω et un biais fixe en tension, l'équation RδQ̇+M_QδQ+C_xQδx=0 entraîne δQ=−C_xQ δx/(M_Q+iωR). La force conjuguée fournit K_eff=K−C_xQ²/(M_Q+iωR). Avec la convention exp(iωt), sa partie imaginaire est positive, et le travail cyclique injecté par l'interface est πX² Im K_eff. Le calcul de ∫Ri²dt avec i=δQ̇ donne cette même valeur au second ordre. La source continue à tension fixe fournit V_s∫Q̇ dt=0 dans le régime périodique. Les nombres de T05 (4/3+2i/3 et 98/51+16i/51, rapport des pertes 17/8) sont corrects.

Réserve de composition : lorsque les pertes sont redistribuées ou conservées comme énergie interne, la périodicité du seul mouvement ne signifie plus celle de l'état complet. L'identité de travail par cycle exige une réponse électrique périodique et un domaine de linéarisation où les coefficients sont les mêmes. Si R dépend de T et si la seule excitation depuis l'équilibre sans courant est petite, les pertes sont d'ordre X² ; la dérive thermique peut être de cet ordre sur un premier cycle, sans modifier la réponse au premier ordre. Sur un long horizon fermé, l'accumulation de chaleur peut invalider ce point de linéarisation. La quantité de chaleur produite n'est pas sa température ni son entropie sans modèle d'échange. Cela ne contredit ni T05 ni T07.

Pour T05-O, les invariants de permutation S=Q₁+Q₂, N=Q₁²+Q₂² déterminent bien la paire **non ordonnée** par la somme et le produit (S²−N)/2. Avec h=(d−x)/a :

    R Ṡ=V₁+V₂−hS,
    R Ṅ=2(V₁Q₁+V₂Q₂)−2hN.

Pour V₁=V₂, le modèle mécano-électrique se ferme sur x,p,S,N. Sous interventions sélectives, à charges permutées, ΔṄ=2(V₁−V₂)(Q₁−Q₂)/R ; le signe annoncé dans T05 est correct. À N=S²/2, les charges coïncident, donc le quotient a un stabilisateur, pas nécessairement un défaut mécanique.

## 2. Condition de composition avec un corps thermique commun

Raccordons aux deux branches un corps thermique commun uniforme, capacité C_th>0, refroidissement H_th(T−T_r), dissipations de frottement et des deux résistances intégralement déposées dans ce corps. Supposons que la capacité électrique C(x) et le ressort du modèle T05 ne dépendent pas de T (sinon ajouter le couplage thermoélastique/diélectrique réversible et une constitutive thermodynamique compatible). R(T)>0 est la même résistance pour les deux branches. Le stockage total H+ C_th T satisfait alors

    (H+C_th T)̇ = Fv + V₁Q̇₁ + V₂Q̇₂ − H_th(T−T_r).

La puissance de chauffage résistif est exactement

    P_R = [(V₁−hQ₁)² + (V₂−hQ₂)²]/R(T).

Pour V₁=V₂=V, elle devient (2V²−2VhS+h²N)/R(T). La puissance électrique de source est V Ṡ, également déterminée. Ainsi **le quotient (x,p,S,N,T) est fermé** pour le modèle à corps thermique commun, résistances et interfaces symétriques et tension commune. Il détermine l'énergie et la production d'entropie du contrat, après ajout des flux de refroidissement et du frottement selon T07. C'est une condition suffisante de composition physique de cette réduction : chaque quantité requise de la nouvelle interface est constante sur ses fibres et les dérivées réduites restent calculables. L'hypothèse de corps homogène peut être limitée par les temps de diffusion, le réservoir idéal doit rester distinct des stocks finis, et le quotient ne garantit pas la préparation des charges à partir de n'importe quel état.

Ce résultat ne requiert pas que les charges cachées possèdent toutes la même variable de mode énergétique. T05 réduit par la permutation, en conservant deux polynômes symétriques, alors que T07 réduit les modes inductifs découplés par sommes d'énergies. La condition R_h=r(T)I de T07 est nécessaire et suffisante pour **sa** agrégation par énergie seule, à ports cachés nuls et préparations arbitraires ; elle ne doit pas être transposée aux charges RC où le terme de source est linéaire en charge. Le terme de puissance −2VhS montre précisément pourquoi le S de T05 est pertinent pour la fermeture sous tension commune.

## 3. Deux mécanismes de rupture distincts

**A. Port sélectif.** Reprenons le témoin de T05, h=3/4,R=1, charges (1,2) ou (2,1), V₁=1,V₂=0. Même position, moment, S,N et stockage électrique 15/8 J aux unités réduites choisies. Mais

    P_R(1,2)=37/16, P_R(2,1)=13/16, ΔP_R=3/2.

Le chauffage du corps commun produit donc immédiatement deux dérivées thermiques différentes de 3/(2 C_th), malgré la même énergie initiale et la même température. Le bilan n'est pas violé : la puissance électrique de source et la variation de stockage diffèrent elles aussi, selon Q̇₁. L'effet apparaît dans cette classe même si l'on connaît parfaitement l'énergie totale. Cela confirme le contre-exemple général de T07 : les ports sélectifs détruisent une symétrie dont le quotient dépend.

**B. Frontière thermique sélective, même commande électrique symétrique.** Prenons V₁=V₂=0, h=3/4,R=1, mêmes charges permutées. Les pertes électriques totales sont égales, 45/16, et le quotient électromécanique isotherme de T05 reste exact. Mais raccordons la première résistance au seul corps thermique A mesuré et la seconde à un corps B séparé (résistances supposées indépendantes de la température dans ce contre-témoin). Les températures initiales A et B peuvent être égales à T₀; les capacités thermiques sont positives. Les puissances transférées au corps A valent 9/16 ou 9/4, donc ΔP_A=−27/16, alors même que P_total est identique. Le bilan total du système à deux corps demeure correct et les deux productions d'entropie sont non négatives. La température de A, manifestation effective particulière, distingue seulement la réalisation matérielle des branches. L'élément causal distinct est ici le raccordement thermique, pas une action sélective électrique ; il montre pourquoi l'équivalence d'un sous-système doit être requalifiée après interconnexion. Si la résistance de chaque branche dépend ensuite de sa température locale, la dissymétrie thermique peut en retour rompre également le quotient électromécanique.

Plus généralement, si une fraction connue w_j∈[0,1] de chaque perte est déposée dans le corps observé et le complément comptabilisé ailleurs, le flux y est w₁P₁+w₂P₂. Sous tension commune et résistances identiques, la différence après permutation des charges vaut (w₁−w₂)(P₁−P₂). Le flux est donc invariant sur **toutes** les fibres de permutation pour toutes charges et tensions admissibles qui permettent P₁≠P₂ si et seulement si w₁=w₂. Nécessité par le témoin V=0 ci-dessus ; suffisance par symétrie. Cette condition porte sur l'interface thermique déclarée, pas sur toutes les répartitions physiques de chaleur.

## 4. Verdict et qualification

- T05 et T07 traitent deux objets compatibles mais différents : quotient par permutation sous famille d'interventions, et fermeture d'une somme d'énergies cachées sous famille dissipative. Aucun des deux ne garantit automatiquement la stabilité de sa représentation dans un nouvel environnement.
- Pour une composition donnée, il faut que **chaque puissance/flux et chaque loi de frontière requis** soient définis sur les fibres de la représentation réduite, avec des domaines de faisabilité cohérents. Si les ports source, les répartitions thermiques ou les constitutives changent, vérifier à nouveau le contrat. La conservation du total ne suffit pas pour prédire un flux particulier.
- Les deux nouveaux témoins ont été vérifiés par arithmétique rationnelle exacte (contrôle exécuté en Python, module fractions). Aucun modèle de rayonnement, température distribuée, actionneur non idéal ou circuit actif n'est certifié. Les principes de réduction exacte, bilans de systèmes multi-énergie et dépendance aux frontières ont des antériorités fortes (Li–Rabitz, Ramírez et al., références vérifiées de T07). Aucun nouveau principe de physique, résultat matériel ou priorité internationale revendiqué.

La composition légitime est un contrat d'interface entre les structures ; elle ne fait pas de leurs objets une unique géométrie. Une modification de frontière peut perdre l'invariance d'une sortie sans changer les lois physiques générales.
