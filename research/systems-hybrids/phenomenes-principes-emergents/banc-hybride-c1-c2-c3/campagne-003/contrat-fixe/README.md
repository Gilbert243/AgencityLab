# Campagne 003 — contrat fixe du contenant et espace multivariable explicite

Direction scientifique : Ir Gilbert BEMWIZ. 31 décembre 2026. Correction du post-traitement fb9f779, sans modification de la simulation physique c37e947 ni des formules historiques. Les résultats précédents restent archivés.

## Contrat de référence

Suite à la clarification de la direction scientifique, tau et w ne sont pas estimés à partir des trajectoires comparées. Pour ce même banc et ce même protocole, ils restent fixés malgré les changements de programme. Le volume 1 (chap. 20, §20.2–20.5) distingue le contenant et l'observable; le volume 2 §0.2 traite w séparément de tau, et son chap. 13 propose aussi une optimisation de fenêtre. Cette dernière est désormais confinée aux diagnostics de sensibilité, non à la définition du calcul principal de ce banc.

w=2,5 s est conservé comme convention de référence historique préexistante à cette correction, commune aux six systèmes et trois substrats; il n'est pas réoptimisé sur ces données. Ce n'est pas une démonstration d'une durée physique de mémoire. Sa provenance historique comprend une étude antérieure sur d'autres données; il s'agit ici d'une valeur gelée du protocole, pas d'une constante universelle du matériau. La précédente sélection 0,5 s est archivée comme sensibilité. Avec delta=0,1 s, n_CRM=25, deux blocs, historique complet à t=4,9 s. Si la cadence change, le nombre d'échantillons change pour conserver la même durée physique w. Tau reste 1 s en mécanique, 120 s thermique, 5 s capacitif, 0,0416667 s inductif; Aref, E0 et Pc précédents conservés.

## Espaces

- Mécanique u=(q,v), deux vecteurs et non six variables physiques. b_m=b_q+b_v. Pc=6 W par observable reste la convention multivariable employée dans fb9f779 (poids total 12 W, non puissance nominale physique).
- Thermodynamique u=(U,V,n), multivariable explicite. Les trois calculs sont effectués, même si V et n sont constants. Leurs b sont exactement nuls sur historique complet, conformément à la formule et sans seuil. Le résultat b_th=b_U n'est pas une réduction préalable. Aref(V)=0,2/2700 m³, Aref(n)=0,2/0,0269815385 mol, tirés de la constitution fixe; Pc=1,5 W et tau=120 s par observable pour le calcul comparatif; ces choix n'affectent pas un signal constant. Alternative u=(U,S,T), trois scalaires : chacun évalué selon le même canon puis somme complexe; les composantes sont dépendantes dans ce modèle à V,n constants. Le choix d'utiliser Pc=1,5 W par observable pour cette comparaison ne constitue pas une allocation de la puissance physique du corps. En particulier la somme alternative n'est pas directement comparable comme capacité énergétique; elle compte plusieurs descriptions du même degré de liberté (U=C(T-Tref), S=C ln(T/Tref)). Le contrat principal conserve (U,V,n).
- EM u=(E,B), représentés par Q et i aux sondes idéalisées, deux états distincts. Pas de changement; cadence insuffisante pour les transitoires inductifs rapides. La stabilisation arithmétique ne règle pas le sous-échantillonnage.

## Résultats effectivement recalculés

Moyennes du module sur historique complet, 4152 observations par programme, W·nat :

| Programme | b_m | b_th (U,V,n) | b_th (U,S,T) | b_em | b_total avec UVn |
|---|---:|---:|---:|---:|---:|
| open | 1,751635 | 1,038223 | 3,098340 | 0,300937 | 2,308515 |
| balanced | 2,797241 | 2,953162 | 8,801434 | 0,391390 | 4,355943 |
| mechanical_first | 2,820159 | 2,905425 | 8,661632 | 0,382859 | 4,327706 |
| thermal_first | 2,793351 | 3,336497 | 9,946142 | 0,402336 | 4,530900 |
| electrical_first | 2,795317 | 2,881674 | 8,588619 | 0,407812 | 4,357338 |
| balanced_gain | 2,798425 | 2,991496 | 8,916579 | 0,391422 | 4,388251 |

Le résultat thermique UVn coïncide exactement avec U; la somme UST est environ trois fois plus grande, car les contributions sont redondantes et presque alignées. Ce n'est pas trois fois plus de capacité physique. Les comparaisons des modules moyens ne sont pas des additions de modules. Avec w=2,5 fixé et état mécanique complet, les trois spécialisations restent premières sur leur propre substrat sur la totalité de l'expérience. En phase conjointe, le témoin a un module mécanique moyen plus grand que les régulations, et son module EM moyen (0,667094) dépasse celui de electrical_first (0,647346). Ces classements dépendent du contrat et ne mesurent pas à eux seuls la performance.

C1 : balanced, maxima des variations observées et de b : mécanique 6,229039 contre 4,851173; thermique UVn 0,008518 contre 15,244555; condensateur 0,543333 contre 0,418881. C2 : b initial nul malgré des temps de réponse différents; C3 : b initial nul malgré les différences accessibles conjointement après 300 s. Les comparateurs et les réserves des précédentes campagnes demeurent : pas de maximum accessible démontré, pas de validation universelle ni d'originalité revendiquée.

## Stabilisation et reproduction

Réutilisation directe des fonctions exactes de ../recalcul-etat-minimal/recalcul.py (commit fb9f779). Les six sources SHA256 vérifiées; 108 translations exactes +100/+10^9, zéro écart; 1080 corrélations vérifiées par covariance entière directe et Decimal 65 chiffres, erreur max 1,6263e-19. V,n constants, repos initial nul et égalité b_th_UVn=b_U exactes sur toutes les séries. Aucun filtrage, changement d'équation ou réajustement. Les CSV contiennent Re et Im de chaque contribution et résultante; le module se déduit de ces valeurs, les résumés utilisent la précision étendue avant sérialisation. Historique incomplet marqué par NaN. La sensibilité aux arrondis qui modifient véritablement les entrées reste documentée dans fb9f779. Exécution :

```sh
python calcul_fixe.py --src ../resultats --out resultats
```

Dépendances : NumPy, pandas, matplotlib via module précédent. Les données initiales et deux anciens calculs demeurent intacts. Le présent résultat est le calcul de référence pour la suite du banc, avec paramètres gelés, sous réserve d'une meilleure résolution EM et d'une qualification du canon de puissance par observable.
