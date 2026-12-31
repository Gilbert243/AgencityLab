# Campagne 003 — état minimal, sélection de w et stabilisation

Direction scientifique : Ir Gilbert BEMWIZ. 31 décembre 2026. Post-traitement des six CSV physiques de la campagne 003 (commit c37e947), comparé au calcul historique 245e63e. Les six SHA256 sont vérifiés contre le manifeste physique. Les anciens résultats demeurent intacts. Aucune mesure matérielle, aucune modification de la formule de b.

## États et références

- Mécanique : (q,v), deux observables vectorielles, v=dq/dt, mais q seul ne suffit pas à spécifier l'état instantané. Les coordonnées cartésiennes d'un vecteur ne constituent pas des variables physiques distinctes au sens de l'agrégation. La mécanique du rail a deux degrés d'état scalaires indépendants x,v, immergés dans R³ chacun. Les paramètres du calcul historique sont maintenus : tau=1 s, mu=12 kg, E0=0,5 J/kg, Pc=6 W par observable; Aref(q)=1 m, Aref(v)=1 m/s=L0/tau. Le volume 2 §12.1.4 agrège les flux individuels : b_m=b_q+b_v. Cette convention attribue le même poids canonique 6 W aux deux observables du même objet, pas deux sources énergétiques de 6 W. Le total de poids vaut 12 W; le choix de répartir une puissance caractéristique de contenant de 6 W entre observables n'est pas fixé par les textes. À titre de sensibilité seulement, une répartition égale donne b_m/2 (colonne m_fixed_budget); aucune validation physique de cette répartition. Le script ne modifie pas la formule et préserve les deux composantes.
- Thermique : (U,V,n) pour le système simple; V,n constants dans ce banc, C=180 J/K. U-Uref=C(T-Tref), S-Sref=C ln(T/Tref), Tref=293,15 K. T et S ne sont pas indépendants ici. U est le signal principal, T et S sont des alternatives calculées séparément (pas additionnées). Aref(U)=180 J, Aref(T)=1 K, Aref(S)=C/Tref J/K pour une variation de 1 K au premier ordre. Même tau=120 s, Pc=1,5 W, E0=1 K.
- EM : les variables Q et i représentent respectivement E et B aux sondes idéalisées. Elles demeurent indépendantes; Q : tau=5 s, Aref=10 C, Pc=1 W; i : tau=0,0416667 s, Aref=1 A, Pc=1,2 W. somme complexe. La cadence 0,1 s reste insuffisante pour les transitoires inductifs; pas de nouvelle simulation physique ni d'interpolation prétendant les résoudre.

## Sélection de fenêtre

Chap. 13 du volume 2, équation 13.2 : minimisation de la variance angulaire locale de Theta=atan2(O,M), pas de l'argument de b. On utilise des segments d'orientation définie (S>0), angles déroulés sans franchir de trous, fenêtres locales de n points. Critère moyenné sur les mêmes instants disponibles pour tous les candidats de chaque signal-programme; poids égaux par signal-programme. Grille commune 0,5 à 30 s (17 valeurs), garde 5 points par bloc reprise des campagnes 001–002 (évite notamment le Pearson scalaire réduit à ±1 à deux points). 30 s borne opérationnelle, non optimum universel; grille et borne fixées avant comparaison. Une fenêtre est choisie pour chaque substrat et tous les programmes, pour ne pas confondre différences de programme et de réglage. Deux blocs CRM représentent 2w de durée conventionnelle; premier indice valide 2n-1, soit 0,9 s pour la valeur choisie. La variance locale exige un historique plus long. La couverture est la fraction de fenêtres locales à orientation définie, moyennée sur les programmes et observables.

| Substrat | w retenu (s) | Phi2 à 0,5 s | Phi2 à 2,5 s | couverture à 0,5 s |
|---|---:|---:|---:|---:|
| mécanique | 0,5 | 0,159609 | 0,806306 | 84,52% |
| thermique | 0,5 | 0,035499 | 0,184607 | 85,48% |
| EM | 0,5 | 0,099625 | 0,476900 | 70,61% |

Les minima sont à la borne inférieure admissible. Cela ne démontre pas une durée physique minimale de mémoire, ni une convergence de w en affinant la cadence. La variance angulaire peut favoriser les fenêtres courtes; la formation d'une mémoire physique n'est pas équivalente à une corrélation non nulle. Le choix reste expérimental et rétrospectif; il n'est pas optimisé sur C1–C3. Tests à meilleure résolution nécessaires.

## Stabilisation

Même formule historique b, M/O, D, S, J, mêmes stencils. Reprise de [la stabilisation des campagnes 001–002](https://github.com/Gilbert243/AgencityLab/tree/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation). Les décimales d'entrée sont converties sans arrondi en entiers sur une grille exacte. Origine soustraite exactement. Les numérateurs des stencils sont entiers. Pour accélérer la CRM, les covariances et variances centrées sont calculées avec des sommes préfixes entières exactes : n sum xy - sum x sum y, algébriquement identique aux blocs centrés. Produits et sommes exacts avant conversion longdouble; division, normes, log1p et orientation en précision étendue. Ni seuil, ni filtre, ni modification d'entrée. Les résultats CSV sont sérialisés en float64; NaN marque historique incomplet. Tests indépendants : 900 corrélations de blocs contre calcul entier direct et division Decimal à 65 chiffres, erreur maximale 2,1684e-19; 60 translations exactes +100/+10^9 dans les unités propres aux cinq signaux et six programmes, écart exactement nul. Les variables constantes et le repos initial sont vérifiés. Les coordonnées physiques ne sont pas modifiées.

La sensibilité à une modification réelle de l'information subsiste. Arrondi volontaire à 10^-10 dans les unités natives de chaque observable (pas une précision instrumentale postulée) : plus grand écart ponctuel en mécanique q 3,71322, v 3,10785 W·nat; courant 0,66157; U 0,46283; Q 0,000237. Écart moyen par programme moyenné sur les six : q 0,92717, v 0,97058. Ces chiffres ne doivent pas être interprétés comme précision physique. Comparaison strictement à ancien w=2,5 s et anciennes observables : max des écarts complexes 0,040293 mécanique, 0,000010803 thermique, 0,0000001277 EM. Le changement des résultats principaux vient surtout du choix d'état et de w, non de l'arithmétique.

## Résultats

Moyennes du module (W·nat) sur historique complet, 4192 instants par série (25 152 sur les six) :

| Programme | b_m | b_th | b_em | résultante complexe : module |
|---|---:|---:|---:|---:|
| open | 1,821302 | 1,028046 | 0,319335 | 2,244620 |
| balanced | 3,552653 | 2,919187 | 0,601263 | 3,863160 |
| mechanical_first | 3,627911 | 2,870494 | 0,593728 | 3,899958 |
| thermal_first | 3,516694 | 3,297958 | 0,604627 | 3,847303 |
| electrical_first | 3,532711 | 2,847354 | 0,613689 | 3,890910 |
| balanced_gain | 3,551016 | 2,957243 | 0,601280 | 3,889841 |

Les trois spécialisations restent premières dans leur substrat sur la totalité de l'expérience, avec ces références. En phase couplée, S4 a un module EM 0,769628 contre 0,724709 pour le témoin : l'ancienne inversion EM n'est pas robuste au choix de w. Le témoin a la plus grande résultante moyenne durant cette phase (5,118601), malgré son mauvais suivi. La résultante n'est pas une mesure universelle de performance ou de capacité. Pour T vs U, écart complexe maximal 4,415e-5 lié à la précision des données; S vs U : écart moyen 0,05505 et maximum 0,54606, puisque la transformation logarithmique est non linéaire. Même information d'état ne signifie donc pas nécessairement même valeur historique de b pour deux coordonnées non linéairement équivalentes. Ne pas sommer les trois.

![Courbes](resultats/b_substrats.png)

C1 : pour balanced, maxima des expressions de variations observées vs maxima historiques : mécanique 6,229039 vs 5,024858; thermique 0,008518 vs 15,234161; capacité électrique (b_Q seulement) 0,543333 vs 0,418881. Pas une estimation du maximum accessible. C2 : mêmes temps physiques analytiques, 15,652 et 14,4 s pour balanced et gain, les b initiaux sont nuls. C3 : mêmes différences conjointes effectivement accessibles sur 300 s; b_total au départ nul, paire balanced/open donne 0,49258 W. Les décisions précédentes sont maintenues : aucune validation universelle, capacité latente et manifestation historique distinctes, aucune revendication d'originalité. L'approximation C2 est le modèle continu non saturé.

## Reproduction

```sh
python -m pip install numpy pandas matplotlib
python recalcul.py --src ../resultats --out resultats
python comparaison_legacy.py --src ../resultats --out resultats --legacy ../calcul-agencite
```

Les CSV contiennent Re, Im, module pour chaque observable, les agrégations complexes, les alternatives T/S et l'ancien état avec w=2,5 stabilisé. Les colonnes *_legacy_stable isolent la stabilisation numérique. Les tableaux fenetres.csv, stabilite.csv, comparaison.csv, synthese.csv et candidats.csv et les empreintes du manifeste permettent la vérification. Pour la mémoire et l'EM, prochaine expérience nécessaire : nouvelle cadence adaptée, même protocole et nouvelle sélection documentée. Les fichiers précédents restent inchangés.

Références : MIT 8.09, Advanced Classical Mechanics, chap. 1, espace des phases (q,p); MIT RES.2-008, Thermodynamics and Climate Change, §4.4, entropie d'un solide incompressible; Gilbert BEMWIZ, Agencity Theory vol. 1 chap. 20, vol. 2 §12.1.4, §12.2, chap. 13.
