# Une condition de fondement des relations mixtes : quotient de similarité et région ouverte de réalisabilité

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** Investigation indépendante 05, 1 janvier 2027. Démonstration constructive, simulations numériques de qualification, pas d'expérimentation matérielle. Aucun changement de la théorie, de la définition de l'agencité mécanique ou de ses paramètres.

## 1. Interrogation et acquis

Les campagnes historiques ont produit des candidats de faible variance. Par exemple, l'approximation de la cinétique sur 10 et 30 s par une somme affine des parties de b, et une quasi-relation reliant tension moteur, courant, partie imaginaire de b et orientation. Il faut déterminer quel invariance ces relations possèdent **avant** de multiplier les ajustements.

Documents de départ : [analyse 03](https://github.com/Gilbert243/AgencityLab/tree/4fbee70bad6b33984e88da99c36128a1edc77a4e/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-relations-mixtes-03), rapport 04 d'exploration ACP transmis par le coordinateur, les deux volumes théoriques, les [démarches, soupçons et stratégies](https://github.com/Gilbert243/AgencityLab/tree/9791de605b17c44c3c21f2aa06473b8f326c7ce1/research/structuration-dynamique). L'approche suit D04 (Einstein : réexaminer le présupposé), D02 (Maxwell : relier les descriptions), D06 (Shannon : abstraire l'observable de la réalisation), D11 (Noether : invariance), D09 (Faraday : variation interventionnelle), ST03/04/08/09/10/11/13/15/18 ; soupçons S03, S06, S10, S11, S14, S18. L'enjeu : une loi fondamentale doit survivre à une modification de la réalisation physique qui préserve ce qu'elle prétend caractériser.

Le volume I, chapitres 12 et 14, distingue la structure Is (identité matérielle), l'interne Iint (programme et état variable), le potentiel Ipot (environnement accessible), le causal Icaus (configuration effectivement agissante), l'effectif Ieff (observable manifesté). La boucle `(Is,Iint,Ipot) → Icaus → Ieff → (Is,Iint,Ipot)_{suivant}` n'identifie pas ces catégories. Les grandeurs β, Θ et b de l'agencité mécanique actuelle sont calculées depuis une manifestation particulière d'Ieff, et non toutes les configurations de cette boucle. Le fait que d'autres informations influencent cette manifestation ne suffit pas à les reconstruire. Cette restriction est déjà reconnue par le lemme de non-reconstruction du §12.6.3 ; nous cherchons ici une **conséquence structurelle précise sur les formes des équations physiques**, sans refaire les contre-exemples isolés des études précédentes.

Hypothèses discriminantes :

1. Existe-t-il une transformation physique du matériel qui modifie indépendamment les échelles énergétiques, électriques et thermiques tout en laissant intactes l'histoire agencitique ? Si oui, définir un quotient de représentations, avec invariants complets sur un ensemble d'observables déclaré.
2. Après passage à ce quotient, une relation d'égalité universelle entre les grandeurs agencitiques et physiques reste-t-elle imposée ? Pour ne pas conclure d'un seul contre-exemple, chercher une région réalisable **ouverte** dans l'espace des coordonnées mixtes.
3. Vérifier les conséquences sur les candidats ACP sans réajuster leurs coefficients, et sans appeler une transformation de données une nouvelle simulation.

## 2. Une symétrie de réalisation physique, pas un changement d'unités

Considérer la classe volontairement simple des actionneurs électriques réciproques, sans inductance ni saturation dans le domaine considéré, à charge mécanique inertielle/visqueuse et un compartiment thermique de résistance. Un entraînement électrique de type moteur à courant continu ou actionneur linéaire peut réaliser ce contrat. La tension d'alimentation est une entrée commandée, pas une quantité arbitrairement déclarée mesurée. Sa capacité et les pertes des équipements hors frontière ne sont pas prétendues illimitées dans le monde réel.

Grandeurs physiques **retenues dans les relations** : énergie cinétique K (J), tension moteur ℒ (V), courant ℹ (A), puissance Joule P_J, puissance électrique P_el, puissance mécanique convertie P_m, flux thermique sortant Q̇, température absolue T. La lettre b reste réservée à l'agencité. ℒ signifie tension, pas volume. La position et ses dérivées interviennent exclusivement dans la construction analytique et le calcul prescrit de β, jamais dans la relation finale recherchée. Les paramètres usuels du moteur et de la thermique ci-dessous sont des paramètres classiques du modèle, pas de nouvelles constantes de la théorie.

**Transformation physique (nouveau système matériel et conditions causales, même manifestation mécanique).** Pour μ, α, ξ > 0, une famille similarité exacte satisfait

```text
β' = β ; Θ' = Θ ; b' = b ; |b|' = |b|
K' = μK ; P_el' = μP_el ; P_J' = μP_J ; P_m' = μP_m ; Q̇' = μQ̇
ℐ' = αℐ ; ℒ' = (μ/α)ℒ ; T' = ξT.
```

Les relations sont point par point ; elles valent aussi pour les intégrales des puissances et les moyennes sur une même durée par linéarité du calcul d'intégration. Les paramètres agencitiques Pc=6 W, τ=1 s, w=2,5 s, Aref=1 m restent strictement ceux de la chaîne archivée. Pc est ici la normalisation commune fixée par le contrat de recherche, non une puissance électrique imposée en sortie. Les affirmations sur β, Θ sont indépendantes du choix de cette normalisation ; si un autre contrat physique décidait de faire varier Pc, il faudrait transporter la grandeur b en conséquence, sans modifier β.

**Preuve par lois classiques.** Dans cette preuve seulement, q(t) désigne la trajectoire et ses dérivées le mouvement imposé. Les trois équations usuelles sont

```text
m q¨ + γ q˙ = k ℐ
ℒ = k q˙ + R ℐ
C_th T˙ = R ℐ² − H(T−T_bath).
```

Le coefficient réciproque k a les unités N/A ou V·s/m ; γ est le coefficient de charge visqueuse, R la résistance, C_th la capacité thermique et H le coefficient d'échange. Les termes dissipatifs de charge peuvent évacuer leur chaleur hors du compartiment de résistance ; les frontières énergétique et thermique ne sont donc pas confondues. Transformer le matériel et les entrées :

```text
m' = μm ; γ' = μγ ; k'=(μ/α)k ; R'=(μ/α²)R
C_th'=(μ/ξ)C_th ; H'=(μ/ξ)H ; T_bath'=ξT_bath
ℒ'(t)=(μ/α)ℒ(t) ; T_initial'=ξT_initial.
```

Les équations sont multipliées par μ, μ/α et μ, respectivement ; les solutions conservent q(t), tandis que le courant est multiplié par α et la température par ξ. Les identités énergétiques classiques sont préservées, les transformations des grandeurs énoncées suivent et l'agencité mécanique calculée par le même moteur demeure exactement identique. La liberté ξ ne signifie pas qu'on puisse réchauffer arbitrairement un appareil donné sans modifier ses matériaux ; elle exprime l'existence de systèmes idéaux distincts à paramètres et environnement thermiques choisis dans une plage physique. Même restriction pour μ et α. Le résultat n'affirme pas qu'un appareil standard supporte n'importe quelle transformation ni qu'un robot particulier se comporte pareil sans changer son contrôleur.

### Invariants **complets** dans l'espace d'observables déclaré

Sur les états de fonctionnement moteur avec ℒ ℹ>0, prendre P_el=ℒ ℹ (un seul canal, double facteur pour les campagnes à deux moteurs), et la durée w déjà fixée :

```text
r₁ = K/(w P_el)
r₂ = P_J/P_el
r₃ = Q̇/P_el.
```

Ces rapports sont sans dimension et exactement invariants **sous la famille de transformations physiques ci-dessus**, à β,Θ constants. Le rapport P_m/P_el = 1−r₂ est la relation classique de bilan de ce moteur idéal, pas une relation agencitique supplémentaire. Un rapport de température T/T_bath serait invariant si la température de bain était ajoutée aux observables. Le symbole Q̇ désigne le flux, pas la chaleur cumulée.

Réciproquement, soit deux tuples positifs en K, courant, tension, P_J,T (Q̇ peut être signé), de mêmes valeurs r₁,r₂,r₃. Ils sont reliés par cette action sur les observables : choisir μ=P_el'/P_el, α=ℹ'/ℹ et ξ=T'/T. L'égalité des trois rapports implique exactement les transformations de K, P_J et Q̇ ; la définition de P_el impose la tension. **L'égalité des trois rapports est donc nécessaire et suffisante pour l'équivalence des tuples sous ce groupe de similarité**. Cela ne démontre pas l'équivalence de toutes leurs trajectoires ni de tous leurs matériels ni de leur Iint. Le quotient a trois coordonnées. Pour chercher un invariant mixte valable dans cette classe et stable sous ces variations de réalisation, les coordonnées pertinentes sont (β,Θ,r₁,r₂,r₃), et non les tensions, températures et énergies absolues prises isolément.

Ce résultat de composition n'est pas un nouvel invariant absolu de la nature : il est exact pour la classe explicitée. Il est plus contraignant qu'une simple cohérence dimensionnelle sous changement d'unité, car μ,α,ξ multiplient des grandeurs effectivement différentes mesurées dans les **mêmes** unités SI. Les quantités normalisées par Pc ne sont pas nécessairement invariantes sous ce changement réel de réalisation.

## 3. Limite au-delà de la similarité : ouverture des régions réalisables

**Question :** une égalité analytique non triviale reliant β et les trois rapports est-elle au moins imposée ? Nous construisons un contre-exemple de dimension pleine, et non deux cas particuliers.

### 3.1 Les deux coordonnées finales de β sont libres sur un ouvert non vide

Construction de réalisation (et non inclusion de la position dans les variables de la relation) : sur la fenêtre et les échantillons adjacents nécessaires, poser q(t)=a(t+c)², a>0 et c>2w, avec instant terminal 0. Les deux fenêtres de q sont non constantes, leur dérivée positive, le mouvement est régulier. Le centrage de chaque fenêtre retire sa composante constante. Les deux coefficients CRM du moteur vectoriel archivé peuvent être étudiés dans la preuve.

Avec z=s−w/2, L=moyenne(z²)=w²/12 et H₂=moyenne((z²−L)²)=w⁴/180, les deux coefficients linéaires des fenêtres centrées sont ℓ₊=2(c−w/2), ℓ₋=2(c−3w/2). Les deux parties z et z²−L sont orthogonales par symétrie. On obtient

```text
CRM_position = (ℓ₊ℓ₋ L+H₂)/sqrt[(ℓ₊²L+H₂)(ℓ₋²L+H₂)]
CRM_croisé = ℓ₊ sqrt(L)/sqrt(ℓ₊²L+H₂).
```

Leur quotient `tan Θ` ne dépend pas de a, mais varie analytiquement avec c : son carré est ℓ₊²L(ℓ₋²L+H₂)/(ℓ₊ℓ₋L+H₂)². Il n'est pas constant, comme on le voit en comparant c=2w (limite depuis la droite) et c→∞ : au premier, le numérateur dépasse le dénominateur ; à la seconde limite, le quotient tend vers 1. Il existe donc une région de c où dΘ/dc≠0. Dans le contrat discret, remplacer les intégrales par les moments des n temps centrés et décaler les centres de demi-pas ; la décomposition et la non-constance demeurent sur les pas suffisamment petits. Les différences centrées d'un polynôme quadratique donnent exactement ses dérivées.

La variation positive de a laisse inchangés les coefficients normalisés, mais augmente strictement la norme dynamique sous-jacente (la norme combine un terme d'ordre a et un terme d'ordre a²), donc le contraste logarithmique et, sur sa branche positive, le module de β. Ce contraste est une composante déduite de la définition ; pas une nouvelle grandeur physique. Pour a choisie sur cette branche positive, |β| varie strictement avec a, indépendamment de la variation locale de Θ avec c. Le théorème d'inversion locale donne une image ouverte non vide dans le plan (Re β, Im β). Le domaine de Θ est ici conditionnel à cette construction ; on ne prétend pas que toutes les valeurs de β sont réalisables. La même idée peut examiner des branches différentes, sans nécessité pour la preuve.

Test numérique : Jacobien de (Re β, Im β) par rapport à (a,c), autour de a=0,30 et c=5,55 s, avec pas 0,1, 0,025, 0,01 s et trois incréments de différentiation. Le moteur stable a été utilisé directement ; voir [table des Jacobiennes](resultats/jacobien_beta.csv). Le calcul ne constitue pas la preuve de non-constance ; celle-ci est analytique.

### 3.2 Chaque coordonnée physique est réalisable indépendamment sur un même ouvert

Pour chacun de ces mouvements prescrits, fixer au temps terminal un tuple cible de K>0, courant ℹ>0, tension ℒ>0, P_J>0, T>0 et Q̇ quelconque dans une boîte bornée. Il suffit d'imposer

```text
ℒℐ − P_J > K/w.
```

C'est une **condition suffisante de cette construction**, pas une prétendue borne universelle. Pour c>2w, elle garantit une charge visqueuse positive lors de la réalisation qui suit. Le produit ℒℹ a les unités W, comme K/w.

Dans la preuve seulement, poser s=q˙(0) et a₀=q¨(0), positifs. Les paramètres matériels réalisant le tuple sont

```text
m = 2K/s²
γ = [ℒℐ − P_J − m s a₀]/s²
k = (m a₀+γ s)/ℐ
R = P_J/ℐ².
```

Puisque a₀/s=1/c<1/(2w), γ>0 sous la condition précédente. Le circuit et la charge sont passifs, l'alimentation réalise un mouvement positif par un courant et une tension positifs sur le support considéré (choisir c légèrement au-delà de l'extrémité des échantillons). Appliquer la tension de commande classique calculée à partir du mouvement prescrit, ℒ(t)=k q˙(t)+R(m q¨(t)+γ q˙(t))/k. Le système physique à paramètres constants admet ce mouvement comme solution exacte de son équation différentielle. Ce recours à une entrée externe correspond à une configuration admissible d'Icaus et ne prétend rien sur l'autonomie du système.

Pour la thermique, choisir H>0 tel que T_bath=T−Q̇/H>0. Pour un temps initial négatif fini, choisir C_th assez grand. La solution de l'équation thermique linéaire peut atteindre le T cible par une condition initiale positive (formule explicite de variation des constantes) ; son coût et ses réserves thermiques sont représentés par ce paramètre. Ainsi Q̇ et T sont réglables indépendamment dans la boîte, sans modifier la mécanique ni les autres coordonnées au terminal. Aucun réservoir thermique fictif n'est détecté dans les archives ; ceci est un nouveau modèle discriminant synthétique explicitement défini.

Conclusion : le produit d'un ouvert non vide de (Re β, Im β) et d'une région ouverte de (K,ℹ,ℒ,P_J,T,Q̇) est réalisable. Les moyens de transformation et les conditions informationnelles diffèrent, et les lois classiques restent toutes satisfaites. La région est ouverte **dans l'espace de tuples à un instant**, pas dans un espace fonctionnel de toutes les histoires temporelles. Cela suffit à la conclusion suivante.

### 3.3 Conséquence pour les formes de loi

Il n'existe pas d'égalité réelle analytique universelle **non identique**, de ces huit coordonnées, valable pour tous les systèmes de cette classe dans tout domaine analytique connexe contenant l'ouvert précédent. En effet une fonction réelle analytique qui s'annule sur un ouvert non vide s'annule identiquement sur sa composante connexe. Pour une relation polynomiale/rationnelle (hors pôles), le même verdict s'exprime par identité de polynômes. Les identités physiques classiques ℒℹ=P_el et P_el=P_m+P_J, et les dépendances de définition b=Pcβ, |b|²=(Re b)²+(Im b)², Θ=argβ sur la branche considérée restent valides ; elles ont été retirées des coordonnées indépendantes. L'ajout du module et de l'orientation ne recrée pas une dimension indépendante.

La projection continue et localement ouverte du domaine physique sur les trois rapports (on peut choisir P_el,I,T puis K,P_J,Q̇ en fonction des rapports) donne aussi un **ouvert dans les cinq coordonnées du quotient (Re β, Im β, r₁,r₂,r₃)**. Même une égalité analytique invariante sous le groupe réduit ne peut donc être universellement imposée par cette classe ouverte. Il faut imposer des contrats de structure/causalité supplémentaires, au lieu de simplement chercher des compositions indépendantes des unités.

Ce résultat ne réfute ni les inégalités, ni des lois implicites conditionnelles sur un domaine de matériels/entrées plus étroit, ni des propriétés temporelles complètes. Une fonction lisse qui serait nulle sur cet ouvert mais non analytique globalement n'est pas concernée hors de cette région. Aucune affirmation sur l'impossibilité absolue de toutes les relations futures.

## 4. Qualification effective

Le [programme de construction](region_ouverte.py) choisit deux amplitudes et deux décalages, à chacun des pas 0,1 et 0,025 s. Pour chaque mouvement, les 64 sommets de la boîte physique suivante sont réalisés indépendamment :

| Coordonnée | Bornes |
|---|---:|
| K | 4 et 12 J |
| Courant | 1,2 et 2,5 A |
| Tension | 8 et 14 V |
| P_J | 1 et 3 W |
| T | 295 et 315 K |
| Q̇ | −2 et +4 W |

Une simulation **indépendante, à tension commandée**, intègre les équations mécaniques/thermiques par DOP853, puis recalcule β depuis la solution mécanique obtenue, et compare aux six valeurs physiques demandées. Cela évite de vérifier une égalité en réutilisant seulement le calcul qui l'impose. Les bornes sont toutes strictement réalisables et les paramètres positifs. Le script contient également une orbite de 27 similarités indépendantes, à trois échelles × trois échelles × trois échelles.

Résultats : **512/512** réalisations exécutées, huit mouvements/pas distincts ; erreur maximale des six cibles 7,95×10⁻⁹ dans leurs unités SI respectives ; erreur de trajectoire 2,60×10⁻¹² m, erreur de b 7,22×10⁻¹⁰ W·nat, résidu du bilan énergétique 1,43×10⁻¹⁴ W. Les 27 transformations vérifient exactement les paramètres prescrits (écart numérique nul) et l'erreur maximale de b est 3,34×10⁻¹⁶ W·nat. Tous les paramètres choisis sont physiquement positifs ; aucune trajectoire ne produit une température négative. Le déterminant du Jacobien β (coordonnées brutes choisies) varie de −0,00354 à −0,00394 selon le pas, donc il n'est pas presque nul au niveau des erreurs de calcul.

**Rang joint vérifié séparément.** [rang_joint.py](rang_joint.py) perturbe successivement les huit coordonnées de construction autour d'un intérieur du domaine physique et recalcule les huit grandeurs finales depuis les solutions intégrées, sans substituer les cibles aux résultats. Coordonnées entrantes et sortantes normalisées par leurs échelles de base fixes uniquement pour examiner le conditionnement. Pour pas 0,1/0,025 s et incréments relatifs 10⁻⁴/10⁻⁵, les quatre Jacobiennes numériques ont **rang 8/8** à seuil 10⁻⁶, plus petite valeur singulière 0,006254–0,006838, conditionnement 146–160 environ. Cela corrobore l'ouverture donnée par la construction analytique ; ne pas faire de la seule estimation numérique une démonstration.

[Jacobiennes jointes](resultats/jacobien_joint.csv) · [synthèse du rang](resultats/rang_joint.csv).

[Manifeste](resultats/manifest.json) · [512 réalisations et preuves](resultats/systemes_construits.csv) · [27 similarités vérifiées](resultats/similarite.csv) · [Jacobiennes](resultats/jacobien_beta.csv).

![Région réalisable](resultats/region.png)

## 5. Revenir aux candidats ACP 04 : variation de structure, pas simple test entre deux graines

Les 194 472 observations du fichier fusionné (SHA256 6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2) contiennent toutes **la même masse de 12 kg et la même résistance de 1,2 Ω**. Les deux campagnes ne peuvent donc qualifier une indépendance structurelle à ces deux paramètres. Vérification effective des identités du simulateur (deux moteurs) : P_el=2ℒℐ à erreur maximale nulle, P_J=2Rℐ² à 5,69×10⁻¹⁴ W, P_el=P_m+P_J à 1,14×10⁻¹³ W. Le code historique de la campagne 002 confirme la convention de paire de moteurs.

Le [script d'audit](audit_archives.py) reprend les 38 trajectoires retenues par la déduplication 04 et reconstruit exactement les 5 358 fenêtres complètes de 10/30 secondes. Les coefficients des quasi-relations 04 sont **inchangés**. On applique ensuite à ces coordonnées une transformation algébrique cohérente avec la similarité du modèle classique. Il ne s'agit pas d'une resimulation du robot historique : les limites de batterie, la reconfiguration des contrôleurs, la traction et les bilans de tâche des matériels transformés devraient être qualifiés indépendamment avant de prétendre que ces trajectoires sont reproduites par ce simulateur particulier.

- Candidat 10 s, K≈9,87974+11,02579 moyenne(Re b)+8,09289 moyenne(Im b). Sur campagne 002, MAE par trajectoire médiane 1,472 J (reproduction du rapport 04). Si les grandeurs énergétiques sont multipliées par 0,5 sans modifier b, l'erreur médiane devient 6,230 J ; pour un facteur 2, 12,336 J. Sur 001, 3,833 → 5,888 / 7,742 J. À 30 s, 002 : 0,933 → 6,170 / 12,030 J. Ce n'est donc pas un invariant de similarité.
- Candidat électrique 10 s en coordonnées normalisées : erreur RMS 001=0,2865 de départ ; courant ×0,5 et tension ×2 en préservant les puissances (μ=1, α=0,5) → 1,8025. Courant ×2 et tension ×0,5 → 1,3868. Candidat électrique 30 s, 002=0,2249, même variation α=0,5 → 2,276. La relation dépend fortement de l'échelle de réalisation du moteur, alors que les produits, énergies et agencité sont préservés. Aucun paramètre de la théorie n'a été réajusté.
- Les trois rapports de similarité sont contrôlés sur les fenêtres à puissance électrique non nulle ; l'invariance est algébrique, ne constitue pas une découverte statistique ni une nouvelle relation empirique entre rapports et agencité.

Ne pas déduire que ces candidats sont inutiles dans le matériel initial. Leur précision descriptive est celle d'un matériau d'étude spécifique. Pour savoir si l'un des rapports conserve une relation utile conditionnelle, il faut faire varier au moins les paramètres structurels et les entrées causales (ou les normaliser de façon compatible avec leur rôle).

[Fenêtres exactes auditées](resultats/fenetres_audit.csv.gz) · [Résultats de stress K](resultats/stress_K.csv) · [résultats électriques](resultats/stress_electrique.csv) · [rapports](resultats/invariants_dimensionnels.csv) · [manifestes sources](resultats/archive_manifest.json).

## 6. Antériorités et apport

E. Buckingham, *On Physically Similar Systems; Illustrations of the Use of Dimensional Equations*, 1914, [publication originale](https://doi.org/10.1103/PhysRev.4.345) : analyse des quantités et de leurs groupes sans dimension. Notre quotient applique les symétries physiques d'une famille de réalisation, et sa preuve de complétude est une conséquence algébrique de celles-ci. J. C. Willems, *The Behavioral Approach to Open and Interconnected Systems*, 2007, [publication originale](https://doi.org/10.1109/MCS.2007.906923) et [PDF auteur](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf) : les lois contraignent les trajectoires admissibles des variables manifestes et l'élimination de variables latentes change ce qui est observable dans un système ouvert. [MIT 2.086, modèle électromécanique](https://live.ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2012/b389200665d10edf4a750902f2a81e6e_MIT2_086F12_lec_2007bridge.pdf) : circuit réciproque, constante de couple/force contre FEM, résistance. Les fondements ne sont pas nouveaux ; l'intégration explicite de l'agencité dans ces conditions de réalisation et les contre-épreuves sont le travail de ce dossier. Aucun brevet, article ou revendication de priorité internationale.

**Avant :** on savait que les produits adimensionnels importent, et qu'une observable d'un système ouvert ne détermine pas les variables latentes. On avait des quasi-relations ACP générées dans un corpus de structure fixe. **Après :** le programme dispose (i) d'un quotient exact de similarité, dont les trois invariants sont nécessaires et suffisants pour transporter les tuples déclarés sous une famille de réalisations, et (ii) d'une démonstration d'ouverture de dimension pleine : aucune égalité analytique mixte universelle supplémentaire n'est imposée dans ce domaine, même après passage au quotient. **Sans le résultat :** on risquerait de consacrer la variation de composants observée dans deux campagnes à une relation invariante, tout en n'ayant modifié ni masse ni résistance. La contribution est une condition de découverte et de falsification spécifique, pas une nouvelle loi physique autonome.

## 7. Suite recommandée et reproductibilité

Ne pas recommencer une ACP sur davantage de graines du même matériel pour répondre à une question de structure. Préparer une campagne discriminante en variant séparément Is (rapport de masse/inertie, résistance/couplage, capacité thermique), Ipot (conditions extérieures), Icaus (contrat d'action), Iint (réalisation de contrôleur), et en décidant explicitement quel type d'Ieff constitue l'observable. Les rapports r₁,r₂,r₃ éliminent précisément les trois transformations de similarité envisagées, pas les autres degrés de liberté : rechercher une loi conditionnelle seulement avec une justification physique du contrat restant. Ne pas écarter a priori une composition de variables dérivées ; une relation nouvelle pourrait être utile en contraintes, régimes, réduction ou diagnostic, mais le domaine devra être qualifié.

Les scripts sont exécutables avec les versions des dépendances déjà utilisées (numpy, pandas, scipy, pyarrow, matplotlib). Exemple, depuis ce dossier :

```bash
python region_ouverte.py --stable /chemin/stabilisation/calcul_stable.py
python rang_joint.py --stable /chemin/stabilisation/calcul_stable.py
python audit_archives.py --source /chemin/observations_fusionnees.parquet --prior /chemin/etude-04
```

Les calculs ne nécessitent pas le redéploiement du simulateur historique. Les journaux conservent le premier échec du seuil absolu de précision sur β numérique et la reprise avec pas maximal du solveur réduit ; ni le modèle ni le seuil n'ont été changés. Aucun calcul de force identitaire ou grandeur interdite ne sert de relation découverte : les dérivées de la trajectoire n'interviennent qu'en preuve et pour reproduire le calcul historique de β, Θ.
