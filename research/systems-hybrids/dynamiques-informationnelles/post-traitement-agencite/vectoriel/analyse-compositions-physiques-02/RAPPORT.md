# Composition des grandeurs physiques et agencité — investigation 02

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab, 1 janvier 2027.
Référence de départ : `3e6104e6188dd300bbdf66b69b639fe83f6527e6`. Rapport de travail : les résultats analytiques et expérimentaux ci-dessous ont été exécutés ; l'analyse multivariée des deux campagnes est en cours de qualification. Il ne s'agit ni d'une loi physique universelle ni d'une validation de l'agencité.

## Résultat discriminant : mêmes histoires scalaires d'énergie, agencité différente

Le problème est plus fort que la comparaison d'intégrales voisines entre robots. Construisons un point matériel horizontal, de masse fixe, qui exécute six excursions lisses prescrites à partir du repos. Pour la j-ième excursion, sur un intervalle de durée T, sa position est `r(t) = A_j p(s) d_j`, avec `s=(t-t_j)/T`, `p(s)=64 s^3(1-s)^3`, et `d_j` un vecteur unitaire constant pendant cette excursion. Position, vitesse et accélération s'annulent aux jonctions ; il n'y a aucun changement d'orientation du corps à énergétiser dans ce modèle de point matériel. Prenons des directions différentes sans changer les amplitudes, les instants ni les durées.

Les identités mécaniques sont exactes : la norme de la vitesse et le produit scalaire accélération-vitesse sont indépendants de `d_j`. Donc la totalité des séries scalaires `K = m |v|²/2`, puissance résultante `dK/dt = m a·v`, puissance d'actionnement `dK/dt + γ|v|²`, dissipation visqueuse `γ|v|²`, chaleur évacuée et production d'entropie isotherme `γ|v|²/T0` est identique entre les trajectoires. Énergie potentielle horizontale et énergie interne constantes ; l'actionneur idéal externe échange du travail réversible et, si γ>0, compense les frottements. Ce n'est pas un modèle de batterie, de moteur ou de calcul physique complet. Toute composition arbitraire de ces historiques scalaires possède donc exactement la même entrée.

Le calcul de b n'est pas modifié : `pipeline()` du calcul vectoriel stabilisé, même τ=1 s, w=2,5 s, Aref=1 m, Pc=6 W pour le substrat mécanique initial. Positions échantillonnées en entiers exacts sur une grille rationnelle ; coefficients analytiques de la cinématique physique ; masse modifiée dans les stress tests avec Pc proportionnel à m selon la référence canonique, sans réestimer les paramètres à partir des données. La CRM vectorielle est la convention opérationnelle des travaux antérieurs ; le cas 1D est aussi une immersion du calcul scalaire.

### Résultats exécutés

65 trajectoires (13 réglages × 5 séquences de directions), 130 paires à histoires scalaires identiques, écart maximum exact des historiques 0. Le résidu de quadrature du bilan de travail est au plus 4,41e-13 J. Pour m=12 kg, γ=0, amplitude 1 m, T=2,5 s, observation 20 s et pas 0,0125 s :

| Directions | Re ∫b dt | Im ∫b dt | ∫|b|dt |
|---|---:|---:|---:|
| Parallèles | 9,4613 | -0,3846 | 23,1898 |
| Alternées ±x | -7,6778 | -1,5536 | 21,8596 |
| Trois positives puis trois négatives | 4,4259 | -2,0325 | 24,1814 |
| Axes x/y alternés | -18,9498 | -1,6833 | 31,3198 |
| Axes x/y/z cycliques | -20,3638 | -16,4479 | 32,7945 |

Unités J·nat. Dans chacun de ces cas, énergie cinétique moyenne = 3,830026 J, travail entrant et sortant = 135,887462 J chacun, travail net et dissipation = 0. Pour parallèles/alternées 1D, distance complexe de l'intégrale = 17,178873 J·nat ; pour parallèles/trois axes = 33,875635 J·nat. Ainsi toute fonction déterministe des historiques scalaires déclarés, même une IA de capacité illimitée, doit faire au moins 16,937818 J·nat d'erreur complexe sur l'une des deux dernières trajectoires (inégalité triangulaire). Pour l'intégrale du module, cette borne d'erreur vaut 4,802363 J·nat. Dans 129/130 paires explorées, les intégrales complexes et les intégrales du module diffèrent ; une paire orthogonale/trois axes égale au régime de pulses de 5 s est conservée, pas une universalité de distinction.

Les quatre pas 0,1, 0,05, 0,025 et 0,0125 s, les durées des excursions 1 / 2,5 / 5 s, les amplitudes variées et les masses 6/12/24 kg testent la persistance du contre-exemple. Il demeure une expérience contrôlée numérique sur des mouvements prescrits, pas une mesure de laboratoire matériel. Démonstration d'égalité des historiques par orthogonalité ; distinction de b vérifiée numériquement, robuste aux pas étudiés, non preuve de convergence générale.

![Trajectoires et flux](resultats/01_directions_b.png)

![Histoires énergétiques communes](resultats/02_bilans_identiques.png)

### Sens inverse

Même trajectoire ±x, paramètres inchangés, γ=0, 2 ou 5 kg/s : b est exactement identique à la précision calculée, ∫|b|dt = 21,751017 J·nat (pas 0,05 s), alors que la chaleur et le travail net de l'actionneur passent de 0 à 25,533507 et 63,833768 J, et l'entropie produite de 0 à 0,087100 puis 0,217751 J/K. La position n'identifie pas la dissipation ou l'énergie de l'actionneur. Ce résultat ne concerne pas une éventuelle agencité thermique ou multi-substrat ; il interdit seulement de déduire ces bilans du b mécanique calculé avec l'observable position et le même Pc de référence.

### Statut et portée

Les lois de Newton, le théorème travail-énergie et la non-localité de la CRM (Volume 2, §3.4) préexistaient. Le résultat est un contre-exemple spécifiquement construit pour les compositions de bilans scalaires, pas la découverte d'une énergie cachée ni d'un nouveau principe naturel. Il montre quelle information de structure temporelle directionnelle est perdue par des historiques d'énergies scalaires, et où une recherche de composition doit changer de variables. Les vecteurs de force, trajectoires orientées, covariance temporelle ou autres descripteurs historiques ne sont pas inclus dans la classe d'impossibilité. Les candidats et échecs restent tous disponibles.

Reproduction : `python experience_direction.py --out resultats`. Le calcul stable historique n'est ni écrasé ni modifié.
