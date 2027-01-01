# Campagne 10 — Particularisation des architectures : mécanique pure (T01)

Direction scientifique Ir Gilbert BEMWIZ. AgencityLab. Référentiel 09 commit `8189371b76c78bbb6fb4c4649e4d83672e283b61`, notamment `01-REFERENTIEL-AXIOMATIQUE-SCIENTIFIQUE.md` et `02-QUALIFICATION-DES-FONDEMENTS.md` ; campagne 08, T1 M1–M3 (maturation et contre-expertise précédemment réalisée), campagne 07 A (quotient), B (régularisation), C (hessiennes), premier passage 05. Référence croisée aux structures transversales et à la confrontation 09. Le présent travail n'est ni une nouvelle maturation générale ni une géométrie de l'agencité ; il particularise les structures à des systèmes de mécanique macroscopique et en déduit un critère d'équivalence exactement calculable pour une classe de ressources distribuées. Aucun changement des textes historiques, aucune branche modifiée.

## 1. Architecture mécanique : objets, opérations, conditions

**Support et configurations.** Un contrat de représentation indexe un espace mécanique Q (variété de configurations régulière ou ensemble stratifié avec contraintes), un état physique complet retenu X, des domaines admissibles, une masse métrique M(q)>0 si cette réduction convient, un ensemble de modes de structure/mécanisme ℓ, des états internes z et ressources restantes R. Exemple de forme locale d'état : x=(q,v,z,R,ℓ), avec v tangent à Q et sous-ensemble des configurations admissibles déterminé par contraintes et modes. Il n'est pas imposé que X soit un produit complet : égalités holonomes, contacts unilatéraux, variables internes, architecture et dépendances peuvent le restreindre. Le support matériel ne se confond pas avec sa configuration ; le même Q peut recevoir des masses, géométries ou lois constitutives distinctes.

**Lois et réalisation.** Pour un système lagrangien naturel régulier, on peut écrire
```
L(q,v)=1/2 M_q(v,v)−V(q)
d/dt L_v−L_q=F_ext+F_int+F_contrainte.
```
Les forces sont cotangentes, les contraintes et impulsions reçoivent la loi propre au contrat. Dans une frontière qui inclut les mécanismes internes, leurs forces d'action/réaction sont prises en charge par les interactions correspondantes ; ne pas additionner une deuxième copie de leur travail comme apport extérieur. Les coordonnées mécaniques ne suffisent pas à toute description : un dispositif avec réserve ou mémoire exige z,R et un modèle de leur évolution. Le système n'est pas présumé conservatif ou réversible. Un bilan d'énergie mécanique d'un système naturel, pour contrainte idéale fixe non travaillante et forces non conservatives, a la forme dE/dt=⟨F_nc,v⟩ ; frottement, contrainte mobile, impact, variation de masse, échanges de matière ou mécanisme de conversion exigent leurs termes déclarés. Un modèle de frottement ne certifie pas à lui seul le bilan thermodynamique.

**Transitions et histoire.** Le contenu de l'architecture est la relation H_{c,T}⊂X×Hist×X des histoires admissibles sous contrat c et horizon T, avec leurs flux, mécanismes et conditions de préparation. Un contrat ouvert peut contenir les trajectoires des interactions extérieures, leurs valeurs accessibles, leurs contraintes. Le résultat observable est une projection π(x), par exemple (q,v) ou son historique. Les possibilités sont obtenues en quantifiant les histoires réalisables; les observations effectives n'en donnent qu'une projection. Les opérateurs de changement de mécanisme ℓ→ℓ' sont eux-mêmes des transitions avec conditions; ils ne sont pas déclarés gratuits. Une composition temporelle exige le même état terminal/initial complet, y compris réserve et mode, ou une transition physique de préparation qui les raccorde. Les durées s'additionnent lorsqu'elles sont séquentielles. Une composition parallèle exige une interconnexion de contraintes de mouvement et efforts compatibles, plus absence de double comptage de ressources. Il ne s'agit pas de la somme arbitraire des trajectoires.

**Axiomes conditionnels (issus A1–A6).**
- A1 spécialisé : X admissible dans un domaine physique déclaré, H_{c,T} décrit des solutions de lois mécaniques et de contraintes, non l'ensemble de toutes les courbes mathématiques.
- A2 : π est un morphisme de description, non une loi du mouvement. Égalité observable n'autorise ni égalité de préparation ni substitution matérielle.
- A3 : la concaténation est associative pour des histoires de configurations complètes compatibles, avec durée et ressources additives si leur modèle les définit ; l'identité descriptive n'implique pas un retour physique sans coût.
- A4 : les bilans de travaux/impulsions sont typés et comptabilisés une fois sur des ports/interfaces disjoints.
- A5 : aucune stochastique imposée ici ; si elle intervient, ses distributions, filtrations et observations seront déclarées.
- A6 : régularité C² dans les exemples lisses, métrique positive, loi de contact ajoutée explicitement dans le cas non lisse ; les théorèmes d'unicité ne sont employés que si les hypothèses sont réunies.

### Rôles informationnels particularisés (pas une partition)

Les données de masse, géométrie et architecture constitutive sont Is relativement à la frontière et à l'horizon ; une reconfiguration peut les changer. Les états d'actionneurs, ressorts supplémentaires, registres mécaniques et réserves R sont Iint **lorsqu'ils sont internes**. La configuration extérieure effectivement accessible par les interactions/canaux retenus est Ipot, et non l'ensemble abstrait des futurs mouvements possibles. Les configurations de forces, couples, réactions et commandes effectivement agissantes sont Icaus dans le contrat, même si elles compensent sans modifier q. L'historique mesuré (q,v) est Ieff. Une force peut elle-même être observée et avoir deux rôles sans compter une seconde substance. Le retour d'un effet présent peut modifier la prochaine configuration interne si une relation de retour est donnée ; aucune fermeture markovienne universelle n'est présupposée. Préserver FA27–28 : lieu conceptuel et mesure ne sont pas assimilés, aucune grandeur agencitique introduite.

## 2. Sept expressions structurelles et leurs propriétés complémentaires

Les familles déjà établies sont conservées ; il serait erroné de les identifier à une seule géométrie.

| Famille de 05–09 | Particularisation dans l'architecture | Propriété/obstruction, validation héritée |
|---|---|---|
| M1 fibré-connexion et holonomie | Mode mécanique à symétrie axiale libre, base de formes (r,φ), fibre θ ; moment axial P conservé seulement dans la frontière sans couple axial extérieur. Reconstruction θdot=P/(I0+mr²)−α(r)φdot. | Courbure, inversion/concaténation de phases géométriques, retour forme ≠ retour orientation ; budgets cinématiques de M1-R, enroulement et dérive séparés. Ce transport ne caractérise pas un système dissipatif quelconque. |
| M2 géométrie projective des trajectoires | Sous-contrat naturel conservatif à E>V, g_E=2(E−V)M. L'observation est l'ensemble des chemins non horodatés à couches calibrées. | M2-E : dans famille conforme, V non constant, dim≥2, trois couches complètes suffisent au pire cas, deux laissent une famille fractionnaire. Temps et vitesses omis ; non-invariance sous changement d'énergie. Ce résultat ne se transfère pas à frottement, champ quelconque ou état réduit arbitraire. |
| M3 géométrie des contraintes | C(q) cône admissible de vitesses au contact, M métrique ; v+=P_C^M v− seulement dans la loi parfaitement inélastique frictionless résolue conjointement. | M3-C critère exact de composition de deux projections (normales colinéaires ou M⁻¹-orthogonales) ; admissible ≠ correct ; M3-S limites orientées. Résolvante MB et pénalité positive-part U traitent des limites de régularisation mathématiques, pas compliance universelle. |
| Quotients 07-A / 08 | π conserve une famille de tests (trajets, temps, observation, compatibilité de préparation) ; une condition admissible peut dépendre de z,R,ℓ. | Fibres exactes pour un contrat, raffinement par interventions ; aucune partition minimale grossière garantie sans hypothèses. Les modes individuels peuvent être cachés dans (q,v). |
| C 07, stabilité statique ternaire | Hessienne du potentiel mécanique approprié à conditions de frontière et équilibres, sur variations admissibles. | Positivité des blocs bilatéraux ≠ minimisation conjointe : Schur, signe de cycle. Pas d'équivalence générale de stabilité énergétique locale et stabilité dynamique spectrale. |
| Viabilité 09 | X=(q,v,R_i) sur un guide horizontal de test, R_i réserves d'impulsion à force limitée ; H contient q(t) dans corridor tout horizon. | Frontière de maintien exacte, dépendance à la distribution de ressources; même kinematique libre et mêmes Ftot,Jtot peuvent donner maintien possible/impossible. Aucune énergie de ressource fictive. |
| Relations typées triple 09 | Les transitions mécaniques portent durée, variation d'énergie, transferts de travail et budget mécanique réellement consommé. | Conservation de potentiel sur cycles algébriques et contraintes orientées de ressources sont distinctes. Un graphe bilanciellement cohérent n'autorise pas automatiquement une histoire physique compatible. |

M1 traite essentiellement une holonomie sur un espace de formes ; M2, identifiabilité de géodésiques ; M3, correction de vitesses ; 09, maintien sur un intervalle avec ressources ; et les structures transversales concernent compositions/quotients. Ce sont des **particularisations complémentaires**, non des applications déguisées d'une quantité globale. Les preuves numériques et analytiques du passage 08 sont héritées, non réexécutées à ce stade de campagne 10.

## 3. Construction discriminante : quotient mécanique de tous les horizons de maintien

La campagne 09 a obtenu le défaut d'agrégation (réserve totale et force totale seules). Le contrat suivant particularise 07-A/08 aux **expériences mécaniques complètes sur les seuils de maintien** ; il établit quel objet réduit suffit exactement et quelle information il ne préserve pas. D04/D06 (remplacer les totaux par la structure comprise), D15/D21 (décomposition des mécanismes), D09 (variation d'horizon), ST04/ST10/ST11/ST13/ST15/ST18 ; S09, S13, S17, S18, S22 ; F19/F20/F33 comme motivation du maintien et des ressources, pas reproduction des phénomènes.

### 3.1 Modèle et signature

Un mobile mécanique idéal de masse m>0 évolue sur guide horizontal, vitesse initiale v≥0, sans perturbation, contact ni frottement autre que mécanismes autorisés. N mécanismes indépendants à forces ajustables 0≤f_i≤F_i avec F_i>0, réserves J_i≥0 telles que ∫f_i≤J_i, tous disponibles à t=0 ; ils peuvent agir simultanément. Équation m vdot=−Σ f_i. Nous fixons **un même v suffisamment élevé** pour que mv≥ΣJ_i dans toutes les réalisations comparées ; aucun renversement avant épuisement complet. Sinon on utilise le contrat d'arrêt (09 section 2) et la formule suivante ne doit pas être prolongée sans traiter cet arrêt.

Définir les durées positives d_i=J_i/F_i, et la mesure discrète typée
```
ν = Σ_{i:d_i>0} F_i δ_(d_i),
G(t)=∫ min(t,s) dν(s)=Σ min(F_i t,J_i),
B(T)=∫_0^T G(t) dt.
```
ν porte des poids de force et des abscisses en temps ; G en N·s, B en N·s². Le déplacement minimal pour rester dans un corridor de marge d≥0 à horizon T est
```
D_min(T)=vT−B(T)/m,
maintien réalisable ⇔ d≥D_min(T).
```
La nécessité par Fubini et bornes cumulatives, et l'atteinte par activation précoce simultanée, sont exactement les preuves 09. Aucune assimilation de l'impulsion à une énergie ni de ν à un stock de matière.

### 3.2 Théorème d'équivalence pour tous les horizons

Pour deux familles de mécanismes A,B de même m,v dans le régime non-renversement commun, les ensembles de marges viables sont identiques pour tout T>0 **si et seulement si** ν_A=ν_B. La mesure est donc un quotient exact du modèle distribué relativement à ce contrat de tests, même lorsque les dispositifs ont des nombres et décompositions différents.

Preuve : mêmes marges admissibles ⇔ mêmes frontières D_min (non négatives) ⇔ B_A(T)=B_B(T) pour tous T. Comme B est C¹ et B'=G, les G coïncident. La dérivée à droite de G est
```
G'_+(t)=Σ_{i:d_i>t} F_i = ν((t,+∞)).
```
Elle est en escalier, décroissante et détermine tous les poids aux durées par leurs sauts, y compris le poids cumulé si plusieurs mécanismes ont la même durée. Une réserve nulle est invisible dans ce contrat sans réapprovisionnement. Ainsi l'égalité de G implique l'égalité de ν sur (0,+∞). La réciproque est immédiate de l'intégrale.

**Horizon borné.** Si les tests ne concernent que 0<T≤H, le critère devient égalité des restrictions des mesures sur (0,H) et de leurs masses totales sur [H,+∞). Preuve : la dérivée à droite à t<H donne fonctions de survie pour 0<t<H ; leur limite quand t↑H donne la masse sur [H,+∞). Les contributions de durées ≥H ont le même terme F_i t pour t≤H. Le point H n'est pas distingué d'une durée supérieure sans intervention dépassant H. Même toutes ces courbes ne suffisent donc pas à identifier l'inventaire mécanique individuel. La connaissance expérimentale bruitée de B et ses dérivées soulève un autre problème de conditionnement ; identifiabilité exacte ne prouve pas robustesse numérique.

**Composition.** Deux familles indépendantes attachées au même mobile et même contrat ont ν_comb=ν_1+ν_2. Leur G et B s'additionnent, le déplacement minimal utilise une seule fois vT−(B_1+B_2)/m (ne pas additionner deux déplacements contenant chacun vT). On peut remplacer une famille par une autre de même ν dans ce système parallèle, tant que ni interconnexion ni règle de préparation ne distingue les mécanismes et que mv reste au moins réserve totale. Cela est une congruence **du contrat de maintien**, pas de toute modification matérielle.

### 3.3 Témoins physiques idéalisés et contre-exemples

- A : deux mécanismes (F,d)=(1 N,1 s),(1 N,1 s), et B : un seul (2 N,1 s). Même ν=2 N·δ_1s, donc même B(T) et mêmes frontières à tout horizon commun. Pour m=1 kg, v≥2 m/s, à T=1 s, B=1 N·s² ; à T=2 s, B=3 N·s², exactement dans les deux. La distinction matérielle du nombre de mécanismes existe, mais le test de maintien ne la mesure pas.
- C : deux mécanismes (1,0,5),(1,1,5), mêmes Ftot=2 N et Jtot=2 N·s, mais ν différente. B(1)=0,875 N·s² et B(2)=2,75 N·s² ; A donne 1 et 3. À marges entre les seuils correspondants une réalisation reste viable et l'autre non (09). Ce n'est pas une simple égalité de corrélations.
- D, E : mêmes deux mécanismes étiquetés, même F_i=1 N, D a J=(1,0), E a J=(0,1) en N·s. Même ν=1 N·δ_1s à tout horizon et mêmes trajets de maintien possibles. Intervention supplémentaire **désactiver le mécanisme étiqueté 1** : D ne dispose plus de force utile, E conserve sa signature. L'égalité de ν ne survit pas à cette classe de reconfiguration. De même, recharger seulement la réserve d'un mécanisme fait intervenir une information absente de ν. Si une telle intervention est admise, la représentation doit conserver les informations nécessaires sur l'étiquetage et les mécanismes. Le quotient est donc exactement particulier au contrat testé.
- Horizon H=1 s : (1 N,1 s) et (1 N,2 s) sont indiscernables pour 0<T≤H mais pas ensuite. Ne pas annoncer une assurance à un délai non qualifié.
- M3 apporte une objection à toute transposition non contrôlée du signe de cette composition : si les mécanismes indépendants sont remplacés par deux restrictions de vitesse non orthogonales, la projection séquentielle peut être dissipative mais non conforme à la projection conjointe. Les ressources distribuées de cette section ne garantissent pas la compatibilité de ces contraintes. M1 apporte une autre objection : mêmes budgets de variation n'impliquent pas même phase si l'enroulement ou le moment axial non nul est caché.

L'architecture conserve ainsi simultanément 1) la configuration matérielle complète, 2) la contrainte de réalisation, 3) la famille mathématique des tests, 4) un quotient exact pour ce contrat, 5) la transformation révélatrice qui détruit ce quotient. Ce sont des objets et opérations, non une nouvelle force.

### 3.4 Qualification internationale

[Willems, Dissipative Dynamical Systems, Part I, 1972](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/1972.1.pdf) (DOI 10.1007/BF00276493) traite stockage, fourniture, comportement et composition. Son [approche comportementale, article scientifique auteur](https://emis.de/ft/9948) fait des trajectoires autorisées l'objet central. [Aubin, Viability Kernels and Capture Basins](https://epubs.siam.org/doi/10.1137/S036301290036968X) fournit le cadre de viabilité. [Kelly & Murray 1995](https://doi.org/10.1002/rob.4620120607) pour mécanique à symétrie ; [Matveev & Trautman 2014](https://doi.org/10.1007/s00220-013-1850-7) pour géométrie conforme/projective ; [Moreau 1988](https://link.springer.com/chapter/10.1007/978-3-7091-2624-0_1) pour contact unilatéral, et [Bregman et al. 2003](https://doi.org/10.1016/j.jat.2003.08.004) pour projection d'intersection. Ces sources ont été vérifiées aux passages et/ou notices accessibles des campagnes précédentes et de cette séance.

L'antériorité la plus proche du quotient ν est **Evans–Tindemans–Angeli, A Graphical Measure of Aggregate Flexibility for Energy-Constrained Distributed Resources**, [texte auteur](https://arxiv.org/abs/1805.09315) et [dépôt institutionnel](https://repository.tudelft.nl/record/uuid%3Abb161357-c19d-4efa-8502-937071ebfc3a), lequel construit des signatures agrégées des dispositifs hétérogènes non rechargeables pour les services électriques ; [Minimizing Unserved Energy](https://doi.org/10.1109/TPWRS.2019.2910388) décrit aussi les limites et garanties de répartition. Notre invariant discret est une formulation élémentaire analogue, particularisée à un test mécanique qui intègre une seconde fois le profil d'impulsion. Le résultat ne doit pas être annoncé comme découverte mondiale ; mérite uniquement d'être retenu comme critère exact et outil de confrontation des architectures. Une éventuelle suite devra quantifier ce que l'invariant offre face à la meilleure méthode classique de flexibilité et à l'observation sous intervention. Aucune expérimentation matérielle.

## 4. Cartographie des 32 fondements

FAxx désigne le registre 09, C = constructif (la prémisse change la structure ou sa preuve), R = respecté/neutralité, L = limité au domaine, hors preuve; aucun code ne confère un axiome universel.

| Code | Emploi effectif |
|---|---|
| FA01 | C : loi Newton/Lagrange, métrique de masse, loi de contact particulière ; bilans conditionnels. |
| FA02 | C : états complets, fenêtres d'observation et frontières; quotient ν de contrat spécifique. |
| FA03 | C : espace Q et configurations restreintes, modes. |
| FA04 | R/C : configuration typée et support explicite, pas de substance informationnelle. |
| FA05 | C : forces, impulsions, temps, travaux, énergie distincts, ν non énergie. |
| FA06 | C : transitions H et changement d'état/mécanisme explicités. |
| FA07 | R : provenance naturelle, artificielle ou hybride n'est pas une variable de l'invariant. |
| FA08 | C : rôles relatifs et non exclusifs, pas double comptage dans composition. |
| FA09 | C : masse, géométrie, mode et F_i données constitutives conditionnelles. |
| FA10 | C : réserves/modes internes et états de préparation, si dans frontière. |
| FA11 | R/L : configuration du milieu accessible définie par canal; aucune identification de ν à Ipot. |
| FA12 | C : force et action effective, maintien q constant sous compensation possible (09). |
| FA13 | C : projection (q,v), observations d'horizon; π n'est pas état complet. |
| FA14 | C : loi mécanique fixe, mécanismes variés, possibilités distinctes et manifestation effective. |
| FA15 | C : maintien sur intervalle et horizontal stationnaire, pas mouvement imposé. |
| FA16 | C : forces externes, internes selon frontière; pas origine causale déduite du trajet. |
| FA17 | C : H ensemble d'histoires, seuils de maintien ≠ histoire observée. |
| FA18 | C : désactivation/remplacement d'un mécanisme détruit équivalence; coût de changement non supposé. |
| FA19 | C : F_i,J_i,T,m,v et marge explicites, non-renversement; horizon borné change quotient. |
| FA20 | C/L : composition mécanique parallèle indépendante, pas prétention d'émergence hybride dans T01. |
| FA21 | C : frontière des forces, conditions de liaison, métrique physique, horizons, représentation géodésique. |
| FA22 | C : preuves d'indiscernabilité et d'intervention révélatrice. |
| FA23 | R/C : même modèle complet + mêmes forces donnent solution unique du double intégrateur. |
| FA24 | R : aucune intention, conscience ou autonomie présupposée. |
| FA25 | C : état observable mécanique (q,v) sous contrat ; autres substrats hors T01. |
| FA26 | R/L : boucle possible si relation de retour donnée; aucune dynamique fermée de ces rôles prouvée. |
| FA27 | R : distinction conceptuel/métrologique, aucune géométrie d'agencité. |
| FA28 | R : aucune somme de manifestations entre substrats ou conservation universelle postulée. |
| FA29 | C : moment axial conditionnel M1, énergie mécanique conservée seulement M2 naturel conservatif, perte cinétique M3 ; inverse non exigé. |
| FA30 | C : même ν mais mécanismes différents et non-substitution sous désactivation. |
| FA31 | C : transport de métrique pour projection et géométrie ; seuil de corridor et force liés aux coordonnées physiques calibrées. |
| FA32 | C : trajectoire libre ou maintien identiques, réserves/composition et possibilités distinctes, donc observation seule non suffisante. |

## 5. Vérification reproductible

Code JavaScript effectivement exécuté (contrôle de témoins, non substitut aux preuves analytiques) :

```js
let lists=[[[1,1],[1,1]],[[2,1]],[[1,.5],[1,1.5]],[[1,1],[1,0]],[[1,0],[1,1]]];
let prof=(L,t)=>L.reduce((s,[F,h])=>s+F*Math.min(t,h),0);
let integ=(L,t)=>L.reduce((s,[F,h])=>{let l=Math.min(t,h);return s+F*(l*t-.5*l*l)},0);
let ts=[0,.25,.5,1,1.5,2,3];
console.log(lists.map(L=>({L,B:ts.map(t=>integ(L,t)),G:ts.map(t=>prof(L,t))})));
```
Sorties observées : B_A=B_B=[0,0.0625,0.25,1,2,3,5], G_A=G_B=[0,0.5,1,2,2,2,2]. C : B=[0,0.0625,0.25,0.875,1.75,2.75,4.75], G=[0,0.5,1,1.5,2,2,2]. D et E : B=[0,0.03125,0.125,0.5,1,1.5,2.5], G=[0,0.25,0.5,1,1,1,1] identiques avant désactivation, différence ensuite directement démontrée. Ces calculs sont arithmétiques, zéro expérience physique.

## 6. Décision

Particularisation mécanique effective, preuves de 05–09 maintenues, mécanisme de quotient des horizons spécifié, nouvelle condition nécessaire et suffisante dans sa classe, obstruction sous reconfiguration. Le monde scientifique possède déjà les outils de mécanique, viabilité et agrégation des ressources ; le travail précise l'articulation des principes FA avec une architecture mécanique et apporte un exemple de ce qu'une particularisation exacte doit préserver. Sans lui, cette articulation manquerait au patrimoine, mais aucune perte de découverte mondiale n'est établie. Ne poursuivre cette signature que sous programme concret et comparaison internationale, notamment bruit, interventions matériellement accessibles, couplages et contraintes partagées. Dans un dispositif où mécanismes dissipatifs, récupération ou charge variable sont présents, reprendre les équations et non extrapoler le théorème. Aucune géométrie du concept d'agencité, aucun changement de formule et aucune ref déplacée.
