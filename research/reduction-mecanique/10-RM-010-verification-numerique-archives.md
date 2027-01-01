# RM-010 — Vérification numérique sur données archivées (2027-01-01)
Direction scientifique : Ir Gilbert BEMWIZ.
Suite de RM-009. Exécution de post-traitement des CSV existants, sans nouvelle simulation ni réajustement.

## Provenance et contrat
Dépôt maître AgencityLab, branche research/dynamiques-informationnelles, commit 243e749bd65348aef2463f1a20d203769e44af6d.
Racine : research/systems-hybrids/dynamiques-informationnelles/.
- campagne-002/resultats/configuration.json : m=12 kg, g=9,81 m/s², gravité locale sur relief, pas de masse centrale radiale.
- post-traitement-agencite/vectoriel/stabilisation/README.md : m=12 kg, Pc=6 W, position vectorielle et cadence de chaque trajectoire. b est le descripteur vectoriel historique, non le nouvel état (q,qdot) RM-002. Un nat est un comptage sans dimension physique.
- post-traitement-agencite/vectoriel/stabilisation/comparaison.csv : 72 trajectoires, 191424 observations complètes sous-jacentes ; seules les moyennes et maxima de module (144 nombres) ont été relus dans ce CSV.
- post-traitement-agencite/vectoriel/analyse-realisabilite-couts-transformations-06/complement-qualification-01/realisability/resultats/scenarios.csv : 702 lignes (351 configurations distinctes masse/amplitude/période/pas, chaque configuration répétée pour deux résolutions de mesure), masses 1,12,48 kg ; b_re,b_im,b_abs.
- post-traitement-agencite/vectoriel/analyse-structures-mixtes-05/bounds/same_K_opposite_sign.csv : 106 paires intra-trajectoire sélectionnées en raison de projections de signes opposés. Rapport bounds/RAPPORT.md précise la masse 12 kg et la convention b. 105 Kdelta_J exactement nuls, une paire avec écart numérique non nul. Plus/minus re,im sont composantes du b archivé; q est un autre descripteur et n'est pas substitué à b.
Constantes : G=6.67430e-11 SI, c=299792458 m/s, hbar=1.054571817e-34 J s.

## Exécution
Calcul IEEE float64 des deux membres séparément en JS : L=(G/c^5)b, R=(Gm²/(hbar c))*(hbar/(m²c^4)*b). Calcul composante par composante ; résidu relatif |L-R|/max(|L|,|R|), zéro si deux membres nuls. Valeurs de modules en W·nat ; pas d'inférence d'une consommation matérielle. Pour m=12 : alpha=303998437921149000, G/c^5=2.756145933363686e-53, hbar/(m²c^4)=9.066316104158978e-71.

| Test | Nombre | Résidu relatif maximal |
|---|---:|---:|
| Modules moyens et maximaux robots | 144 | 2.2184597517465544e-16 |
| Différences signées de modules moyens, paires entre robots au sein de chaque expérience | 180 (144 non nulles) | 3.033942402150943e-16 |
| b complexe, oscillateurs | 702 | 2.2850739798544485e-16 |
| module b oscillateurs | 702 | 2.97389768412734e-16 |
| Delta b complexe, paires archivées | 106 | 2.1872717589183378e-16 |
| module Delta b, paires archivées | 106 | 2.6437854477043214e-16 |

Ces égalités sont des identités algébriques, non des lois empiriquement discriminantes. Le nombre d'observations sous-jacentes n'est pas le nombre de tests exécutés. Les lignes ne sont pas statistiquement indépendantes. Les 106 paires sont sélectionnées, pas un échantillon aléatoire.

### Résultats robots campagne 002
| Graine | Robot | Module moyen | hbar abs(b)/(m²c^4) | G abs(b)/c^5 |
|---|---|---:|---:|---:|
| graine_1901 | Erratique | 0.7868387047760659 | 7.133728420486838e-71 | 2.168642296381704e-53 |
| graine_1901 | Explorer | 0.8177715737677608 | 7.414175588774081e-71 | 2.2538977974604356e-53 |
| graine_1901 | JERPAT-9 | 1.1124056343043525 | 1.0085421116650734e-70 | 3.065952265238793e-53 |
| graine_1901 | Long | 0.8477092748541524 | 7.685600250255131e-71 | 2.3364104705639515e-53 |
| graine_1901 | Safe | 0.46262762860465445 | 4.194328319447258e-71 | 1.2750692572404041e-53 |
| graine_1901 | Short | 0.8477092748541524 | 7.685600250255131e-71 | 2.3364104705639515e-53 |
| graine_901 | Erratique | 0.8188721088970776 | 7.424153388140198e-71 | 2.256931032881626e-53 |
| graine_901 | Explorer | 0.8253920892748434 | 7.483265591237937e-71 | 2.2749010502854163e-53 |
| graine_901 | JERPAT-9 | 1.077662921918883 | 9.770432703848188e-71 | 2.9701962797835566e-53 |
| graine_901 | Long | 0.7876912093505943 | 7.141457496439754e-71 | 2.1709919233979646e-53 |
| graine_901 | Safe | 0.45852395680938696 | 4.15712313376364e-71 | 1.2637589389100182e-53 |
| graine_901 | Short | 0.7876912093505943 | 7.141457496439754e-71 | 2.1709919233979646e-53 |

Short-Long ont des moyennes identiques 12/12; 144/180 paires ont des moyennes différentes. Ce dernier nombre n'est pas une preuve de différence complexe instantanée. Moyennes pondérées des modules stables 001=0.4525776081507625, 002=0.8025746322302096. 
Exemple Erratique, graine 1901 : K=8.702278006773128 J aux deux instants. Ordre chronologique 798,5 puis 803 s. b1=0.029176577937830215-0.003262018692279291i, b2=-0.010546895614474966-0.008543910025515992i. Delta b=-0.03972347355230518-0.005281891333236701i; |Delta b|=0.04007309230789172; delta de module=-0.015785028437639233; Gb variation/c^5=(-1.0948369009026587e-54,-1.4557663318569231e-55). L'égalité K1=K2 n'impose pas b1=b2. Témoins choisis pour signes opposés, pas une généralisation inductive.
Oscillateur à période 2 s, amplitude 1 m, dt=.1 s : b=0.252873476478678+2.6570210940903816i pour 1,12,48 kg (Pc fixé, trajectoire prescrite). La relation dimensionnelle ne contraint donc pas b à varier avec la masse. Attention : calibration conventionnelle et modèle idéal.

## Contrainte gravitationnelle RM-009
R v²/(G Mstar)+(R/r)^4 <= [(e+sqrt(2))*exp(2 R^(5/2)|b|/(m(G Mstar)^(3/2)))-e]^2 (et forme forte avec terme mixte positif).
Domaine : mouvement radial autour d'une masse centrale fixe, r>0, b non nul, descripteur RM-002 avec calibration Pc=m(G Mstar)^(3/2)/(2R^(5/2)), tau=sqrt(R³/(G Mstar)).
Bilan : 0 ligne éligible identifiée dans les sources analysées. Ni les robots terrestres commandés sur routes, ni les oscillateurs harmoniques ne répondent à ce contrat. Le b historique position vectorielle n'est pas le b RM-002. Ne pas substituer arbitrairement g à GMstar/r² ni une force moteur à la gravitation. La borne n'est ni confirmée ni réfutée numériquement sur ces données. Une relation dérivée de la définition ne devient pas une loi indépendante par vérification.

## Reproduction minimale (Python, bibliothèque standard)
Télécharger les trois CSV aux chemins figés ci-dessus. Dans leur dossier respectif, puis appeler les fonctions avec les chemins locaux. 
```python
import csv, math, itertools
G,c,h = 6.67430e-11,299792458,1.054571817e-34
def read(p):
    with open(p,newline='') as f: return list(csv.DictReader(f))
def err(m,b):
    L = (G/c**5)*b
    R = (G*m*m/(h*c))*((h/(m*m*c**4))*b)
    return abs(L-R)/max(abs(L),abs(R)) if L or R else 0
def modules(p):
    rows=read(p)
    print(len(rows),sum(int(x['complete_rows']) for x in rows))
    print(max(err(12,float(x[k])) for x in rows for k in ('mean_abs_b','max_abs_b')))
    groups={}
    for x in rows: groups.setdefault((x['campagne'],x['experience']),[]).append(float(x['mean_abs_b']))
    delta=[b-a for g in groups.values() for a,b in itertools.combinations(g,2)]
    print(len(delta),sum(d!=0 for d in delta),max(map(lambda d:err(12,d),delta)))
def oscillateurs(p):
    rows=read(p)
    print(len(rows),max(err(float(x['mass_kg']),complex(float(x['b_re']),float(x['b_im']))) for x in rows))
    print(max(err(float(x['mass_kg']),float(x['b_abs'])) for x in rows))
def variations(p):
    rows=read(p)
    d=[complex(float(x['plus_re']),float(x['plus_im']))-complex(float(x['minus_re']),float(x['minus_im'])) for x in rows]
    print(len(d),max(err(12,v) for v in d),max(err(12,abs(v)) for v in d))
```
Le pseudocode Python de reproduction reprend les calculs JS effectivement exécutés; de très faibles différences d'arrondi sont possibles. Il n'a pas été exécuté séparément. 
## Décision
Identités : conserver comme normalisations sans prétention de loi nouvelle. Contre-exemples empiriques archivés : conserver la non-unicité du module selon la masse et la non-unicité de b selon K, dans ce modèle. Gravitation : suspendre verdict numérique jusqu'aux données radialement compatibles et recalcul du bon descripteur. Ni preuve d'originalité ni expérience matérielle. Main inchangée.
