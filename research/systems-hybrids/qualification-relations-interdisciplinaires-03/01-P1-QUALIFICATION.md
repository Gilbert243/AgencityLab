# P1 — Qualification finale de la frontière mémoire thermomécanique

Direction scientifique : Ir Gilbert BEMWIZ. Source figée : a6dec17a0281fe6d81d599ffc0622c890703f529, dossier relations-fondamentales-2026-12-27. Verdict : **spécialisation exacte de résultats classiques**, modèle mathématiquement valide ; pas de nouvelle loi scientifique ni de mesure physique. Aucun manuscrit de découverte à publier.

## Contrat et bilan physique

Particule overdamped dans un potentiel harmonique U=kz²/2, k>0 N/m, coefficient visqueux γ>0 kg/s, température T>0 K, τ=γ/k en s. À chaque pas Δ>0 s le centre est déplacé de −d u_t (d≠0 m), donc z augmente de d u_t. Les entrées indépendantes, centrées, variance 1, sont indépendantes de la fluctuation thermique. Le facteur a=exp(−Δ/τ) et x=a²∈(0,1). En régime stationnaire relatif, z_t=a z_(t−1)+d u_t+η_t avec innovation thermique indépendante de variance (k_BT/k)(1−x). Le travail signé moyen du saut vaut W=kd²/2 J puisque E[z u_t]=0. W n'est ni E[|travail|], ni le coût total d'un appareil. L'excès d'énergie potentielle U_ex=W/(1−x), q=2W/(k_BT), Q=2U_ex/(k_BT)=q/(1−x). Le bilan moyen idéal donne chaleur nette dissipée W par intervalle, puissance W/Δ. Le centre du piège peut dériver sans borne ; sa course, son actionneur, les impulsions de durée finie, la préparation, la lecture, la synchronisation, la calibration et la génération des entrées sont hors modèle. W et U sont en joules ; q,Q,x et capacités sont sans dimension et ne sont pas des bits. Les contraintes d'énergie moyenne ne sont pas des limites du maximum instantané.

## Antériorité décisive : réduction exacte

White, Lee & Sompolinsky, *Short-Term Memory in Orthogonal Neural Networks*, PRL 92 148102 (2004), [DOI](https://doi.org/10.1103/PhysRevLett.92.148102), [texte](https://arxiv.org/pdf/cond-mat/0402452), éqs. (1)–(4),(8). Les passages des éqs. (2)–(4) ont été effectivement lus. Leur modèle linéaire bruité r_t=A r_(t−1)+v u_t+ξ_t, avec p_j=A^jv, covariance C=Σ p_j p_jᵀ + εΣ A^j(A^j)ᵀ (bruit blanc isotrope de variance ε), donne capacité de rappel m_j=p_jᵀ C⁻¹p_j, diminution relative de l'erreur quadratique optimale. Posons r=z/d, A=a, v=1, ε=(1−x)/q. La covariance est C=(1+ε)/(1−x). Substitution exacte (et non approximation asymptotique) :

- m_j=q(1−x)x^j/(q+1−x).
- C_H=Σ_(j=0)^(H−1) m_j=q(1−x^H)/(q+1−x).
- C_∞=q/(q+1−x).

Le passage de bruit d'innovation ε constant à la trajectoire ε=(1−x)/q est précisément le choix FDT du modèle physique. Il ne change pas la formule de White. La réduction inverse n'existe pas en général : White permet matrices et bruit à amplitude indépendante, P1 impose un scalaire et une trajectoire thermique. La classe P1 est donc incluse dans la classe connue, pas une généralisation de cette dernière. Le compromis de mémoire à long terme et interférence est déjà discuté chez White dans d'autres architectures. Kubo, *The fluctuation-dissipation theorem* (1966), [DOI](https://doi.org/10.1088/0034-4885/29/1/306), donne le fondement FDT, cité dans l'étude initiale. Le processus OU est le modèle harmonique linéaire correspondant ; il n'est pas universel.

Autres sources primaires, passages ciblés examinés (nous ne prétendons pas lecture intégrale de chaque texte) :
- Ganguli, Huh & Sompolinsky (2008), [PNAS](https://doi.org/10.1073/pnas.0804451105), [texte](https://pmc.ncbi.nlm.nih.gov/articles/PMC2596211/), éqs. 1–5 : information de Fisher sur les entrées avec covariance conditionnelle du bruit. Pour le scalaire P1, J_j=q x^j, distinct de m_j qui incorpore aussi les autres entrées comme interférences. Ni J_j ni m_j ne sont une quantité de bits.
- Dambre et al. (2012), [DOI](https://doi.org/10.1038/srep00514), [texte](https://pmc.ncbi.nlm.nih.gov/articles/PMC3400147/pdf/), théorèmes 4,7 et fig.4 : capacités de calcul et bruit. P1 somme les capacités de la sous-famille de cibles linéaires du passé.
- Rodan & Tiño, [texte](https://petertino.github.io/web/PAPERS/esn_jumps.pdf), §§2,6 : covariance et readout linéaire. Carroll (2022) [DOI](https://doi.org/10.1063/5.0078151), [texte](https://arxiv.org/pdf/2201.01605), §C : ajustement de mémoire selon la tâche.
- Takasu & Aoyagi (2025), [DOI](https://doi.org/10.1103/cwvm-s53p), [texte](https://arxiv.org/html/2504.19657v2), éqs. 2,4 et §B.3 : capacité de rappel de RNN bruités, même forme MSE.
- Palomar & Verdú (2006), [texte](https://palomar.home.ece.ust.hk/papers/2006/PalomarVerdu_TransIT2006_gradI_vectorGMMSE.pdf), §III.A éqs.13–15 : estimation et information mutuelle de canaux gaussiens ; attention facteur 1/2 de la convention réelle.

## Optima exacts, limites et correction de bord

Pour H≥2, le signe de la dérivée de C_H est celui de g(x)=1−H(q+1)x^(H−1)+(H−1)x^H. g(0)=1, g(1)=−Hq, et g'(x)=H(H−1)x^(H−2)(x−q−1)<0 pour 0<x<1. L'unique racine est l'optimum non contraint. H=1 : optimum à la limite x→0. Une cible de retard j>0 a sa propre optimum donnée par j(1−x)(q+1−x)=qx. Ce sont des dérivations élémentaires d'une expression connue. La limite x=0 ne représente pas des paramètres physiques finis positifs.

À q fixé, Q≤Qmax impose x≤1−q/Qmax. Si q≥Qmax, il n'existe **aucun x strictement positif** admissible (égalité : seul x=0 dans la fermeture). Si q peut varier et qmax≥Qmax>0, le point de fermeture q=Qmax,x=0 est un supremum approchable avec q=Qmax(1−x), et n'est pas un maximum réalisable à paramètres finis. À x donné, q_opt=min(qmax,Qmax(1−x)), après quoi dans la région de stockage active C_H=Qmax(1−x^H)/(1+Qmax) décroît. Hors de cette région l'optimum est la racine scalaire tronquée au bord. Le cas qmax=0 donne capacité nulle, avec normalisation z/d à éviter.

La limite q→0 et x=1−q² donne C∞→1, mais C_H≤Hq→0 et Q=1/q→∞. Elle ne démontre pas qu'un dispositif fini conserve à coût nul ; le résultat vient de l'horizon infini et de l'énergie stockée. À Q constant une variation de x change la mémoire finie C_H, pas C∞.

## Modes multiples

Pour un système stable linéaire à réponse H_j et entrées indépendantes standardisées, covariance signal Σs=Σ H_j H_jᵀ ; covariance thermique Σth=k_BT K⁻¹ pour matrice de raideur K symétrique définie positive. Par application du résultat de White aux cibles et sommation des traces, C∞=tr[(Σs+Σth)⁻¹Σs]. Posons S=K^(1/2)Σs K^(1/2)/(k_BT), valeurs propres s_i≥0. C∞=Σ s_i/(1+s_i), tr S=2U_ex/(k_BT). Concavité de s/(1+s) : C∞≤n(2U_ex)/(n k_BT+2U_ex), égalité si tous s_i égaux. Pour rang r>0 on peut remplacer n par r ; si r=0, capacité nulle. L'égalité peut ne pas être accessible avec une seule entrée scalaire. Pour entrée gaussienne, I=(1/2)log det(I+S) nats : mesure classique distincte de la capacité de rappel. Ce ne sont ni une borne de Landauer ni une loi de toutes mémoires ; métastabilité, entrées corrélées, lecture avec historique, feedback ou autre support changent le contrat.

## Épreuves réellement exécutées et réalité physique

Le script historique a été réexécuté en V8 avec sortie JSON identique : 1 600 280 comparaisons de grille, 10 000 contrôles Jensen, 20 trajectoires simulées, 4 configurations et 5 répétitions. La contre-expertise a exécuté indépendamment le programme p1-reduction-verification.js en arithmétique rationnelle BigInt : 39 032 égalités/comparaisons scalaires, 21 609 matricielles, zéro divergence. La relation est démontrée mathématiquement, non vérifiée dans un matériau. Les trajectoires sont des simulations, non des observations.

Di Terlizzi et al., [Science 2024](https://doi.org/10.1126/science.adh1823), [données Dryad](https://doi.org/10.5061/dryad.h44j0zpsw) : instruments et traces de piège commutant, archive SwitchingTrap.zip 285,39 MB, 20 traces (10 à 18 nm, 5 à 70 nm, 5 à 280 nm), positions et forces, commutation aléatoire entre deux états fixes du centre. Ce ne sont pas les incréments indépendants à cadence fixe de P1. Comparer éventuellement la relaxation intrapuits avec centre et temps synchronisés ; pas valider le contrat de rappel par simple régression sur ces traces. Archive non téléchargée par économie. Pour une future expérience propre au contrat : piège harmonique calibré, bain contrôlé, entrée pseudo-aléatoire centrée indépendante connue, centre et position enregistrés simultanément, cadence et résolution inférieures à Δ et τ, étalonnage k,γ,T,d ; comparer covariances, biais, travail signé, capacité de rappel sur répétitions indépendantes et coût complet. Sans intérêt scientifique indépendant établi, aucune dépense ni expérience matérielle supplémentaire recommandée.

## Valeur et clôture

Avant : covariance stationnaire, mémoire linéaire bruitée, bilan thermique OU et optimisation scalaire étaient accessibles. Après : démonstration explicite de la spécialisation, correction des limites de faisabilité, reproduction indépendante et documentation interne utile pour dimensionner un mode harmonique. Sans ce travail, aucune connaissance fondamentale inaccessible n'est démontrée ; les méthodes antérieures prédisent la même frontière. La valeur pédagogique du rapprochement ne justifie pas un article de découverte. Clôturer P1 comme résultat classique correctement instancié et conserver sans altérer les historiques.
