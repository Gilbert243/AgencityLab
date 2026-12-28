# Méthodologie de confrontation des instruments
Direction scientifique : Ir Gilbert BEMWIZ.

1. Définir avant exécution le contrat expérimental (fonction et domaine, tolérances, horizons, observables, coûts). Réserver des configurations non utilisées pour régler le mécanisme. 
2. Construire oracle de vérité sur domaine fini ou preuve analytique ; séparer le générateur de l'oracle. Recueillir les états et témoins positifs, et les certificats négatifs jamais inférés de la non-convergence. 
3. Éprouver des cas compatibles et incompatibles ; modifier une contrainte à fois (ressource, fixation, orientation, horizon, accès) ; s'assurer que le moteur peut infirmer une hypothèse. 
4. Tester les oracles contre un calcul indépendant ou une énumération ; pour la physique calcul KCL, cas divisors connus, invariances et limites, résidus, sensibilité de pas, échelle de conductance et tolérance, contrôles de précision. 
5. Comparer politiques sur mêmes conditions. Compter coût d'information additionnelle, écritures, accès et calcul séparément. Exposer résultats conditionnels et inconditionnels : réussite de la nouvelle tâche, conservation parmi toutes les instances, conservation conditionnelle à acquisition, pertes/restauration, coûts, conflits. Un taux de conservation 100% obtenu sans apprendre n'est pas une réussite.
6. Oracle statique, trajectoire discrète et simulation temporelle ne sont pas interchangeables ; préserver limites et réversibilité propre. Aucune traduction directe en joules. Une validation physique exigera un protocole matériel indépendant.
7. Publier résultats bruts par scénario et réexécuter les sources avant le commit. Préserver tests négatifs, bugs de modélisation et non-résultats ; ne rien présenter comme essai réel sur matériel. 
8. Confrontation ultérieure avec autres IA : harmoniser unités et contrat, importer mêmes cas/exiger même oracle, rejeter toute comparaison qui change la cible. Tester invariances de représentation, proposition d'interchange minimal dans le contrat transversal. 
Le dossier est une boîte à outils préparatoire, pas la campagne originale. Aucun résultat d'optimisation, loi universelle, publication ou application physique n'est revendiqué. 
