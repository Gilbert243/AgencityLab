# Campagne physique 003 — chariot électrothermomécanique

**Direction scientifique :** Ir Gilbert BEMWIZ  
**Date :** 31 décembre 2026  
**Statut :** simulation classique exécutée, données et figures reproductibles. Aucune mesure matérielle ni calcul d'agencité.

Cette campagne enrichit le [banc C1–C2–C3 v0.1](../README.md) et reprend les caractéristiques des robots des [campagnes 001–002](https://github.com/Gilbert243/AgencityLab/tree/research/dynamiques-informationnelles/research/systems-hybrids/dynamiques-informationnelles). Les nouvelles consignes et les petits changements de programmes donnent une évolution riche, intelligible, sans changer la constitution du chariot. Les équations ne contiennent aucune grandeur agentique. Le modèle est explicable au tableau et constitue un support d'expériences ultérieures ; il ne vise pas encore une loi originale.

## 1. Le système

Un chariot de masse totale 12 kg sur un rail horizontal, deux moteurs CC identiques, un bloc thermique rigide représenté par un solide équivalent, une résistance de chauffage et un condensateur de service. Un bus extérieur de 12 V fournit simultanément les trois branches, avec une limite de puissance positive de 40 W. La source peut absorber une restitution moteur, comptée séparément. Il n'y a ni métabolisme, ni réaction chimique, ni batterie électrochimique interne dans ce premier système. Le modèle ne compte pas la consommation effective du processeur, des capteurs et des convertisseurs idéalisés. Les programmes sont des règles déterministes et discrètes.

```mermaid
flowchart TD
  B["Source 12 V, 40 W"] --> A["Répartiteur de puissance"]
  A --> M["Deux moteurs CC"]
  A --> H["Chauffage"]
  A --> C["Condensateur"]
  M --> X["Chariot (position, vitesse)"]
  M --> T["Corps thermique (U, V, n)"]
  H --> T
  C --> L["Charge électrique extérieure"]
  C --> T
  T -->|Résistance moteur| M
  X --> P["Programme de commande"]
  T --> P
  C --> P
  P --> A
```

Les grandeurs calculées couvrent trois phénomènes physiques indépendamment des descriptions de programme. La frontière contient chariot, roues, moteurs, chauffage, corps thermique équivalent et condensateur. Le rail, les perturbations, la source et la charge électrique sont extérieurs. Le volume et la quantité de matière ci-dessous sont ceux du corps thermique modélisé, pas ceux de l'intégralité du chariot.

### Valeurs communes

| Quantité | Valeur |
|---|---:|
| Masse totale du chariot | 12 kg |
| Masse inertielle avec roues | 13,2 kg |
| Rayon, inertie d'une roue | 0,1 m ; 0,006 kg·m² |
| Résistance moteur à 293,15 K | 1,2 Ω |
| Inductance par moteur | 0,05 H |
| Constante moteur | 0,18 N·m/A |
| Frottement visqueux | 1,1 N·s/m |
| Capacité thermique du corps équivalent | 180 J/K |
| Conductance thermique vers l'ambiance | 1,5 W/K |
| Ambiance | 293,15 K |
| Condensateur et résistance de charge série | 10 F ; 0,5 Ω |
| Bus et plafond de puissance positive | 12 V ; 40 W |
| Période de commande | 0,1 s |

Les valeurs sont des paramètres de simulation, pas des caractéristiques certifiées d'un robot réel. Les paramètres historiques ont été repris lorsqu'ils convenaient ; les autres sont des valeurs explicites du banc. Le rail est assez long dans le modèle pour ne pas imposer de butée. Le chariot est guidé sans glissement ; pas de collisions, rotation de lacet, adhérence limite ou endommagement.

## 2. Mécanique

La position est un seul vecteur **q=(x,0,0)** et la vitesse sa dérivée **(v,0,0)** ; les colonnes des trois coordonnées décrivent le même observable. La rotation des roues est déduite de x/r. Avec mₑ = m + 2Jroue/r² :

$$\dot x=v,\qquad m_e\dot v=2ki/r+F_{ext}-cv.$$

On conserve séparément la quantité de mouvement de translation du chariot mv, la quantité de mouvement généralisée mₑv, l'énergie cinétique de translation et celle des roues. La force nette généralisée est mₑdv/dt, la puissance mécanique des moteurs Fmotor v, le travail est intégré par le solveur. Ne pas traiter mₑv comme la quantité de mouvement linéaire totale du chariot.

![Mécanique](resultats/02_mecanique.svg)

## 3. Thermodynamique

Le bloc isotherme équivalent représente le stockage thermique du montage. Il est fermé, rigide, non réactif, à capacité constante. On adopte, uniquement pour matérialiser le volume et la quantité de matière dans ce modèle, un équivalent aluminium de capacité massique 900 J/(kg·K), masse volumique 2700 kg/m³, masse molaire 0,0269815385 kg/mol. Sa masse vaut 0,2 kg et fait partie des 12 kg (aucune addition).

$$U-U_{ref}=C_{th}(T-T_{ref}),\quad V=7,4074\times 10^{-5}\ \mathrm{m^3},\quad n=7,41248\ \mathrm{mol}.$$

Tref = 293,15 K. U est une énergie interne relative ; l'origine absolue est sans effet sur les bilans. V et n sont constants parce que le système est fermé et rigide. Un corps solide à volume constant ne requiert pas ici une équation des gaz parfaits. La pression et l'enthalpie ne sont pas calculées arbitrairement : aucune loi de pression mécanique du corps n'est incluse. La variation d'entropie du corps est

$$S-S_{ref}=C_{th}\ln(T/T_{ref}).$$

Le bilan est

$$C_{th}\dot T=2R(T)i^2+R_c I_c^2+P_h+\dot Q_{ext}-G(T-T_a).$$

Les pertes Joule moteur et branche électrique réchauffent le corps, le chauffage apporte une puissance réglable, l'ambiance retire ou apporte de la chaleur. Une perturbation extérieure de chaleur est imposée comme un flux ; son dispositif physique et son coût ne sont pas intégralement modélisés.

La production d'entropie due à la conversion Joule/chauffage est enregistrée sous l'hypothèse d'une dissipation à T, et la production due à l'échange conductif avec l'ambiance vaut G(T−Ta)(1/Ta−1/T). Le total d'entropie produite par l'ensemble chariot-environnement est **non calculé** : il manquerait notamment le dispositif externe imposant le flux de chaleur ainsi que les températures de certaines dissipations. Les cumuls partiels sont séparés de l'entropie d'état.

![Thermodynamique](resultats/03_thermodynamique.svg)

## 4. Électromagnétisme

Les deux moteurs partagent un courant identique i. La tension aux bornes d'un moteur est commandée :

$$L\dot i=V_m-R(T)i-kv/r,\quad R(T)=R_0[1+\alpha_R(T-T_a)].$$

La valeur illustrative alpha_R = 0,0039 K⁻¹ doit être calibrée sur un vrai moteur. L'énergie magnétique totale des deux bobinages vaut Li². Le flux lié par moteur est Li, grandeur de circuit, distincte de l'induction locale.

Le condensateur de service est un modèle de stockage idéal :

$$Q_c=C_e V_c,\quad C_e\dot V_c=I_c-G_{load}V_c,\quad E_{cap}=\frac12 C_e V_c^2.$$

Il ne peut être rechargé que dans le sens positif ; sa décharge provient de la charge extérieure. Ainsi une baisse de consigne n'implique pas une décharge instantanée en l'absence de charge. Cette limite matérielle est volontairement conservée. Aucun champ interne de condensateur de 10 F ou de moteur n'est inventé par une géométrie irréaliste.

Pour observer aussi les champs **E et B**, on définit deux points de mesure sur des segments coaxiaux idéaux de connexion, en régime quasi-statique, de rayons intérieur rᵢ=1 mm, extérieur rₑ=4 mm et point r=2 mm. Dans le repère local radial/azimutal/axial :

$$\mathbf E=(V/[r\ln(r_e/r_i)],0,0),\qquad
\mathbf B=(0,\mu_0 I/[2\pi r],0).$$

Le premier point utilise la tension et le courant d'un moteur, le second la tension du condensateur et le courant de sa charge. La tension est entre les conducteurs et le signe du courant fixe l'orientation azimutale. Les valeurs sont des champs locaux calculés dans une géométrie spécifiée, pas une cartographie de tous les champs du robot. Les composants transverses nuls sont ceux du modèle idéal ; les longueurs des sondes sont supposées négligeables pour leur stockage énergétique et leur retard. Ces mesures sont déductibles de V et I et ne sont pas des degrés de liberté supplémentaires.

![Électromagnétisme](resultats/04_electromagnetisme.svg)

## 5. Les commandes et les programmes internes

Chaque programme reçoit les mêmes consignes et les mêmes états disponibles. Il conserve les mêmes matériaux et actionneurs. Le calculateur met ses demandes à jour toutes les 100 ms ; elles restent constantes entre ces instants. Le répartiteur électronique applique en permanence le budget de puissance et les contraintes de tension.

```text
Toutes les 0,1 s :
  lire x, v, i, T, Vc ; lire les trois consignes
  F_dem = Kp (x_cible - x) - Kd v
  i_cible = limiter(F_dem / (2k/r))
  V_moteur_dem = limiter(kv/r + R(T) i_cible)
  P_chauffage_dem = limiter(G(T_cible-Ta) + Kt(T_cible-T))
  I_charge_dem = limiter(Kv (V_cible-Vc), minimum=0)
  appliquer la règle de répartition du programme
Entre les instants de commande :
  respecter la limite de puissance du bus et intégrer les lois physiques
```

Témoin open : tension moteur nulle (freinage passif par le circuit), chauffage constant 15 W et aucune recharge. Ce témoin a toujours des interactions physiques. Les autres programmes ont les mêmes régulations PD/proportionnelles, la seule différence étant leur règle de répartition lorsque le budget est dépassé ou un gain thermique.

| Programme | Particularité |
|---|---|
| open | Commandes fixes |
| balanced | Répartition proportionnelle aux demandes |
| mechanical_first | Priorité aux deux moteurs, reste partagé proportionnellement |
| thermal_first | Priorité au chauffage |
| electrical_first | Priorité à la recharge |
| balanced_gain | Même programme que balanced, gain thermique 11 au lieu de 10 W/K |

La puissance demandée dépend de la tension et du courant courants. Les demandes de puissance positive satisfont le bilan suivant, en watts.

$$\max(0,2V_mi)+P_h+(V_c+R_cI_c)I_c\leq40.$$ Les CSV enregistrent consignes, effort et courant souhaités, demandes et commandes effectivement appliquées, branche d'allocation, saturation et numéro d'itération. La régénération est restituée. Le numéro d'itération est un événement de programme, pas un comptage d'instructions CPU. Aucune intelligence artificielle ni métrique de cognition n'est supposée.

![Commandes et puissances](resultats/05_commandes_puissances.svg)

## 6. L'expérience, 420 secondes

Tous commencent au repos à x=v=i=0, T=303,15 K, Vc=6 V. Le chauffage de 15 W compense exactement le flux vers l'ambiance, la source fournit 15 W, le condensateur contient 180 J et 60 C. Les états de tous les programmes sont identiques sur les 30 premières secondes. Les consignes et perturbations utilisent des rampes cosinus déterministes ; les amplitudes et instants exacts sont dans la fonction environment du script.

| Temps | Phénomène |
|---|---|
| 0–30 s | Repos et régime thermique stationnaire |
| 30–90 s | Consigne de position +1,2 m puis −0,8 m |
| 90–150 s | Consigne de température +1,5 K |
| 150–210 s | Consigne électrique +0,6 V puis charge résistive |
| 210–270 s | Perturbations de force, flux thermique et charge, de signes et moments distincts |
| 270–330 s | Consignes et perturbations simultanées, concurrence énergétique |
| 330–420 s | Récupération, avec une courte sollicitation électrique de service |

![États physiques](resultats/01_etats.svg)

### Exemple calculable à la main

À t=0, T=303,15 K donne U−Uref=1800 J, et G(T−Ta)=15 W. Les moteurs immobiles ont une puissance mécanique et électrique nulle ; la recharge et la charge externe sont nulles. Le condensateur de 10 F à 6 V porte 60 C et stocke 180 J. Le champ radial idéal dans sa sonde de charge vaut environ 2164 V/m, le champ azimutal est nul. Tous ces chiffres se retrouvent à la première ligne du CSV. Le tableau exemples_tableau.csv donne dix instants par programme.

## 7. Résultats effectivement obtenus

Intégration RK4 à 0,02 s, deuxième intégration au demi-pas 0,01 s avec les mêmes instants de commande ; sortie toutes les 0,1 s. Six séries de 4201 observations, 25 206 lignes et 101 colonnes. Les six CSV comprimés sont les données simulées complètes à cette cadence. Les graphiques lisent exclusivement ces données et la synthèse provient du manifeste.

Écarts maximaux aux consignes sur la phase conjointe 270–330 s :

| Programme | Position (m) | Température (K) | Tension (V) | Énergie positive de source, toute expérience (J) |
|---|---:|---:|---:|---:|
| open | 72,273 | 2,258 | 5,644 | 6300,0 |
| balanced | 10,968 | 0,839 | 1,388 | 7935,2 |
| mechanical_first | 0,669 | 0,948 | 2,058 | 7979,4 |
| thermal_first | 23,470 | 1,254 | 1,561 | 7871,0 |
| electrical_first | 15,168 | 0,886 | 0,835 | 7945,9 |
| balanced_gain | 11,175 | 0,813 | 1,390 | 7934,0 |

Le témoin dérive sur le rail sans correction de position : son déplacement n'est pas un défaut de conservation d'énergie. Le plafond commun engendre des compromis ; dans ce modèle, une priorité au chauffage ne donne pas le meilleur suivi de température, notamment parce que le moteur constitue aussi une source de chaleur. La modification de 10 % d'un seul gain change les dynamiques. Ces observations sont explicables par les lois et programmes explicités ; elles ne démontrent pas un principe nouveau. Les énergies sont des coûts de simulation physique, sans consommation de processeur ou de convertisseur réel ; les services obtenus ne sont pas équivalents, donc ne pas conclure à une efficacité globale relative à partir de leur seule consommation.

### Qualification

- État stationnaire commun à tous avant la première commande : égalité numérique exacte.
- Respect du plafond de puissance positive dans les six séries (tolérance d'arrondi).
- Bilan instantané, bilan intégré, finitude des états, limites de tension et courant vérifiées.
- Résidu énergétique absolu maximal inférieur à 0,002 J pour les trajectoires principales.
- Écart maximal pas/demi-pas sur les cinq états : inférieur à 0,014 A pour le courant (variante de gain, maximum ponctuel), les autres grandeurs présentent des écarts beaucoup plus faibles. Consulter le manifeste pour chaque état et programme. La cadence 0,1 s est trop grossière pour toutes les évolutions électriques dont la constante inductive est de l'ordre de 0,04 s ; un essai à résolution plus fine est indispensable pour des dérivées électriques fiables.
- Les traces de très faible amplitude en fin de relaxation sont des valeurs numériques, pas des mesures de signaux physiques à précision arbitraire. Les domaines d'incertitude instrumentale et les tests de robustesse métrologique restent à définir.
- Le code ne contient pas de loi agentique. Aucun calcul ni résultat relatif à cette grandeur n'est produit ici.

## 8. Données, programmes et reproduction

Dans ce dossier :

- campagne_physique.py : simulation, six programmes, génération des CSV, manifeste, tableaux et figures ; réutilise ../banc_hybride.py (paramètres et répartiteur).
- resultats/*.csv.gz : six séries complètes de 101 colonnes à 0,1 s. Les colonnes sans ambiguïté sont décrites par domaines ci-dessus et leurs unités SI figurent dans les noms.
- resultats/manifest.json : paramètres, résultats, convergence, SHA256 des CSV, environnement.
- resultats/synthese.csv : comparaison globale ; resultats/exemples_tableau.csv : instantanés pour lecture et calcul à la main.
- resultats/*.svg : les cinq figures.

Python 3.10+, NumPy et Matplotlib (versions effectivement utilisées consignées dans le manifeste et requirements.txt). Depuis ce dossier :

```bash
python -m pip install -r requirements.txt
python campagne_physique.py --out resultats
python campagne_physique.py --out resultats --figures-only
```

Pour une résolution temporelle plus fine, sans modifier les programmes ni leurs 100 ms de période :

```bash
python campagne_physique.py --dt .005 --observation .01 --out resultats_fins
```

La dernière commande décrit une possibilité reproductible, pas une exécution réalisée dans cette campagne. Le pas et la cadence doivent diviser exactement la durée et les périodes pertinentes. Les CSV sont au format gzip déterministe et ne sont pas arrondis. Les scripts et données historiques demeurent inchangés. Le dictionnaire des 101 colonnes figure dans dictionnaire.csv.

### Références physiques

- [Banc v0.1](../README.md) : lois, bilan et qualification de base.
- MIT OpenCourseWare, 6.641, Electrodynamic Fields, chapitre 13, problème 13.1.4, [champs coaxiaux](https://ocw.mit.edu/courses/6-641-electromagnetic-fields-forces-and-motion-spring-2005/ce8c13c06a34b5c78207bd0c1764f236_13.pdf#page=41).
- MIT OpenCourseWare, Thermodynamics and Climate Change, section 4.4, [entropie d'un solide incompressible](https://ocw.mit.edu/courses/res-2-008-thermodynamics-and-climate-change-summer-2020/mitres-2-008su22_book_new.pdf#page=121) (équations 4.64–4.69).

Les équations utilisées sont classiques. Cette campagne est une infrastructure scientifique descriptive et numérique. Elle pourra servir aux études ultérieures de propriétés de la structuration dynamique, en maintenant les données physiques indépendantes des hypothèses qui seront testées.
