# Territoire 1 — construction issue des fondements : géométrie de maintien et composition de réserves mécaniques

Direction scientifique : Ir Gilbert BEMWIZ. Campagne 09. Contrat : pas de géométrie ou nouvelle équation d'agencité, pas de mobilité ou autonomie présupposée. Sources : socle `9791de6`, P2 maintien, P4 origine, P5 capacité/manifestation, P6 transformation des capacités, P7 contraintes, P8 composition, P9 frontière, P10 observation ; substrats v0.3 blob `00bc461c43106a869c836609d9b63a7b86f68962` (§5–6.2, notamment maintien sans variation), volume 1 chap.12/14 ; volume 2 §23.6.1. Méthodologie transverse Lobi 9d311826 : problème, soupçon, anticipation discriminante, démonstration, antériorité, suspension si redondant.

## 1. Genèse intellectuelle

Le besoin est distinct de l'intersection instantanée de M3, de la clôture d'une boucle de M1 et de la reconstruction géodésique de M2 : une configuration peut être admise maintenant mais incapable de **rester dans un ensemble de configurations admissibles** au cours du temps. La capacité de maintien n'est ni la manifestation actuelle ni la seule capacité des mécanismes isolés. D04 suspend l'assimilation « état admissible = état viable » ; D09 impose une perturbation ou réduction de réserve et observe ce qui change ; D21/D15 construisent puis composent les ensembles accessibles ; ST13 cherche états effectifs indiscernables mais capacités différentes, ST14 comptabilise les ressources et ST16 déplace la frontière. S05, S09, S13, S17, S18, S22 ; phénomènes F19/F20/F21/F22 et F33 motivent les distinctions de maintien, assistance et ressources partagées, sans prétendre reproduire ces phénomènes.

Anticipation : des dispositifs de mêmes réserves et mêmes maxima totaux mais répartitions différentes peuvent ne pas offrir le même maintien. Pour en faire un énoncé exact, nous considérons un banc mécanique idéal, un chariot sur guide horizontal friction négligeable, à petite échelle, masse m>0, mouvement unidimensionnel. La frontière de service est un intervalle [a,L] de positions, pas une force de contact ; l'enjeu est de ne pas en sortir, sans contact de butée. Des mécanismes mécaniques de traction, indépendants, peuvent exercer des forces opposées au déplacement pendant un temps limité ; les maxima et budgets sont des contraintes matérielles abstraites, pas des énergies ni une fonction de coût supposée universelle.

## 2. Objet et théorème pour un mécanisme

État (q,v,R), avec qdot=v, m vdot=u, Rdot=−|u|, |u|≤F, R≥0, R(0)=J. Force F>0 (N), réserve J≥0 (N·s), durée T>0. Une réserve d'impulsion est par définition ici un plafond d'intégrale de la force absolue, correspondant par exemple à un temps d'activation maximal à force pleine ; elle n'est pas l'énergie d'un actionneur. On veut q(t)∈[a,L] pour tout t∈[0,T]. On suppose q0∈[a,L] et v0=v≥0 ; si v<0 changer orientation et utiliser a. Cette dynamique est Newtonienne, sans perturbation extérieure, ni délai d'activation, ni frottement, ni réapprovisionnement. Les forces sont mesurables ; les sauts de force ne sont pas des impulsions de Dirac.

Définir la marge d=L−q0, et j=min(J,FT,mv). Alors l'ensemble exact des états viables jusqu'à T est décrit par

    d ≥ vT − (j T − j²/(2F))/m.                      (1)

Le membre droit est une longueur. Il représente le déplacement du contrôle qui freine à fond pendant j/F puis ne force plus, et qui n'inverse jamais le mouvement. Cette trajectoire est monotone, donc demeure dans l'intervalle si (1) est vraie.

**Nécessité.** À chaque temps s, l'intégrale pondérée de la force opposée au mouvement, sous un plafond F et un budget J, est maximisée en dépensant la réserve le plus tôt possible. En effet, pour f(t)=|u(t)|, cumul B(t)=∫_0^t f(τ)dτ≤min(Ft,J). Par Fubini, ∫_0^s(s−τ)f(τ)dτ=∫_0^s B(t)dt≤∫_0^s min(Ft,J)dt. Comme q(s)=q0+v s+(1/m)∫_0^s(s−τ)u(τ)dτ, tout contrôle est à s au moins aussi avancé que le freinage saturé précoce, tant que celui-ci n'a pas encore atteint v=0.

- Si J≤mv ou FT≤mv, j est la réserve réellement disponible avant T, et la borne à s=T établit (1). Même en présence d'efforts positifs, lesquels ne peuvent améliorer le déplacement minimal, la nécessité demeure.
- Si J≥mv et FT≥mv, le freinage atteint le repos à s*=mv/F. À s*, le seul plafond de force impose q(s*)≥q0+mv²/(2F). La trajectoire de référence reste ensuite à cette position ; le membre droit de (1) est exactement mv²/(2F). Nécessité établie même si un autre contrôle inverse ensuite le mouvement. 
Cas limites : v=0 donne d≥0, u=0 ; J=0 donne mouvement libre et d≥vT ; F=0 traité séparément par mouvement libre. Pour l'horizon infini et v>0 : maintien dans le corridor possible ssi J≥mv et d≥mv²/(2F), puisqu'une réserve J<mv ne peut jamais annuler la vitesse, qui reste >0 ; un échec à un T donné implique échec à tout horizon supérieur. L'ensemble viable est donc différent du domaine instantané [a,L]×R×R_+. Ce n'est pas une norme de puissance ni une loi universelle de mouvement.

**Transformation des possibilités.** Si la marge d est suffisante pour mouvement libre jusqu'à T, Jmin=0. Sinon poser Δ=vT−d>0 ; l'inverse sur la branche réalisable de l'expression jT−j²/(2F)≥mΔ est
     
    Jmin=F [T−√(T²−2mΔ/F)],

si le radicand est non négatif et la racine obtenue ≤min(FT,mv), sinon maintien impossible sous cette force maximale. La contrainte de marge et celle de réserve sont donc deux fonctions de ressources quantitativement liées, et modifier F sans changer m,q0,v peut changer l'ensemble de possibilités. Il ne s'agit pas d'une indépendance ontologique entre potentiel et manifestation : ils sont distingués dans ce contrat.

## 3. Composition de mécanismes et défaut exact de leur agrégation

Soient N forces indépendantes u_i, chacune |u_i|≤F_i, ∫|u_i|≤J_i, m vdot=Σu_i. On considère le sous-régime Σ min(J_i,F_i T)≤mv, qui garantit que le freinage précoce utilisant ces réserves ne renverse pas la vitesse avant T. Noter j_i=min(J_i,F_i T). En appliquant la preuve cumulative à chaque i, le maintien est exactement possible ssi

    d ≥ vT − [Σ (j_i T−j_i²/(2F_i))]/m.                (2)

Tous les optimums sont simultanément réalisables par action précoce de chaque mécanisme, parce que leur disponibilité est indépendante, qu'ils peuvent agir en même temps et ne partagent pas de limite de force supplémentaire. Si un support ou une interface impose une contrainte commune, cette preuve n'est plus suffisante ; cela fait apparaître explicitement un nouveau contrat de composition. Pour T plus long avec réserves suffisantes pour inverser la vitesse, la trajectoire doit être arrêtée lorsque vitesse nulle, et on doit recalculer la frontière. Nous ne généralisons pas (2) au-delà du sous-régime.

**Théorème de défaut d'agrégation.** Lorsque J_i≤F_i T pour tout i et ΣJ_i≤mv, une représentation par force totale Ftot=ΣF_i et réserve totale Jtot=ΣJ_i donne un déplacement minimal fictif qui peut être trop favorable. La différence exacte (déplacement minimal réel moins agrégé) est

    δd = (1/(2m)) [Σ J_i²/F_i − Jtot²/Ftot]
       = (1/(2m)) Σ F_i (J_i/F_i − Jtot/Ftot)² ≥0.

Le développement du carré prouve l'identité ; égalité ssi toutes les durées d'activation pleine J_i/F_i sont égales. Ce critère n'est pas une corrélation statistique. Il caractérise dans le contrat une perte causée par l'agrégation de deux ressources. L'objet pertinent pour la composition n'est pas seulement Ftot,Jtot, mais leur **distribution de durées** (ou, pour cette fonction et ce régime, le second moment pondéré des durées). Si l'on veut une représentation qui fonctionne à tous horizons y compris les saturations, le profil de réserve cumulative maximale Σmin(F_i t,J_i) est un candidat suffisant pour ce problème de freinage précoce, pas une propriété de toute commande possible. À travers une frontière qui regroupe les mécanismes, le profil peut rester observable sans attribuer les forces à leur origine ; il n'est pas un nouveau substrat.

**Témoin discriminant.** m=1 kg, v=2 m/s, T=1 s, q0=0, marge d=1,3 m, deux mécanismes F1=F2=1 N. Réalisation A J1=J2=0,5 N·s : déplacement minimal 2−(1−0,25)=1,25 m, maintien possible. Réalisation B J1=0,9 et J2=0,1 N·s : 2−(1−0,41)=1,41 m, maintien impossible. Même Ftot=2 N, Jtot=1 N·s, masse, position, vitesse, énergie cinétique initiale, et trajet libre initial (si aucun mécanisme ne force). L'agrégation naïve prédit 1,25 m pour les deux. La perte pour B est 0,16 m. Le résultat ne dépend pas de corrélation ou d'ajustement, et la même loi Newtonienne gouverne A et B. La redistribution de réserve modifie une possibilité sans imposer une variation immédiate de manifestation.

## 4. Maintien stationnaire sans variation observable

Une autre forme de maintien est plus stricte : q(t)=q0, v(t)=0 face à une force extérieure constante D>0. Un mécanisme exerçant u exactement opposé à D peut maintenir cet état ssi F≥D et J≥DT dans le modèle de réserve précédente. Si ces conditions sont satisfaites, u=−D, Rdot=−D, qdot=0. Le travail mécanique des forces appliquées est nul puisque la vitesse est nulle ; aucune contradiction avec le bilan énergétique, et aucune affirmation de consommation d'énergie égale à D T (unités N·s, pas joules). Un support passif idéal peut fournir une réaction constante à coût d'impulsion non borné dans ce modèle ; il n'est donc pas représenté par un actionneur à J fini. Deux descriptions (appui naturel et dispositif de maintien artificiel) peuvent donner la même manifestation fixe avec forces locales différentes selon frontière. Une simple observation de position stationnaire ne distingue ni la provenance du maintien, ni la réserve encore disponible. Le résultat constitue un test négatif contre l'assimilation « cause exige variation de configuration observable » mentionnée v0.3 §6. Les mécanismes simultanés ne sont pas additionnés en un nouvel objet agencitique.

## 5. Qualification, antériorités et décisions

Preuves analytiques exactes sous les hypothèses déclarées. Contrôles JS des deux configurations A/B et de l'identité du défaut pour 1 000 paires de durées déterministes et pondérations positives : voir sortie ci-dessous. Aucune expérience matérielle. Les résultats ne s'appliquent pas aux forces non disponibles instantanément, couplages cachés, actionneurs limités en travail ou puissance plutôt qu'impulsion, variation de masse, frottements non modélisés, contrainte d'interface commune, information insuffisante pour choisir le contrôle, ou perturbation stochastique. L'activation à force maximale est mathématiquement admissible par hypothèse, pas validée matériellement. À temps fixé, maintenir une trajectoire spécifique et rester dans un ensemble sont des contrats distincts.

Antériorités primaires vérifiées (niveau notice/résumé et passages accessibles) :
- J.-P. Aubin, [Viability Kernels and Capture Basins of Sets Under Differential Inclusions](https://epubs.siam.org/doi/10.1137/S036301290036968X) : caractérise viabilité/contraintes. La famille d'équations de viabilité est bien établie ; le calcul (1) n'est pas une nouvelle théorie.
- C. A. Desoer, [Pontriagin's maximum principle and the principle of optimality](https://doi.org/10.1016/0016-0032(61)90700-1), 1961, et [optimal control of double integrator with minimum total variation](https://arxiv.org/abs/1901.00491), établissent des antériorités fortes sur commande saturée/minimum de ressources du double intégrateur, objectifs différents de ce corridor. Notre démonstration utilise un ordre des cumuls monotones, sans nécessité de reproduire toute l'analyse du contrôle optimal.
- M. Evans, S.H. Tindemans, D. Angeli, [A Graphical Measure of Aggregate Flexibility for Energy-Constrained Distributed Resources](https://arxiv.org/abs/1805.09315), stockage hétérogène sous contraintes de puissance et énergie, établit déjà l'intérêt du profil de flexibilité et l'insuffisance de simples totaux ; [Flexibility Framework With Recovery Guarantees](https://repository.tudelft.nl/record/uuid%3A6ab193e9-f12b-4a07-9edd-32ca9f4ed9bc) 2022, DOI 10.1109/TSG.2022.3173900, traite agrégation exacte et pertes. La transposition vers une équation mécanique et le défaut quadratique précis doivent donc être comparés à ce patrimoine : **aucune originalité mondiale établie** et ne pas renommer l'agrégation de ressources.

Le programme a gagné une articulation concrète, non une loi nouvelle : (i) maintien vs frontière admissible, (ii) distribution de réserves vs budget total, (iii) insuffisance du mouvement visible pour inférer capacité, (iv) attribution des rôles à une frontière. Ces quatre fondements modifient réellement la construction et conduisent à une inégalité et un contre-exemple, au lieu de simples citations. La preuve (2) et l'identité de défaut sont distinctes de l'addition naïve de deux optimums incompatibles de 08 : ici les optimums locaux peuvent se réaliser ensemble, mais leur agrégat fictif sous-estime le coût parce qu'il relâche la répartition matérielle de réserves. Le rapprochement avec le profil temporel des ressources de MT2 demeure une analogie de composition, pas une identité des modèles.

**Décision.** Conserver la structure de maintien et agrégation comme construction scientifique issue des fondements, avec résultats négatifs et limites. Déclasser toute prétention de nouveauté générale de la viabilité ou des ressources distribuées. Ne poursuivre des variantes que si elles posent une question réellement non résolue dans les théories établies (par exemple comparaison d'un certificat de flexibilité mesurable sous information limitée avec les méthodes classiques) ; aucune géométrie d'agencité, aucun changement de la théorie historique.


## Annexe reproductible (JavaScript exécuté)

```js
let err=0,min=Infinity,max=0;
for(let i=1;i<=1000;i++){
 let F1=1+(i%13)/13,F2=.5+(i%17)/17,a=(i%29)/29,d=(i%31)/31,
 J1=F1*a,J2=F2*d,m=1+(i%7)/7,mean=(J1+J2)/(F1+F2),
 lhs=.5/m*(J1*J1/F1+J2*J2/F2-(J1+J2)**2/(F1+F2)),
 rhs=.5/m*(F1*(a-mean)**2+F2*(d-mean)**2);
 err+=Math.abs(lhs-rhs)>1e-12?1:0;
 min=Math.min(min,lhs);max=Math.max(max,Math.abs(lhs-rhs));
}
let q=J=>2-J.reduce((s,x)=>s+x-x*x/2,0);
console.log({tests:1000,err,min,max,A:q([.5,.5]),B:q([.9,.1]),defect:q([.9,.1])-q([.5,.5])});
```
Résultat observé : {"tests":1000,"err":0,"min":0,"max":3.157196726277789e-16,"A":1.25,"B":1.4100000000000001,"defect":0.16000000000000014}. Pas de simulation matérielle, pas de démonstration statistique ; simple contrôle arithmétique secondaire.
