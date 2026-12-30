# Maturation et contre-expertise indépendante — 30 décembre 2026

Direction scientifique : Ir Gilbert BEMWIZ. Programme structuration dynamique. Référentiel : branche research/structuration-dynamique, portefeuille après C02 (45e375b). Travail complémentaire aux recherches de Dot, sans modifier les documents historiques ni la formule de l'agencité (lettre b réservée).

## Objet et statut
Étudier la capacité de structurer sa dynamique, non simplement la structure matérielle. Ni autonomie, intelligence, ni origine exclusivement interne ne sont requises. Les quatre branches demeurent distinctes. Contributions considérées : DeepSeek, Grok et Meta dans la restitution de la dernière mission ; Gemini dans rapport-recherche-structuration-dynamique.md (29 décembre), et le rapport antérieur DeepSeek (Texte collé(6).txt). Les deux fichiers ont été effectivement lus. Le README et le portefeuille de la branche ont été consultés. Aucun rapport de maturation ultérieur de Dot n'a été constaté dans le README lu. Les preuves et calculs de ce document sont propres à cette séance. Les originaux restent distincts ; ne pas les remplacer par cet audit.

## SD-P04 — Inversion d'un effet structurel selon le temps ET les contraintes terminales
Gemini propose un réseau linéaire dx/dt = A x + e_0 u, A=-0.2 I-L, n=6, chaîne de poids 1, raccourci 0–4 de poids 1.5. W(T)=int_0^T exp(At)BB^T exp(A^Tt)dt. Le coût J=int u² dt est un effort quadratique de commande, pas en général un travail en joules. Aucune valeur de dissipation ou d'énergie totale n'est déduite. x(0)=0.

Recalcul indépendant en 60 décimales mpmath : diagonalisation symétrique et intégration analytique de chaque entrée modale (expm1). Pour la cible x(T)=e_4, le gain J_initial/J_modifié = (W0^{-1})44/(W1^{-1})44. Si seule x_4(T)=1 est imposée, les autres états étant libres, le gain vaut W1_44/W0_44. C'est la différence décisive, et non un changement de système.

| T | Gain cible complète | Gain cible seule | Pénalité cible complète e_2 |
|---:|---:|---:|---:|
|0.5|0.259749|192616.774|470485.912|
|1|1.573721|3824.273|6344.190|
|2|12.150543|167.718|77.695|
|4|67.148804|23.512|1.9621|
|8|100.176085|9.496|2.0889|

Racine numérique de gain complet=1 dans [0.5,1] : T=0.847581901. L'inversion de Gemini est reproduite, avec écarts mineurs de conditionnement. Elle n'apparaît pas dans les cinq points testés pour la cible seule ; aucune affirmation pour tous les T.

**Déduction exacte.** Partitionner W selon la cible et les autres états : W=[[a,c^T],[c,D]]. Pour W positive définie, J_complet=1/(a-c^T D^{-1}c), J_cible=1/a, d'où J_complet/J_cible=1/(1-r²), r²=c^T D^{-1}c/a dans [0,1). L'effet d'une modification est donc le produit du gain de propagation (a1/a0) et du changement du facteur d'indépendance terminale ((1-r1²)/(1-r0²)). Une liaison qui améliore la propagation peut dégrader la capacité à sélectionner indépendamment les états terminaux. Cela explique pourquoi le coût peut changer de signe suivant le contrat. Il ne s'agit pas d'un scalaire absolu de capacité de structuration.

**Déduction asymptotique.** Pour la cible seule, si d=min{k: e_j^T A^k B != 0}, alors e_j^T exp(At)B ~ (e_j^T A^d B)t^d/d!, et J_cible ~ (2d+1)(d!)²/((e_j^T A^d B)² T^(2d+1)) quand T tend vers 0. Pour la chaîne positive et le raccourci, d passe de 4 à 1. Le rapport des coûts tend ainsi vers (1.5²*9*(4!)²/3) T^-6, soit 3888 T^-6. Cela caractérise un changement d'échelle d'effort sous contrat réduit, pas une loi générale du travail physique.

**Antériorité forte :** Klickstein, Shirin, Sorrentino, Energy scaling of targeted optimal control of complex networks, Nature Communications 8, 15145 (2017), https://doi.org/10.1038/ncomms15145 ; Klickstein/Sorrentino 2018 https://arxiv.org/abs/1808.07146. La commande ciblée, le gramien réduit, la distance et les effets de temps sont déjà connus. L'algèbre du complément de Schur est classique. Aucun résultat de priorité mondiale revendiqué. Le test précise la proposition et empêche une généralisation erronée. Pour la suite, explorer l'effet de la capacité à choisir/modifier les couplages sur des familles de transformations à contrat égal, bilan physique complet, et comparer les lois résultantes aux travaux de commande ciblée et co-design. Ne pas assimiler une liaison statique ajoutée à une capacité de restructuration effectivement mobilisée ; inclure déclenchement, origine, préparation, commande de reconfiguration et ressources.

## SD-P04 — Deux autres rapprochements, statut
Meta : marche à deux taux fixés p=exp(F/2), q=exp(-F/2), T=1 en unités normalisées. Egalité des bornes élémentaires TUR/KUR si F*tanh(F/2)=2, racine 2.3993572805. Vo, Vu, Hasegawa 2022 https://doi.org/10.1088/1751-8121/ac9099 relient déjà activité et dissipation. Le croisement survient sans reconfiguration ni adaptation du marcheur. Il réfute l'identification du régime de coût avec les trois régimes de capacité de structuration. Conserver les bornes comme outils ; pas comme définition de l'agencité. Une TUR/KUR ne s'applique après un changement que si ses hypothèses restent satisfaites.

DeepSeek : fenêtre des taux lent/rapide inversée dans le rapport récent. Pour taux de décroissance positifs a_lent<a_rapide, une fenêtre de séparation possible est a_lent << f_int << a_rapide, en unités temporelles cohérentes. Elle n'est en soi ni nécessaire ni suffisante pour une substitution : il faut couplage aux entrées/sorties, tâches, bruit, coût, etc. Le spectral gap seul ne détermine pas la mémoire mobilisable.

Gemini : mismatch cost (Kolchinsky/Wolpert 2021, https://doi.org/10.1103/PhysRevE.104.054107) recalculé pour le canal binaire et coût arbitraire de reconfiguration 1.5 kBT. Pour p0=.7,.5,.3,.1,.05, coûts de désalignement .019410,.148991,.384355,.763826,.903722 ; seuils 77.2798,10.0677,3.90265,1.96380,1.65980 cycles. Le seuil infinitésimal C/MC n'est exact comme décision de bilan que si le coût de base du processus, service, effets futurs et autres coûts sont identiques ; en général utiliser l'économie nette réelle par cycle, non seulement MC. Pas de nouvelle loi universelle.

## SD-P01 — Réfutation du spectre suffisant et nécessaire
Deux modèles A0=diag(-1,-4), A1=R A0 R^T avec rotation 45 degrés, B=e1, C=e1^T. Ils ont exactement le même spectre et les mêmes temps propres, mais les réponses impulsionnelles sont h0(t)=exp(-t), h1(t)=(exp(-t)+exp(-4t))/2. Recalcul à t=1 : 0.3678794412 et 0.1930975400. Les pôles seuls ne déterminent pas la fidélité de description. Inversement A2=diag(-1,-8), même B,C, modifie le spectre global sans modifier la réponse. Si on veut aussi changer le mode lent invisible : A3=diag(-1,-0.1), la réponse reste exp(-t). Donc le spectre lent seul n'est ni nécessaire ni suffisant pour ce contrat entrée-sortie. Les projections modales, ports, mémoire et bilans comptent. Une modification d'une coordonnée ne doit pas être confondue avec une intervention physique : B,C demeurent fixes ici. Résultat mathématique élémentaire et classique ; utile pour préciser le soupçon. Conserver P01 indépendamment : transport de la fidélité sous interventions, comparer aussi bilans, coût réel et modèles complets. Pas de réidentification nécessaire si la modification et le modèle sont déjà connus.

## SD-P03 — Rétention, lecture, effet physique
Gemini : bit symétrique, taux de bascule k0 exp(-E) en unités thermiques, information retenue 1-H2((1-exp(-2k0 t_r exp(-E)))/2). Optimisation du rendement selon son coût supposé ln2+2+0.25 E, avec t_o=.5, k0=1. Pour t_r=10,100,1000,10000, optimum E=7.1960,9.6516,12.0886,14.5111 ; rendement .208520,.184922,.166241,.151065. Reproduction du phénomène dans ce modèle et paramètres. L'optimum fini dépend explicitement de la pénalité alpha E ; si alpha=0 et reste du coût constant, le rendement croît vers une limite, pas d'optimum fini. Ce n'est donc pas une déduction de Kramers et Landauer seuls. Proesmans et al. 2020 https://doi.org/10.1103/PhysRevE.102.032105 donne des coûts minimaux sous contrôle du potentiel et conditions précises, pas cette pénalité arbitraire.

Contre-exemple minimal de séparation mémoire/dissipation : deux états de même énergie, transitions thermiques symétriques de taux r, au départ équiprobables ; la distribution reste uniforme et le flux net et la production d'entropie marginale stationnaire sont nuls dans ce modèle, tandis que l'information sur l'état initial décroît avec r et t. À t=1, r=.001,.1,1 : I=.988602,.561415,.013253 bits. Ce bilan ne comprend pas le coût de préparation, de mesure, ni les corrélations avec un registre joint. La perte de corrélation ne doit pas être interprétée comme absence de tout coût physique. Ce cas montre l'insuffisance de la dissipation marginale comme mesure d'une mémoire. Une sollicitation sous seuil peut aussi changer temporairement une réponse (relaxation), donc pas de iff général seuil/réponse. Shohat/Lahini 2023, https://doi.org/10.1103/PhysRevLett.130.048202, constitue un phénomène matériel établi de lecture par dissipation lors du franchissement du maximum. Poursuivre séparation information de lecture / transformation durable / bilan, en utilisant données matérielles et protocoles définis, notamment conservation des autres mémoires. Pas d'expérience matérielle faite.

## SD-P02 — Composition : le gain de précision ne se réduit pas au nombre
Pour courants indépendants de moyennes m_i et variances v_i>0, précision de leur somme (sum m_i)^2/sum v_i <= sum(m_i²/v_i), par Cauchy-Schwarz, égalité si m_i/v_i constant. Meta avait affirmé l'additivité sans cette hypothèse. Exemple deux courants de moyennes 1,3 avec variances 1,1 : somme des précisions 10, précision du courant agrégé 8. Si covariance -0.5 ou +0.5, précision agrégée 16 ou 5.3333, mêmes marginales ; valeurs calculées. C'est une identité statistique et non une loi de gain par organisation, la réalisation physique des corrélations doit être évaluée à bilan commun. Une coordination peut améliorer ou dégrader une réponse ; diversité des seuils ne suffit pas à démontrer la robustesse ni une croissance universelle en log N. Conserver P02 : rechercher les conditions où les interactions produisent des possibilités effectivement nouvelles (ou déplacent les dépendances), et non seulement une variance modifiée. Ne pas imposer un pont vers P04.

## Décision et portée
Les quatre pistes restent actives. Les résultats présents sont des tests et déductions de clarification, non quatre découvertes. En particulier P04 : inversion liée à un contrat terminal plus fort, distinction propagation/sélectivité et asymptote à court terme. P01 : spectre insuffisant ; P03 : optimum de mémoire dépend d'une loi de coût non établie ; P02 : composition non additive. Les propositions non retenues à ce stade restent en réserve (non-réciprocité, seuils, temps de restructuration, prétentions topologiques, géométrie thermodynamique) et peuvent être réouvertes si une relation substantielle se dégage. Les déclarations de renoncement à une grandeur universelle chez certains agents ne démontrent pas l'impossibilité d'une grandeur nouvelle. Pas de forçage inverse non plus.

Monde avant/après/sans : les résultats classiques demeurent vrais. Cet audit corrige des interprétations et réduit le risque de poursuivre des artefacts ; il ne démontre pas encore une relation fondamentale internationalement originale. Il reste à trouver une relation entre capacité de structurer sa dynamique et grandeurs physiques à l'intérieur d'une classe de mécanismes, capable de prédire davantage qu'une description spécialisée connue, ou de la simplifier substantiellement.

## Reproduction
Python, mpmath 1.3.0, scipy 1.17.0, numpy. Script effectivement exécuté pour les calculs P04 et P03 :
```python
import mpmath as m
import scipy.optimize as so
import numpy as np
m.mp.dps=60
n=6
def calc(edges,T):
    A=-m.mpf('0.2')*m.eye(n)
    for i,j,k in edges:
        A[i,i]-=k;A[j,j]-=k;A[i,j]+=k;A[j,i]+=k
    lam,V=m.eigsy(A)
    G=m.matrix(n)
    for i in range(n):
        for j in range(n):
            z=lam[i]+lam[j]
            G[i,j]=V[0,i]*V[0,j]*m.expm1(z*T)/z
    W=V*G*V.T
    return W, W**-1
chain=[(i,i+1,m.mpf(1)) for i in range(5)]
for T in [m.mpf('0.5'),1,2,4,8]:
    W0,Q0=calc(chain,T);W1,Q1=calc(chain+[(0,4,m.mpf('1.5'))],T)
    print('T',T,'full gain4',float(Q0[4,4]/Q1[4,4]),'penalty2',float(Q1[2,2]/Q0[2,2]),'full gain5',float(Q0[5,5]/Q1[5,5]),'target-only gain4',float(W1[4,4]/W0[4,4]),'values4',float(Q0[4,4]),float(Q1[4,4]))
f=lambda t: float(calc(chain,m.mpf(t))[1][4,4]/calc(chain+[(0,4,m.mpf('1.5'))],m.mpf(t))[1][4,4]-1)
print('crossover',so.brentq(f,.5,1))
P=np.array([[.85,.25],[.15,.75]])
q=np.array([.8,.2])
def kl(a,b):return np.sum(a*np.log(a/b))
for p in [.7,.5,.3,.1,.05]:
    v=np.array([p,1-p]);mc=kl(v,q)-kl(P@v,P@q)
    print('mismatch',p,mc,1.5/mc)
for tr in [10,100,1000,10000]:
    def eta(e):
        z=-np.expm1(-2*tr*np.exp(-e))/2
        I=1+(z*np.log(z)+(1-z)*np.log1p(-z))/np.log(2)
        return I/(np.log(2)+2+.25*e)
    opt=so.minimize_scalar(lambda x:-eta(x),bounds=(0,40),method='bounded')
    print('memory',tr,opt.x,-opt.fun)
print('TUR crossing',so.brentq(lambda f:f*np.tanh(f/2)-2,2,4))

```
Contrôles additionnels P01 P02 P03 :
```python
import numpy as np
from scipy.linalg import expm
from scipy.special import xlogy
A=np.diag([-1.,-4.]); R=np.array([[1.,-1.],[1.,1.]])/np.sqrt(2)
M=R@A@R.T; z=np.array([1.,0.])
print(np.linalg.eigvalsh(A),np.linalg.eigvalsh(M),z@expm(A)@z,z@expm(M)@z)
for rate in [.001,.1,1]:
    p=(1-np.exp(-2*rate))/2
    print(rate,1+(xlogy(p,p)+xlogy(1-p,1-p))/np.log(2))
for c in [-.5,0,.5]: print(c,16/(2+2*c),10)
```
Limites : aucun banc expérimental ni mesure de consommation réelle ; les études externes citées ont été consultées au niveau des résumés et résultats accessibles, pas d'audit international exhaustif. Aucune modification de la formule historique ni fusion des pistes.
