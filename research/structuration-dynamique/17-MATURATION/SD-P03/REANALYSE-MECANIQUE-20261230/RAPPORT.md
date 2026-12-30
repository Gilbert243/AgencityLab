# SD-P03 — Lisibilité directionnelle, travail de lecture et conservation d'une configuration matérielle

30 décembre 2026. Direction scientifique : Ir Gilbert BEMWIZ.

**Référence intellectuelle :** SD-P03, commit 9650ba509683e5b3acac21f0734f34c61697d22d. Travail indépendant des autres projets. **Statut :** réanalyse légère de deux corpus primaires expérimentaux ; qualifications partielles complémentaires, aucun bilan complet de la structuration et aucune découverte originale revendiquée.

## 1. Problème repris

Le cycle précédent distinguait la direction de sollicitation, le canal de lecture et la direction de changement d'état/mécanisme. Il montrait conditionnellement que, pour deux branches stables de raideurs symétriques K0 et K1 et une même viscosité isotrope η, le contraste longitudinal vaut A vᵀ(K1−K0)v, alors que le contraste vectoriel vaut A|| (K1−K0)v ||. À amplitude et durée fixées, la dissipation mécanique du modèle est 4ηA²/τ, indépendante de la direction ; pourtant les contrastes peuvent s'annuler dans certaines directions. Une forme quadratique indéfinie permet l'angle mort longitudinal malgré l'absence de noyau vectoriel. Ces résultats sont classiques (quotient de Rayleigh et bilan visqueux linéaire). Aucun résultat universel sur l'énergie ou la mémoire n'en découle.

Il restait à trouver un système matériel dont on puisse exploiter ensemble : (i) des mesures dans plusieurs directions pour des configurations identifiées, (ii) des boucles de travail et des frontières de stabilité, (iii) une observation indépendante de la conservation/transformation interne, (iv) le bilan des ressources mobilisées pour préparer, lire et transformer l'état. Deux corpus réels donnent séparément des réponses aux premiers éléments. L'absence des variables nécessaires dans l'un ou l'autre n'autorise pas à les fusionner comme si un même dispositif avait été testé.

## 2. Sources primaires

* Xinyu Hu, Ting Tan, Benlong Wang et Zhimiao Yan, *A reprogrammable mechanical metamaterial with origami functional-group transformation and ring reconfiguration*, Nature Communications 14, 6709 (2023), [DOI 10.1038/s41467-023-42323-1](https://www.nature.com/articles/s41467-023-42323-1). Article, méthodes, légendes et classeur source officiel consultés. Assemblage de groupes origami C/R, reconfiguration des anneaux, changement des capacités mécaniques ; la géométrie permet des réponses axiales distinctes selon les directions. La comparaison Fig.4b oppose l'axe x/y (Poisson ν=0) à x/y+45° (ν=−1 pour certaines configurations), à travers les modes de déformation définis par les auteurs.
* Tian Chen, Mark Pauly et Pedro M. Reis, *A reprogrammable mechanical metamaterial with stable memory*, Nature (2021), [DOI 10.1038/s41586-020-03123-5](https://www.nature.com/articles/s41586-020-03123-5). Article, méthodes, légendes, **image de la figure 1 effectivement examinée**, données source Fig.1 et Fig.3 téléchargées. Chaque unité m-bit possède deux équilibres stables, la programmation magnétique commute une coque bistable ; sous compression, les chemins de charge et les raideurs dépendent de la configuration. La lecture mécanique est une réponse à un déplacement ; elle préserve l'état du bit à l'intérieur du protocole étudié. Les auteurs rapportent cycles mécaniques du même m-bit et une programmation répétée sur 1 000 cycles. Ce n'est pas une preuve que toute amplitude ou toute direction préserve l'état.
* Lei Wu et Damiano Pasini, *Zero modes activation to reconcile floppiness, rigidity, and multistability into an all-in-one class of reprogrammable metamaterials*, Nature Communications (2024), [DOI 10.1038/s41467-024-47180-0](https://www.nature.com/articles/s41467-024-47180-0). Texte et figures consultés ; l'activation de métacharnières modifie les modes zéro et la réponse de compression, jusqu'à modifier la topologie de la structure. Données non traitées dans cette étude. Antériorité directe de la séparation entre configuration matérielle et loi mécanique effective.
* Dor Shohat et Yoav Lahini, PRL (2023), [DOI 10.1103/PhysRevLett.130.048202](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.130.048202), [arXiv:2209.00572](https://arxiv.org/abs/2209.00572). Antériorité du cycle SD-P03, revue à partir du résumé primaire : la dissipation excédentaire transitoire signale le dépassement de la plus grande sollicitation explorée dans des feuilles froissées et les changements irréversibles associés. Aucun fichier de trajectoires accessible confirmé lors de la recherche ciblée. Ni reproduction ni généralisation.
* Shohat, Hexner et Lahini, PNAS (2022), [DOI 10.1073/pnas.2208743119](https://pubmed.ncbi.nlm.nih.gov/35867743/). Référence primaire repérée dès le cycle précédent ; le rapprochement entre courbes de force et changements structuraux par imagerie 3D est déjà documenté. Pas de réanalyse.
* Adhikari et al., PRL 134, 018202 (2025), [DOI 10.1103/PhysRevLett.134.018202](https://doi.org/10.1103/PhysRevLett.134.018202), et Engel et al., NJP 28, 084401 (2026), [DOI 10.1088/1367-2630/ae861f](https://doi.org/10.1088/1367-2630/ae861f), travaux numériques déjà examinés dans le cycle antérieur. Le premier examine la mémoire sous sollicitations multidirectionnelles ; le second la lecture statique. Ne pas leur attribuer une validation matérielle.

Ces sources démontrent que lecture non destructive, reconfiguration, anisotropie et mémoire mécanique ne sont pas en eux-mêmes des contributions nouvelles du programme.

## 3. Vérification directionnelle sur anneaux origami (Hu et al.)

Le classeur donne, pour Fig.4b, des courbes brutes force (N) – déplacement (mm) pour cinq familles ou modes de chargement, chacun dans deux modes axiaux. Le script a lu 276 095 lignes de couples numériques réparties en dix séries ; neuf sont monotones non décroissantes, la dernière comporte un seul recul de 0,001663 mm suivi de la poursuite du chargement. Les deux courbes supplémentaires de la Fig.S25 comportent 1 432 et 12 311 points, toutes deux sans retour. Une série monotone n'est pas une boucle d'hystérésis. La petite inversion isolée ne constitue pas un cycle. Aucun bilan de dissipation complète ne peut donc être calculé ici.

Nous calculons l'intégrale trapézoïdale de la force enregistrée le long du déplacement monotone (N·mm = mJ) à déplacements communs de 5, 10 et 15 mm, en interpolant localement les bornes. Cette intégrale est le travail signé **du canal enregistré** ; les efforts/contraintes du montage et de toutes les directions, et l'énergie stockée, ne sont pas mesurés indépendamment. Il ne s'agit ni du coût de lecture total, ni de l'énergie dissipée. Les déplacements sont absolus tels qu'enregistrés et non des déformations normalisées ; les dimensions effectives et les contraintes transverses peuvent différer suivant les modes. Les comparaisons ci-dessous ne servent pas d'estimation d'un tenseur K ni de validation du modèle visqueux idéal.

Résultats à 10 mm, pour les trois paires dont les deux forces initiales sont proches de zéro :

| Groupe et mode | F(ν=0) N | F(ν=−1) N | Intégrale ν=0 mJ | Intégrale ν=−1 mJ |
|---|---:|---:|---:|---:|
| CII traction partielle | 4,416 | 6,969 | 23,026 | 34,034 |
| CII compression partielle | 2,158 | 1,669 | 11,030 | 7,607 |
| CIII compression complète | 4,556 | 2,815 | 31,429 | 16,076 |

L'ordre entre les modes directionnels n'est donc pas commun aux familles, ni même aux deux modes CII : traction et compression produisent des ordres opposés. Ce n'est pas une définition d'un nouveau mécanisme ; le comportement directionnel non linéaire des anneaux est expliqué par leur géométrie. Les résultats sont calculés sur des séries du classeur, non des réplicats statistiquement indépendants. Les horizons ont été choisis descriptivement après lecture de la couverture des séries. Les cinq familles ne sont pas cinq essais appariés d'un même échantillon réorienté.

Le cas CI traction contient un décalage initial de −3,997 N dans la colonne ν=−1 et une force initiale de 0,000611 N dans ν=0. À 10 mm, l'intégrale brute donne 3,387 contre 11,945 mJ ; après soustraction purement descriptive de la force initiale constante, elle donne 43,358 contre 11,939 mJ. La conclusion directionnelle dépend de cette convention. Nous ne décidons pas si le décalage est un préchargement physique ou un tare instrumental. Les deux valeurs sont conservées, le cas CI est exclu du tableau de comparaison. Les R commencent à 10,184 et 29,308 mm et montrent un comportement de bifurcation ; ils ne couvrent pas le même intervalle initial. L'un a le petit recul mentionné et n'est pas interpolé par recherche monotone.

**Résultat négatif discriminant :** des mesures directionnelles de chargement réelles montrent une réponse identifiable et du travail de canal différent mais ne suffisent pas à déterminer la dissipation ou le caractère non destructif de la lecture. Aucune loi de type égales dissipation / contraste différent n'est testée avec ces seules courbes.

## 4. Travail mécanique de lecture de deux configurations persistantes (Chen et al.)

La figure 1d montre les cycles de compression d'un même m-bit dans deux états programmés. Les auteurs décrivent une préservation de l'état bistable pendant les déformations du protocole, la géométrie de l'unité étant observée séparément. Les deux courbes expérimentales ont chacune 768 points, un trajet montant puis descendant, retour au voisinage de l'origine. Les deux courbes de simulation dans le fichier sont monotones, non des cycles expérimentaux.

**Étiquette des états :** l'image officielle Fig.1d effectivement visualisée montre la courbe forte (rouge) ON, la faible (turquoise) OFF ; le texte concorde. Dans le classeur, les en-têtes des colonnes expérimentales sont l'inverse (OFF sur la forte, ON sur la faible), de même pour les colonnes de simulation. Cette discordance des métadonnées empêche d'associer sans réserve la valeur calculée à un nom d'état. Nous utilisons uniquement « forte » (colonnes E/F, index 4/5) et « faible » (G/H, index 6/7) ; le fichier conserve les étiquettes originales. Aucun renommage du corpus ni accusation d'erreur du résultat physique. Une clarification ultérieure par les auteurs serait nécessaire si l'étiquette était un enjeu.

L'ordonnée officielle est la force par aire (kPa). L'abscisse est numériquement 0 à 0,25 et le texte des méthodes définit ε=0,25 comme déformation adimensionnelle. Le graphique porte néanmoins le signe %. Les valeurs ci-dessous sont conservées dans les unités numériques des axes ; sous la convention ε adimensionnelle des méthodes, l'intégrale a les dimensions d'une densité de travail en kPa (= kJ/m³ de volume de référence). Sans clarification de la convention d'échelle de la figure, ne pas transformer ce résultat en énergie absolue.

Intégrales signées sur les trajets réels complets : 0,0168691 (forte) et 0,00250721 (faible), rapport 6,73. Les deux traces ne reviennent pas exactement au même point de déplacement/force ; elles ne sont donc pas des boucles strictement fermées. On ne proclame ni une dissipation exactement égale à ces intégrales ni un bilan thermique. À état interne, géométrie, température et toutes les autres variables restaurées, un bilan mécanique fermé pourrait être attribué à des pertes ; le classeur seul ne démontre pas ces conditions.

Pour éviter les écarts d'extrémité, nous comparons les aires entre branches montante et descendante sur des fenêtres communes de la même boucle, en gardant le sens de trajet. Ce sont des **aires partielles du cycle jusqu'à 0,255**, non des pertes d'un essai indépendant de moindre amplitude.

| Fenêtre ε=0,005→ | Ordonnée forte montante à la borne | Ordonnée faible montante à la borne | Contraste absolu | Aire de branches forte | Aire de branches faible |
|---|---:|---:|---:|---:|---:|
| 0,05 | 0,483743 | 0,033107 | 0,450636 | 0,00462067 | 0,00016554 |
| 0,10 | 0,733463 | 0,065100 | 0,668364 | 0,00943286 | 0,00053013 |
| 0,15 | 0,752954 | 0,097755 | 0,655199 | 0,01288881 | 0,00104653 |
| 0,20 | 0,634836 | 0,205746 | 0,429090 | 0,01519147 | 0,00168251 |
| 0,25 | 0,475230 | 0,352898 | 0,122331 | 0,01649342 | 0,00241901 |

La différence des ordonnées monte puis diminue : lire près de la fin du chargement ne maximise pas la distinction des deux courbes. Les aires de branches accumulées augmentent alors même que le contraste terminal diminue. Cette observation descriptive ne prouve pas un coût net inférieur pour une lecture réellement arrêtée à 0,10 : la branche de retour mesurée a été obtenue après sollicitation jusqu'à 0,255. Pour choisir une amplitude optimale, il faudrait mesurer des cycles complets indépendants à amplitudes appariées, leurs variabilités et leurs coûts réels. Le seuil de discernabilité statistique n'est pas calculé, les points d'une trajectoire ne sont pas des essais indépendants.

La programmation magnétique constitue une action différente de la lecture mécanique. Le classeur Fig.3 contient des données de courant d'excitation et de position, ainsi que des courbes de force de la coque et de champ/gradient. Ces données ont été inventoriées et aucun bilan de programmation n'a été calculé : sans tension synchronisée, puissance auxiliaire, pertes et convention de frontière, un courant seul ne permet pas de calculer l'énergie électrique. Il serait donc fautif de comparer le coût en joules d'une programmation à celui d'une lecture sur ces seuls tableaux.

## 5. Ce que le rapprochement permet, et ce qu'il ne permet pas

Hu : la direction et le mode propres au matériau changent la réponse et le travail fourni, mais la dissipation et la conservation interne ne sont pas observables dans les courbes monotones. Chen : le cycle mécanique lit des états persistants dont la conservation a été rapportée, avec des contrastes et des aires différentes ; aucune variation en directions multiples dans cette figure ni coût complet de changement d'état. Ce n'est pas le même dispositif et aucune égalité de ressources entre eux n'est prétendue.

La question utile subsistante est un contrat expérimental sur un seul dispositif : deux (ou plusieurs) configurations persistantes, réponse vectorielle et longitudinale dans les mêmes directions, cycles appariés par amplitude et durée, estimation des pertes et de l'état avant/après, inclusion du travail de préparation et contrôle des coûts de l'instrumentation. Il reste à vérifier si la limite d'amplitude sûre et l'ensemble des directions effectivement lisibles possèdent une relation stable avec le changement de mécanisme et les pertes, au-delà de la géométrie et des explications existantes. Ne pas imposer une nouvelle grandeur pour cela.

**Avant :** la lecture non destructive, l'efficacité mécanique liée à la géométrie, le changement de loi effective et les pertes hystérétiques sont déjà établis. **Après :** le programme dispose d'une réanalyse quantitative vérifiable des deux premiers phénomènes et d'une séparation concrète entre force directionnelle, intégrale de travail, aire partielle et coût de programmation. **Sans le présent résultat :** aucune nouvelle propriété scientifique internationale ne serait perdue ; notre programme serait plus exposé à confondre une intégrale sous une courbe de chargement et une dissipation, ou une perte de contraste et une absence de mémoire.

**Verdict :** déclasser toute revendication d'originalité fondée sur la seule anisotropie, la séparation lecture/écriture, le coût d'une lecture ou l'efficacité du modèle spectral. Préserver le résultat mathématique conditionnel du cycle précédent comme contrôle interne. Conserver en réserve active la question du contrat matériel complet jusqu'à disponibilité d'un corpus réellement conjoint. Le résultat numérique présent ne justifie ni preprint indépendant, ni expérimentation matérielle coûteuse, ni extrapolation universelle. Aucun test physique, aucune simulation nouvelle, aucun transfert entre projets, aucune information convertie en énergie.

## 6. Reproduction

Trois classeurs publics téléchargés via les liens « Source data » officiels, en conservant leur nom local :

* [hu.xlsx](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-42323-1/MediaObjects/41467_2023_42323_MOESM16_ESM.xlsx) (30 Mo).
* [memory_fig1.xlsx](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-020-03123-5/MediaObjects/41586_2020_3123_MOESM8_ESM.xlsx).
* [memory_fig3.xlsx](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-020-03123-5/MediaObjects/41586_2020_3123_MOESM10_ESM.xlsx).

Figure publiée dont les unités et légendes ont été vérifiées : [figure 1, image officielle](https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41586-020-03123-5/MediaObjects/41586_2020_3123_Fig1_HTML.png). Le programme enregistre SHA-256, tailles, entêtes, nombre de couples, domaines de déplacement, inversions, intégrales et fenêtres communes. Seuls les résultats dérivés et le code sont conservés ici, sans réhéberger les sources ni les illustrations. Exécution effective Python et openpyxl 3.1.5 :

```sh
python p03_mechanical.py /chemin/vers/classeurs --out results.json
```

L'échec initial d'une assertion stricte de monotonie sur le canal R (un recul mesuré de 0,001663 mm) a été corrigé en enregistrant explicitement le recul et en excluant cette série de l'interpolation monotone ; aucun point n'a été supprimé pour faire passer l'assertion. Calcul final réussi.
