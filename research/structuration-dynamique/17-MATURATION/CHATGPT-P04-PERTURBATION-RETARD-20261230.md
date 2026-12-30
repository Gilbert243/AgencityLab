# SD-P04 — Sollicitation commune, retard informationnel, effort et accessibilité (30 décembre 2026)
Direction scientifique : Ir Gilbert BEMWIZ. Genèse : Gilbert, exemple bicyclette/voiture soumise aux intempéries, même situation mais mobilisation différente des informations et des efforts. Modèle, déduction et vérification numérique : ChatGPT. Suite de CLARIFICATION-CAPACITE-MANIFESTATION-20261230.md. Les contributions des autres IA et les quatre axes indépendants restent préservés. Pas de modification de b ni de Pc.

## Problème et contrat
Écart latéral x à une trajectoire de référence. Masse m, écart initial x(0)=v(0)=0, force perturbatrice F constante sur [0,T], avec signe initialement inconnu (deux essais ±F, F>0 désigne le module). Force correctrice u, disponible dans les mêmes limites pour les systèmes comparés. Information exacte sur le signe et l'amplitude mobilisable à t=δ; protocole sans action correctrice avant δ. Ce retard représente disponibilité/mobilisation de l'information et non variation instantanée de capacité. La perturbation, l'horizon, les états initiaux et le matériel sont identiques. Après δ, action idéale sans autre retard, modèle exact, pas de bruit. Absence d'amortissement. Objectif terminal x(T)=v(T)=0, distinct du maintien de toute la trajectoire. Newton : m x''=F+u (pour le cas positif, le signe négatif inverse u). Bilan E'= (F+u)v. Aucune modification d'une loi établie.

## Calcul exact — coût quadratique
Poser L=T-δ et r=T-t. Les conditions finales donnent ∫_0^L u dr=-FT et ∫_0^L r u dr=-FT²/2. Le minimum de Q=∫u²dt est la projection orthogonale sur les fonctions affines en r, par décomposition de toute commande admissible en une composante affine et une composante orthogonale aux moments.
u*(r)=-FT/L - 6FTδ/L³ (r-L/2).
Q_min=F²T²/L [1+3δ²/L²].
Si seule la vitesse finale est imposée, u=-FT/L et Q_v=F²T²/L. Si seule la position est imposée, Q_x=3F²T⁴/(4L³). Le changement d'exposant entre les différents contrats n'est pas un changement des lois de la nature. Pour δ=0, restauration des deux variables et maintien exact possibles avec u=-F, Q=F²T. Pour δ>0, avant correction, x(δ)=Fδ²/(2m), v(δ)=Fδ/m : maintien exact de toute la trajectoire impossible sous ce protocole, même avec puissance ultérieure illimitée.
Q a unité N² s et n'est pas l'énergie mécanique. Cas physique conditionnel : actionneur électromagnétique idéal F_act=k_f I, résistance constante R>0, E_J=(R/k_f²)Q est la chaleur de Joule. Énergie mécanique, récupération, électronique, acquisition d'information, fabrication et pertes autres à comptabiliser séparément. Ne pas appeler Q énergie totale ni Pc. Bilan mécanique dans ce modèle conservé.

## Frontière exacte avec saturation
Pour |u|≤U_max, poser h=U_max/F, w=-u/F. Exiger ∫w=T et ∫r w=T²/2. Pour hL≥T, le moment max à intégrale fixée est atteint par w=-h pour 0≤r<r0, +h au-delà, r0=(L-T/h)/2 (réarrangement monotone). Ce max vaut hL²/4+TL/2-T²/(4h). Le moment cible est accessible si et seulement si hL²-2Tδ-T²/h≥0 : le moment minimum est ≤TL/2 et les moments intermédiaires sont atteints par convexité.
h_min=T(δ+sqrt(δ²+L²))/L². Minimum d'amplitude et minimum quadratique sont deux problèmes distincts ; Q_min sans saturation est une borne inférieure quand saturation. En notant a=δ/T, h_min=[a+sqrt(a²+(1-a)²)]/(1-a)². Si h=2, délai maximal a=(3-sqrt(6))/2≈0.275255. Au-delà, retour à position et vitesse impossible avec ces ressources, quelle que soit la loi de commande autorisée après δ. Aucun changement de Pc supposé.
Pour L→0 à T,F fixés : Q_min~3F²T⁴/L³ ; Q_v~F²T²/L ; h_min~2T²/L². Différence entre coût croissant et changement d'accessibilité sous budget fini.

## Vérification numérique exécutée
Quadrature composite des points milieux (100000 points, T=F=1), en JavaScript. Les résultats reproduisent les moments -1 et -0,5 et le coût analytique (erreur relative < 1e-9 sur six cas). Pas d'expérience matérielle ni optimisation numérique indépendante. Reproduction :
```js
for(const a of [0,.1,.25,.5,.75,.9]) {
 let L=1-a,N=100000,A=0,B=0,C=0;
 for(let i=0;i<N;i++){let r=L*(i+.5)/N;
 let u=-1/L-6*a/L**3*(r-L/2);
 A+=u*L/N; B+=r*u*L/N; C+=u*u*L/N;}
 console.log(a,A,B,C,(1+3*a*a/L**2)/L,(a+Math.sqrt(a*a+L*L))/L**2);
}
```
[
  {
    "delay": 0,
    "cost": 1,
    "numerical": 0.9999999999980838,
    "impulse": -0.9999999999980838,
    "moment": -0.49999999999999983,
    "peak": 1
  },
  {
    "delay": 0.1,
    "cost": 1.1522633744855966,
    "numerical": 1.152263374481462,
    "impulse": -1.0000000000000002,
    "moment": -0.49999999999499956,
    "peak": 1.2414055726095576
  },
  {
    "delay": 0.25,
    "cost": 1.7777777777777777,
    "numerical": 1.777777777733331,
    "impulse": -0.9999999999999997,
    "moment": -0.4999999999875012,
    "peak": 1.8499011822970577
  },
  {
    "delay": 0.5,
    "cost": 8,
    "numerical": 7.999999999400036,
    "impulse": -0.9999999999999999,
    "moment": -0.499999999974995,
    "peak": 4.82842712474619
  },
  {
    "delay": 0.75,
    "cost": 112,
    "numerical": 111.99999998919986,
    "impulse": -1.0000000000000016,
    "moment": -0.4999999999625004,
    "peak": 24.64911064067352
  },
  {
    "delay": 0.9,
    "cost": 2440.000000000002,
    "numerical": 2439.999999756996,
    "impulse": -0.9999999999999987,
    "moment": -0.4999999999550014,
    "peak": 180.55385138137424
  }
]

## Portée et antériorités
Méthode de Gramien/commande minimale et intérêt anticipatif connus : UC Davis, Control of LTI systems, https://web.cs.ucdavis.edu/~raissa/Classes/253-S25/ECS253_Lec11_2025.pdf ; Energy scaling of targeted optimal control of complex networks, https://pmc.ncbi.nlm.nih.gov/articles/PMC5413984/ ; Feedforward model predictive control, https://www.sciencedirect.com/science/article/abs/pii/S1367578811000368 . Consultation des extraits de recherche web, pas lecture exhaustive. Résultat mathématique exact du contrat, pas revendication d'originalité internationale. Il illustre comment délai de mobilisation, dynamique inertielle, effort et horizon composent une relation de régime sans ajouter b dans Newton. Hypothèse à poursuivre : chercher quels mécanismes d'information et d'action déterminent les changements de forme de telles relations, au-delà de la contrôlabilité linéaire déjà connue. La relation avec b n'est pas établie et l'exemple ne prouve pas que l'agencité diminue quand une perturbation dévie la trajectoire. Même capacité disponible à matériel fixé si δ tient à la seule situation; différences de mécanisme si δ est une propriété stable du canal ou du traitement. Comparer réponses à des perturbations répétées avec conventions de b et Pc identiques. Ne pas assimiler agencité, obéissance à une cible ou dépense d'énergie. Cas variable Pc à étudier séparément. P01, P03, P02 restent actifs et indépendants ; pas de nouveau résultat revendiqué sur eux dans cette séance.
