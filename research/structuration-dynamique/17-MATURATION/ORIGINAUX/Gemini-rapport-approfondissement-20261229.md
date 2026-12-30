# Rapport scientifique indépendant — Structuration dynamique des systèmes

**Programme :** Structuration dynamique des systèmes (`AgencityLab`)\
**Direction scientifique :** Ir Gilbert BEMWIZ\
**Date du rapport :** 29 décembre 2026\
**Statut du document :** Contribution indépendante de recherche fondamentale (mandat de lecture seule, aucune modification du dépôt GitHub)

---

## Légende épistémique

Conformément aux exigences de rigueur du mandat, chaque énoncé substantiel est explicitement qualifié :

* **`[ÉTABLI]`** : connaissance, théorème ou résultat publié dans la littérature scientifique vérifiée.
* **`[DÉDUIT]`** : conséquence logique ou analytique obtenue par composition directe de lois ou de résultats établis.
* **`[NUMÉRIQUE]`** : résultat obtenu et vérifié par calcul exact ou simulation légère dans le présent environnement Python (`numpy` / `scipy`).
* **`[CONJECTURE]`** : proposition testable et falsifiable, motivée par des résultats établis ou numériques, mais non démontrée en général.
* **`[INTUITION]`** : piste exploratoire ou analogie heuristique n'ayant pas encore reçu de formalisation ni de test décisif.

---

## 1. Identité et moyens réellement mobilisés

* **Identité :** Gemini (assistant IA développé par Google), agissant en qualité de chercheur indépendant dans le cadre de la phase complémentaire de découverte du programme *Structuration dynamique des systèmes*.
* **Moyens effectivement mobilisés :**
  * **Recherche documentaire web (`google:search`)** : vérification des références primaires, DOI, identifiants arXiv, théorèmes et résultats publiés (thermodynamique stochastique, transport optimal, calcul morphologique, contrôlabilité des réseaux complexes, allostérie mécanique, émergence causale).
  * **Tentatives de navigation directe (`google:browse`)** : test d'accès aux URLs `raw.githubusercontent.com` et `github.com` fournies dans le mandat.
  * **Calcul scientifique local (`execute_bash`, Python 3 avec `numpy` et `scipy`)** : écriture et exécution de vérifications numériques exactes (quadrature du Gramien de contrôlabilité, décomposition spectrale, rang de Kalman, divergence de Kullback-Leibler / *mismatch cost*, compromis rétention de Kramers vs dissipation en temps fini).
  * **Raisonnement analytique et critique** : analyse dimensionnelle, composition de bornes, recherche active de contre-exemples et d'antériorités.
* **Limitation majeure sur l'environnement de calcul :** l'environnement bash local ne dispose d'aucun accès internet sortant ; aucun clonage Git ni téléchargement de dépôt n'a été effectué.

---

## 2. Documents effectivement consultés et limitations d'accès

### 2.1 Documents du dépôt GitHub (`Gilbert243/AgencityLab`)

Par honnêteté scientifique, **aucun des sept fichiers du dépôt GitHub n'a pu être lu directement** au cours de cette session :

* Les appels à `google:browse` sur les versions brutes (`raw.githubusercontent.com`) pour les sept documents (`00-PROGRAMME-SCIENTIFIQUE.md`, `02-DEMARCHES-INTELLECTUELLES/REGISTRE.md`, `03-SOUPCONS-SCIENTIFIQUES/REGISTRE.md`, `04-STRATEGIES-DE-DECOUVERTE/REGISTRE.md`, `05-CORPUS-DE-PHENOMENES/REGISTRE.md`, `06-REGISTRE-DES-GRANDEURS/REGISTRE.md`, `PORTEFEUILLE-20261229.md`) ont été refusés par la politique de sécurité du navigateur distant (`POLICY_DECISION_DENY`).
* Les appels à `google:browse` sur les pages `github.com` correspondantes (`00-PROGRAMME-SCIENTIFIQUE.md` et `PORTEFEUILLE-20261229.md`) n'ont pas permis d'accéder au contenu (message d'indisponibilité de l'outil).
* Une recherche web ciblée (`"Gilbert243 AgencityLab structuration dynamique"`) n'a retourné aucun résultat indexé publiquement.

### 2.2 Sources effectivement exploitées

1. **Le présent mandat** (intégralité des 14 sections : ambition scientifique, liste des grandeurs, 12 soupçons, démarches, corpus de phénomènes, position sur l'agencité et la réserve de la lettre $b$).
2. **La mémoire méthodologique consolidée du programme** (issue d'une séance antérieure avec Ir Gilbert BEMWIZ, rappelant le recentrage méthodologique du 25 décembre 2026 : vocabulaire descriptif vs éléments typés vs expressions mathématiques, porte d'évaluation en 3 dimensions, discipline anti-surpromesse, prise en compte du coût de préparation).
3. **La littérature scientifique primaire vérifiée** (section 3 et section 15).

**Conséquence :** les rapprochements développés ici sont véritablement *indépendants* du portefeuille `PORTEFEUILLE-20261229.md`. Il appartiendra à la direction scientifique de vérifier, lors de la confrontation collective, d'éventuelles convergences ou complémentarités avec les travaux déjà archivés.

---

## 3. Connaissances scientifiques externes étudiées

Les piliers suivants ont été recherchés, vérifiés et utilisés comme matériau de composition et comme garde-fou d'antériorité :

1. **Unification thermodynamique du transport optimal et limites de vitesse** `[ÉTABLI]` : Van Vu & Saito (*Phys. Rev. X* 13, 011013, 2023 ; *Phys. Rev. Lett.* 130, 010402, 2023) unifient les relations d'incertitude thermodynamique (TUR), la dissipation minimale et les limites de vitesse thermodynamiques en introduisant une mobilité dynamique d'état et une généralisation discrète de la formule de Benamou-Brenier. En continu sur-amorti (*overdamped*), Aurell, Mejía-Monasterio & Muratore-Ginanneschi (*Phys. Rev. Lett.* 106, 250601, 2011) relient la chaleur/dissipation minimale en temps fini au problème de transport optimal quadratique (distance de Wasserstein $L_2$).
2. **Principe de Landauer en temps fini** `[ÉTABLI]` : Proesmans, Ehrich & Bechhoefer (*Phys. Rev. Lett.* 125, 100602, 2020 ; *Phys. Rev. E* 102, 032105, 2020) montrent qu'effacer un bit en temps fini $\tau$ sous contrôle total réduit la dissipation d'un facteur pouvant atteindre un ordre de grandeur par rapport aux protocoles heuristiques. Point géométrique décisif : à temps court, déplacer la probabilité seulement jusqu'au *bord* du macro-état cible divise la distance de transport par 2, ce qui **réduit la dissipation d'un facteur 4**.
3. **Coût de désalignement (*Mismatch Cost*) et thermodynamique de la modularité** `[ÉTABLI]` : Kolchinsky & Wolpert (2021, *Dependence of integrated, instantaneous, and fluctuating entropy production on the initial state in quantum and classical processes*, et extensions récentes aux circuits booléens et algorithmes, arXiv:2411.16088, 2024) établissent que pour un processus physique fixe $G$ opérant sur une distribution réelle $p$ au lieu de l'optimum $q^*$, la production d'entropie excédentaire est minorée par la contraction de l'entropie relative : $\mathrm{MC}(p) = D_{\mathrm{KL}}(p \| q^*) - D_{\mathrm{KL}}(G p \| G q^*) \ge 0$. Parallèlement, Boyd, Mandal & Crutchfield (*Phys. Rev. X* 8, 031036, 2018) quantifient la **dissipation de modularité** lorsque des unités locales ne peuvent pas exploiter les corrélations globales. Ouldridge, Govern & ten Wolde (*Phys. Rev. X* 7, 021004, 2017) montrent l'écart entre la limite réversible et les contraintes biochimiques réelles de copie.
4. **Énergie de commande des réseaux complexes** `[ÉTABLI]` : Yan, Ren, Lai, Lai & Li (*Phys. Rev. Lett.* 108, 218703, 2012) établissent les bornes inférieure et supérieure de l'énergie minimale de contrôle d'un réseau linéaire $\dot{x} = A x + B u$ en temps $T_f$ via les valeurs propres du Gramien de contrôlabilité symétrique : loi de puissance en $T_f^{-1}$ à horizon court (avec un exposant beaucoup plus élevé pour la borne supérieure $E_{\max}$), saturation ou décroissance exponentielle à horizon long selon le signe des valeurs propres de $A$.
5. **Allostérie mécanique et métamatériaux programmables** `[ÉTABLI]` : Rocks et al. (*PNAS* 114(10):2520–2525, 2017) démontrent expérimentalement et numériquement que le retrait d'à peine **\~1 % des liaisons en 2D** (\~5 sur 400) ou **\~0,5 % en 3D** (\~4 sur 740) dans un réseau élastique désordonné suffit à programmer une réponse allostérique longue portée ($\eta = \pm 1$) sans modifier globalement la matière.
6. **Calcul morphologique et dynamique passive** `[ÉTABLI]` : McGeer (*Int. J. Robotics Res.* 9(2):62–82, 1990) démontre la marche bipède passive stable par cycle limite gravitationnel sans actionneur ni calcul. Hauser, Füchslin & Nakajima (2014) et Müller & Hoffmann (*Artificial Life* 23(1):1–24, 2017) formalisent comment un corps souple et non linéaire peut prendre en charge des fonctions dynamiques autrement assurées par un contrôleur numérique (calcul par réservoir physique).
7. **Émergence causale et information effective** `[ÉTABLI]` : Hoel, Albantakis & Tononi (*PNAS* 110(49):19790–19795, 2013) montrent qu'à gros grain spatio-temporel, l'information effective ($\mathrm{EI}$) peut dépasser celle du niveau microscopique par gain de déterminisme et réduction de dégénérescence — résultat accompagné d'un débat épistémologique actif sur la distinction entre émergence *épistémique* et *ontologique*.

---

## 4. Phénomènes, grandeurs et lois rapprochés

Avant tout rapprochement, nous distinguons strictement les catégories ontologiques afin d'éviter la confusion entre variables physiques et descriptions mathématiques :

| Catégorie | Éléments mobilisés | Statut / Rôle |
| --- | --- | --- |
| **Grandeurs physiques mesurables** | Énergie libre $\Delta F$, travail $W$, chaleur $Q$, température $T$, temps d'opération $\tau$, temps de rétention $t_r$, hauteur de barrière $\Delta E_b$, mobilité $\mu$, raideur $k_i$, amortissement $\gamma$, énergie de commande $E_u$ | Quantités dimensionnées (J, K, s, N/m, etc.) soumises aux lois de conservation et de dissipation |
| **Grandeurs informationnelles / statistiques** | Entropie de Shannon $H$, information mutuelle $I(X_0; X_{t_r})$, divergence de Kullback-Leibler $D_{\mathrm{KL}}(p \| q^*)$, probabilité d'erreur $p_{\text{err}}$, distance de Wasserstein $\mathcal{W}_2(p_0, p_\tau)$ | Mesures sans dimension (ou métriques de transport) portant sur des distributions d'états |
| **Propriétés mathématiques / structurelles** | Matrice d'état $A$, Laplacien pondéré $L$, Gramien de contrôlabilité $W_c(\tau)$, spectre $\{\lambda_i\}$, nombre de conditionnement $\kappa(W_c)$, rang de Kalman, symétries d'automorphisme / sous-espaces invariants, modularité du protocole | Objets déterminant la *géométrie* des transformations admissibles indépendamment de la quantité d'énergie totale |
| **Mécanismes physiques** | Diffusion / relaxation sur-amortie, recyclage élastique / inertiel, échappement activé (Kramers), couplage allostérique par retrait de liaisons, reconfiguration paramétrique ($A \to A + \Delta A$) | Processus causaux concrets reliant les grandeurs dans un support matériel donné |
| **Conditions expérimentales / régime** | Horizon temporel $\tau$, période de variation de l'environnement $T_{\text{env}}$, nombre de répétitions $N$ d'une tâche, caractère local ou global du contrôle | Paramètres fixant le régime dans lequel une loi ou un compromis domine |

**Note terminologique sur l'agencité ($b$) :** Conformément au mandat, la lettre $b$ est strictement réservée à l'agencité et n'est utilisée pour aucune autre grandeur (les barrières énergétiques sont notées $\Delta E_b$ ou $U_0$, la matrice d'actionneur est notée $B$ majuscule). Aucune formule ni unité n'est présupposée pour $b$.

---

## 5. Démarches intellectuelles et stratégies effectivement employées

Au-delà de leur simple énumération, cinq stratégies ont été effectivement exécutées :

1. **Composition de lois issues de disciplines disjointes :** couplage de la borne de transport optimal thermodynamique (physique statistique), du *mismatch cost* (thermodynamique du calcul) et du Gramien de contrôlabilité (théorie de la commande des réseaux).
2. **Inversion de la question habituelle :** au lieu de demander *« quelle commande $u(t)$ minimise l'énergie pour une structure $A$ donnée ? »* (problème standard), nous inversons la relation : *« quand et comment modifier la structure $A \to A + \Delta A$ remplace-t-il la commande $u(t)$ — et quel est le coût caché de ce remplacement ? »*
3. **Changement de régime et test limite :** variation systématique des rapports d'échelles temporelles ($\tau$, $t_r / t_o$, $N$ cycles) pour observer si l'avantage d'une restructuration s'inverse.
4. **Test de réfutation immédiate (tuer la première intuition) :** exécution numérique immédiate d'une modification topologique « évidente » (ajouter un raccourci entre les deux extrémités d'une chaîne) qui a *échoué de manière spectaculaire* et révélé un phénomène structurel profond (le piège d'automorphisme et de sous-espace invariant).
5. **Abstraction du support matériel :** le même système linéaire amorti $\dot{x} = (-\gamma I - L) x + B u$ décrit formellement un réseau masse-ressort sur-amorti, un réseau électrique RC couplé ou une cinétique de diffusion/régulation linéarisée — ce qui permet de dégager un résultat transversal tout en identifiant exactement où l'analogie se brise (inertie/recyclage d'énergie).

---

## 6. Raisonnements développés et évolution des intuitions

### 6.1 Trois rapprochements majeurs

1. **Rapprochement A — Restructuration topologique vs commande active (Énergie × Temps × Symétrie × Spécialisation)**\
   *Intuition initiale :* ajouter un raccourci entre le nœud commandé (0) et le nœud cible éloigné ($n-1$) devrait réduire massivement l'énergie de commande $E_u^*$.\
   *Rupture / évolution :* le premier test numérique sur une chaîne uniforme de 6 nœuds a donné une énergie **infinie** ($\lambda_{\min}(W_c) \approx -1{,}3 \times 10^{-18}$, rang de Kalman tombé de 6 à 4). La fermeture de la chaîne en anneau a créé une symétrie de réflexion qui a rendu deux paires de nœuds indifférentiables depuis l'actionneur. Une seconde tentative (« briser la symétrie » en augmentant la raideur du lien `1–2` de $+0{,}4$) a *encore* échoué (rang de Kalman = 5) parce qu'un vecteur propre antisymétrique exact $v = \frac{1}{2}(0, -1, -1, 0, 1, 1)^T$ demeurait orthogonal à l'actionneur ! Ce n'est qu'en déplaçant le raccourci vers le nœud `4` (topologie véritablement asymétrique) que la contrôlabilité complète a été préservée — révélant alors **deux autres lois inattendues** : une *inversion de signe avec l'horizon temporel $\tau$* et une *pénalité sévère de spécialisation* sur les tâches orthogonales.

2. **Rapprochement B — Taxe de désalignement (*Mismatch Cost*) vs coût de plasticité architecturale**\
   *Intuition initiale :* un système doté d'une meilleure organisation ou mémoire s'adapte mieux aux changements d'environnement.\
   *Évolution :* la composition du théorème de Kolchinsky & Wolpert avec un coût discret de reconfiguration $W_{\text{reconfig}}$ montre que la plasticité n'est **pas** toujours thermodynamiquement avantageuse. Elle obéit à une **loi de seuil de persistance** $M^* = W_{\text{reconfig}} / \mathrm{MC}(p, P)$. En dessous de $M^*$ cycles de stabilité environnementale, un système *rigide et imparfait* gaspille **moins** d'énergie qu'un système *plastique* qui réaligne sans cesse sa structure.

3. **Rapprochement C — Mémoire stockée vs mémoire mobilisable (Barrière de Kramers × Transport en temps fini)**\
   *Intuition initiale :* augmenter la barrière d'énergie d'une mémoire améliore sa qualité (rétention).\
   *Évolution :* cela est vrai pour l'information mutuelle stockée $I(X_0; X_{t_r})$, mais faux pour le **rendement net par unité d'énergie dépensée** $\eta = I / W_{\text{tot}}$. Dès qu'on inclut le coût d'effacement/manipulation en temps fini (Proesmans et al.) et une fraction même modeste de dissipation liée au contrôle de la barrière, un **optimum fini $\Delta E_b^*(t_r, t_o)$** émerge, et il croît *logarithmiquement* avec le rapport des temps $t_r / t_o$.

---

## 7. Relations scientifiques identifiées ou soupçonnées

### 7.1 Relation R1 — Loi d'amortissement directionnelle de la restructuration `[DÉDUIT]` `[NUMÉRIQUE]`

Pour un système linéaire contrôlé $\dot{x} = A x + B u$ amené de $0$ à une cible $x_f$ en un temps $\tau$, l'énergie minimale de commande est :

$$
E_u^*(A, \tau; x_f) = x_f^T W_c(A, \tau)^{-1} x_f, \qquad W_c(A, \tau) = \int_0^\tau e^{A t} B B^T e^{A^T t}\, dt
$$

Si une modification structurale $A_0 \to A_1 = A_0 + \Delta A$ de coût ponctuel $C_{\text{struct}}(\Delta A)$ est envisagée pour une tâche répétée $N$ fois à l'horizon $\tau$, la restructuration est énergétiquement rentable si et seulement si :

$$
N > N^*(\tau, x_f) = \frac{C_{\text{struct}}(\Delta A)}{x_f^T \big[W_c(A_0, \tau)^{-1} - W_c(A_1, \tau)^{-1}\big] x_f}
$$

**à condition que le dénominateur soit strictement positif** (ce qui dépend à la fois de la direction $x_f$, de l'horizon $\tau$, et de la préservation du rang de contrôlabilité).

### 7.2 Relation R2 — Frontière de bascule entre tolérance passive et plasticité architecturale `[DÉDUIT]` `[NUMÉRIQUE]`

Pour un mécanisme physique cyclique fixe $P$ conçu pour un prior optimal $q^*(P)$ mais exposé à un environnement réel $p$ pendant $M$ cycles, le coût de désalignement cumulé vaut au moins $M \cdot k_B T \big[ D_{\mathrm{KL}}(p \| q^*) - D_{\mathrm{KL}}(P p \| P q^*) \big]$. Si une reconfiguration $P \to P'$ réalignant $q^*(P') = p$ coûte $W_{\text{reconfig}}$, la bascule est thermodynamiquement justifiée si et seulement si :

$$
M > M^* = \frac{W_{\text{reconfig}}}{k_B T \big[ D_{\mathrm{KL}}(p \| q^*) - D_{\mathrm{KL}}(P p \| P q^*) \big]}
$$

Cette relation unifie dans un même cadre formel la **plasticité biologique**, la **reconfiguration matérielle** et le **coût d'adaptation d'un modèle statistique ou d'un circuit**.

### 7.3 Relation R3 — Compromis énergétique optimal de la mémoire physique `[DÉDUIT]` `[NUMÉRIQUE]` `[CONJECTURE]`

Pour un bit physique à double puits de barrière $\Delta E_b$ (en unités de $k_B T$), maintenu pendant $t_r$ et effacé/réécrit en temps $t_o$, le taux de basculement thermique de Kramers $r \sim k_0 e^{-\Delta E_b}$ et le coût opérationnel $W_{\text{tot}}(\Delta E_b, t_o) \simeq k_B T \ln 2 + \frac{d^2}{\mu t_o} + \alpha \Delta E_b$ (où $\alpha \in (0,1]$ capture la fraction dissipée du contrôle de barrière) induisent un rendement net :

$$
\eta(\Delta E_b; t_r, t_o) = \frac{1 - H_2\!\left(\tfrac{1}{2}(1 - e^{-2 k_0 t_r e^{-\Delta E_b}})\right)}{\ln 2 + \dfrac{d^2}{\mu t_o} + \alpha \Delta E_b}
$$

qui atteint un maximum fini $\Delta E_b^*(t_r, t_o)$ croissant approximativement comme $\ln(k_0 t_r)$ (croissance logarithmique lente avec l'horizon de rétention).

### 7.4 Relation R4 — Substituabilité bornée entre organisation passive et dissipation en temps fini `[CONJECTURE]`

Les bornes de transport optimal (Van Vu & Saito 2023) et le facteur 4 de Proesmans et al. (2020) suggèrent que, pour une transformation macroscopique imposée $(p_0 \to p_\tau)$ en temps $\tau$ :

* Le **coût d'information minimal** ($\Delta F$ ou $k_B T \Delta H$) est un *invariant indépendant de l'architecture*.
* Le **coût de vitesse** ($\mathcal{W}_2^2 / (\mu \tau)$) est en revanche *fortement modulable par l'organisation matérielle* (réduction de la distance effective de transport dans l'espace des états, couplage élastique, asymétrie de potentiel).

Cette décomposition en un terme *invariant* et un terme *géométriquement réductible* précise directement les soupçons 1, 2 et 9 du mandat.

---

## 8. Conséquences effectivement déduites

1. **Inexistence d'une « meilleure organisation » universelle (`[DÉDUIT]` + `[NUMÉRIQUE]`) :** modifier $A$ ne réduit pas uniformément le coût de toutes les transformations. Une modification topologique opère une *déformation anisotrope* de l'ellipsoïde d'accessibilité $\{x : x^T W_c^{-1} x \le E\}$.
2. **Inversion temporelle de l'utilité d'une structure (`[NUMÉRIQUE]`) :** la *même* liaison physique ajoutée peut multiplier par \~3,8 le coût énergétique d'une cible en régime rapide ($\tau = 0{,}5$) tout en le divisant par **100** en régime lent ($\tau = 8{,}0$). La valeur fonctionnelle d'une organisation ne peut donc pas être définie indépendamment de l'échelle de temps $\tau$ de son emploi.
3. **Vulnérabilité à l'invariance cachée lors de l'auto-organisation (`[DÉDUIT]` + `[NUMÉRIQUE]`) :** une restructuration locale qui améliore l'efficacité énergétique d'un chemin peut accidentellement créer un sous-espace propre orthogonal aux actionneurs (rang de Kalman déficient) et **rendre certains états strictement inatteignables**, même après une perturbation asymétrique naïve.
4. **Limites thermodynamiques de la plasticité (`[DÉDUIT]`) :** lorsque l'environnement oscille plus vite que le seuil $M^*$, l'absence de plasticité (accepter la taxe de désalignement) bat énergétiquement l'adaptation continue.
5. **Distinction opérationnelle entre mémoire stockée et mémoire utile (`[NUMÉRIQUE]`) :** maximiser l'information mutuelle $I$ pousse vers $\Delta E_b \to \infty$, ce qui fait diverger le coût de contrôle ; maximiser l'information mobilisée par unité d'énergie $I / W_{\text{tot}}$ sélectionne une barrière finie qui dépend explicitement du rapport temporel $t_r / t_o$.

---

## 9. Calculs, démonstrations et vérifications numériques réalisés

Trois expériences numériques exactes ont été exécutées en Python (`numpy` / `scipy`, double précision 64 bits). Les résultats ci-dessous sont reproduits tels qu'obtenus par le script `numerical_checks_v2.py` et `numerical_checks.py`.

**Système :** $\dot{x} = (-\gamma I - L) x + B u$, avec $n = 6$, $\gamma = 0{,}2$, poids uniformes $k = 1{,}0$, commande scalaire injectée uniquement au nœud 0 ($B = e_0$).

| Topologie | Rang de Kalman | $\lambda_{\min}(W_c)$ | Conditionnement $\kappa(W_c)$ | Statut |
| --- | ---: | ---: | ---: | --- |
| Chaîne uniforme $A_0$ | 6 / 6 | $2{,}873 \times 10^{-9}$ | $2{,}20 \times 10^{8}$ | Contrôlable |
| Anneau symétrique (`0–5`, $k=1{,}0$) | 4 / 6 | $-1{,}280 \times 10^{-18}$ | $3{,}90 \times 10^{29}$ | **Non contrôlable** |
| Raccourci (`0–5`, $k=1{,}0$) + perturbation (`1–2`, $+0{,}4$) | 5 / 6 | $-3{,}071 \times 10^{-18}$ | $3{,}84 \times 10^{29}$ | **Non contrôlable** |
| Raccourci asymétrique (`0–4`, $k=1{,}5$) | 6 / 6 | $1{,}047 \times 10^{-9}$ | $3{,}24 \times 10^{8}$ | Contrôlable |

**Vérification algébrique du mode propre invariant** pour `0–5` ($k=1{,}0$) + `1–2` ($+0{,}4$) : la décomposition spectrale de $A_{\text{af}}$ révèle exactement $\lambda = -1{,}2000$ (soit $\lambda_L = 1$) associé au vecteur propre $v = (0,\; -0{,}5,\; -0{,}5,\; 0,\; 0{,}5,\; 0{,}5)^T$, vérifiant $B^T v = 7{,}2 \times 10^{-16} \approx 0$.

| Horizon $\tau$ | $E_0(n_4)$ | $E_{\text{as}}(n_4)$ | **Gain sur $n_4$** | $E_0(n_2)$ | $E_{\text{as}}(n_2)$ | **Pénalité sur $n_2$** | Gain sur $n_5$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0,50 | $2{,}918 \times 10^{12}$ | $1{,}123 \times 10^{13}$ | **0,3× (perte)** | $1{,}337 \times 10^{8}$ | $6{,}290 \times 10^{13}$ | **470 306×** | 0,1× |
| 1,00 | $1{,}368 \times 10^{10}$ | $8{,}696 \times 10^{9}$ | **1,6×** | $7{,}759 \times 10^{6}$ | $4{,}922 \times 10^{10}$ | **6 343,5×** | 0,2× |
| 2,00 | $1{,}697 \times 10^{8}$ | $1{,}397 \times 10^{7}$ | **12,2×** | $8{,}080 \times 10^{5}$ | $6{,}276 \times 10^{7}$ | **77,67×** | 0,3× |
| 4,00 | $1{,}123 \times 10^{7}$ | $1{,}673 \times 10^{5}$ | **67,1×** | $2{,}079 \times 10^{5}$ | $4{,}075 \times 10^{5}$ | **1,96×** | 0,5× |
| 8,00 | $4{,}085 \times 10^{6}$ | $4{,}085 \times 10^{4}$ | **100,0×** | $1{,}269 \times 10^{5}$ | $2{,}651 \times 10^{5}$ | **2,09×** | 0,6× |

Lecture directe : **un même raccourci structural fait passer le coût de la cible $n_4$ d'une pénalité sévère à $\tau=0{,}5$ (0,3×) à un gain de deux ordres de grandeur à $\tau=8{,}0$ (100,0×), tout en multipliant par 2,09× à 470 306× le coût de la cible orthogonale $n_2$.**

### 9.2 Expérience 2 — Seuil de bascule entre *Mismatch Cost* et coût de reconfiguration

Canal de Markov binaire bruité $P = \begin{pmatrix} 0{,}85 & 0{,}25 \\ 0{,}15 & 0{,}75 \end{pmatrix}$ optimisé pour l'environnement $q^* = (0{,}8,\; 0{,}2)$, avec un coût de reconfiguration architecturale arbitrairement fixé à $W_{\text{reconfig}} = 1{,}5\, k_B T$ (seuil proportionnel à $W_{\text{reconfig}}$).

| Probabilité environnementale $p(\text{état } 0)$ | $D_{\mathrm{KL}}(p \| q^*)$ | *Mismatch Cost* ($k_B T$/cycle) | Seuil de bascule $M^*$ (cycles) |
| ---: | ---: | ---: | ---: |
| 0,80 | 0,0000 | 0,0000 | $\infty$ |
| 0,70 | 0,0282 | 0,0194 | 77,3 |
| 0,50 | 0,2231 | 0,1490 | 10,1 |
| 0,30 | 0,5827 | 0,3844 | 3,9 |
| 0,10 | 1,1457 | 0,7638 | 2,0 |
| 0,05 | 1,3416 | 0,9037 | 1,7 |

### 9.3 Expérience 3 — Barrière de Kramers vs rendement informationnel net

Paramètres normalisés ($k_B T = 1$) : $k_0 = 1{,}0$, $d = 1{,}0$, $\mu = 1{,}0$, $t_o = 0{,}5$, $\alpha = 0{,}25$.

| Horizon $t_r$ | Rapport $t_r / t_o$ | Barrière optimale $\Delta E_b^*$ ($k_B T$) | Information préservée $I^*$ (bit) | Rendement net $\eta^*$ (bit/$k_B T$) |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 20 | 7,20 | 0,9367 | 0,20852 |
| 100 | 200 | 9,64 | 0,9436 | 0,18492 |
| 1 000 | 2 000 | 12,08 | 0,9499 | 0,16624 |
| 10 000 | 20 000 | 14,53 | 0,9554 | 0,15106 |

À noter la progression exacte par sauts de $\Delta E_b^* \approx +2{,}44\, k_B T$ par facteur 10 sur $t_r$, très proche de $\ln(10) \approx 2{,}3026$ (la légère correction provient du compromis avec le dénominateur $\ln 2 + d^2/(\mu t_o) + \alpha \Delta E_b$).

---

## 10. Mécanismes concurrents et contre-exemples

1. **Dynamique sous-amortie et recyclage réversible d'énergie (contre-exemple à la borne de transport sur-amortie) :** dans les pendules, la locomotion animale élastique ou la marche passive de McGeer (1990), l'énergie cinétique et l'énergie potentielle élastique s'échangent de manière quasi réversible le long d'un cycle limite. La dissipation minimale ne suit alors **pas** la loi de Langevin sur-amortie $\mathcal{W}_2^2 / (\mu \tau)$ mais dépend des pertes par impact et frottement interne.
2. **Coût de préparation et d'optimisation (rappel méthodologique du programme) :** dans R1 et R2, calculer la restructuration optimale $\Delta A$ ou estimer la distribution environnementale $p$ consomme lui-même des opérations, du temps et de l'énergie. Si ce coût de préparation $C_{\text{prep}}$ est négligé, on surestime artificiellement l'avantage de la plasticité.
3. **Émergence causale épistémique vs ontologique :** comme le souligne la littérature critique autour de Hoel et al. (2013), un gain d'information effective à macro-échelle peut refléter une meilleure *description interventionnelle* plutôt qu'une nouvelle force physique irréductible.
4. **Rupture d'analogie dans l'Expérience 1 :** $E_u^* = \int_0^\tau \|u(t)\|^2 dt$ mesure une *énergie de commande $L^2$* (norme mathématique du signal d'entrée), qui n'est égale à la dissipation thermodynamique réelle (en joules) que dans des systèmes linéaires passifs spécifiques (ex. dissipation Joule dans un circuit RC ou travail dissipé sur une résistance).
5. **Régime oscillant rapide ($T_{\text{env}} < M^*$) :** contre-exemple direct au soupçon selon lequel la restructuration ou la mémoire adaptative serait systématiquement supérieure à une architecture rigide.

---

## 11. Pistes abandonnées et leurs raisons

* **Tentative de construire une formule universelle combinant toutes les grandeurs (énergie, information, mémoire, organisation, temps) en un seul scalaire unifié :** abandonnée. Les unités, les mécanismes dominants (sur-amorti vs inertiel) et les dépendances au temps ($\tau$ vs $t_r$) montrent qu'une compression prématurée masquerait précisément les seuils de bascule et les antagonismes directionnels.
* **Raccourci topologique symétrique comme stratégie d'accélération générale :** abandonné dès la première vérification numérique (perte de contrôlabilité par création de sous-espaces invariants).
* **Exploration purement qualitative de la « mémoire stockée vs mobilisée » sans modèle physique de barrière :** écartée au profit du modèle explicite de Kramers + Landauer en temps fini, seul capable de produire un optimum fini calculable et falsifiable.

---

## 12. Nouveaux soupçons et phénomènes découverts

1. **Nouveau soupçon S13 — Le piège de l'invariance cachée dans la restructuration :** `[CONJECTURE]` *Lorsqu'un système naturel ou artificiel modifie localement son couplage pour abaisser le coût énergétique d'une transition fréquente, la probabilité de créer involontairement une symétrie spectrale (ou un quasi-sous-espace invariant) qui dégrade brutalement son accessibilité globale est non négligeable et doit être bornée structurellement.*
2. **Nouveau soupçon S14 — Signature temporelle de l'organisation matérielle :** `[NUMÉRIQUE]` / `[CONJECTURE]` *L'avantage énergétique d'une modification structurale peut changer de signe avec l'horizon temporel $\tau$. Il existe une échelle temporelle critique $\tau_c(A_0, \Delta A, x_f)$ en dessous de laquelle l'organisation optimisée est **pire** que l'organisation naïve.*
3. **Nouveau soupçon S15 — Loi d'échelle universelle $\Delta E_b^* \sim \ln(t_r / t_o)$ :** `[NUMÉRIQUE]` *Dans tout support physique où la persistance repose sur un franchissement thermiquement activé et la mobilisation sur un contrôle dissipatif en temps fini, l'architecture mémoire énergétiquement optimale devrait adapter sa barrière de façon logarithmique au rapport entre temps de rétention et temps d'usage — reliant biologie moléculaire, mémoires électroniques et matériaux adaptatifs.*

---

## 13. Propositions de recherche méritant une maturation

Conformément au principe de sobriété (ne pas multiplier les projets), seules **trois propositions** présentant un fort potentiel de déduction, de falsification et de généralisation sont retenues :

* **Objet :** étendre l'Expérience 1 à des systèmes *non linéaires* et *sous-amortis* (pendules couplés, treillis élastiques inspirés de Rocks et al. 2017) et intégrer le coût de calcul/préparation de $\Delta A$.
* **Question centrale :** existe-t-il une frontière universelle $(N^*, \tau_c)$ séparant les régimes où la commande active domine ceux où la restructuration topologique domine, sans perte de contrôlabilité ?

### P2 — Seuils thermodynamiques de la plasticité en environnement non stationnaire (*Mismatch Cost* dynamique)

* **Objet :** étendre la relation R2 aux processus à mémoire (chaînes de Markov d'ordre supérieur, réseaux de régulation biochimique) soumis à des environnements alternants ou stochastiques.
* **Question centrale :** comment le compromis entre *tolérance au désalignement*, *restructuration ponctuelle* et *dissipation de modularité* (Boyd et al. 2018) détermine-t-il la fréquence optimale de plasticité d'un système adaptatif ?

### P3 — Optimum d'efficacité de la mémoire physique en temps fini (Pont Kramers × Optimal Transport)

* **Objet :** remplacer l'approximation analytique $W_{\text{tot}}$ de l'Expérience 3 par une optimisation variationnelle exacte du protocole de double puits (Proesmans et al. 2020) sous contrainte de rétention $t_r$.
* **Question centrale :** la loi d'échelle $\Delta E_b^* \sim \ln(k_0 t_r)$ et la dégradation en $t_o^{-1}$ restent-elles valides dans les régimes hors équilibre réel (polymères à mémoire de forme, commutation ferroélectrique, bascules génétiques) ?

---

## 14. Le monde avant, après et sans les contributions envisagées

| Dimension | P1 (Restructuration vs Commande) | P2 (Plasticité vs *Mismatch Cost*) | P3 (Mémoire physique optimale) |
| --- | --- | --- | --- |
| **Le monde avant** | On sait calculer $E_u^*$ à $A$ fixe (Kalman / Yan et al. 2012) et concevoir des réseaux allostériques statiques (Rocks et al. 2017), dans deux littératures séparées sans arbitrage dynamique ni garde-fou spectral. | On sait borner le *mismatch cost* d'un processus fixe (Kolchinsky & Wolpert 2021) et modéliser la plasticité séparément, sans loi de seuil thermodynamique de bascule architecturale. | On connaît séparément le taux d'échappement de Kramers et le coût de Landauer en temps fini (Proesmans et al. 2020), sans optimiser conjointement rétention $t_r$, temps d'accès $t_o$ et dissipation totale. |
| **Le monde après** | Critères de conception quantitatifs pour décider *quand* et *comment* reconfigurer un robot souple, un réseau électrique ou une architecture matérielle sans créer de modes incontrôlables ni pénaliser les régimes rapides. | Prédiction des régimes où la rigidité bat l'adaptation dans les systèmes biologiques, computationnels et matériels exposés à des environnements changeants. | Bornes d'efficacité physique directrices pour les mémoires basse consommation, les capteurs moléculaires et les matériaux à mémoire de forme, distinguant strictement capacité stockée et rendement mobilisable. |
| **Le monde sans** | On continuerait à concevoir des systèmes reconfigurables par essais-erreurs locaux, en ignorant les inversions temporelles $\tau_c$ et les pièges d'invariance spectrale. | On continuerait à supposer implicitement que « plus de plasticité » ou « plus de mémoire » améliore nécessairement l'efficacité, au risque de sur-concevoir des systèmes énergétiquement perdants. | La performance des mémoires continuerait d'être évaluée principalement en bits stockés et temps de rétention, sans métrique unifiée d'énergie nette mobilisable par bit et par échelle de temps. |

---

## 15. Références scientifiques vérifiables

 1. **Aurell, E., Mejía-Monasterio, C., & Muratore-Ginanneschi, P. (2011).** *Optimal Protocols and Optimal Transport in Stochastic Thermodynamics.* Physical Review Letters, 106(25), 250601. DOI: `10.1103/PhysRevLett.106.250601` (arXiv:1012.2037).
 2. **Boyd, A. B., Mandal, D., & Crutchfield, J. P. (2018).** *Thermodynamics of Modularity: Structural Costs Beyond the Landauer Bound.* Physical Review X, 8(3), 031036. DOI: `10.1103/PhysRevX.8.031036` (arXiv:1708.03030).
 3. **Hauser, H., Füchslin, R. M., & Nakajima, K. (2014).** *Morphological Computation: The Body as a Computational Resource.* In H. Hauser, R. M. Füchslin & R. Pfeifer (Eds.), *Opinions and Outlooks on Morphological Computation*, pp. 226–244.
 4. **Hoel, E. P., Albantakis, L., & Tononi, G. (2013).** *Quantifying causal emergence shows that macro can beat micro.* Proceedings of the National Academy of Sciences (PNAS), 110(49), 19790–19795. DOI: `10.1073/pnas.1314922110`.
 5. **Kolchinsky, A., & Wolpert, D. H. (2021).** *Dependence of integrated, instantaneous, and fluctuating entropy production on the initial state in quantum and classical processes.* Physical Review E, 104, 054107 (et extension aux circuits et algorithmes : *Mismatch cost of computing: from circuits to algorithms*, arXiv:2411.16088v1, 2024).
 6. **McGeer, T. (1990).** *Passive Dynamic Walking.* The International Journal of Robotics Research, 9(2), 62–82.
 7. **Müller, V. C., & Hoffmann, M. (2017).** *What Is Morphological Computation? On How the Body Contributes to Cognition and Control.* Artificial Life, 23(1), 1–24.
 8. **Ouldridge, T. E., Govern, C. C., & ten Wolde, P. R. (2017).** *Thermodynamics of Computational Copying in Biochemical Systems.* Physical Review X, 7(2), 021004. DOI: `10.1103/PhysRevX.7.021004` (arXiv:1503.00909).
 9. **Proesmans, K., Ehrich, J., & Bechhoefer, J. (2020).** *Finite-Time Landauer Principle.* Physical Review Letters, 125, 100602. DOI: `10.1103/PhysRevLett.125.100602` (arXiv:2006.03242) ; voir aussi *Optimal finite-time bit erasure under full control*, Phys. Rev. E, 102, 032105.
10. **Rocks, J. W., Pashine, N., Bischofberger, I., Goodrich, C. P., Liu, A. J., & Nagel, S. R. (2017).** *Designing allostery-inspired response in mechanical networks.* PNAS, 114(10), 2520–2525. DOI: `10.1073/pnas.1612139114` (arXiv:1607.08562).
11. **Van Vu, T., & Saito, K. (2023a).** *Thermodynamic Unification of Optimal Transport: Thermodynamic Uncertainty Relation, Minimum Dissipation, and Thermodynamic Speed Limits.* Physical Review X, 13, 011013. DOI: `10.1103/PhysRevX.13.011013` (arXiv:2206.02684).
12. **Van Vu, T., & Saito, K. (2023b).** *Topological Speed Limit.* Physical Review Letters, 130, 010402.
13. **Yan, G., Ren, J., Lai, Y.-C., Lai, C.-H., & Li, B. (2012).** *Controlling Complex Networks: How Much Energy Is Needed?* Physical Review Letters, 108, 218703. DOI: `10.1103/PhysRevLett.108.218703` (arXiv:1204.2401).

---

## 16. Limites de ces travaux et moyens nécessaires pour aller plus loin

1. **Inaccessibilité des registres GitHub :** la présente contribution n'a pas pu être recoupée avec le corpus complet ni avec `PORTEFEUILLE-20261229.md`. La première action utile lors de la confrontation collective sera d'identifier les recouvrements exacts et les écarts.
2. **Modèles jouets de petite dimension :** les vérifications numériques portent sur des systèmes à 6 degrés de liberté linéaires amortis, un canal de Markov binaire et un double puits scalaire. Le passage à des réseaux réels (élasticité non linéaire, grands graphes clairsemés, régimes sous-amortis avec impacts) nécessite des simulations dédiées.
3. **Absence de mesure du coût de préparation ($C_{\text{prep}}$) :** les seuils $N^*$ et $M^*$ supposent connus le coût ponctuel $W_{\text{reconfig}}$ et la cible/distribution $p$. Une théorie complète devra intégrer le coût thermodynamique et computationnel de *l'estimation* et du *calcul* de la reconfiguration.
4. **Exigence de précision sur l'énergie réelle vs énergie de commande :** pour P1, passer de la norme mathématique $\int \|u\|^2 dt$ à un bilan thermodynamique complet (puissance mécanique/électrique fournie, énergie stockée réversiblement, chaleur dissipée) exigera un formalisme **port-hamiltonien** avec dissipation explicite.
5. **Non-préjugé sur l'agencité ($b$) :** ce rapport confirme qu'il est fécond d'étudier d'abord les relations entre grandeurs existantes (énergie, entropie relative, distance de transport, Gramien, temps) sans imposer prématurément de grandeur unifiée $b$. Toute éventuelle définition ultérieure de $b$ gagnera à être testée contre les trois contre-exemples identifiés ici (invariance cachée, inversion temporelle $\tau_c$, régime oscillant rapide $T_{\text{env}} < M^*$).