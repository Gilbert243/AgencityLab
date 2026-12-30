# Séance de contre-expertise et maturation — 30 décembre 2026

Direction scientifique : Ir Gilbert BEMWIZ. Auteur des déductions et calculs nouveaux de cette séance : ChatGPT (OpenAI). Les projets restent indépendants. Lettre b réservée à l'agencité. Pas d'expérience matérielle ni de revendication d'originalité mondiale. Portefeuille C02 et CHATGPT-SEANCE-02 / CHATGPT-MOBILISATION-TEMPORELLE relus sur la branche de recherche.

## Provenance des contributions reçues
- **Gemini** : document original disponible, archivé séparément sous ORIGINAUX/Gemini-rapport-P04-P03-approfondi-20261230.md. Résultats rapportés : R=0, précharge et durée delta, proofreading biochimique, lecture multidirectionnelle d'hystérons. Scripts de Gemini annoncés mais non fournis ici ; ne pas attribuer les nouveaux calculs ci-dessous à Gemini.
- **Meta AI** : rapport SD-P03 et SD-P02 transmis par Gilbert dans la discussion du 30 décembre 2026. Prix de la lecture, mémoire de point de retour, effacement et loi de Rayleigh ; rapprochement May/portefeuille et corrélation des réponses, synchronisation/variété. GitHub non consulté selon le rapport. Le présent registre conserve la provenance et les pistes, pas une copie intégrale du texte de discussion.
- **DeepSeek** : rapport transmis dans la même discussion. Fenêtre spectrale et coût de modification ; transport de description par spectre lent ; diversité des seuils/logarithme des explorateurs ; alternance sur ressource renouvelable ; dissipation et vieillissement. Déclare lecture du portefeuille, du programme et d'un extrait C02 ; aucune simulation. Texte original conservé dans la discussion, non recopié intégralement ici.
- **Grok** : rapport autonome transmis dans la même discussion ; régimes de compensation, synchronisation et compression de variété, TUR locales, hypothèse d'hystérésis de régime. Déclare lecture de plusieurs registres mais pas des constructions récentes. Pas de simulation. Texte original dans la discussion, non recopié intégralement ici.
- **ChatGPT** : corrections et constructions de cette séance, identifiées ci-après. Les rapports ne sont pas fusionnés ni réattribués.

## SD-P04 — Une frontière temporelle nouvelle dans le modèle déjà étudié
Origine : modèle trois condensateurs de ChatGPT, vérification et extension R=0 de Gemini, et hypothèse de précharge libre de Gemini. Nouveau résultat ChatGPT : le régime delta^-3 rapporté par Gemini à T fixe ne peut pas être la limite delta→0 du circuit complet. À horizon T>0 fixe, A0 contrôlable, choisir la commande sur [0,T-delta] qui atteint exp(-A1 delta)e1, puis u=0 ; son effort reste borné. Le Gramien total converge au gramien fixe positif. Donc J→J_fixe(T) et delta^3 J→0. Les valeurs de Gemini pour delta>=.005 sont correctes à la précision affichée, mais l'extrapolation est réfutée. La précharge est un mécanisme possible de régime intermédiaire, non la limite à T fixe.

### Limite conjointe, R>0 fixe
Même contrat que séance 02 : gamma=.2, A0=-K(1,2), A1=-K(2,1), B=e0, x(T)=e1, source idéale, J=int u²dt, délai total T, dernier régime durant delta. Unités de référence du modèle (T et delta en secondes normalisées). T→0 et delta/T→0. Soit G_A(t)=int_0^t exp(Ar)BB^T exp(A^Tr)dr. Transformer l'état final par exp(-A1 delta) donne W=G_A0(T-delta)+G_{-A1}(delta) exactement ; cible z=exp(-A1 delta)e1. Coût J=z^T W^-1 z.

Base orthonormée e0,v=(0,1,2)/sqrt5,w=(0,2,-1)/sqrt5. Les noyaux du premier intervalle ont composantes 1+O(r), sqrt5 r+O(r²), (1/sqrt5)r²+O(r³). Sur le second, composante w=-(3/sqrt5)r+O(r²), e0=1+O(r), v=O(r). Après projection orthogonale sur les deux premières composantes (complément de Schur), la contribution longue est T^5/900 (norme résiduelle du monôme r²: T^5/180, facteur 1/5). La contribution courte est 3 delta³/5. Les perturbations du meilleur ajustement long dues au court intervalle sont d'ordre inférieur : normaliser les deux fonctions faciles par 1 et T ; leur Gramien est d'ordre T avec matrice limite inversible ([1,r/T]); corrections de coefficients dues au court intervalle d'ordre O(delta²/T), plus petites contributions du résidu d'ajustement long O(T²) sur le court intervalle. Les termes T² delta² et T^4 delta sont o(T^5+delta³), par delta/T→0 et Cauchy–Schwarz. Le gain de réajustement est O(delta^4/T+T^3 delta²)=o(T^5+delta³). Le complément de Schur vaut donc (T^5/900+3 delta³/5)(1+o(1)). Les composantes faciles de z contribuent un coût O(T^-3) ; la cible dure corrigée tend vers 2/sqrt5 (coefficients de régression en base physique tendent vers zéro, notamment O(T+delta²/T²)). D'où :

J_min ~ (4/5)/(T^5/900+3 delta³/5).

La formule n'est pas applicable à delta/T constant non nul (contrat différent, coefficients différents). Quand delta=T^p et p>1 en unités normalisées, J_min=Theta(T^-min(5,3p)). Transition p=5/3. À p>5/3 le coût revient à 720 T^-5 ; à 1<p<5/3, J~(4/3) delta^-3 ; au seuil les deux voies contribuent. Pour R fixe strictement positif, W_phys~R J_min par l'encadrement du bilan de séance 02 ; pas de coût propre de commutation. La fenêtre intermédiaire n'est donc pas un invariant indépendant de l'horizon.

### Cas R=0 : seconde frontière
Gemini a établi les exposants -3 et -1 à fractions fixes. Nouveau calcul ChatGPT : avec v(t)=x0, feuilles linéaires D0=diag(-1.2,-2.2), D1=diag(-2.2,-1.2), entrées v0=(1,2), v1=(2,1). L'infimum du travail dissipatif physique D=W_phys-1/2 est asymptotiquement 3.2 fois l'effort virtuel int v² : par stabilité/bornes finies, ||feuilles||_L2=O(T)||v||_L2 ; développer x^T Kx donne D=3.2 int v² (1+O(T)) uniformément. Les conditions x0(0)=x0(T)=0 peuvent être approchées par couches limites et correction exacte des deux états feuilles (densité des commandes lisses compactement supportées et surjectivité de l'opérateur terminal). Sans pénalité de courant, c'est un infimum, possiblement non atteint par commande régulière. La même transformation du gramien des feuilles supprime la propagation tardive. Dans la base (v0/sqrt5,w=(2,-1)/sqrt5), le noyau dur long commence par 2 r/sqrt5, et le court par 3/sqrt5 ; la projection sur la composante facile (constante à l'ordre dominant) donne T³/15+9 delta/5, avec corrections négligeables pour delta/T→0. Cible dure²→4/5. Donc :
D_inf ~ 2.56/(T³/15+9 delta/5).
Pour delta=T^p, D_inf=Theta(T^-min(3,p)), transition p=3. La vérification numérique ci-dessous porte sur l'effort virtuel exact pondéré, dont l'équivalence physique est démontrée, non sur des mesures de dissipation. Ex. p=2, R>0 rétablit l'exposant fixe 5 alors que R=0 donne l'exposant 2 au lieu de 3. L'écart d'exposant n'est donc pas invariant au changement de pénalisation quand la durée mobilisable tend vers zéro plus vite que T. Aucun bilan du coût de reconfiguration ou de saturation. Dans les deux cas, une borne de courant rend impossible toute cible fixe à horizon arbitrairement petit.

### Portée et antériorités
La durée de disponibilité d'un mécanisme et la manière physique de payer son activation déterminent ensemble la frontière où ce mécanisme devient dominant ou négligeable. Ce n'est pas une nouvelle loi fondamentale validée expérimentalement. Antériorités fortes : Li et al. https://arxiv.org/abs/1712.06434 (résumé ouvert; texte HTML non accessible) ; Trélat/Zuazua https://arxiv.org/abs/2609.37077 (résumé : expansion spectrale fine des gramiens fixes). Recherche ciblée effectuée, pas qualification exhaustive de la limite conjointe. L'exploration hors électricité demeure active. Gemini rapproche le proofreading https://doi.org/10.1103/PhysRevResearch.5.043145 (double interrogation déjà établie) ; son indice effectif -ln eta/Delta à Delta fixé n'établit pas un exposant asymptotique en Delta ; l'analogie de court-circuit avec commutation colinéaire n'est pas une identité démontrée. Il faut varier Delta et l'intensité de fuite avec bilan thermodynamique, comparer notamment https://doi.org/10.1088/1367-2630/acc757. Ne pas traiter cette antériorité comme une découverte de notre programme.

## SD-P01 — Conjecture spectrale de DeepSeek
La condition lambda_rapide << f << lambda_lente est vide pour des taux de relaxation positifs usuels (lent < rapide). Inverser les signes ne prouve pas une fenêtre de substitution. Une fenêtre entre taux lent et rapide peut exister pour une tâche exigeant conservation d'un mode et relaxation d'un autre, mais résonance, contrôlabilité, observabilité et couplages sont nécessaires.
En outre, même spectre entier ne suffit pas pour conserver une description réduite : A0=diag(-1,-10), A1=Q A0 Q^T avec Q rotation pi/4, mêmes valeurs propres, symétriques négatives. Pour P=(1,0), A0 donne z'=-z ; sous A1, z'=-5.5 x1+4.5 x2 (avec orientation standard de Q). À x=(1,0), dérivée -5.5 au lieu de -1 ; erreur non nulle à variation spectrale nulle. La réciproque est fausse : modifier -10 en -20 conserve exactement z'=-z. Ceci prolonge la contre-expertise déjà archivée, pas une revendication de nouveauté. La préservation du spectre lent n'est ni nécessaire ni suffisante sans contrat précisant modes, observables, entrées et sous-espaces. Continuer sur transport interventionnel et énergétique, sans remplacer le projet par cette conjecture.

## SD-P03 — Lecture contre transformation : de la mémoire athérmique au risque thermique
Meta : propriétés de retour et d'effacement de Preisach connues (revue https://pmc.ncbi.nlm.nih.gov/articles/PMC10051722/). Le critère exact requiert une boucle mineure effectivement fermée dans une histoire admissible, non simplement une amplitude inférieure à un ancien maximum. Exemple relais alpha=1,beta=-1 : partir saturé négativement à -2, monter à +2, descendre à 0 (état +), puis -1.5, puis 0 (état -). Aucun dépassement des extrema globaux, mais changement durable de réponse. La pile des extrema doit être suivie, 0 n'était pas un point de retour protégé. Rayleigh cubique requiert densité/contrat adéquats ; information acquise n'est pas proportionnelle au nombre de seuils sans modèle de lecture. Couplage fort ne suffit pas à abolir la propriété ; signe et ordre des interactions importent.
Gemini : Adhikari et al. https://doi.org/10.1103/PhysRevLett.134.018202 est une étude par simulation, pas une expérience matérielle selon le résumé ouvert. Les résultats de six hystérons sont rapportés par Gemini sans code disponible ; contraste de signal n'est pas information mutuelle ni garantie de lecture non destructive. Conserver séparément.

Nouvelle déduction conditionnelle ChatGPT : à température absolue Theta>0, une sollicitation sous le seuil athérmique ne garantit pas de conservation. Modèle de deux états s=±1, premier saut de taux r_s(h)=r0 exp(s k h), k=ell/(k_B Theta), r0=nu exp(-E_m/(k_B Theta)), approximation Bell-Kramers, source https://pmc.ncbi.nlm.nih.gov/articles/PMC10183322/. Lecture conditionnée à l'absence de saut par dY=s mu h dt+sqrt(S)dB_t, bruit du capteur indépendant des sauts. Champ déterministe non adaptatif, coût propre et délais de commutation négligés ; le modèle doit rester valable pour le champ choisi. Risque maximal de premier saut <=q exige pour les deux états r0 int exp(±kh)dt <= -ln(1-q)=L. L'information de discrimination (SNR²) est mu² int h² dt/S ; erreur conditionnelle pour classificateur à seuil nul Phi(-mu sqrt(int h²/S)). Addition des contraintes impose r0 int cosh(kh)dt <= L. Donc int h² dt <= (L/r0) max_h h²/cosh(kh). Cette borne est atteinte dans le modèle idéal par deux phases d'amplitude opposée égales en durée, chacune à l'optimum. x=kh résout x tanh(x)=2, x*=2.065338139, max x²/cosh(x)=1.064444157. Pour un champ de signe fixe, max x² exp(-x)=4/e²=0.541341133. Gain en discrimination carrée pour même risque maximal : 1.966309397. Cette comparaison ne concerne pas la dissipation totale ni une loi universelle ; risque de premier saut plus strict que conservation d'état final. Si amplitude bornée ou temps de lecture limité, l'optimum change. Le capteur est supposé, la cinétique et les coûts de lecture réels doivent être qualifiés. Calcul du maximum effectué avec scipy brentq. La direction P03 reste indépendante, avec une piste quantitative pour tester l'interaction mémoire/temps/température/observation.

## SD-P02 — Précision locale et possibilités collectives
Meta rapproche May et l'effet portefeuille : propriétés distinctes et antériorités fortes ; ne pas appeler la distinction une découverte. Variance de la moyenne de N variables identiquement distribuées, corrélation commune rho : sigma²[1+(N-1)rho]/N. Synchronisation nominale n'implique pas perte de variété sous interventions ; DeepSeek logarithme des explorateurs conditionnel au modèle spécifique ; Grok compression sous couplage et TUR locales comme conjecture, avec antériorité directe Lee/Hyeon/Jo https://doi.org/10.1103/PhysRevE.98.032119.
Construction analytique ChatGPT : deux unités dx_i=(-kappa x_i-g(x_i-x_j)+u_i)dt+sqrt(2D)dB_i, bruits indépendants, kappa>0,g>=0. Modes orthonormés commun/différentiel de taux kappa et kappa+2g. Au repos variance x_i = D/2*(1/kappa+1/(kappa+2g)) ; variance de la moyenne D/(2kappa) indépendante de g. Sous |u_i|<=M, l'écart stationnaire commandable vérifie |x1-x2|<=2M/(kappa+2g), borne atteinte à commandes opposées. La précision individuelle s'améliore et la variété de réponses différentielles réalisables sous contrat décroît simultanément, sans perte de rang pour g fini (entrées indépendantes). Pas de loi de dissipation déduite ; exemple de séparation exacte entre synchronisation, précision, capacité et contrainte d'intervention, plutôt que nombre d'unités. Pas d'expérimentation. Cette construction n'est pas assimilée à P04.

## Décision
P04 : poursuivre la qualification de la limite conjointe et chercher la transposition mécanique et cinétique sous contrat physique complet. P03 : tester la séparation observation/conservation en température finie et couplages, sans effacer les travaux historiques Preisach ni Gemini. P01 : conjecture d'équivalence spectrale rejetée sous forme générale ; conserver en réserve des hypothèses plus étroites, développer le transport effectif. P02 : caractériser les lois de composition sous ressources et possibilités d'intervention, distinctes des fluctuations spontanées. Pistes non empruntées conservées par auteur ; aucune clôture des quatre recherches, aucune fusion imposée.

## Reproductibilité des calculs ChatGPT
Les deux scripts et leurs sorties réelles sont reproduits ci-dessous. Le premier emploie 80 chiffres et 64 termes de série (pas de certification formelle de l'erreur de troncature); le second 60 chiffres et intégrales analytiques. 

### late_switch.py

```text
import mpmath as m
m.mp.dps=80
def A(a,c):
    g=m.mpf('.2')
    return m.matrix([[-a-c-g,a,c],[a,-a-g,0],[c,0,-c-g]])
A0,A1=A(1,2),A(2,1)
B=m.matrix([1,0,0]); target=m.matrix([0,1,0])
def gram(A,t):
    if t==0:return m.zeros(3)
    # Dimensionless power series for exp(A*t*r)B; integrate products exactly.
    coeff=[B]
    for k in range(1,65):coeff.append(A*coeff[-1]*t/k)
    G=m.zeros(3)
    for k in range(len(coeff)):
        for j in range(k+1):
            c=coeff[k]*coeff[j].T/(k+j+1)
            G+=c if k==j else c+c.T
    return t*G
def cost(T,d):
    G=gram(A0,T-d)+gram(-A1,d)
    y=m.expm(-A1*d)*target
    return (y.T*m.lu_solve(G,y))[0]
def pred(T,d):return m.mpf(4)/5/(T**5/900+m.mpf(3)/5*d**3)
print('p,T,delta,J,J/J_asym,delta^3*J,T^5*J')
for p in [m.mpf('1.2'),m.mpf('1.5'),m.mpf(5)/3,m.mpf('2'),m.mpf('3')]:
    for T in map(m.mpf,['.01','.0001','.000001','.00000001']):
        d=T**p; J=cost(T,d)
        print(','.join(m.nstr(x,10) for x in [p,T,d,J,J/pred(T,d),d**3*J,T**5*J]))
print('fixed T=.1: delta,J,delta^3*J')
T=m.mpf('.1')
for d in map(m.mpf,['.005','.001','.0001','.00001','.000001','0']):
    J=cost(T,d);print(','.join(m.nstr(x,12) for x in [d,J,d**3*J]))
```

### results.csv

```text
p,T,delta,J,J/J_asym,delta^3*J,T^5*J
1.2,0.01,0.003981071706,68406648.94,3.237135318,4.316167756,0.006840664894
1.2,0.0001,1.584893192e-5,5.262015974e+14,1.571134725,2.094846291,5.262015974e-6
1.2,1.0e-6,6.309573445e-8,6.382077225e+21,1.202328989,1.603105319,6.382077225e-9
1.2,1.0e-8,2.511886432e-10,9.063198255e+28,1.077315091,1.436420122,9.063198255e-12
1.5,0.01,0.001,1813050722.0,1.360039854,1.813050722,0.1813050722
1.5,0.0001,1.0e-6,1.375988552e+18,1.032010525,1.375988552,0.01375988552
1.5,1.0e-6,1.0e-9,1.337557563e+27,1.00317003,1.337557563,0.001337557563
1.5,1.0e-8,1.0e-12,1.333755353e+36,1.0003167,1.333755353,0.0001333755353
1.666666667,0.01,0.0004641588834,1.581735362e+10,1.188498376,1.581735362,1.581735362
1.666666667,0.0001,2.15443469e-7,1.349875037e+20,1.014281104,1.349875037,1.349875037
1.666666667,1.0e-6,1.0e-10,1.333485471e+30,1.001966167,1.333485471,1.333485471
1.666666667,1.0e-8,4.641588834e-14,1.33136443e+40,1.00037244,1.33136443,1.33136443
2.0,0.01,0.0001,1.342007927e+12,1.192895935,1.342007927,134.2007927
2.0,0.0001,1.0e-8,6.890824787e+22,1.008740184,0.06890824787,689.0824787
2.0,1.0e-6,1.0e-12,7.196770098e+32,1.00009116,0.0007196770098,719.6770098
2.0,1.0e-8,1.0e-16,7.199967687e+42,1.000000912,7.199967687e-6,719.9967687
3.0,0.01,1.0e-6,7.287946895e+12,1.012220312,7.287946895e-6,728.7946895
3.0,0.0001,1.0e-12,7.200864091e+22,1.000120013,7.200864091e-14,720.0864091
3.0,1.0e-6,1.0e-18,7.20000864e+32,1.0000012,7.20000864e-22,720.000864
3.0,1.0e-8,1.0e-24,7.200000086e+42,1.000000012,7.200000086e-30,720.0000086
fixed T=.1: delta,J,delta^3*J
0.005,14892096.216,1.861512027
0.001,84755477.2617,0.0847554772617
0.0001,81705680.7389,8.17056807389e-5
1.0e-5,81616661.6806,8.16166616806e-8
1.0e-6,81614403.3895,8.16144033895e-11
0.0,81614232.2581,0.0
```

### zero_resistance.py

```text
import mpmath as m
m.mp.dps=60
g=m.mpf('.2'); w=m.mpf('3.2'); v0=m.matrix([1,2]);v1=m.matrix([2,1])
D0=m.diag([-1-g,-2-g]);D1=m.diag([-2-g,-1-g])
y=m.matrix([1,0])
def gram(D,v,t):
    return m.matrix([[v[i]*v[j]*m.expm1((D[i,i]+D[j,j])*t)/(D[i,i]+D[j,j]) for j in range(2)] for i in range(2)])
def cost(T,d):
    W=gram(D0,v0,T-d)+gram(-D1,v1,d)
    z=m.expm(-D1*d)*y
    return w*(z.T*m.lu_solve(W,z))[0]
def pred(T,d):return m.mpf('2.56')/(T**3/15+m.mpf(9)/5*d)
print('p,T,delta,J_virtual,J_virtual/J_asym,delta*J_virtual,T^3*J_virtual')
for p in map(m.mpf,['1.5','2','3','4']):
    for T in map(m.mpf,['.01','.0001','.000001','.00000001']):
        d=T**p;J=cost(T,d)
        print(','.join(m.nstr(x,10) for x in [p,T,d,J,J/pred(T,d),d*J,T**3*J]))
```

### results_R0.csv

```text
p,T,delta,J_virtual,J_virtual/J_asym,delta*J_virtual,T^3*J_virtual
1.5,0.01,0.001,1469.641965,1.033380279,1.469641965,0.001469641965
1.5,0.0001,1.0e-6,1425864.14,1.002560761,1.42586414,1.42586414e-6
1.5,1.0e-6,1.0e-9,1422578611.0,1.000250586,1.422578611,1.422578611e-9
1.5,1.0e-8,1.0e-12,1.422257786e+12,1.000025006,1.422257786,1.422257786e-12
2.0,0.01,0.0001,14303.47133,1.006085314,1.430347133,0.01430347133
2.0,0.0001,1.0e-8,142229995.3,1.000058358,1.422299953,0.0001422299953
2.0,1.0e-6,1.0e-12,1.422222999e+12,1.000000583,1.422222999,1.422222999e-6
2.0,1.0e-8,1.0e-16,1.42222223e+16,1.000000006,1.42222223,1.42222223e-8
3.0,0.01,1.0e-6,1376470.297,1.003676258,1.376470297,1.376470297
3.0,0.0001,1.0e-12,1.371478535e+12,1.000036432,1.371478535,1.371478535
3.0,1.0e-6,1.0e-18,1.371429071e+18,1.000000364,1.371429071,1.371429071
3.0,1.0e-8,1.0e-24,1.371428576e+24,1.000000004,1.371428576,1.371428576
4.0,0.01,1.0e-8,30545653.27,1.010233845,0.3054565327,30.54565327
4.0,0.0001,1.0e-16,3.830118626e+13,1.000119778,0.003830118626,38.30118626
4.0,1.0e-6,1.0e-24,3.839900931e+19,1.0000012,3.839900931e-5,38.39900931
4.0,1.0e-8,1.0e-32,3.839999009e+25,1.000000012,3.839999009e-7,38.39999009
```
