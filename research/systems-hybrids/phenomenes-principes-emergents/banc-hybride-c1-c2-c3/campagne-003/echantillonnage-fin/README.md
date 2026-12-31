# Campagne 003 — échantillonnage fin et contre-épreuves C1–C3

Direction scientifique : Ir Gilbert BEMWIZ. 1 janvier 2027.
Parent scientifique : 8147003d8c080ed6cc6e20b24ec17eedfcb00d86.
Source physique et CRM : campagne 003, contrat fixe et correction de Pc électromagnétique. Les historiques sont conservés.

## Contrat gelé

Les six programmes, 420 s de simulation, les sollicitations, états initiaux et paramètres matériels sont identiques. Les commandes restent calculées toutes les 0,1 s (pas d'accélération logicielle). Le pas RK4 est affiné à 0,0025 puis 0,00125 s, avec observations communes à 0,0025 s ; la trajectoire la plus fine est décimée à 0,005, 0,01, 0,02 et 0,1 s pour séparer l'erreur d'observation de l'erreur d'intégration. Le pas de 0,0025 s fournit environ 16,7 échantillons par constante inductive de référence.

Le calcul de b importe exactement la fonction historique stabilisée de recalcul-etat-minimal/recalcul.py (covariances entières exactes et précision étendue, sans seuil). Aucun filtrage ni optimisation sur les observations. w=2,5 s, soit 25, 125, 250, 500 et 1000 échantillons par bloc selon la cadence. Deux blocs de mémoire ; comparaison à support commun de 5 à 420 s (borne haute exclue). Tau est inchangé : mécanique 1 s ; thermique 120 s ; charge 5 s ; courant 0,05/1,2 s. Aref et Pc sont ceux du dernier contrat, mécaniques 6 W, thermiques 1,5 W, électromagnétiques 40 W par observable au sens du contrat du port d'alimentation positif. Les deux premiers poids ne sont pas des puissances matérielles nominales certifiées ; le dernier est également une référence conditionnelle du modèle. Aucun recalibrage.

Mécanique : deux vecteurs (q,v) à deux coordonnées nulles, équivalents exactement à leurs composantes x dans ce banc. Thermodynamique : (U,V,n), V,n constants et b exactement nuls ; (U,S,T) calculé en complément, avec redondance physique, non additionné à UVn. Electromagnétique : (Q,i), deux coordonnées indépendantes du modèle concentré. Les sommes sont complexes ; aucune somme des modules n'est utilisée comme résultante. Les courants inductifs et charge capacitive conservent leurs temps locaux distincts.

## Qualification numérique

Le simulateur C++ est une traduction scalaire des équations Python inchangées, vérifiée sur les six programmes au pas historique 0,02 s, observations 0,1 s ; erreur d'état maximale < 8e-14 dans les unités respectives, cumul d'énergie d'alimentation < 3e-12 J. Les limites de constitution sont vérifiées à chaque pas. Les bilans et la convergence sont enregistrés indépendamment du calcul de b. Les résultats de conversion ne constituent pas une validation matérielle.

## C1 : capacité et transformation

Le registre original est conservé. Le diagnostic temporel compare |b| à l'énergie d'une différence d'état passée, divisée par le même horizon historique (pas un supremum). Masse de châssis 12 kg conservée pour ce comparateur, et non la masse effective avec roues 13,2 kg ; référence thermique 303,15 K. La variante inductive L*(delta i)^2/tau est un diagnostic complémentaire (deux moteurs identiques), non un nouveau candidat et non additionné à une capacité mesurée sur un autre horizon. Interpolation linéaire au décalage inductif exact, pas de changement de tau. La comparaison de b_EM total avec le seul condensateur est informative mais ne mesure pas le courant inductif.

Les essais indépendants réinitialisent les six systèmes, avec un historique stationnaire commun d'au moins 5 s ; à l'instant précédent la sollicitation, b=0 exactement pour tout observable. Trois interventions constantes séparées : force -7 N pendant 1 s, extraction thermique 12 W pendant 120 s, charge électrique 0,18 S pendant 5 s. Les amplitudes sont prises dans la campagne existante, sans ajustement. Le simulateur Python original est utilisé à deux pas (0,01 et 0,005 s). Les différences sont comparées au programme open à environnement et état initial égaux. Les termes positifs obtenus constituent des témoins accessibles et donc des bornes inférieures du supremum s'il contient ces programmes. Ce n'est pas une recherche du supremum exact, ni une variation des paramètres structurels.

## C2 : temps de réponse et sensibilité

Pour le test isolé thermique, aucune puissance moteur ou charge n'intervient et le chauffage ne sature pas. Gain K=0,10,11 W/K selon le programme. La formule continue tau=180/(1,5+K) est dans C2.csv pour la comparaison avec l'ancien protocole. Le calcul exact en temps échantillonné, maintien de la commande pendant h=0,1 s, donne facteur a=exp(-Gh/C)-K/G*(1-exp(-Gh/C)), tau_eff=-h/log(a). Le gain statique d'une perturbation d'ambiance est G/(G+K), par les mêmes équations à l'équilibre. La perturbation thermique de -12 W donne une variation finale -12/(G+K), avec le même facteur de réponse. L'accord entre la trajectoire RK4 et la récurrence est vérifié dans essais_isoles.csv. Eref=180 J pour l'écart de référence de 1 K, comme dans l'ancien calcul (pas un stock universel). C2_rhs_rate_W et C2_rhs_gain_W emploient le temps échantillonné exact ; aucune nouvelle constante ajustée.

## C3 : capacité conjointe et redistribution

Contrat comparatif historique : 30 à 330 s, mêmes états et conditions avant 30 s, même scénario ultérieur. Les termes d'énergie des différences à 330 s entre chaque programme et open sont conjointement réalisés dans les trajectoires, sans addition des maxima isolés. Ce sont des bornes inférieures conditionnelles du supremum de C3, pas une résolution complète du problème d'optimisation. Le modèle utilise des ressources partagées, non une séparabilité universelle. La composante inductive n'est pas ajoutée au candidat original. La relation secondaire de redistribution est vérifiée sur les échantillons à 0,1 s où les deux programmes, référencés à balanced, tirent effectivement 40 W sans régénération. Une différence d'allocation de puissance n'est pas par définition l'agencité.

## Reproduction et limites

`sh reproduire.sh` (g++ C++17, Python/NumPy/pandas/matplotlib). Les CSV de synthèse, diagnostics, manifeste et figure sont déposés ; les séries intégrales physiques et complexes générées sont régénérables localement à partir des sources gelées et leurs empreintes sont dans le manifeste. Le stockage des volumineux fichiers redondants n'est pas nécessaire. Le script ne modifie pas la théorie. L'agencité historique est une manifestation inférée, pas un accès direct à une capacité latente. Qualifier distinctement une égalité universelle, une approximation locale et une capacité de prédiction future.

## Résultats et décisions

Sur le support commun, à 2,5 ms, moyennes de |b| (W, selon les références historiques) :

| Programme | Mécanique | Thermique UVn | EM | Total UVn |
|---|---:|---:|---:|---:|
| open | 1,71624 | 1,03762 | 10,49199 | 11,89933 |
| balanced | 2,79071 | 1,95330 | 13,26273 | 13,44163 |
| mechanical_first | 2,80347 | 1,96806 | 12,82926 | 12,84368 |
| thermal_first | 2,78641 | 2,33466 | 13,53065 | 13,66787 |
| electrical_first | 2,78735 | 1,93754 | 13,71042 | 13,97086 |
| balanced_gain | 2,79191 | 1,96448 | 13,25756 | 13,45397 |

1 008 006 lignes physiques à 2,5 ms, dont 996 000 comparées sur le support commun de 5 à 420 s. Les 54 translations exactes et 324 comparaisons Decimal donnent écart nul et erreur max 1,0842e-19 respectivement. Résidu de bilan max 6,032e-7 J ; puissance max 40 W. Ecart d'intégration max du courant 0,002356 A. Erreur L1 complexe relative max sur les six systèmes entre pas intégration 2,5 et 1,25 ms, observation identique 5 ms : mécanique 0,514 %, thermique 0,0161 %, EM 0,0004 %. Entre observations 5 et 2,5 ms, même trajectoire : respectivement 0,153 %, 1,982 %, 1,683 % ; à 0,1 s les maxima étaient 6,325 %, 55,412 %, 49,131 %. Ces erreurs intégrées ne sont pas une preuve de convergence uniforme.

**Pics non qualifiés.** Pour thermal_first, max |b_EM| aux cadences 100, 20, 10, 5, 2,5 ms : 33,356 ; 74,211 ; 99,572 ; 133,577 ; 172,691 W. Le maximum fin à 321,700 s coïncide avec une mise à jour de commande : puissance moteur 13,4157 W juste avant (321,6975 s), 11,4170 W à la mise à jour ; puissance de charge 11,5935 puis 12,8659 W. |b| dépasse la limite d'alimentation, qui reste respectée. Le descripteur n'est pas une puissance consommée. Explication conditionnelle : pour u continu avec saut non nul de dérivée, la différence seconde centrée est d'ordre 1/delta_t à l'instant de rupture. Si le produit A·X ne s'annule pas, D croît et J=ln((e+D)/(e+S)) augmente avec l'affinement ; si S reste non nul, |b| peut alors croître logarithmiquement. Le canon dérivatif requiert une régularité que les commandes à maintien d'ordre zéro ne garantissent pas. Ce mécanisme explique pourquoi on ne peut pas déclarer les maxima convergés. Pas de filtre, de seuil, de plafonnement ou de changement de formule. Les valeurs intégrées et les classements restent descriptifs du protocole ; une qualification mathématique des ruptures et/ou acquisition à bande passante physique spécifiée est nécessaire avant une loi publique sur les pics.

**C1 (égalité universelle rejetée pour b historique au départ).** balanced, maxima temporels RHS contre b : mécanique 6,2423 vs 4,8507 W ; thermique UVn 0,008518 vs 19,2227 W ; condensateur 0,54345 vs 125,828 W ; inductif 0,44930 vs 45,045 W (les maxima ne sont pas nécessairement simultanés). Les essais isolés fournissent mieux qu'une comparaison de maxima : à partir d'un historique commun b=0, différences balanced/open accessibles après les horizons propres : 2,75921 kg m/s, 722,51359 J, 1,85735 C. Bornes inférieures du RHS : 0,317219 ; 0,039861 ; 0,034497 W. Toutes positives. Le calcul de b instantané ne prédit donc pas cette capacité future. Pas de réfutation d'une capacité latente indépendante, non mesurée.

**C2 (égalités universelles rejetées au départ).** Relaxations exactes au pas de commande : 120 s, 15,608643 s (balanced), 14,355943 s (balanced_gain). Gains statiques 1, 0,130435, 0,12. RHS de vitesse de relaxation 10,03207 et 11,03836 W ; RHS de sensibilité 1,304348 et 1,32 W. b thermique initial nul. Récurrence analytique vérifiée sur tous les instants de commande (erreur max < 1e-8 K). Le système de commande classique suffit à expliquer la différence, sans nouvelle loi.

**C3 (égalité universelle rejetée au départ).** Les paires accessibles depuis la même histoire stationnaire donnent RHS entre 0,475645 et 0,503658 W pour les cinq régulations comparées à open, avec b total initial exactement nul, dans UVn et UST. Le comparateur redistribution, à puissance égale 40 W, présente une erreur absolue moyenne entre 13,407 et 23,186 W suivant le programme, sans identité générale. Ce n'est pas une frontière maximale résolue ; les capacités conjointes sont conditionnées par les ressources communes et le système.

**Verdict :** conserver le descripteur historique, les composantes séparées, les bilans et les contre-exemples. Ne pas revendiquer C1–C3 en lois universelles de capacité prédictive à partir de b instantané ; les suspendre comme relations de capacité latente tant qu'il n'y a pas de mesure indépendante. La résolution fine révèle une question numérique/mathématique distincte sur les ruptures de régularité. Aucun résultat de priorité mondiale revendiqué, aucune expérimentation matérielle, aucun réglage opportuniste.
