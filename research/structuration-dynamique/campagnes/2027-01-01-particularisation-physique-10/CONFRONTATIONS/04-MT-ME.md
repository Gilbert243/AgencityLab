# Confrontation 04 — T04–T05 : une relaxation de port commune, deux bilans physiques distincts

Direction scientifique : Ir Gilbert BEMWIZ, campagne 10. Lecture de T04/RAPPORT.md §§1–2 et T05/RAPPORT.md §3 dans les dossiers de travail contemporains. Comparaison analytique indépendante, pas de nouvelle campagne ni de mesure.

## 1. Exactitude de la réduction

T04 : mécanique quasi statique imposée, deux masses thermiques symétriques de capacité C, température de référence T0, conductance g>0 constante, coefficient thermoélastique γ≠0. La rigidité en régime harmonique périodique après extinction du transitoire vaut

    K_MT(s)=k+Δ_MT s/(s+λ_MT),
    Δ_MT=2T0 γ²/C >0, λ_MT=2g/C >0.

T05 : déplacement imposé petit autour d'un équilibre stable x0, Q0, capacité de plaques C(x)=a/(d−x), source de tension constante, inductance négligée, R>0, sans ajout d'inertie/amortissement mécanique dans la rigidité de l'interface. Pour M=(d−x0)/a>0 et h=−Q0/a≠0,

    K_ME(s)=K−h²/(M+sR)
           =(K−h²/M)+(h²/M) s/(s+M/R).

Donc K0_ME=K−h²/M, Δ_ME=h²/M>0, λ_ME=M/R>0. h est une dérivée croisée de l'énergie et non un coefficient thermoélastique. λ est un taux (s⁻¹) dans les deux modèles, Δ une rigidité (N/m) ; la compatibilité dimensionnelle ne rend pas égales les grandeurs constitutives. La dernière écriture résulte exactement d'une division algébrique. À références K0 et Δ connues, la **réponse mécanique normalisée** z=(K*−K0)/Δ à une fréquence non nulle est identique dans les deux classes :

    z = iω/(λ+iω) = (1+ir)/(1+r²), r=λ/ω.

En particulier (Re z−1/2)²+(Im z)²=1/4, Im z>0 (arc supérieur entre les deux limites). C'est la courbe classique de relaxation de premier ordre, pas une nouvelle géométrie fondamentale. L'égalité z est une équivalence du port mécanique linéarisé, pas de l'espace d'états ni de la matérialité des dispositifs. La correspondance λ augmente quand g augmente et diminue quand R augmente : la variation physique d'une résistance ou d'une conductance ne se transporte pas par simple identification symbolique. λ_ME=M/R n'est pas la variable de flux magnétique λ du modèle hamiltonien complet T05.

## 2. Témoin algébrique transversal unique

Au même ω>0, deux taux r et 1/r, r≠1, donnent z(r) et z(1/r) avec les mêmes parties imaginaires et parties réelles qui somment à 1. Exemple exact r=1/4 et r=4 :

| r | Re z | Im z |
|---:|---:|---:|
|1/4|16/17|4/17|
|4|1/17|4/17|

Preuve : insertion dans la formule ci-dessus. Ainsi le travail cyclique normalisé W/(πX²Δ)=4/17 ne distingue pas les deux cas; les parties réelles et la relaxation libre le font. La correspondance réalisée dans le modèle MT à ω=2, C=15 est g=15/4 et 60 W/K, exactement les témoins de T04 déjà exécutés. Dans les unités réduites T05 (M=3/4, h=−1, K=2, ω=1), choisir R=3 et R=3/16. Alors K0=2/3, Δ=4/3; les deux rigidités effectives valent respectivement 98/51 + 16i/51 et 38/51 + 16i/51. Les pertes égales sont πX²(16/51) dans les unités de travail correspondantes; il ne s'agit pas de comparer ces valeurs réduites numériquement à des joules de T04. Ce deuxième témoin résulte de la même preuve, pas d'un autre phénomène indépendant. Contrôle dimensionnel : R=M/λ, [M]=V/Coulomb, [R]=V/A, [λ]=s⁻¹. Aucune mesure matérielle, aucune extrapolation du modèle hors de la petite excitation.

Sous Δ>0, K0 connu et ω>0, la paire réelle-imaginaire distingue r par r=Im z/Re z. Observer seulement l'amortissement ne suffit pas, mais connaître davantage d'observables résout cette ambiguïté **dans cette classe**. Si γ=0 ou h=0 (biais de charge nul), Δ=0, normalisation impossible et port découplé ; si λ=ω la paire réciproque coïncide. Si les paramètres K0 et Δ sont inconnus, une seule mesure complexe peut être insuffisante. Plusieurs modes, inductance, non-linéarité des contacts, hystérésis, source active, transitoire non éteint, instabilité, dérive thermique ou processus ouverts invalident cette forme réduite ou imposent des paramètres supplémentaires.

## 3. Pourquoi le bilan n'est pas interchangeable

MT : travail mécanique externe F q' ; port thermique interne H12=g(T1−T2). V_MT est une disponibilité quadratique autour de T0, non l'énergie totale. Vdot=Fq'−g d²/T0 avec d=T1−T2. Ce terme de perte approche T0 σ12, où σ12=g d²/(T1 T2), et non un flux de chaleur sortant du système. Les transferts thermiques internes et les modifications de température moyenne d'ordre supérieur doivent être conservés dans un bilan complet. En régime périodique linéarisé, W=∫g d²/T0 dt ; on ne prétend pas une production nulle d'entropie ni un cycle thermodynamique complet réellement fermé.

ME : H_ME est le stockage mécanique + électromagnétique, Hdot=F x'+Vs i−Ri²−η(x')². Dans la réduction L=0, avec tension Vs constante et charge revenant à sa valeur initiale, ∫Vs i dt=Vs ΔQ=0 ; ce n'est pas une annulation instantanée du pouvoir de la source et cela ne couvre ni conversion amont, ni préparation du biais, ni entretien d'une source réelle. Si Vs varie, le terme de travail électrique peut être non nul même pour ΔQ=0. Pour η exclu de la rigidité de l'interface et en régime périodique, W_ME=∫Ri²dt correspond à de la chaleur Joule produite, non à un terme d'entropie déjà déterminé (température du résistif et échanges requis). Avec η>0 inclus dans le port total, il faut ajouter sa dissipation séparée. La source et le pont thermique ont donc des places différentes dans les architectures, et l'identité des rigidités n'impose ni égalité de leurs coûts complets ni égalité de production d'entropie.

## 4. Décision scientifique

Conserver une structure **partagée au niveau de la réponse de port dans la classe de relaxation scalaire**, et les deux mécanismes physiques dans leurs territoires propres. C'est une composition par changement de représentation dûment typée (FA20, FA22, FA29–31), non une fusion des graphes, ports, stockages, effets de source et processus. Le modèle de relaxation de premier ordre et les observables de module complexe sont classiques ; sources primaires déjà vérifiées dans T04 (Biot, Zener) et T05 (Seeger–Boser, van der Schaft–Jeltsema), pas de nouvelle qualification bibliographique exhaustive ici. Le témoin donne un test d'insuffisance de la dissipation scalaire et révèle exactement les hypothèses nécessaires à l'équivalence. Aucune priorité internationale, aucune grandeur d'agencité introduite.
