# État de l'art critique, préparation
Source historique détaillée : 33847a6/04-ANTERIORITES-ET-ORIGINALITE.md ; maturation : 5e9534d/programme-recherche/ch04/SELECTION.md. Relecture directe complémentaire K&D p.9 §6.4, Luo pp.11–12 §VI, et correction TSS 2023. 

| Antériorité | Contrat et résultat | Différence |
|---|---|---|
| Knoblauch, Husain, Diethe (2020), ICML | Optimalité en apprentissage continu, mémoire et complexité; correction ultérieure | Ne pas reprendre les théorèmes invalidés |
| [Knoblauch–Diethe 2026 §6.4](https://arxiv.org/pdf/2612.28835) | Séparation d'histoires, optimalité faible, question slabs d≥2 dans modèle en bits | Notre contrat plus précisément promis, sortie quelconque, sans fonction objectif. Borne a fortiori utile à optimalité faible, qui impose aussi invariance |
| [Luo et al. 2015 §VI](https://www.cse.ust.hk/~yike/icde15.pdf) | Approximation affine streaming erreur maximale, n+2 observations, ε=n² ; sortie droite admissible ou signalement d'infaisabilité; bit décodé par faisable/infaisable | Antériorité directe, élimine priorité générale. M-SLAB utilise deux branches faisables et ensembles de témoins disjoints |
| INDEX, Kremer–Nisan–Ron 1999 | Borne distributionnelle communication unidirectionnelle randomisée | Mécanisme classique, pas contribution autonome |
| Guha–McGregor STOC 2008 ; Assadi–Karpov–Zhang PODS 2019 | Mémoire/passes en LP, optimisation géométrique | Objectif/decisional peuvent séparer des histoires même si témoins se recouvrent |
| Bishnu et al. 2018 | Représentation/interrogation de régions | Obligation plus forte que recherche d'un témoin |
| Dagan–Kur–Shamir COLT 2019 ; Chen–Papadimitriou–Peng FOCS 2022 | Mémoire de prédiction linéaire, apprentissage PAC continu | Contrats statistiques ou dimension croissante; ne résolvent pas directement le contrat présent |
| Statistiques suffisantes, contrôle dual, diagnostic actif, superviseurs | États augmentés, acquisition d'observations et décision sous observation partielle | Explications générales connues ; M-SLAB n'est pas une théorie de transformation endogène |
| [TSS 2022](https://doi.org/10.1007/s10626-021-00354-0), [correction 2023](https://doi.org/10.1007/s10626-023-00384-w) | Après correction de structure d'adjacence, synthèse classique généralement plus efficiente dans banc étudié; validité théorique non annulée | Ne pas présenter TSS comme méthode généralement supérieure, ni preuve de M-SLAB |

## Différentiel exact Luo
Le résultat de décision/faisabilité sous promesse est trivial. Le résultat de recherche reste difficile. Changer uniquement les dernières contraintes dans le gadget Luo n'est pas une réduction immédiate : pour une région convexe commune, projection sur normale commune est un intervalle ; trois intervalles deux à deux intersectants ont une intersection commune (Helly 1D). Notre construction modifie les normales et crée des réponses terminales disjointes. Ce raisonnement ne prouve pas absence de toute autre réduction antérieure.

## K&D
Le §6.4 questionne la croissance de mémoire pour |y−θᵀx|≤ε, d≥2, avec encodage en bits. Précision infinie peut encoder l'histoire ; pas de cardinalité naïve sur scalaires. Contribution possible : version promise orientée témoin. Ne pas annoncer réponse générale à tous modèles ou priorité mondiale. Les preuves Lean rapportées par auteurs n'ont pas été exécutées.

Les comparaisons secondaires reprennent la qualification historique ; pas de nouvelle consultation intégrale de chaque publication. Les références principales ont été reconsultées. Conserver l'analyse de validité et les limites dans 07.
