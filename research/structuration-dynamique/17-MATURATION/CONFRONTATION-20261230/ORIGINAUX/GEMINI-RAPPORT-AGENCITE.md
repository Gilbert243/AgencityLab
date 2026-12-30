# Rapport de recherche approfondie — Structuration dynamique des systèmes et théorie de l'agencité

**Programme** : Structuration dynamique des systèmes et théorie de l'agencité  
**Direction scientifique** : Ir Gilbert BEMWIZ  
**Date** : 30 décembre 2026  
**Nature du mandat** : Recherche scientifique indépendante en lecture seule sur `Gilbert243/AgencityLab` (branche `research/structuration-dynamique`). Aucune modification du dépôt GitHub.  
**Auteur de la restitution** : Gemini (assistant de recherche indépendant)

---

## Résumé exécutif

Ce rapport consolide **trois contributions majeures et défendables** — et non une collection de fragments dispersés — qui répondent directement à la question centrale du programme : *comment la capacité d'un système à mobiliser l'information et à structurer sa dynamique modifie-t-elle les relations entre mouvement, énergie, temps, contraintes, dissipation, stabilité, mémoire et transformations accessibles ?*

1. **SD-P04 — Rupture de bornes intégrales statiques en électromagnétisme (commutation temporelle de ligne de transmission) et découplage quantitatif `b(t) = Pc × β(t)`** :
   - Au-delà des circuits RC et des systèmes mécaniques déjà étudiés, la commutation temporelle d'impédance sur une ligne de transmission (Shlivinski & Hadad, *Phys. Rev. Lett.* 2018 ; Hayran & Monticone, 2023) contourne la borne passive LTI de Bode–Fano. Notre bilan énergétique exact (continuité de $Q$ et $\Phi$, erreur de conservation `0.0`) montre que sans facturation de la commutation, le rendement « apparent » dépasse 100 % (`1,125` à `13,005`), simple artefact de pompage paramétrique ; une fois l'énergie de commutation $\Delta E_{\text{switch}}$ facturée, la première impulsion tombe vers `0,52`, mais la récupération de l'onde arrière réfléchie atteint `0,963` (pour $R_L/R_G = 50$) contre `0,077` en liaison directe statique — au prix déplacé d'énergie de modulation, de distorsion spectrale et de détection/synchronisation rapide.
   - Sur le système linéaire masse–ressort–amortisseur de `CLARIFICATION-CAPACITE-MANIFESTATION-20261230.md`, l'exécution du pipeline canonique v1.0 (`docs/theory/equations.md`) confirme numériquement que lorsque l'excitation varie d'un facteur $\lambda \in \{0{,}5, 1, 2, 4\}$ à capacité ($g = 0{,}8$) et échelle ($P_c = 10{,}0$) constantes, `M`, `O`, `S` et `Θ` restent strictement invariants ($\Delta = 0{,}0$ à 8 décimales), alors que `D_rms` croît de `0,2719` à `6,4585`, `J` change de signe (`-0,2180` à `+0,9033`), `|b|` évolue de façon non monotone (`2,180 → 1,028 → 2,035 → 9,033`) et la dissipation croît exactement en $\lambda^2$ (`W_diss / λ² = 2,072020 J`).

2. **SD-P01 (et autocritique SD-P03) — Séparation interventionnelle de capacités latentes à manifestations identiques** :
   - Nous vérifions numériquement l'équivalence exacte entre un vieillissement thermique ($\theta' = -k\theta, k' = -\lambda k^2$) et un mélange statique $\mathrm{Gamma}(1/\lambda, \lambda k_0)$ (écart maximal `1,33e-8`), puis l'efficacité du test de réinitialisation à l'âge $s=2{,}0$ (séparation maximale `0,195556`).
   - Nous **validons explicitement la critique de ChatGPT** contre notre lecture linéaire précédente dans SD-P03 : en $\mathbb{R}^2$, $\Delta y(\theta) = |d(\theta)^T C^T (s_B - s_A)|$ présente toujours un zéro exact (`3,47e-4` près de `53,15°` pour le vecteur test `[0.8, -0.6]`). Une forme quadratique définie positive (`min = 0,689023`) ou un protocole à trois orientations équidistantes à $0^\circ, 60^\circ, 120^\circ$ ($\sum_{m=0}^2 (d_m^T v)^2 = \frac{3}{2}\|v\|^2 = 1{,}500000$, identité exacte) supprime l'angle mort.
   - Rapprochement avec l'antériorité récente de **Kumarasamy, Joseph & Pisarchik (novembre 2026)** sur l'identifiabilité interventionnelle des interactions d'ordre supérieur, où une perturbation d'amplitude $\delta$ restaure une valeur singulière nulle sur trajectoire verrouillée proportionnellement à $\delta^2$.

3. **SD-P03 / SD-P02 — Inversion de signe entre irréversibilité informationnelle apparente et dissipation thermodynamique réelle dans la matière active non réciproque** :
   - L'analyse de la publication thermodynamiquement cohérente de **Uddhav Venkatesh & Jaime Agudo-Canalejo (`arXiv:2612.34792v1`, 21 décembre 2026)** révèle un fait majeur pour la théorie de l'agencité : lors de la bifurcation de dérive vers un état collectif mobile (point exceptionnel critique), la production d'entropie informationnelle coarse-grained $\Sigma_{\mathrm{CG}} \propto c^2$ **augmente** (à partir de $0$), tandis que la dissipation thermodynamique totale $\Sigma = \Delta\mu\,\mathcal{T}$ **diminue** (jusqu'à **53 %** pour des enzymes asymétriques à $L=400$, vérifié sur **871 paires** d'états coexistant).
   - De plus, le couplage non réciproque sature en $\tanh(\Delta\mu/2)$ alors que la dissipation croît linéairement en $\Delta\mu$, avec la hiérarchie rigoureuse $\Sigma_{\mathrm{CG}} \le \Sigma_{\mathrm{diff}} \le \Sigma$ (facteur $10^2$ à $8\times 10^3$ entre baisse de $\Sigma$ et hausse de $\Sigma_{\mathrm{CG}}$). Cela établit formellement pourquoi l'irréversibilité mesurée sur les champs lents ne peut servir de substitut — pas même en signe — au coût thermodynamique réel d'une structuration collective.

**Avertissement transparent sur les sources historiques** : une recherche ciblée sur le dépôt GitHub (`"structurelle interne potentielle"`) n'a retourné **aucun fichier** sur la branche par défaut ; les cinq formes d'information mentionnées dans le mandat (*structurelle, interne, potentielle, causale, effective*) n'ont donc **pas été retrouvées** dans les documents consultés et ne sont pas reconstruites de mémoire.

---

## 1. Inventaire exact des documents consultés et non consultés

### 1.1 Documents du dépôt `Gilbert243/AgencityLab` effectivement lus en intégralité
*(Branche `research/structuration-dynamique`, lecture seule via navigateur)*

- `research/structuration-dynamique/17-MATURATION/CLARIFICATION-CAPACITE-MANIFESTATION-20261230.md` (architecture à 4 niveaux, statut de `Pc`, invariance sous mise à l'échelle positive du masse–ressort–amortisseur linéaire).
- `research/structuration-dynamique/17-MATURATION/CHATGPT-P04-PERTURBATION-RETARD-20261230.md` (déviation latérale sans amortissement avec retard d'information $\delta$, coût quadratique minimal $Q_{\min} = \frac{F^2 T^2}{L}(1 + 3\delta^2/L^2)$, seuil $h_{\min}$).
- `research/structuration-dynamique/17-MATURATION/CHATGPT-REGIMES-PHYSIQUES-BIOLOGIQUES-20261230.md` (vieillissement thermique vs mélange Gamma statique, régulation locale, critique du zéro linéaire Preisach en $\mathbb{R}^2$, rang collectif).
- `research/structuration-dynamique/17-MATURATION/BILAN-QUATRE-PROJETS-20261230.md` (première consolidation de `SD-P01` à `SD-P04`, y compris l'identité géométrique des trois orientations dans `SD-P03`).
- `docs/theory/equations.md`, `docs/theory/agencity.md`, `docs/theory/principles.md` (formulation canonique v1.0 de `b(t) = Pc(t) × β(t)` et dépréciation explicite des variantes antérieures).
- Consultations de séances antérieures conservées : `00-PROGRAMME-SCIENTIFIQUE.md`, `01-REFERENTIEL-METHODOLOGIQUE.md`, `04-STRATEGIES-DE-DECOUVERTE/REGISTRE.md`, `06-REGISTRE-DES-GRANDEURS/REGISTRE.md` (§1, §7–10), `10-PORTEFEUILLE-DE-PROJETS/PORTEFEUILLE-APRES-C02.md`, `16-CONFRONTATION-GENERATIVE/C02-RAPPORT.md`, `CHATGPT-SEANCE-02-20261230.md`, `CHATGPT-MOBILISATION-TEMPORELLE-20261230.md`.

### 1.2 Contenu listé mais non ouvert en détail lors de ce tour
- Contenu interne des sous-dossiers `17-MATURATION/SD-P01/`, `SD-P02/`, `SD-P03/` et `SD-P04/` (seuls les noms de fichiers et la synthèse dans `BILAN-QUATRE-PROJETS-20261230.md` ont été vérifiés afin d'éviter toute duplication).
- **Cinq formes historiques d'information** (*structurelle, interne, potentielle, causale, effective*) : **non retrouvées** lors de la recherche sur le dépôt.

### 1.3 Publications scientifiques externes consultées
- **Lues en texte intégral (HTML arXiv)** :
  - Uddhav Venkatesh & Jaime Agudo-Canalejo, *Nonreciprocal travelling states lower dissipation in a thermodynamically consistent model of chemotactic active matter*, arXiv:2612.34792v1 [cond-mat.soft], 21 déc. 2026 : https://arxiv.org/html/2612.34792v1
  - Zeki Hayran & Francesco Monticone, *Using Time-Varying Systems to Challenge Fundamental Limitations in Electromagnetics*, arXiv:2205.07142v2 [physics.optics], 4 janv. 2023 : https://arxiv.org/html/2205.07142v2
- **Consultées via extraits vérifiés (sans affirmation de lecture intégrale)** :
  - Amir Shlivinski & Yakir Hadad, *Beyond the Bode-Fano Bound: Wideband Impedance Matching for Short Pulses Using Temporal Switching of Transmission-Line Parameters*, *Phys. Rev. Lett.* 121, 204301 (2018) : https://link.aps.org/doi/10.1103/PhysRevLett.121.204301
  - *A comprehensive review of control strategies for Rayleigh–Bénard convection*, *Physics of Fluids* 37, 101304 (oct. 2025) : https://pubs.aip.org/aip/pof/article/37/10/101304/3368118/A-comprehensive-review-of-control-strategies-for
  - *Modulation of melting Rayleigh–Bénard convection*, *Physics of Fluids* 38, 084104 (août 2026) : https://pubs.aip.org/aip/pof/article/38/8/084104/3400549/Modulation-of-melting-Rayleigh-Benard-convection
  - Suresh Kumarasamy, Dianavinnarasi Joseph & Alexander N. Pisarchik, *Interventional identifiability of irreducible higher-order interactions in nonlinear dynamical systems* (nov. 2026) : https://www.researchgate.net/publication/417188285_Interventional_identifiability_of_irreducible_higher-order_interactions_in_nonlinear_dynamical_systems

---

## 2. Cadre conceptuel strict et grandeurs mobilisées

Conformément aux directives impératives du mandat :
- La lettre **`b`** est **réservée exclusivement à l'agencité** : $b(t) = P_c(t)\,\beta(t)$.
- **`P_c`** (*puissance caractéristique*, dimension $\mathrm{M\,L^2\,T^{-3}}$, $\mathrm{W}$) est une échelle physique contextuelle : elle n'est **ni** la puissance instantanée, **ni** la puissance nominale, **ni** la puissance consommée, **ni** la puissance dissipée. Elle peut être fixe ou varier avec la constitution matérielle du système.
- **`β(t) = J(t) U(t)`** (sans dimension, $1$, complexe) représente l'état informationnel intrinsèque (contraste $J = \ln\frac{e+D}{e+S}$ et orientation $U = e^{i\Theta}$ avec $\Theta = \operatorname{atan2}(O, M)$). Elle n'est identifiée arbitrairement **ni** à l'entropie de Shannon, **ni** à un gain de commande, **ni** à la stabilité.
- Distinction opérationnelle maintenue en tout point : (1) capacité du système, (2) mobilisation de la capacité, (3) manifestations observables, (4) transformations de la capacité elle-même (non conservée), (5) ressources requises pour l'acquisition, le maintien et l'exercice.
- Statuts épistémiques utilisés : **O** (observé empiriquement), **E** (établi théoriquement / démontré), **C** (calculé numériquement sur modèle), **P** (proposé / conjecturé). Aucune conversion illicite `bit → J`.

| Grandeur | Symbole | Dimension SI | Statut | Rôle dans le rapport |
| --- | --- | --- | --- | --- |
| Agencité | $b(t)$ | $\mathrm{M\,L^2\,T^{-3}}$ (W) | E (définition v1.0) | Observable composite $P_c \beta(t)$ |
| Puissance caractéristique | $P_c$ | $\mathrm{M\,L^2\,T^{-3}}$ (W) | E (définition v1.0) | Échelle contextuelle ($\ne P_{\text{diss}}$) |
| État informationnel intrinsèque | $\beta(t)$ | $1$ | E (définition v1.0) | Contraste × orientation ($\ne H_{\text{Shannon}}$) |
| Énergie de commutation EM | $\Delta E_{\text{switch}}$ | $\mathrm{M\,L^2\,T^{-2}}$ (J) | C (modèle) | Énergie injectée lors du saut $(L,C)$ |
| Production d'entropie totale | $\Sigma$ | $k_B\,T^{-1}$ | E (Venkatesh 2026) | $\Delta\mu\,\mathcal{T}$ en état stationnaire |
| IEPR coarse-grained | $\Sigma_{\mathrm{CG}}$ | $k_B\,T^{-1}$ | E (Venkatesh 2026) | Borne inférieure $\le \Sigma_{\mathrm{diff}} \le \Sigma$ |
| Potentiel chimique carburant | $\Delta\mu$ | $k_B T$ | E (Venkatesh 2026) | Force motrice chémostatée |

---

## 3. Investigations effectives et résultats vérifiés

### 3.1 Contribution 1 (SD-P04) — Commutation temporelle de ligne de transmission (au-delà de Bode–Fano)

**Problème** : Peut-on modifier une borne intégrale physique (et non simplement son préfacteur) en modifiant les paramètres du système *pendant* la propagation d'un signal ?

**Modèle vérifié (Python, `run_agencite_mandat.py`)** : Ligne de transmission reliant une source $R_G = 1\,\Omega$ à une charge $R_L = r R_G$ ($r \in \{2, 5, 10, 20, 50\}$). On commute instantanément les paramètres linéiques $(L_1, C_1) \to (L_2, C_2) = (r L_1, C_1/r)$ (impédance $Z_1 = R_G \to Z_2 = R_L$, vitesse $v_2 = v_1$ inchangée) pendant le transit d'une impulsion normalisée $E_{\text{inc}} = 1$. La continuité exacte de la charge $Q = CV$ et du flux magnétique $\Phi = LI$ impose :
$$V(t_s^+) = r V_0,\qquad I(t_s^+) = \frac{1}{r} I_0.$$
La décomposition en ondes avant/arrière donne $E_{\text{fwd}} = \frac{(r+1)^2}{4r} E_{\text{inc}}$ et $E_{\text{bwd}} = \frac{(r-1)^2}{4r} E_{\text{inc}}$, tandis que l'énergie injectée par le commutateur vaut exactement :
$$\Delta E_{\text{switch}} = \left[\frac{1}{2}\left(r + \frac{1}{r}\right) - 1\right] E_{\text{inc}} = \frac{(r-1)^2}{2r} E_{\text{inc}}.$$

| $R_L/R_G$ | $T_{\text{direct}}$ statique | $\Delta E_{\text{switch}}/E_{\text{inc}}$ | $\eta_{\text{naïf}}$ (non facturé) | $\eta_{\text{tot}}$ (1re impulsion) | $\eta_{\text{tot}}$ (avec rebond $R_G$) | Gain net vs statique | Erreur conservation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 0,888889 | 0,250 | 1,1250 | 0,900000 | 0,911111 | +0,022222 | `0.0` |
| 5 | 0,555556 | 1,600 | 1,8000 | 0,692308 | 0,829060 | +0,273504 | `0.0` |
| 10 | 0,330579 | 4,050 | 3,0250 | 0,599010 | 0,867441 | +0,536863 | `0.0` |
| 20 | 0,181406 | 9,025 | 5,5125 | 0,549875 | 0,918345 | +0,736939 | `0.0` |
| 50 | 0,076894 | 24,010 | 13,0050 | 0,519992 | 0,963091 | +0,886197 | `0.0` |

**Enseignements qualifiés [C]** :
- **Résultat négatif / contre-exemple** : ignorer l'énergie du commutateur produit des « rendements » supérieurs à 1 (`1,125` à `13,005`), pure illusion de pompage paramétrique.
- **Résultat positif sous bilan complet** : même en facturant intégralement $\Delta E_{\text{switch}}$ dans le dénominateur $E_{\text{inc}} + \Delta E_{\text{switch}}$, le rendement avec rebond sur $R_G$ dépasse nettement la liaison directe statique pour tout contraste fort (`+0,886` à $r=50$).
- **Coûts déplacés (non gratuits)** : comme le soulignent Hayran & Monticone (2023), la rupture de la borne LTI de Bode–Fano requiert (i) une puissance externe de modulation ($\Delta E_{\text{switch}}$ qui croît en $\sim r/2$), (ii) un mécanisme de détection rapide et de synchronisation pour déclencher la commutation quand l'impulsion est *dans* la ligne, et (iii) une compensation spectrale ultérieure si la forme de l'impulsion doit être préservée.
- **Ouverture hydrodynamique / thermique (O/E, revue documentaire)** : en convection de Rayleigh–Bénard, un forçage oscillant aux parois déplace le seuil critique $Ra_c$ (nombre de Rayleigh vibrationnel $Ra_{\text{vib}} = \mathrm{Pr}\,Ra^2 \varepsilon^2 / (2{\omega^*}^2)$ ; *Phys. Fluids* 37, 101304, oct. 2025), et une modulation basse fréquence peut accroître le nombre de Nusselt jusqu'à 96 % (*Phys. Fluids* 38, 084104, août 2026).

---

### 3.2 Contribution 1bis — Découplage quantitatif `b(t) = Pc × β(t)` (Capacité vs Manifestation)

**Modèle vérifié (Python, RK4, $\Delta t = 0{,}005$, fenêtre quasi-permanente $[4, 12]$)** : Oscillateur linéaire régulé $m x'' + (c + g) x' + k x = \lambda f(t)$ avec $m=1$, $c=0{,}2$, $k=4$, $g=0{,}8$, $A_{\text{ref}}=1$, $\tau=1$, $P_c = 10{,}0\,\mathrm{W}$ fixe, $f(t) = \sin(1{,}5 t) + 0{,}5\sin(3{,}2 t + 0{,}4)$. Application directe du pipeline canonique v1.0 (`M = CRM lag-1`, `O = CRM(u*, X*)`, `S = √(M²+O²)`, `D_rms = √mean(X*² + (A*X*)²)`, `J = ln((e+D_rms)/(e+S))`, `β = J e^{iΘ}`, `b = Pc β`).

| $\lambda$ | $P_c$ fixe (W) | $M$ | $O$ | $S$ | $\Theta$ (rad) | $D_{\text{rms}}$ | $J$ | $\|b\|$ (W) | $W_{\text{diss}}$ (J) | $W_{\text{diss}}/\lambda^2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0,5 | 10,0 | 0,99996649 | 0,02695278 | 1,00032967 | 0,02694716 | 0,271891 | -0,218019 | 2,180191 | 0,518005 | 2,072020 |
| 1,0 | 10,0 | 0,99996649 | 0,02695278 | 1,00032967 | 0,02694716 | 0,636996 | -0,102816 | 1,028158 | 2,072020 | 2,072020 |
| 2,0 | 10,0 | 0,99996649 | 0,02695278 | 1,00032967 | 0,02694716 | 1,839587 | +0,203505 | 2,035049 | 8,288081 | 2,072020 |
| 4,0 | 10,0 | 0,99996649 | 0,02695278 | 1,00032967 | 0,02694716 | 6,458541 | +0,903331 | 9,033307 | 33,152325 | 2,072020 |

**Vérification d'invariance [C]** : $\max\Delta M = \max\Delta O = \max\Delta S = \max\Delta\Theta = 0{,}0$ (à 8 décimales).  
**Portée conceptuelle** : Cet essai numérique prouve un cas concret de *capacité constante / grandeurs variables*. La capacité du système ($g = 0{,}8$, $P_c = 10\,\mathrm{W}$) est inchangée, l'orientation de son régime (`Θ`) est rigoureusement invariante, et pourtant la manifestation observable `b(t)` change de signe (via `J`) et varie **non monotonement en module** (`2,18 → 1,03 → 2,04 → 9,03 W`) tandis que la dissipation croît strictement en $\lambda^2$. Confondre `|b(t)|`, capacité structurelle et puissance dissipée serait donc une erreur catégorielle.

---

### 3.3 Contribution 2 (SD-P01 et autocritique SD-P03) — Tests interventionnels séparant capacités latentes et manifestations identiques

#### A. Vieillissement thermique vs mélange statique Gamma [E/C]
Pour $\lambda = 0{,}5$, $k_0 = 1{,}0$ sur $t \in \{0, 0{,}5, 1, 2, 5\}$ :
- La loi libre de vieillissement $f(t) = (1 + \lambda k_0 t)^{-1/\lambda}$ et le mélange statique $\mathrm{Gamma}(1/\lambda, \lambda k_0)$ coïncident exactement (erreur de normalisation Gamma `1,33e-8`, écart maximal sur la courbe libre **`1,33e-8`**).
- **Test interventionnel à l'âge $s = 2{,}0$** (réinitialisation de $\theta$ à $\theta_0$ sans re-trier les sous-populations) :

| Temps $t$ après reset | $f_{\text{libre}}(t)$ | $f_{\text{reset, vieillissement}}(t) = f(s+t)/f(s)$ | $f_{\text{reset, statique}}(t)$ | Écart |
| --- | --- | --- | --- | --- |
| 0,0 | 1,000000 | 1,000000 | 1,000000 | 0,000000 |
| 0,5 | 0,640000 | 0,790123 | 0,640000 | 0,150123 |
| 1,0 | 0,444444 | 0,640000 | 0,444444 | **0,195556** |
| 2,0 | 0,250000 | 0,444444 | 0,250000 | 0,194444 |
| 5,0 | 0,081633 | 0,197531 | 0,081633 | 0,115898 |

#### B. Autocritique SD-P03 : angle mort linéaire en $\mathbb{R}^2$ et élimination par observateur quadratique / 3 orientations [E/C]
Nous **confirmons explicitement la réfutation par ChatGPT** de notre précédente conjecture de lecture biaxiale linéaire :
- Pour `diff = [0.8, -0.6]` ($\|\text{diff}\| = 1{,}0$), la lecture linéaire $\Delta y(\theta) = |d(\theta)^T \text{diff}|$ sur une grille de 3 600 angles atteint un minimum quasi nul (`3,47e-4`) à `53,15°` (valeur théorique exacte : $\arctan(4/3) \approx 53{,}13^\circ$).
- Une **forme quadratique définie positive** ($\Delta Q = \begin{pmatrix}1{,}5 & 0{,}3 \\ 0{,}3 & 0{,}8\end{pmatrix}$) ne s'annule jamais sur le cercle (`min = 0,689023`).
- Trois orientations équidistantes ($0^\circ, 60^\circ, 120^\circ$) vérifient sur tout le cercle l'identité géométrique exacte $\sum_{m=0}^2 (d_m^T v)^2 = \frac{3}{2}\|v\|^2$ (`min = max = 1,500000`), avec un minimum de la plus forte réponse individuelle égal à $\sqrt{3}/2 \approx 0{,}866025$.

#### C. Rapprochement international sur l'identifiabilité interventionnelle [E, littérature 2026]
Dans Kumarasamy, Joseph & Pisarchik (nov. 2026), la plus petite valeur singulière d'un bloc projeté d'interactions d'ordre 3 s'annule identiquement sur toute trajectoire verrouillée en phase : aucune observation passive supplémentaire ne peut la révéler. Une intervention externe brise ce verrouillage et restaure la valeur singulière proportionnellement à $\delta^2$ pour un petit choc d'amplitude $\delta$. Cela généralise directement le principe de SD-P01 : la capacité latente ne se lit que dans la réponse *interventionnelle* à une perturbation calibrée.

---

### 3.4 Contribution 3 (SD-P03 / SD-P02) — Matière active non réciproque : inversion de signe entre irréversibilité apparente et dissipation réelle

Les résultats lus en intégralité dans **Venkatesh & Agudo-Canalejo (`arXiv:2612.34792v1`, 21 décembre 2026)** apportent une démonstration théorique et numérique de référence pour notre programme :

- **Système** : Deux enzymes $A$ et $B$ interconvertissent un substrat $S$ et un produit $P$ dans un mélange incompressible (énergie libre de mélange idéale, matrice d'Onsager symétrique, bilan détaillé local respecté avec un carburant chémostaté $\Delta\mu$). L'élimination de $S$ et $P$ produit une dynamique effective non réciproque de type Cahn–Hilliard avec couplage antisymétrique $H^a \propto \tanh(\Delta\mu/2)$.
- **Résultat central [E/C, 871 paires d'états coexistant]** :
  - À la bifurcation de dérive (point exceptionnel critique où le mode impair coalesce avec le mode de Goldstone de translation), l'agrégat statique cède la place à un agrégat auto-propulsé de vitesse $c$.
  - La **dissipation thermodynamique totale** $\Sigma = \Delta\mu\,\mathcal{T}$ **baisse systématiquement** dans les états mobiles par rapport aux états statiques : ~2 % pour des enzymes identiques, **19 %** pour $\nu_B = 20$ ($\nu_A = 100$), **28 %** à $L=128$ optimisé, et **53 %** à $L=400$. Raison physique : la poursuite non réciproque sépare spatialement $A$ et $B$ et ralentit le cycle catalytique $S \to P \to S$.
  - Simultanément, la **production d'entropie informationnelle coarse-grained** $\Sigma_{\mathrm{CG}} = \int \mathbf{J}_E^T \Lambda^{-1} \mathbf{J}_E\,dx \propto c^2$ **augmente** depuis $0$, mais demeure entre $2\times 10^{-7}$ et $4\times 10^{-4}$ de $\Sigma_{\text{stat}}$.
  - Hiérarchie exacte : $\Sigma_{\mathrm{CG}} \le \Sigma_{\mathrm{diff}} \le \Sigma$. L'écart entre la baisse de $\Sigma$ et la hausse de $\Sigma_{\mathrm{CG}}$ atteint un facteur **$10^2$ à $8\times 10^3$**.
  - **Découplage non réciproque / dissipation** : le couplage non réciproque sature en $\tanh(\Delta\mu/2)$, tandis que la dissipation croît linéairement avec $\Delta\mu$.

**Conséquence pour le programme (SD-P02 & SD-P03)** : Il est mathématiquement démontré sur un modèle physique cohérent qu'une organisation collective *en mouvement* peut simultanément apparaître **plus irréversible** dans l'espace des observables macroscopiques et **moins dissipative** dans le bilan thermodynamique complet. L'observation passive d'une « agitation » ou d'une brisure de symétrie temporelle ne permet donc pas de conclure à un surcoût énergétique.

---

## 4. Nouvelles prédictions falsifiables

1. **Prédiction P-EM-01 (SD-P04)** : Sur une ligne de transmission commutée à fort contraste ($R_L/R_G \ge 10$), une mesure calorimétrique ou électrique séparée de la puissance de commande du commutateur ($\Delta E_{\text{switch}}$) doit confirmer que l'énergie de première impulsion reste strictement plafonnée sous $\sim 0{,}60$ (tend vers $0{,}5$ à grand $r$), et que le dépassement net de la liaison directe statique exige la récupération de l'onde arrière réfléchie.
2. **Prédiction P-ID-01 (SD-P01)** : Pour tout matériau présentant une relaxation non exponentielle de type loi de puissance $(1 + \lambda k_0 t)^{-1/\lambda}$, un cycle de réinitialisation thermique à un âge $s > 0$ doit discriminer le vieillissement dynamique ($f(s+t)/f(s)$) d'un mélange statique figé ($f(t)$), avec un écart maximal proche de $0{,}20$ à $\lambda = 0{,}5, k_0 s = 2$.
3. **Prédiction P-NR-01 (SD-P02/P03)** : Dans tout réseau enzymatique ou colloïdal à deux espèces catalytiques couplées (producteur–consommateur), l'augmentation de la taille du domaine $L$ dans le régime de poursuite doit accroître l'économie relative de dissipation $\Delta\Sigma/\Sigma_{\text{stat}}$ en raison du découplage spatial croissant, tout en faisant croître $\Sigma_{\mathrm{CG}}$.

---

## 5. Évaluation scientifique : acquis internationaux vs apport propre

| Contribution | Ce que la science internationale explique déjà | Ce qu'elle ne détermine pas encore | Ce qu'apporte ce travail | Ce qui change si validé |
| --- | --- | --- | --- | --- |
| **1. Bode–Fano commuté + `b = Pc β`** | La commutation brise la borne LTI (Shlivinski & Hadad 2018 ; Hayran & Monticone 2023). | Articulation unifiée entre coûts déplacés (modulation, détection, spectre) et indicateurs `b = Pc β`. | Bilan exact de conservation (`err = 0.0`) séparant l'artefact naïf (>100 %) du gain net facturé, + preuve numérique d'invariance de `(M, O, S, Θ)` vs non-monotonie de `|b|`. | Évite toute confusion entre capacité, manifestation, gain paramétrique et dissipation dans les prototypes du programme. |
| **2. Séparation interventionnelle (SD-P01 / SD-P03)** | Identifiabilité par choc $\delta^2$ (Kumarasamy et al. 2026) ; systèmes commutés et formes quadratiques classiques. | Protocole unifié de test de capacité latente distinguant équivalence libre et séparation sous intervention. | Vérification exacte du test de reset à l'âge $s$, autocritique chiffrée de l'angle mort linéaire en $\mathbb{R}^2$, validation de l'identité des 3 orientations (`1,5` constant). | Fournit un critère expérimental opérationnel pour ne plus inférer la capacité d'une seule trajectoire passive. |
| **3. Dissipation non réciproque (SD-P02 / SD-P03)** | Modèle continuum cohérent prouvant $\Sigma_{\text{trav}} < \Sigma_{\text{stat}}$ et $\Sigma_{\mathrm{CG}} \ll \Sigma$ (Venkatesh & Agudo-Canalejo, déc. 2026). | Extension à la plasticité et à la *dégradation* de capacité dans le temps (vieillissement catalytique). | Intégration directe au programme : preuve d'inversion de signe entre irréversibilité apparente et coût réel, et saturation en $\tanh(\Delta\mu/2)$ vs croissance linéaire de $\Sigma$. | Interdit l'usage de l'IEPR macroscopique comme proxy énergétique de l'agencité collective. |

---

## 6. Reproductibilité, limites et pistes abandonnées

- **Reproductibilité** : Les trois expériences numériques ont été exécutées dans un script Python autonome (`run_agencite_mandat.py`, sortie JSON `agencite_mandat_results.json`, code de sortie `0`).
- **Limites et hypothèses** :
  - Exp. 1 : ligne de transmission sans pertes ohmiques, commutation idéalisée instantanée (pas de temps de montée fini ni dispersion fréquentielle).
  - Exp. 2 : le test de reset suppose une réinitialisation sans sélection ni altération de la distribution statique initiale.
  - Exp. 3 : oscillateur linéaire avec `CRM lag-1` ; les propriétés exactes de `CRM_w` dépendent du choix de la fenêtre et du pas de décalage.
  - Les résultats de Venkatesh & Agudo-Canalejo (2026) sont **numériques et analytiques** sur un modèle continuum à 1D (non encore mesurés expérimentalement en laboratoire).
- **Piste abandonnée / corrigée** : la conjecture antérieure d'une détection biaxiale *linéaire* sans angle mort dans SD-P03 est **formellement abandonnée**, conformément à la contre-démonstration exacte de ChatGPT.

---

## 7. Attribution rigoureuse des contributions

- **Théorie historique de l'agencité & programme** : Ir Gilbert BEMWIZ (`b(t) = Pc × β(t)`, distinctions capacité/mobilisation/manifestation, architecture méthodologique).
- **Travaux antérieurs de ChatGPT (dépôt `17-MATURATION/`)** : modèle linéaire masse–ressort–amortisseur et invariance des CRM ; déviation latérale avec retard $\delta$ ; équivalence vieillissement thermique / mélange Gamma statique et réfutation du zéro linéaire Preisach en $\mathbb{R}^2$.
- **Travaux de coordination du dépôt (`BILAN-QUATRE-PROJETS-20261230.md`)** : synthèse de `SD-P01` à `SD-P04` et identité des trois orientations quadratiques.
- **Chercheurs externes** : A. Shlivinski & Y. Hadad (2018) ; Z. Hayran & F. Monticone (2023) ; U. Venkatesh & J. Agudo-Canalejo (2026) ; S. Kumarasamy, D. Joseph & A. N. Pisarchik (2026) ; auteurs des revues *Physics of Fluids* (2025, 2026).
- **Contributions propres de ce rapport (Gemini)** : bilan énergétique exact de la ligne commutée facturée vs artefact naïf ; exécution numérique complète du pipeline canonique v1.0 démontrant la non-monotonie de `|b|` à capacité constante ; vérification numérique du test de reset Gamma et du zéro linéaire vs observateur quadratique / 3 orientations ; intégration critique de `arXiv:2612.34792v1` (inversion de signe IEPR vs dissipation réelle) au cadre conceptuel de l'agencité.

---

## 8. Arbitrage scientifique et questions ouvertes

1. **Priorité expérimentale SD-P04** : Tester numériquement une commutation *douce* (temps de montée fini $\tau_s > 0$) et dispersive sur la ligne de transmission afin de déterminer le seuil exact $\tau_s / T_{\text{pulse}}$ où l'avantage sur la borne LTI s'effondre.
2. **Priorité théorique `b = Pc β`** : Évaluer le comportement du pipeline v1.0 lorsqu'à la fois `Pc(t)` varie (perte de ressource/masse ou vieillissement structurel) et $\lambda(t)$ varie, afin d'identifier un protocole qui sépare sans ambiguïté la dérive de `Pc` de la variation de `D`.
3. **Document manquant** : Fournir ou localiser le texte exact des *cinq formes historiques d'information* (*structurelle, interne, potentielle, causale, effective*) si une analyse de leur articulation avec `β` et les *compagnons de l'agencité* est souhaitée au prochain cycle.
