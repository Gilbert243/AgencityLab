# Agencité et combinaisons macroscopiques — exploration 01
Direction scientifique : Ir Gilbert BEMWIZ — 1 janvier 2027.

## Contrat
Entrée : bilans_fenetres.csv de l'analyse macroscopique vectorielle stabilisée (6 395 fenêtres, 55 trajectoires, 194 472 observations sources). 5 958 fenêtres actives (prélèvement brut >1 J) retenues ; 3 216 stables au critère numérique précédent (316+1950+86+533+42+289). Aucune modification de b ou de ses paramètres. Pas de M,O,D,S,J,Theta théoriques, vitesse ni accélération en prédicteurs. Cibles : Re(B)/T, Im(B)/T, intégrale |b|/T en W·nat, avec B=∫b dt. L'erreur complexe est la moyenne de la distance euclidienne des deux composantes. Les trois régressions sont indépendantes ; elles ne garantissent pas l'inégalité physique |B|≤∫|b|dt pour les prédictions conjointes.

## Protocole
Pour chaque échelle 10, 30, 60 s : réserver F03/F04/F05 dans 001, et alternativement chaque graine dans 002. Transferts dans les deux sens à 10 et 30 s. 13 tests, dont 9 internes. Pas d'ajustement sur l'ensemble d'évaluation. Comparateur choisi, pour chaque cible, parmi 17 grandeurs physiques par validation GroupKFold (robot, 3 plis) sur entraînement uniquement ; pour le complexe, deux comparateurs univariés éventuellement différents. Régression Ridge régularisée et gradient boosting non linéaire à 70 itérations, 7 feuilles, pour la sélection univariée seulement 20 itérations. Erreur absolue moyenne (MAE) et gain 100(1−MAE candidat/MAE univariée). Test aussi contre la moyenne d'entraînement. Ce criblage est exploratoire, aucune recherche de significativité formelle ; les fenêtres, échelles, stratégies et ensembles d'évaluation ne sont pas indépendants.

K, Ug, Uint=stocks moyens cinétique, gravitationnel, interne relatif à T0. Pg, Pr, Pnet, Pm, Pj, Pd, Ps, Q, Wobs, Pc_obs=énergies transférées divisées par durée (prélèvement, récupération, net, travail moteur signé, pertes Joule, roulement, arrêt, chaleur environnement, travail obstacle et dissipation contact). Pc_obs est une puissance de contact, distincte du Pc théorique. dK,dUg,dUint=variations de stocks par durée. TS=T0 fois production d'entropie par durée, T0=293,15 K confirmé dans les deux moteurs ; TS est une puissance de référence, ne représente pas automatiquement la chaleur ou le coût informationnel. Les ratios de rendement sont des rapports descriptifs à Pg+Pr, non des efficacités universelles. Tous les prédicteurs et leurs formules sont dans le script et le manifeste. Les termes ne sont pas additionnés en un bilan fictif.

## Résultats (modèles non linéaires)
Gains médians en %, sur les 9 tests internes, toutes fenêtres actives | sur les 4 transferts, toutes actives :
| Candidat | Complexe interne | Module moyen interne | Complexe transfert | Module moyen transfert |
|---|---:|---:|---:|---:|
| Bilan joint (27 variables/ratios) |15,4|26,5|2,3|-4,4|
| Stocks/transferts (8) |7,8|7,9|7,9|5,0|
| K, Pm, TS |5,4|7,1|6,0|0,3|
| K, Pg, Q |2,5|2,3|6,8|1,3|
| Conversion/dissipation (10) |-13,1|17,4|-32,2|-1,3|
| Rendements/structure |-8,7|-4,0|-13,6|3,5|
| Pg, Pm, Q |-67,5|-36,0|-58,2|11,0|

Les trois candidats stocks/transferts, K/Pm/TS et K/Pg/Q améliorent l'erreur complexe dans les 13 tests non linéaires (même sur le sous-ensemble stable), mais les gains sont parfois proches de zéro. La régression linéaire ne reproduit pas ce transfert systématique ; son bilan joint dégrade l'erreur complexe dans 3/4 transferts. Pour le module moyen, conversion/dissipation en Ridge améliore les 4 transferts actifs (médiane 19,1%, minimum 2,9%) et stables (19,2%, minimum 10,6%), mais 2/9 seulement en interne (actif). Le bilan joint non linéaire améliore les 9 tests internes pour les deux cibles, sans transfert universel du module. Ne pas assimiler ces gains à une explication causale, ni une prédiction prospective (les bilans du même intervalle sont connus). Comparateur nul : voir tableau complet ; en particulier 001→002 à 10 s, le gain relatif pour le module ne garantit pas de dépasser la moyenne d'entraînement.

## Trois candidats pour maturation
1. Relation complexe de stocks/transferts F(K,Ug,Uint,Pnet,Pm,dK,dUg,dUint), priorité pour transfert.
2. Triplet minimal F(K,Pm,T0*dot(S_irr)), pour joindre état mécanique, conversion et irréversibilité. Alternative compacte F(K,Pg,Q) si la thermodynamique n'est pas renseignée en entropie. Aucun terme universellement nécessaire établi.
3. Relation conditionnelle du module moyen G(Pg,Pr,Pm,Pj,Pd,Ps,Q,T0*dot(S_irr),Pcontact,Pobstacle), à distinguer de la relation complexe. Le contraste entre transfert et validation interne impose de chercher les régimes et leurs comparateurs plutôt que d'affirmer une loi.

Hypothèse audacieuse pour une future campagne préenregistrée : un ensemble dimensionnellement cohérent de stocks, flux et dissipation, conditionné par le régime, peut décrire une partie du flux d'agencité mieux qu'une seule énergie. Éprouver sur d'autres géométries et robots physiquement différents, inclure les fenêtres de repos, distinguer variation de K et K moyen, limiter les prédicteurs redondants, vérifier invariance d'origine pour Ug et normalisation commune. Tester aussi une forme explicite à partir des rapports K/(E_gross+E_recup), W_m/(E_gross+E_recup), T0 ΔS_irr/(E_gross+E_recup) ; cette forme à trois ratios n'a pas été isolément testée ici. L'origine cinématique commune entre b et K, la redondance de bilan, les régimes d'arrêt et la dissipation simulée peuvent expliquer les associations. Aucun statut de loi nouvelle ni d'indépendance de b.

## Reproduction
python combinaisons.py --source bilans_fenetres.csv --out resultats
Script exécuté, 13 partitions × 2 modèles. Notebook vérifié syntaxiquement, non exécuté séparément. Fichiers : comparaison.csv (toutes les mesures), synthese.csv (stable, non linéaire, interne), predictions.csv.gz, comparaison.png, manifest.json (empreinte source).
