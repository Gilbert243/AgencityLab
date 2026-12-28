# Contre-expertise indépendante du diagnostic M-SLAB L2 et portée L3

**Campagne 001 — contrôle ciblé du 28 décembre 2026.** Le diagnostic supplémentaire est postérieur aux observations initiales, non une campagne de confirmation indépendante préenregistrée. Ce rapport ne revendique ni nouvelle théorie ni mesure matérielle.

## Contrôle effectivement réalisé

La vérification Python `verify_diagnostic.py` ne charge ni l'implémentation Node de L2 ni ses oracles. Elle relit les paramètres et sorties exportés dans `L2-diagnostic.json`, construit indépendamment les ensembles admissibles sur les petites grilles entières, contrôle les témoins, les coûts comptables, les trajectoires et l'ensemble des groupes. Exécution :
```sh
python audit-live/verify_diagnostic.py > audit-live/diagnostic-audit.json
```
Résultat : **136 250 contrôles, 5 760 enregistrements de tour, 2 880 séquences, aucune divergence**. SHA-256 du fichier d'entrée : `98a5d69b14909488469d52e61402443ce5bb758ebdf0cb5307121dad5ce130c2`. La sortie conserve les cas inéligibles, les effectifs de tous les groupes et les contrôles par famille.

Le plan croise K∈{6,8,10,12}, s∈{2,3}, δ∈{1,2,3}, l'horizon H∈{δ,δ−1} et deux axes de conservation : 96 scénarios, 10 politiques, trois budgets (non borné, 64, 128 bits). L'allocation initiale q=(s,s) est réalisable. La limite totale 2K ne se sature jamais car chaque coordonnée appartient à [1,K]. Ce ne sont pas 96 systèmes matériels indépendants : les répétitions dérivent d'un même dessin structurel.

## Séparation exacte : information contre horizon d'écriture

Première exigence : q_i=s, i∈{1,2}. La seconde est q_1+q_2=2s+δ. À chaque écriture atomique, une seule coordonnée varie de ±1. Le premier tour a un horizon nul : aucun état d'allocation ne peut enregistrer l'identité de l'ancienne exigence en changeant une coordonnée.

- H=δ : l'état joint unique est (s,s+δ) pour i=1 et (s+δ,s) pour i=2. Tous ces points sont dans le domaine. Incrémenter δ fois l'axe libre réalise la tâche nouvelle en préservant l'ancienne à chaque état discret.
- H=δ−1 : même la nouvelle tâche seule est inaccessible. La hausse de la somme par opération est au plus 1, et sa hausse requise est δ. La faisabilité statique de l'état joint persiste ; la conservation de toute l'information ne peut réparer cette limite d'horizon.
- Mémoire réduite à q : pour les deux anciens axes, l'état initial, la nouvelle demande, les paramètres publics, l'horizon, le programme et les contraintes de support sont identiques. Les états finaux joints requis sont distincts. Une politique déterministe ne peut réussir les deux histoires ; un tirage aléatoire ne garantit pas chacune, et sous équiprobabilité son taux moyen est au plus 1/2. La mémoire d'un bit distinguant les axes suffit ici puisque s est lisible dans q. Cette preuve n'est ni une borne générale du nombre de bits d'apprentissage ni une revendication de priorité.

Les contrôles retrouvent 24/48 succès conjoints pour paramètres-seuls lorsque l'horizon est suffisant. Avec H=δ−1, l'oracle lui-même échoue dans les 48 scénarios, à tout budget. La coïncidence des réussites terminales et continues ici découle de la construction monotone ; elle ne généralise pas aux autres trajectoires.

## Politiques, budgets et résultats

H suffisant, 48 scénarios par ligne ; chiffres = succès conjoints sur 48, avec coûts globaux non confondus avec capacité locale.

| Politique | Sans limite | 64 bits locaux | 128 bits locaux |
|---|---:|---:|---:|
| Paramètres seuls | 24 | 24 | 24 |
| Approximation grossière | 36 | 36 | 36 |
| Full / summary / limited / redundant (chacune) | 48 | 0 (48 débordements) | 48 |
| Région exacte | 48 | 12 (36 inéligibles) | 36 (12 inéligibles) |
| Adaptative | 48 | 12 (36 débordements) | 48 |
| Archive / archive-limited (chacune) | 48 | 48 | 48 |

Le coût maximal local sans plafond observé est de 77 bits pour les historiques exacts, 152 pour la région, 44 pour l'approximation, 79 pour l'adaptative. Les archives atteignent seulement 6–8 bits locaux, mais stockent 69 bits externes et relisent 1 776 bits au total sur les 48 seconds tours adéquats (37 bits par tour). Cette victoire locale n'est pas une victoire en mémoire totale, énergie ou communication ; la comparaison dépend de la contrainte effectivement imposée. Les coûts de représentation concernés sont ceux du modèle, pas des mesures d'une implémentation physique.

**Correction d'interprétation de l'approximation** : ses 36/48 proviennent de la relaxation du masque et du choix déterministe du planificateur. Pour s=3, axe 2, tous les cas d'horizon suffisant échouent ; la nouvelle tâche seule reste atteinte. Par exemple K=6, δ=1, les deux masques sont distincts (38 et 92), mais la trajectoire choisie est identique, (3,3)→(3,4). Un autre planificateur peut, dans ce corpus structuré, exploiter cette distinction et l'état q. Le résultat ne démontre donc pas une impossibilité informationnelle pour la représentation approximative. Les 24/48 paramètres-seuls ont, eux, une justification d'indiscernabilité exacte.

## Antériorités ciblées

- Luo et al. (2015), travail sur l'approximation linéaire par morceaux des flux, DOI [10.1109/ICDE.2015.7113282](https://doi.org/10.1109/ICDE.2015.7113282), [PDF auteur](https://www.ee.columbia.edu/~zgli/papers/ICDE-2015-Stream.pdf). Résumé et première page consultés ; la représentation compacte de contraintes et la conservation d'une erreur bornée sont établies, sans le contrat particulier de délai d'écriture du diagnostic.
- Peng, Giampouras, Vidal (2023), [The Ideal Continual Learner: An Agent That Never Forgets](https://proceedings.mlr.press/v202/peng23a.html), PMLR 202:27585–27610 ; résumé et passages du PDF primaire consultés. Le recours aux intersections d'ensembles d'optima comme information à préserver est déjà explicite. L2 ajoute ici un contrat opérationnel de réallocation, mais ne revendique pas une nouvelle théorie de l'apprentissage continu.
- Walter, Piet-Lahanier (1990), [Estimation of parameter bounds from bounded-error data: a survey](https://doi.org/10.1016/0378-4754(90)90002-Z), résumé éditeur consulté. L'identification ensembliste et l'intersection de contraintes compatibles avec les observations constituent des méthodes établies. L3 ne peut revendiquer comme nouvelle la simple conservation d'un ensemble de paramètres admissibles.
- Knoblauch, Diethe (17 décembre 2026), [Optimal continual learning, revisited](https://arxiv.org/abs/2612.28835), résumé primaire consulté. L'audit formalisé signale que les énoncés mémoire de leur article de 2020 sont faux sous l'ancienne définition, puis obtient des résultats de complexité et mémoire sous une définition réparée et pour une famille expressive de tâches. Les résultats ne sont pas universels pour les classes structurées (intervalles). **Ne pas justifier M-SLAB par l'ancienne nécessité générale de mémoire parfaite** ; la séparation du bit dans la paire L2 repose sur sa preuve autonome.

Les antériorités ne sont pas toutes examinées au texte intégral ; ce contrôle ciblé n'est pas une qualification internationale exhaustive. La séparation horizon / information est une illustration rigoureuse de mécanismes connus, non une découverte internationale démontrée.

## Limite et prochaine épreuve L3

Le protocole de calibration L3 est une proposition de réalisation sur banc à basse tension, ou mesure de longueur de référence. Aucun appareil, donnée de calibration, mesure de dérive, coût énergétique ni observation biologique n'a été acquis. Les paramètres g,d et leurs transformations sont ajustés dans un modèle ; ils ne démontrent pas une restructuration matérielle de l'instrument.

Pour le modèle affine fixé, les bornes déterministes d'erreur aux sommets d'un rectangle d'incertitude sont pertinentes si le domaine et les bornes d'incertitude sont valides ; elles n'établissent ni une probabilité de couverture, ni la validité hors contexte. Une boîte indépendante peut être trop conservatrice lorsque les incertitudes sont corrélées. Une garantie discrète ne couvre pas le temps de stabilisation, les transitoires, le bruit ou les dérives entre relevés.

L'équivalence des deux mécanismes L2 et L3 doit être mise à l'épreuve, pas postulée : obtenir deux histoires d'étalonnage qui partagent réellement la même configuration de départ observable mais possèdent des ensembles de sorties admissibles disjoints, avec marges d'incertitude indépendamment établies. Comparer ensuite l'intervention conservant les informations et celle ne conservant que le réglage, sous ressources comparables. Répéter avec un délai insuffisant défini par des limites de transformation mesurées : borner toutes les actions réalisables avant d'utiliser le terme impossibilité. Les écritures entières L2 ne sont ni des secondes ni des joules.

## Verdict

- **Validé sur modèle** : séparation exacte information/horizon, 10 politiques et comptabilité du corpus contrôlées indépendamment.
- **À corriger dans toute interprétation** : approximation ≠ indistinguabilité démontrée ; archivage ≠ économie globale ; absence de saturation matérielle dans le plan.
- **Acquis classique spécialisé** : distinguer la faisabilité statique, l'atteignabilité et l'identification des contraintes historiques.
- **Non établi** : portée matérielle L3, originalité scientifique générale et supériorité physique d'une organisation de mémoire. Le protocole est un point de départ, pas une observation.
