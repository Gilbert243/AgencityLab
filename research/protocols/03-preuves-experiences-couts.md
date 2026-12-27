# Protocole commun — preuve, expérimentation et coût complet

Adaptation du [plan de recherche](https://github.com/Gilbert243/lobi/blob/ca3e8d6dc4eca5e1886bdfcfebe2eed06a3514ee/docs/recherche/sciences-computationnelles/plan_de_recherche.md), du [bilan méthodologique](https://github.com/Gilbert243/lobi/blob/ca3e8d6dc4eca5e1886bdfcfebe2eed06a3514ee/docs/recherche/sciences-computationnelles/bilan-methodologique-30.md) et de la [qualification CDI](https://github.com/Gilbert243/lobi/blob/ca3e8d6dc4eca5e1886bdfcfebe2eed06a3514ee/docs/recherche/sciences-computationnelles/conservation-dynamique-information/qualification-internationale-materielle/00-RAPPORT-FINAL.md). Respecter en complément les [protocoles spécifiques d'AgencityLab](../../docs/scientific_validation.md).

## Preuve et modélisation
Énoncer domaine, quantificateurs, hypothèses, unités, conditions initiales, opérations autorisées, distinction nécessaire/suffisante et résultat. Identifier les hypothèses physiques et statistiques, validité des approximations, variables inférées et identifiabilité. Une preuve mathématique ne constitue pas une validation physique. Une simulation ne démontre pas une loi universelle. Un test réussi du logiciel ne confirme pas indépendamment la théorie utilisée pour produire les attentes.

## Expérience reproductible
Avant : hypothèse falsifiable, protocole gelé/versionné, métriques, données ou simulateur, comparateurs compétitifs, budgets et règles d'arrêt; justifier échelles, contrôles, répétitions et incertitude. Pour inférences, séparer calibrage et évaluation; tester hors calibrage et garder des données indépendantes si possible. Pour un système hybride, mesurer fonction et maintien des contraintes, pas uniquement la performance locale.

Pendant : conserver versions, commandes, paramètres, graines, matériel, environnement, données brutes et erreurs; signaler toute déviation. Ne pas ajuster a posteriori les seuils ou paramètres pour obtenir le verdict souhaité. Tracer données mesurées, simulées, dérivées, estimées et inconnues séparément.

Après : rapporter dispersion, erreurs, limites et échecs; distinguer tests analytiques, simulations, mesures effectivement instrumentées et expériences humaines/biologiques autorisées. Prévoir réplication indépendante si la revendication le justifie. Pas de mesure d'énergie ou température déduite de simples chronométrages.

## Coût complet
Comparer à qualité, précision, risque, disponibilité, environnement et tâche identiques, ou expliciter le compromis. Inclure coût d'acquisition, préparation, exécution, transfert, mémoire/stockage, données, vérification, repli, maintenance, pièces, infrastructure, alimentation, refroidissement et support du vivant si pertinent. Répartir coûts fixes et récurrents selon horizon et charge; déclarer inclus/exclus et éviter les doubles comptes. Les coûts et ressources restent des vecteurs d'unités distinctes, pas une somme sans justification.
- Calcul : temps réel, mémoire effective, énergie mesurée si instrumentation, complexité et amortissement.
- Physique/biologie : flux entrants/sortants, dissipation, viabilité, fatigue, perfusion, sécurité, durée de fonctionnement, coûts de maintien.
- Système : coût par tâche réussie à garantie comparable, distribution et modes de défaillance.
- L'absence de mesure matérielle interdit d'affirmer un gain matériel mesuré. Une estimation ou simulation peut informer le choix si elle est clairement étiquetée et validée dans son domaine.

## Contre-expertise
Vérifier indépendamment : hypothèses, preuve/calculs, reproduction, cas adverses, antériorités exactes, comparateurs, robustesse et coût. Évaluer si le monde perd une capacité explicative, prédictive ou pratique substantielle sans le résultat. Sinon déclasser ou archiver sans effacer les preuves valides.
