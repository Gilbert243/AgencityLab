# Recherche A — étapes 4 et 5 : conséquences intellectuelles et sélection

Direction scientifique : Ir Gilbert BEMWIZ. Suite du rapport publié au commit c9dcb5e. Recherche A uniquement.

## Décision

**A-P est une piste prospective conditionnelle, non un laboratoire ouvert.** Le problème est intéressant, mais les terrains actuels ne démontrent pas encore l'insuffisance d'une combinaison de métaplasticité, identification, géométrie des tâches et contrôle. Une nouvelle antériorité expérimentale très proche impose en particulier de distinguer dérive à biais fixes et transformation des moyens d'apprentissage eux-mêmes.

L'examen de données primaires a identifié deux briques physiques intéressantes : trajectoires mesurées dans des réseaux résistifs apprenants et réponses de dispositifs memristifs à des séquences de commandes. Aucun corpus examiné ne fournit conjointement des trajectories contrefactuelles stratifiées par état du mécanisme de réglage, des fonctions anciennes maintenues à précision spécifiée et des résultats nouveaux à ressources complètes égales. Les assembler numériquement serait possible, mais constituerait un modèle hybride synthétique, pas la confirmation matérielle d'un phénomène. Nous suspendons donc **l'expérience originale lourde** ; les conditions de réouverture sont explicites ci-dessous.

## 4. Conséquences intellectuelles d'un succès

La piste A-P ne consiste pas à prouver qu'apprendre modifie le futur : les étapes 1–3 l'ont déclassé comme observation générale. Elle porte sur ce qu'un système peut encore apprendre **sans cesser de rendre les services dont il est devenu capable**, et sur la possibilité de déterminer ces futurs avant engagement des moyens de transformation.

Cette question dissocie trois grandeurs opérationnelles, sans les réunir dans une métrique artificielle :

1. Un ensemble de réponses disponibles maintenant, à précision et domaine d'entrées spécifiés.
2. Les transformations de l'état physique qui préservent ces réponses durant une trajectoire.
3. Les transformations que les moyens physiques permettent effectivement, y compris leur propre évolution, disponibilité, usure ou renouvellement.

Le deuxième objet est déjà traité par géométrie des contraintes et viabilité ; le troisième par dynamique, contrôle et identification. Il serait erroné de déclarer leur intersection inconnue de la science. L'effet recherché est une **détermination moins coûteuse ou une frontière physique spécifique**, lorsque la combinaison ordinaire de ces théories ne donne pas le même résultat aux mêmes ressources.

Une réussite substantielle ferait gagner trois possibilités :
- concevoir une architecture qui, pour une famille de fonctions bien précisée, réserve certaines ressources avant saturation irréversible au lieu de constater ultérieurement un oubli ;
- distinguer une nouvelle tâche impossible dans le régime de conservation de celle qui n'est impossible que pour la règle d'apprentissage utilisée ; éviter de sacrifier inutilement un service ancien ;
- choisir un diagnostic avant de transformer un système plutôt que tester toutes les futures acquisitions (ces tests pourraient eux-mêmes modifier le support).

La portée serait spécialisée au départ. Un système analogique de capteurs dont la calibration doit être conservée, un matériau qui doit garder une rigidité fonctionnelle tout en apprenant une réponse supplémentaire, ou une architecture reconfigurable pouvant garder un service actif, offrent des conséquences différentes. Ce sont des exemples d'applications *conditionnelles*, non des fonctionnalités démontrées, ni une preuve de transversalité.

**Réussite partielle possible :** une condition nécessaire précédant l'acquisition, qui exclurait certains objectifs coûteux sans faux refus sous son contrat ; un certificat suffisant de petite amplitude accompagné d'une borne de validité temporelle ; une identification moins chère de certains mécanismes de réglage vérifiée sur dispositifs indépendants. La simple construction d'un simulateur prédisant son propre état ne suffit pas.

**Ce que le monde perdrait sans un tel résultat s'il était obtenu :** une méthode de garantie économique ciblée ou une limite physique exploitable. En l'état actuel, aucune connaissance scientifique indépendante ne serait perdue : le programme a gagné en délimitation, non en résultats fondamentaux.

## 5. Sélection : une antériorité intégrée encore plus proche

### 5.1 Dérive des directions théoriquement disponibles et oubli matériel

Sam Dillavou, Marcelo Guzman, Andrea J. Liu, Douglas J. Durian, *Understanding and embracing imperfection in physical learning networks*, [arXiv:2505.22887v2, 17 mars 2026](https://arxiv.org/html/2505.22887v2), [publication APS acceptée, DOI 10.1103/1gpd-w9sc](https://doi.org/10.1103/1gpd-w9sc), [code et données des auteurs](https://github.com/maguzj/imperfect-learning-physical-systems). Niveau : lecture étendue des sections II.1–II.5, III et annexes de la version auteur ; page de dépôt GitHub et description accessibles ; page APS indexée, ouverture intégrale échouée. L'article mesure un réseau analogique de transistors MOSFET dont les conductances dépendent d'une tension de grille et qui ajustent leurs grilles par apprentissage contrastif local.

Le résultat va au-delà de la seule incapacité à apprendre deux tâches incompatibles. Même si une solution commune existe, le réseau peut cycler entre les réponses à cause d'une dérive due aux composants physiques. La vitesse de cette dérive reste importante lorsque le gradient de l'erreur disparaît. Dans l'approximation linéaire de l'article, les directions de courbure nulle n'ont plus de force restauratrice ; elles dérivent sous biais jusqu'aux limites du dispositif. Le modèle associe le Hessien du contraste et un biais propre aux arêtes, mésuré dans des expériences distinctes pour plusieurs cas (annexe E). Il rend compte des erreurs combinées et de l'amplitude des cycles ; la forme exacte des cycles est moins bien reproduite lorsque les hypothèses linéaires et de biais indépendant de l'état deviennent fragiles. Une partie des paramètres géométriques de solution est choisie près des trajets observés ; dans un cas incompatible l'inférence exploite des trajectoires périodiques. Ne pas présenter toutes ces comparaisons comme des prévisions aveugles.

Une correction de commande, l'overclamping (équation 8), maintient le signal de contraste et réduit plutôt la durée du pas en proportion de l'erreur. Elle supprime une grande partie des effets de dérive dans les tâches étudiées ; l'article rapporte des résultats expérimentaux favorables pour une classification binaire de points à faible séparation. Il ne prouve pas une garantie de toutes les acquisitions futures, ni un bilan énergétique total ; certaines comparaisons de régimes temporels nécessitent prudence car le temps d'ajustement varie avec l'erreur.

**Conséquence décisive pour A-P.** Une perte apparente de directions compatibles peut déjà résulter de biais fixes. La simple observation d'un apprentissage qui altère une autre fonction malgré une solution commune, l'errance dans l'espace des solutions ou une différence liée au calendrier d'acquisition ne justifient plus un laboratoire A à elles seules. Le mécanisme dans cette étude n'a pas besoin d'une variable métaplastique acquise : le biais est constant dans l'équation 5, et l'approximation de l'équation 6 fait intervenir la courbure. Le phénomène recherché devrait au contraire dépendre de **l'état propre évolutif du dispositif qui commande ou rend possible un réglage**, après contrôle de ce modèle à biais fixe. Cette étude fournit ainsi un contrefactuel classique intégré et un comparateur matériel fort, non un déficit théorique établi.

### 5.2 Vérification de la disponibilité de données primaires

| Source contrôlée | Ce qui est attesté par la source | Usage possible, limite pour A-P |
|---|---|---|
| Dillavou et coll. 2026, [dépôt code/données](https://github.com/maguzj/imperfect-learning-physical-systems), article ci-dessus | Répertoires petit et grand réseau ; données brutes annoncées, notebook Mathematica de théorie. Contenu des fichiers binaires non téléchargé. | Comparateur empirique à biais fixe, conservation/dérive de tâches alternées. Absence établie dans le modèle principal d'une variable d'évolution du mécanisme de réglage ; données à examiner avant toute autre affirmation. |
| Dillavou, Beyer, Stern, Liu, Miskin, Durian (2024), [article DOI 10.1073/pnas.2319718121](https://doi.org/10.1073/pnas.2319718121), [Dryad DOI 10.5061/dryad.8w9ghx3vx](https://datadryad.org/dataset/doi:10.5061/dryad.8w9ghx3vx) | Métadonnées et README détaillés consultés. Archive 15,76 Mo et scripts MATLAB, mesures répétées des tensions de grille et des tensions nodales sous plusieurs points de test, données d'entraînement/test, durée d'apprentissage entre deux mesures. La page exige une connexion pour télécharger ; pas de téléchargement ni reproduction. | Géométrie et trajectoires réelles de réseaux non linéaires. Accessible sous conditions du site. README ne documente ni vieillissement indépendamment mesuré ni comparaisons contrefactuelles de nouveaux objectifs conservateurs. Mesures discrètes ne garantissent pas continuité. |
| Mazur, Abdi, Sławek, Cechosz, Szaciłowski (2025), [article DOI 10.1007/s12668-025-02027-w](https://doi.org/10.1007/s12668-025-02027-w), [données AGH 2026, DOI 10.58032/AGH/LSZUBJ](https://doi.org/10.58032/AGH/LSZUBJ) | Dépôt primaire V1, CC0, liste publique de 189 fichiers, raw et processed des figures 2, 4 et 6. Protocoles d'impulsions variables (durée, amplitude, polarité et conditionnement), stabilité et réponse plastique. Archive complète 542,2 Mo ; métadonnées et début de catalogue consultés, aucun téléchargement massif. | Candidat calibrage et validation de modèles physiques d'un dispositif évolutif. Ne mesure pas simultanément les fonctions d'un réseau bénéficiaire, ni son budget de commandes complet. |
| Falk et coll. (2023), [dépôt données/code](https://doi.org/10.5281/zenodo.8019474) | Déjà consigné dans étapes 1–3, référencé par article intégral. Données non téléchargées ici. | Contrôle de commutation et adaptation par entraînement : pas de vieillissement physique mesuré ni conservation simultanée continue. |
| Guzman et coll., *Microscopic imprints of learned solutions in adaptive resistor networks*, [données Zenodo 14680897](https://doi.org/10.5281/zenodo.14680897) | Notice primaire indexée : données stockées pendant apprentissage. Ouverture du dépôt échouée. | À qualifier pour diagnostic géométrique ; accès et variables exactes non vérifiés, donc aucun verdict de disponibilité complète. |
| Zohora et coll. (2024), [article](https://doi.org/10.1038/s41598-024-78290-w), [code des auteurs](https://github.com/Nu-AI/Probabilistic_metaplasticity) | Disponibilité du code déclarée dans l'article, précédemment examinée ; pas de reproduction aujourd'hui. Simulation utilisant caractérisations de dispositifs et modèle de ressources auxiliaires. | Comparateur métaplastique de réseau, non preuve d'une action matérielle simultanée et conservatrice. |

Le terrain matériel le plus prometteur est le **réseau de petites dimensions à réglage résistif/memristif** avec dynamique de son mécanisme de réglage identifiée indépendamment. On peut isoler les sorties anciennes, mesurer les commandes, réserver des nouvelles tâches et comparer à un modèle des composants. Le réseau CLLN réel constitue une excellente base de contrôle ; les traces memristives sont une excellente base d'identification de composant. Mais aucune des sources examinées n'offre à elle seule le protocole conjoint requis. Une fusion de ces données ne devient pas une observation physique de réseau. Une deuxième classe élastique ou numérique demeure envisageable, sans dépense ni développement à lancer avant une première classe qualifiée. La transposition numérique fournit des abaques et oracles exacts, mais nos anciennes campagnes en montrent déjà les limites et ne doit pas être le nouveau point de départ par défaut.

## 5.3 Sélection d'une question plutôt que d'une nouvelle équation

Question conditionnelle : dans une classe où une variable interne fait évoluer l'accessibilité des réglages, quelles observations permettent de garantir *avant* l'acquisition la possibilité de conserver des fonctions spécifiées, à budget et horizon donnés ? Peut-on obtenir ces garanties à moindre coût que l'identification complète ou le diagnostic exhaustif des acquisitions ?

Hypothèses concurrentes :

- H0 : géométrie, biais fixes et garde de fonctionnement suffisants. Le modèle de Dillavou couvre l'effet.
- H1 : un état local de santé/plasticité évolutif supplémentaire est nécessaire, mais un modèle multi-états connu puis contrôle sous contraintes suffisent. Zhu et la littérature métaplastique constituent le comparateur direct.
- H2 : une information réduite, obtenue sans solliciter tous les réglages futurs, fournit un certificat robuste moins coûteux d'accès aux transformations compatibles (à fonctions anciennes rigoureusement préservées).
- H3 : aux observations et budgets autorisés, aucune détermination robuste n'est possible pour certains objectifs. Pour avoir une portée nouvelle, il faudrait dépasser une construction classique d'indiscernabilité ou montrer une frontière spécifique et utile au support considéré.

Aucune de ces hypothèses n'a reçu une validation nouvelle. H0 et H1 sont la référence, pas des adversaires à écarter par convention.

### 5.4 Barrière d'entrée et conditions de réorientation

Avant de lancer une expérience, il faut réunir les six éléments suivants :
1. Une classe et un mécanisme de réglage évolutif identifiables, **distincts d'un biais fixe**, dont l'état est mesurable indépendamment des sorties.
2. Des acquisitions nouvelles réellement réservées avant calibration ; un ensemble ancien avec modalités d'usage et tolérances explicites. Une répétition de deux tâches connues ne teste pas cela.
3. Un protocole qui conserve les sorties ou des bornes physiques entre mesures ; pour une expérience non continue, accepter seulement la qualification aux instants observés.
4. Les ressources observables : coût de mesure, temps, consommables, énergie de commande et de maintien, reconstitution après essais, égalité de conditions initiales et disponibilité locale, non seulement un compteur total d'opérations.
5. Un modèle H0 et un modèle H1 calibrés avec données de préparation strictement séparées du test. Pour une réanalyse passive, il faut admettre que l'oracle contrefactuel n'est pas observé ; il ne peut certifier que les actions testées ou les conséquences justifiées par un modèle validé.
6. Une mesure précise du surplus : faux certificats de conservation (aucun dans les cas garantis en modèle exact), couverture des tâches définies en amont, erreur sur observations indépendantes, budget effectivement économisé par rapport à la meilleure méthode standard. En données physiques, des intervalles d'incertitude et un risque préfixé remplacent les garanties numériques abusives.

Un contrôle **économique**, si un corpus éligible est réellement obtenu, serait une réanalyse aveugle de quelques trajectoires indépendantes : évaluer d'abord H0 avec Hessienne/dérive fixe ; ensuite H1 avec état évolutif mesuré ; comparer enfin simple comptage local de cycles, modèle calibré et signature réduite à coût égal. Aucune grande exploration paramétrique n'est nécessaire pour décider s'il existe un signal résiduel. C'est le seul contrôle proposé avant une éventuelle campagne originale ; il n'a pas été exécuté car les données conjointes et indépendantes nécessaires ne sont pas établies.

Abandonner ou requalifier en étude appliquée si H0/H1 explique la prévision à précision et coûts comparables, si la signature exige la connaissance exhaustive du futur, si l'écart provient d'un état mal apparié, si la notion de maintien n'est validée qu'après réapprentissage, ou si le terrain ne permet pas d'obtenir les observations indépendantes. Si seule la prédiction de réponse d'un dispositif isolé demeure, elle doit retourner à la littérature de caractérisation des memristors plutôt qu'être présentée comme un programme d'acquisition cumulative.

## Verdict final de cette étape

Conserver A-P en **réserve scientifique précise, suspension conditionnelle de l'expérimentation originale**. Son intérêt serait un pouvoir de détermination/garantie économique, et non une propriété universelle inconnue. Au contraire de la simple juxtaposition des études, la nouvelle antériorité intégrée montre déjà, sur un réseau physique, des effets de biais, de géométrie et de politique qui dégradent la conservation malgré une solution commune ; elle fournit une explication compétitive et une correction exécutée par les auteurs. La dynamique propre de la disponibilité des moyens reste un terrain possible mais non une lacune démontrée.

Travail effectif : examen de sources primaires nouvelles, sections et annexes de Dillavou 2026, descriptions de corpus et inventaire de leur disponibilité, sélection et critères discriminants. Aucun fichier brut téléchargé, aucune nouvelle expérience ni simulation lancée, aucun matériel manipulé. Aucun besoin établi d'introduire l'agencité. B et M-SLAB demeurent indépendants.
