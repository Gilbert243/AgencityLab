# Une frontière de la thermodynamique de l’agencité mécanique : entropie cachée à bilan mécanique et électrique identique

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** 1 janvier 2027. Investigation fédérée indépendante, avant confrontation. Résultats analytiques et numériques, non évalués par les pairs ; aucune expérimentation matérielle.

## Résumé scientifique

L'observation mécanique complète, donc toutes les grandeurs agencitiques calculées à partir de cette observation, ne détermine pas la production d'entropie du système hybride. Cette limite subsiste même en connaissant l'historique complet du courant, de la tension, de l'énergie électromagnétique, de l'énergie mécanique, de la chaleur totale et du bilan électrique, si les températures des réservoirs sont distinctes mais que la répartition des flux entre eux n'est pas observée. Dans un modèle électromécanique standard, nous dérivons l'intervalle exact d'entropie possible à description macro identique, ainsi que le risque minimal de reconstruction. Ce n'est pas une correction de la thermodynamique, mais une condition de validité précise de toute loi mixte utilisant l’agencité mécanique comme descripteur thermodynamique.

La limite est concrète dans les archives AgencityLab : **39 280 intervalles** de refroidissement stationnaire strict, dont **16 894 après déduplication par trajectoire**, produisent de l'entropie alors que le flux mécanique calculé est exactement nul aux deux extrémités. La puissance équivalente maximale T₀ σ est 11,9296 W. À l'inverse, des oscillateurs conservatifs idéaux ont une agencité mécanique non nulle sans production thermique. Ces résultats excluent une proportionnalité positive universelle dans les deux sens, et en particulier l'extension sans hypothèses de la borne thermodynamique historique du volume avancé à b mécanique.

## 1. Découverte : pourquoi composer ?

Références : [méthodologie](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/01-REFERENTIEL-METHODOLOGIQUE.md), registres de [démarches](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/02-DEMARCHES-INTELLECTUELLES/REGISTRE.md), [soupçons](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/03-SOUPCONS-SCIENTIFIQUES/REGISTRE.md), [stratégies](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/04-STRATEGIES-DE-DECOUVERTE/REGISTRE.md), [phénomènes](https://github.com/Gilbert243/AgencityLab/blob/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique/05-CORPUS-DE-PHENOMENES/REGISTRE.md). Corpus source : F19 marche passive/entretenue, F20 pendule libre/entretenu, F22 régulation mécanique/thermique, F23 mécanotransduction, F33 répartition des ressources. Nous avons consulté les deux volumes historiques ; en priorité le volume avancé chapitre 18 §18.3–18.7 et chapitre 23 §23.6 sur la fermeture thermodynamique.

Démarche appliquée, non combinatoire artificielle :

- D01 Newton / D02 Maxwell : rapprocher le pendule libre, la machine électrique entraînée et les échanges de chaleur ; le travail mécanique et l'énergie électrique se composent par la conservation, tandis que l'entropie pondère par température les flux dissipés.
- D04 Einstein / D11 Noether : interroger le présupposé « même comportement mécanique implique même coût thermique ». Chercher les transformations qui laissent inchangée la description observable. Une invariance de représentation ne devient pas une conservation de la physique.
- D08 Prigogine / D17 Landauer : séparer énergie dissipée, chaleur dirigée et production d'entropie ; ne pas assimiler un descripteur informationnel et une entropie physique.
- D07 Feynman / D09 Faraday : reconstruire un dispositif minimal dont les paramètres peuvent varier séparément. Ne pas se limiter aux données déjà ajustées.
- D20 Legendre et Hamilton / D21 Gibbs : caractériser la région accessible, non seulement un contre-exemple isolé.

Soupçons S01, S03, S05, S06, S10, S11, S14 et particulièrement S28 (distribution des flux dissipatifs). Stratégies ST03 unification, ST04 composition, ST06 inversion, ST08 limites, ST13 indiscernabilité, ST14 bilan, ST15 intervention et ST18 variation de domaine. La question ne demande ni la preuve ni l'infirmation préalable de la théorie.

### Questions discriminantes et critères avant calcul

1. Peut-on conserver β, Θ, b à chaque instant tout en modifiant l'entropie ? Pour éviter une trivialité consistant à ajouter un radiateur indépendant, employer un seul actionneur dont la résistance série participe au courant qui entraîne le mouvement.
2. La connaissance des grandeurs électriques usuelles lèverait-elle la non-identifiabilité ? Construire des circuits thermiquement distribués mais électriquement indiscernables, maintenir le bilan complet, montrer les valeurs extrêmes réalisables.
3. L'anomalie existe-t-elle déjà dans les simulations d'origine sans modification ? Examiner les intervalles réellement stationnaires et thermiquement actifs, vérifier la cohérence du bilan et le signe de l'entropie, pas une corrélation.
4. Si le régime isotherme unique élimine la différence, la qualifier comme condition de fermeture, plutôt que forcer une nouvelle loi.

Critères : mêmes trajectoires sur support exact du CRM ; même b complexe, β et Θ, point par point, sans changement de convention. En cas d'équivalence électrique, mêmes tension, courant, puissance, stocks et chaleur agrégée. Énergie instantanée résiduelle < 10⁻¹⁰ W et sur cycle < 10⁻⁹ J ; simulation dynamique indépendante doit retrouver la solution analytique <10⁻⁷ sur q, v et courant. Référence classique du témoin stationnaire : modèle thermique réellement codé. Aucune comparaison prétendue à une mesure de laboratoire.

## 2. Composition des lois classiques : une fibre thermo-électrique exacte

Masse m, position longitudinale q, ressort de raideur κ, amortissement γ, actionneur linéaire réciproque de constante k (N/A = V·s/m), circuit série inductif L et résistances Rⱼ. Le même raisonnement existe pour un moteur rotatif permanent ; cette étude utilise un coulisseau et ses trois coordonnées (q,0,0), sans modifier l’agencité mécanique vectorielle.

```
m q¨ + γ q˙ + κ q = k I
V = k q˙ + L I˙ + RΣ I,   RΣ = ∑ Rⱼ
E = ½m q˙² + ½κq² + ½LI²
VI = dE/dt + γ q˙² + RΣ I².
```

L'identité énergétique découle en multipliant les deux premières équations par q˙ et I respectivement. Modèle idéal à coefficients constants, actionneur réversible à quatre quadrants (alimentation autorisant la régénération), sources de travail à entropie nulle dans la frontière retenue, pertes visqueuses vers un bain Tm, résistances série individuellement isothermes, sans fuite thermique entre bains. La température des bains est stationnaire et positive. Il s'agit du bilan de l'actionneur et de ses réservoirs, non d'une affirmation sur la dissipation de tous les équipements d'alimentation. Toute dépense thermique pour des bains réels devra être comptabilisée lors d'une expérience matérielle.

### 2.1 Même mouvement et même agencité, énergie dissipée variable

Pour un mouvement deux fois dérivable, par exemple q=A sin(ωt) (q trois fois dérivable pour la tension avec L>0), on peut déterminer le courant requis I=(m q¨+γ q˙+κq)/k. La tension de commande V_R=kq˙+L I˙+RI satisfait exactement le même mouvement pour chaque R≥0, à condition d'être réalisable par la source.

Tout β, Θ, b mécanique, et tout descripteur déterministe de q(t), est alors identique à travers cette famille. Pour un cycle complet,

```
W_in(R) = ∫γ q˙² dt + R ∫I² dt
ΔW_in = (R₂−R₁)∫I² dt.
```

L'énergie de Joule n'est donc pas identifiable depuis **même l'historique mécanique entier**, et a fortiori depuis b seul, tant que la résistance et la source ne sont pas spécifiées. Dans le modèle idéal sans limite de source, si I n'est pas identiquement nul, R peut produire une dissipation arbitrairement grande à agencité fixée. Ce dernier énoncé est mathématique : une alimentation réelle et des matériaux réels imposent des plafonds. Les témoins finis choisis en respectent un plafond explicite dans les exemples ci-dessous.

Il ne s'agit pas d'un défaut numérique du CRM ni d'un effet d'un radiateur découplé : la résistance intervient directement dans la conversion électrique. Si l'on observe aussi la tension, les résistances totales peuvent être distinguées. D'où l'expérience suivante.

### 2.2 Même mouvement, même courant, même tension, même chaleur **totale**, entropie différente

Maintenir RΣ, I(t), V(t), q(t) identiques et placer la fraction α de la résistance série dans un bain froid Tc, le reste dans un bain chaud Th. Les deux bains restent à température donnée ; température et flux de chaque bain n'ont pas été confondus. Définir QJ=RΣ∫ I² dt et Qm=∫γq˙²dt. Les deux énergies sont non négatives. L'entropie générée par ces dissipations, mesurée par les bains isothermes, vaut sur un cycle :

```
Σ = Qm/Tm + QJ [(α/Tc) + (1−α)/Th].
```

La région exacte compatible avec les mêmes historiques agrégés est

```
Qm/Tm + QJ/max(Tc,Th) ≤ Σ ≤ Qm/Tm + QJ/min(Tc,Th).
```

Les deux bornes sont atteintes en concentrant la résistance série au bain chaud ou froid ; pour des résistances toutes strictement positives, les extrêmes sont des limites arbitrairement approchables. Toutes les valeurs intermédiaires correspondent à une allocation constante α∈[0,1]. La généralisation à plusieurs bains est le même intervalle construit à partir du minimum et du maximum de 1/Tⱼ, par convexité.

En particulier, à QJ>0 et Tc≠Th, aucune fonction des observables agrégées précédemment énumérées et de b/β/Θ ne peut restituer Σ pour toute famille. Toute reconstruction ponctuelle comporte un risque d'erreur absolue maximal **au moins**

```
(QJ/2)|1/Tc − 1/Th|.
```

En effet, si deux états indiscernables réalisent Σmin et Σmax, tout estimateur leur associe la même valeur; l'inégalité triangulaire impose une erreur sur l'un d'eux ≥ la moitié de l'écart. Le centre de l'intervalle atteint cette borne dans le modèle. Cela vaut pour tout estimateur déterministe et, sous erreur absolue espérée, pour un estimateur randomisé sur la même observation. Ce n'est pas une preuve d'impossibilité quand les flux par bain sont connus.

La relation inverse identifie une composante matérielle cachée à partir du bilan d'entropie indépendant, si QJ>0 et Tc≠Th :

```
α = [(Σ−Qm/Tm)/QJ − 1/Th] / [1/Tc−1/Th].
```

Le dénominateur signale aussi une perte d'identifiabilité quand les températures se rejoignent. Dans ce régime le partage n'influence plus Σ : un seul bain suffit pour fermer la description thermodynamique. La limite n'est ainsi pas une contradiction entre mécanique et thermodynamique ; c'est une frontière entre niveaux descriptifs, **exactement située**. β, Θ, b ne réduisent pas cet intervalle car ils restent constants sur cette fibre de réalisations. Pression, volume et température d'un fluide compressible ne sont pas introduits artificiellement : le dispositif est un modèle réversible électromécanique à bains isothermes.

### 2.3 Épreuve numérique discriminante réellement effectuée

Quatre régimes distincts (quasi-résonance, non-résonance, excitation à deux harmoniques, masse et amortissement augmentés), pas .1/.05/.025 s, cinq résistances .25/1/4/16/64 Ω, trois contrats thermiques (300/300, 293,15/313,15, 280/350 K), cinq répartitions de résistance. 900 lignes de simulation analytique-évaluative, dont 765 satisfont les limites numériques ±24 V, ±5 A (une vérification sur la grille des histoires, pas une certification continue du matériel). Pour 16 couples, intégration indépendante Radau, initialisée au même état, alimentée uniquement par V(t) (aucun asservissement numérique à q analytique). Erreurs maximales q 1,23×10⁻¹⁰ m, v 1,78×10⁻¹⁰ m/s, I 3,76×10⁻¹⁰ A. Résidu maximal d'énergie sur cycle 5,86×10⁻¹⁴ J, puissance 2,84×10⁻¹⁴ W. Pas de réutilisation d'un résultat favorable par régression.

Témoin : excitation deux harmoniques, période 5 s, pas 0,05 s. Le calcul est effectué au milieu d'une trajectoire prolongée, y compris les extrémités du cycle intégrées (pas de dérivée d'extrémité). Le même cycle mécanique a ∫|b|dt=4,441252 J·nat dans chaque condition. Courant maximum 0,799537 A.

| Résistance totale | Fraction froide α | Tension max | Travail électrique net | Chaleur Joule | Entropie (J/K) |
|---:|---:|---:|---:|---:|---:|
| 1 Ω | 0 | 2,478 V | 2,725479 J | 0,904722 J | 0,008654 |
| 1 Ω | 1 | 2,478 V | 2,725479 J | 0,904722 J | 0,009300 |
| 4 Ω | 0 | 4,779 V | 5,439646 J | 3,618889 J | 0,016409 |
| 4 Ω | 1 | 4,779 V | 5,439646 J | 3,618889 J | 0,018994 |

À R=1 Ω, les 2 réalisations sont identiques **sur chaque ligne** pour q,v,I,V, stocks mécanique/magnétique, puissance électrique, Joule et visqueuse, β, Θ, b et validité CRM. Seules les colonnes de répartition thermique et d'entropie changent. Avec les températures 280 et 350 K, le risque minimax vaut environ 0,000323 J/K par cycle pour R=1 Ω ; il atteint 0,001293 J/K à R=4 Ω. Le contrôle à températures égales ne présente qu'un écart d'arrondi <10⁻¹² J/K. Le premier essai avait exigé une égalité flottante bit à bit entre allocations à température égale, ce qui était trop fort ; l'échec a été conservé dans le journal et le seuil numérique fixé à 10⁻¹² sans modifier les formules. Les observables mécaniques identiques sont contrôlées bit à bit.

[Résultats des 900 cas](resultats/actuator_energy_entropy.csv) · [16 intégrations](resultats/forward_checks.csv) · [histoires des témoins](resultats/actuator_witnesses.csv.gz).

## 3. Une conséquence pour la loi du module historique

Le volume avancé §18.6 présente une proposition de borne macroscopique
```
|b(t)| ≥ Pdiss(t) + Tamb Ṡint(t),
```
après avoir identifié le membre droit à Tamb Ṡtot si Ṡtot=Ṡint+Pdiss/Tamb. La seconde loi justifie la non-négativité de la production totale d'entropie, **pas à elle seule** l'inégalité la reliant à |b|. Un pont causal distinct et des observables déterminées sont nécessaires. Le nat étant sans dimension dans les unités SI, on doit néanmoins préciser la convention de normalisation (naturelle ici) et le sens physique d'un flux en W·nat avant de le comparer à une puissance. Il ne s'agit pas de changer cette convention pour favoriser la proposition.

### 3.1 Témoin directement présent dans les archives

Le code de simulation 001/002 utilise C=180 J/K, G=1,5 W/K, Tamb=293,15 K. Pendant le refroidissement sans apport Joule, Q̇=G(T−Tamb), C Ṫ=−Q̇, donc :

```
σ = Ṡtot = Q̇ (1/Tamb−1/T) ≥ 0.
Tamb σ = Q̇ (1−Tamb/T) > 0 si T>Tamb.
```

C'est la production due à la conduction thermique entre le corps et l'ambiance. Elle persiste sans travail électrique et sans mouvement de translation. Si la position est constante sur le support du CRM, |b mécanique|=0 par la convention opérationnelle de calcul lorsque l'orientation est indéfinie; il n'y a pas de conclusion sur Θ physique à ces points.

Les intervalles du parquet fusionné 194 472 lignes ont été filtrés **sans condition sur l'amplitude de l'entropie souhaitée**, sauf ΔΣ>10⁻⁸ J/K pour éviter le bruit d'arrondi et T>Tamb+1 K pour éviter la limite d'équilibre. Conditions simultanées : mode wait/arrived ; au moins 2n+2 positions consécutives exactement identiques (n=w/Δt), donc support des deux CRM et stencils immobilisé ; |b|=0 aux deux extrémités ; vitesses linéaire et angulaire nulles aux deux extrémités ; puissances électriques/mécaniques/Joule/frottement nulles ; température décroissante, chaleur sortante ; contrôle du bilan ΔQ+ΔU=0 et calcul de ΔS_int=C ln(T₂/T₁). Résultat :

| Scope | Intervalles | Trajectoires avec témoin | Somme durée (s) | Total ΔΣ (J/K) | max Tamb ΔΣ/Δt (W) |
|---|---:|---:|---:|---:|---:|
| 001 brut | 36 588 | 59 | 3 658,8 | 2,640670 | 1,347946 |
| 002 brut | 2 692 | 12 | 1 346,0 | 6,403183 | 11,929599 |
| Total brut | 39 280 | 71 | 5 004,8 | 9,043854 | 11,929599 |
| Dédupliqué selon archive précédente | 16 894 | 37 | 2 509,4 | 6,227424 | 11,929599 |

Erreur absolue max du bilan de chaleur 6,59×10⁻¹¹ J ; écart maximal de l'intégration d'entropie archivée (point milieu) contre log exact + ΔQ/Tamb 3,77×10⁻¹¹ J/K. Ce sont des **sorties de simulation**, répétées et temporellement dépendantes, non des milliers d'expérimentations indépendantes. Témoin maximal : 002, graine_901, Safe, t=3592,5 s, Δt=.5 s, température 345,684267→345,465829 K, chaleur exportée 39,318730 J, ΔΣ=.020347261 J/K, |b|=0 aux deux extrémités. Tamb ΔΣ/Δt=11,929599 W. Le calcul initial moins strict comptait 42 477 intervalles ; le résultat final exige la constante des positions sur tout le support.

[Table synthétique](resultats/stationary_summary.csv) · [témoin maximal](resultats/stationary_witness.csv) · [cinq fichiers d'intervalles bruts](resultats/) réunis par ordre 00–04, vérifiés égaux au fichier non découpé. [Code du modèle 001](https://github.com/Gilbert243/AgencityLab/blob/f08096e29bbcd81ae3e41d33fa20b18cb631e557/research/systems-hybrids/dynamiques-informationnelles/campagne-001/campagne001.py) et [moteur 002](https://github.com/Gilbert243/AgencityLab/blob/f08096e29bbcd81ae3e41d33fa20b18cb631e557/research/systems-hybrids/dynamiques-informationnelles/campagne-002/moteur.py), méthodes thermal/physics, confirment la définition effective de Σ.

**Interprétation rigoureuse :** si Pdiss dans le volume avancé désigne la chaleur évacuée de ce système ouvert et si le membre droit correspond bien à Tamb σ, la borne transposée à b mécanique est fausse sur ce domaine de refroidissement. Si Pdiss désigne uniquement la dissipation mécanique interne ou si la proposition se restreint à une agencité thermique calculée sur l'histoire de T, le présent test n'est pas ce contrat et n'établit pas sa réfutation. Les termes du volume historique ne doivent donc pas être modifiés silencieusement. La phrase « pour tout système » et la justification par maintien hors équilibre nécessitent une délimitation : ici le système se relaxe ; en outre, l'actionneur activement entretenu de la section 2 permet de vérifier la non-identification même hors refroidissement passif.

### 3.2 Le sens inverse est aussi impossible universellement

Un oscillateur mécanique idéal, ressort sans dissipation et masse ponctuelle sans bruit, décrit q=A sin(ωt), κ=mω² ; toute l'énergie mécanique est constante, moteur débranché, production thermique nulle. En se tenant au contrat mécanique de position, le CRM retourne pourtant un b complexe non nul. Neuf calculs (périodes 5/10/20 s, Δt .1/.05/.025 s, m=2 kg, A=.6 m) sans changer les paramètres du CRM donnent pour Δt=.025 s respectivement ∫|b|dt ≈ 4,97684 ; 17,77584 ; 40,08031 J·nat par cycle, et σ=0. Écart maximal de conservation E ≤4,44×10⁻¹⁶ J. L'absence de dissipation est une hypothèse idéale classique et non une mesure sur un ressort réel. La relation inverse σ≥c|b| avec c>0 échoue sur cette classe. Une modulation d'agencité ne donne donc pas nécessairement un coût thermodynamique, et une augmentation de la production thermique ne suffit pas à imposer >0 d'agencité mécanique.

[Neuf oscillateurs](resultats/oscillateurs_conservatifs.csv) · [programme](oscillateur_passif.py).

![Deux frontières de l’identifiabilité](resultats/thermo_indiscernabilite.png)

## 4. Qualification internationale et fécondité

- Les équations d'actionneur, réciprocité travail électrique-travail mécanique et inductance sont classiques : H. Harry Asada, *Introduction to Robotics*, chapitre 2, équations 2.1.1–2.1.5, [MIT OpenCourseWare](https://ocw.mit.edu/courses/2-12-introduction-to-robotics-fall-2005/9158f91fc935aae58345446fc110f6e7_chapter2.pdf) (cours de l'auteur). [MIT 6.061, chapitre 11](https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/22956cb93817f9edabecd0731b51dd1b_MIT6_061S11_ch11.pdf) fournit la confrontation indépendante à la machine CC.
- La production d'entropie cachée lors d'une projection de variables ou de réservoirs est antérieure : M. Esposito, *Stochastic thermodynamics under coarse graining*, PRE 85, 041125 (2012), [article auteur](https://arxiv.org/abs/1112.5410) et [DOI](https://doi.org/10.1103/PhysRevE.85.041125), [erratum](https://doi.org/10.1103/PhysRevE.86.049904). K. Kawaguchi, Y. Nakayama, *Fluctuation Theorem for Hidden Entropy Production*, PRE 88, 022147 (2013), [article auteur](https://arxiv.org/abs/1209.6333), [DOI](https://doi.org/10.1103/PhysRevE.88.022147). Ces articles établissent des résultats plus profonds en thermodynamique stochastique : nous n'attribuons pas leur formalisation à la théorie de l'agencité et n'utilisons pas abusivement leur théorème hors de ses conditions.
- Le calcul du pire risque à partir de deux observations identiques est une conséquence élémentaire de la distance absolue et du raisonnement par indiscernabilité. Pas de priorité internationale établie sur le circuit témoin et l'identification de la répartition. Les références primaires ont été consultées pour leurs modèles et leur portée ; aucune recherche exhaustive d'antériorité sur le montage de deux résistances n'a été accomplie. Pas de revendication de découverte physique nouvelle.

**Avant** : l'existence de l'entropie cachée lors de la réduction était connue, les dissipations thermiques et mécaniques distinctes sont classiques. **Après ce travail** : on connaît exactement une famille physique standard où le problème persiste malgré la connaissance du flux agencitique mécanique, de toute la position, et des bilans électriques globaux. L'amplitude du domaine d'impossibilité est calculable par QJ et l'écart des inverses de température, puis disparaît dans un régime spécifié. Des milliers d'intervalles des propres simulations rendent observable le problème d'extension de la loi du module. **Sans ce travail** : aucune connaissance nouvelle en thermodynamique générale ne serait perdue, mais resterait l'ambiguïté sur la transposition de la proposition historique à l’agencité mécanique et sur les observables nécessaires à sa qualification. On risquerait de chercher une fermeture impossible par optimisation des paramètres.

### Décisions scientifiques

- Conserver la contrainte d'identifiabilité comme impossibilité conditionnelle et critère de sélection des variables thermiques : connaître les flux par réservoir, ou une température effective physiquement justifiée, est nécessaire dans le cas général, sans prétendre qu'il suffit dans tous les systèmes.
- Ne pas rechercher une nouvelle loi universelle de compensation avec entropie agrégée dans ce contrat : les fibres d'indiscernabilité la rendent impossible si elle prétend déterminer une production totale unique.
- Garder distincte la question d'une **agencité thermique** calculée à partir de T et d'autres observables thermiques. L'exemple ne réfute pas une loi spécifique à cette grandeur, ni une relation dans un domaine fortement contracté. La phase law §18.7 concerne des ajustements thermiques et n'a pas été éprouvée ici; quand q identique et les pertes varient, Θ reste identique par construction, donc une interprétation universelle de Θ mécanique comme indicateur de répartition entropique est inadéquate.
- Une étude ultérieure serait justifiée si elle vise un contrat physique restreint et une conséquence utile, par exemple inférence d'un coefficient de répartition thermique avec vraie mesure d'entropie; le résultat classique ci-dessus rend inutile l'ajout de b dans ce modèle. Étudier l'agencité thermique appartient à un autre mandat; aucune équation historique modifiée.

## 5. Reproduction

Source fusionnée SHA256 `6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2`. Le calcul stable vectoriel historique est le fichier du [commit f08096e](https://github.com/Gilbert243/AgencityLab/commit/f08096e29bbcd81ae3e41d33fa20b18cb631e557), SHA256 consigné dans le manifeste. Le fichier de déduplication est celui de l'investigation 02. Tous les programmes sont exécutés avec les paramètres AgencityLab inchangés : Aref=1 m, τ=1 s, w=2,5 s, Pc=6 W, convention vectorielle opérationnelle.

```bash
python experience.py --repo /chemin/AgencityLab --source /chemin/observations_fusionnees.parquet
python oscillateur_passif.py --stable /chemin/AgencityLab/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py
```

[Manifeste](resultats/manifest.json) · [journal d'exécution](execution.log) · [journal de l'essai initial](execution_initial.log) · [journal oscillateurs](execution_passive.log). Aucun calcul de valeur agencitique thermodynamique, aucune pression/volume/champ inventé, aucune affirmation de validation matérielle.
