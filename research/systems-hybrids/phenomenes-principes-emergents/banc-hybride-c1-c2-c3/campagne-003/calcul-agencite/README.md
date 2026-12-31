# Campagne 003 — calcul historique de b et confrontation C1–C3

Direction scientifique : Ir Gilbert BEMWIZ — 31 décembre 2026.
Données sources : [campagne physique 003](../README.md), commit c37e947ecdcadc8588b38f8f0ba24aff52eb4789. Les six trajectoires sont inchangées; empreintes vérifiées contre le manifeste. Aucune mesure matérielle, aucune nouvelle grandeur postulée.

## Canon et conventions

Volume 1, chap. 20, §20.3–20.5; volume 2, §2.1, §12.1–12.2 (extensions discrète, multivariable et riemannienne), chap. 13 (fenêtre). Reprise des stencils et de la CRM vectorielle du [recalcul historique](https://github.com/Gilbert243/AgencityLab/tree/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel). La CRM vectorielle est une convention opérationnelle de l'étude précédente, pas un nouveau théorème. Une position dans R³ est une seule variable vectorielle, non trois variables physiques. La vitesse est sa dérivée, non un deuxième signal additionné. Le même raisonnement vaut pour les champs EM locaux de géométrie fixée.

Sur u*=u/Aref et t*=t/tau, X et A sont les dérivées première et seconde en temps réduit; D=sqrt(||X||²+(A·X)²), M=CRM(u*,u*), O=CRM(u*,X), S=hypot(M,O), J=ln[(e+D)/(e+S)]. b=Pc J (M+iO)/S si S>0; zéro si S=0. Les deux blocs CRM sont adjacents, centrés par moyenne temporelle de chaque vecteur. Pc=mu E0/tau, jamais la puissance instantanée. Les unités W·nat suivent l'article et les sorties historiques. Les références sont fixes sur tous les systèmes, sans ajustement aux candidats.

| Signal | mu | E0 | tau (s) | Aref | Pc (W) |
|---|---:|---:|---:|---:|---:|
| q vectoriel | 12 kg | 0,5 J/kg | 1 | 1 m | 6 |
| U relatif | 180 J/K | 1 K | 120 | 180 J | 1,5 |
| Q condensateur | 10 F | 0,5 V² | 5 | 10 C | 1 |
| courant i des deux moteurs identiques | 0,1 H = 2L | 0,5 A² | 0,05/1,2 = 0,0416667 | 1 A | 1,2 |

- Mécanique : même canon que les anciennes simulations, masse de translation 12 kg (13,2 kg représente l'inertie réfléchie des roues). Ce choix historique ne constitue pas une mesure de puissance nominale.
- Thermique : tau=C/G, E0=1 K pour mu=C, de manière que mu E0=180 J. La table 20.3 du volume 1 écrit aussi C DeltaT0 dans la colonne E0: multiplier C deux fois serait dimensionnellement incorrect. U évolue; V et n sont constants et b est nul pour ces deux observables quel que soit leur Aref non nul. Le signal T avec Aref=1 K est mathématiquement équivalent à U avec 180 J, hors arrondi.
- EM : Q équivaut à Vc et au vecteur champ E de la sonde de charge à géométrie fixe; i équivaut au vecteur champ B de la sonde moteur. Les deux sont des états indépendants. La tension moteur imposée et le courant de charge externe ne sont pas des états indépendants supplémentaires. 1 V et 1 A sont les références fixes adoptées; la seconde est une convention inductive, non une spécification constructeur. Les temps RC et L/R0 se déduisent du circuit (le RC est celui de la résistance série de charge, pas la constante de toutes les décharges). L'énergie inductive totale vaut L i². b_em=b_Q+b_i selon la somme complexe historique, sans affirmer que ces contributions sont énergétiquement indépendantes. b_total=b_m+b_th+b_em est une agrégation descriptive, non une loi sur la capacité globale.
- w=2,5 s (25 points par bloc), repris de l'historique pour comparaison commune, distinct de tau. w=1 et 6 s pour tous, w=120 s pour thermo également; pas d'optimisation sur le résultat des candidats. Le temps propre moteur est inférieur à la cadence 0,1 s, donc les valeurs liées au courant sont **provisoires** et ne constituent pas une mesure des transitoires rapides. Une sortie 0,01 s ou plus fine et une étude de convergence de b sont nécessaires. Les dérivées centrées sont rétrospectives. Données proches de variance nulle : aucun epsilon ajouté; sensibilité connue aux arrondis. Historique absent sur 49 premières lignes, NaN plutôt que zéro. L'angle arg(b) est conservé si b non nul; il n'est pas forcément l'angle du facteur d'orientation avant multiplication par J.

## Résultats

Six séries de 4201 instants, 4152 instants avec historique complet pour chacune. Moyennes temporelles du module de b (W·nat) sur historique complet :

| Programme | mécanique | thermique | EM | résultante complexe (module) |
|---|---:|---:|---:|---:|
| open | 0,681541 | 1,038223 | 0,300937 | 1,489415 |
| balanced | 1,807882 | 2,953162 | 0,391390 | 3,582775 |
| mechanical_first | 1,848146 | 2,905425 | 0,382859 | 3,560147 |
| thermal_first | 1,748063 | 3,336497 | 0,402336 | 3,823406 |
| electrical_first | 1,791282 | 2,881674 | 0,407812 | 3,538772 |
| balanced_gain | 1,806917 | 2,991496 | 0,391422 | 3,615561 |

![Agencités par substrat](resultats/b_substrats.png)

Pendant la phase conjointe, open a le module EM moyen le plus élevé (0,6671 contre 0,6473 electrical_first) malgré son mauvais suivi électrique. thermal_first présente le module thermique moyen le plus élevé (6,3774), mais balanced_gain a le meilleur suivi thermique (écart maximal 0,813 K contre 1,254 K). Le programme peut structurer en stabilisant comme en modifiant. Les valeurs historiques ne sont pas un classement universel de capacité. Le module moyen est distinct du module de la moyenne complexe. Le classement dépend aussi des références: les valeurs entre domaines ne sont pas des puissances dissipées mesurées.
    
## C1 — transformation

Le registre de candidats propose l'égalité entre |b| et les énergies quadratiques de différence divisées par tau. Première confrontation descriptive: différences observées sur la même trajectoire à tau d'intervalle, sans assimiler ces déplacements à une capacité maximale. Pour balanced, maxima observés des expressions et du module sur les mêmes instants: mécanique 6,22904 contre 2,47911; thermique 0,008518 contre 15,24456; condensateur 0,54333 contre 0,41888. Corrélations ponctuelles -0,16154, 0,30999, 0,04940. Pour Q, comparer uniquement b_Q, car C1 ne comporte pas l'inductance. Ces comparaisons n'établissent ni un supremum ni une égalité sur une capacité latente. Elles écartent le remplacement direct du membre droit par l'agencité historique instantanée en tant que loi universelle des variations observées. Le candidat original de capacité maximale reste non qualifié; une famille de sollicitations bornées, réinitialisées, est nécessaire.

## C2 — temps de réponse

Autour de l'équilibre, moteur immobile, charge nulle, sans saturation, le modèle thermique en retour continu donne tau libre=120 s, tau régulé=180/(1,5+K). Pour K=10 puis 11 W/K: 15,65217 et 14,4 s. Eref=180 J (écart de référence 1 K). Le candidat Eref |1/tau_libre-1/tau_reg| donne 10 et 11 W; le candidat de gain statique Pc|1-G/(G+K)| donne 1,30435 et 1,32 W. Pourtant b_th est exactement nul pendant l'équilibre commun. Ces résultats analytiques du modèle linéaire continu sont des approximations pour le calculateur à maintien d'ordre zéro de 0,1 s; le gain statique demeure celui du modèle non saturé. Ils distinguent une capacité de réponse de sa manifestation présente. Ils ne constituent pas un test d'égalité sur le transitoire d'une sollicitation identique isolée ni une mesure du temps de relaxation matériel. Suspension de l'égalité universelle si elle prétend prédire la capacité depuis l'équilibre à partir de b historique; prolonger sur essai thermique réinitialisé.

## C3 — capacités conjointes

Comparaison descriptive contre open sur 270–330 s: les écarts sont observés au même instant mais héritent de trajectoires antérieures différentes; la division par 1 s est seulement une mise en échelle nominale, pas un test du supremum. Un test plus solide part des cinq états exactement communs à t=30 s, avec les programmes réellement exécutés et le même environnement jusqu'à t=330 s. À cet horizon 300 s, la paire balanced/open donne 0,17753 J mécanique, 0,96075 J exergie thermique locale et 146,63570 J électrique, soit 0,49258 W. Les autres régulations donnent 0,47564–0,50366 W. Au départ tous les b sont nuls. Si l'ensemble admissible contient ces réponses accessibles, le supremum des expressions quadratiques est au moins cette valeur positive. Ce n'est pas le supremum exact; il contredit une identification générale de la capacité conjointe future à |b_total| historique au départ. Les termes portent sur stocks distincts et le terme thermique est quadratique local. Le candidat sur la capacité latente reste ouvert. Secondaire redistribution de puissances: non testé ici, exige des paires réellement à même puissance totale et une partition sans double comptage.

## Qualification et reproduction

Le calcul fait sur les CSV historiques vérifie leurs SHA256, l'équilibre initial b=0, l'immersion 1D dans R³ et V,n constants. Sensibilité moyenne des écarts complexes sur les six systèmes: w=1 s vs 2,5 s, 2,414 W·nat mécanique, 1,499 thermique, 0,543 EM; w=6 s, 1,226, 2,486, 0,321. Pour thermo w=120 s, écart moyen 4,743 sur historique commun (seulement t>=239,9 s). Donc l'ordre des valeurs ne peut être présenté comme indépendant du protocole. Pas de nouvelle loi, priorité internationale non revendiquée; les contre-exemples reposent sur le caractère déterministe du descripteur historique et les bilans classiques. Les calculs n'impliquent pas de nouvelle variable physique. Aucun seuil arbitraire ou recalage a posteriori.

```sh
python -m pip install numpy pandas matplotlib
python calcul_b.py --src ../resultats --out resultats
```

Les CSV gzip contiennent toutes les valeurs complexes, modules et arguments, ainsi que les indicateurs temporels; synthese.csv donne les statistiques par phase; sensibilite.csv et candidats.csv consignent les comparaisons; manifest.json contient empreintes et paramètres. Prochain travail: affiner la cadence EM; tests réinitialisés avec plusieurs amplitudes et expériences discriminantes indépendantes de la calibration. Ne pas redéfinir b pour satisfaire C1–C3.
