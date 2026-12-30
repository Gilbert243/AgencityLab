# Ce que nos trois articles permettent d'anticiper

**Direction scientifique : Ir Gilbert BEMWIZ — 30 décembre 2026**

Synthèse de l'investigation complémentaire. Trois lectures indépendantes des manuscrits et de leurs archives, 30 fiches de prédictions candidates (10 par article, 14 rubriques par fiche), neuf pistes majeures sélectionnées, les autres conservées. Pas d'expérience physique réalisée. Les valeurs sont calculées dans des modèles explicites, non des mesures. Une priorité mondiale reste à qualifier.

## 1. Trois questions, trois mécanismes

| Article | Question pratique | Résultat et frontière |
|---|---|---|
| M-SLAB | Que faut-il conserver avant une demande future ? | Un témoin court peut nécessiter un historique long parce que le dernier contrôle choisit entre des ensembles de solutions disjoints. Sous une promesse de faisabilité, deux coordonnées ne suffisent pas à borner l'information historique. |
| Dynamic Memory Frontier (DMF) | Comment organiser une mémoire qui oublie et ne reçoit le signal que par quelques voies ? | Une frontière exacte entre contraction, spectre, rang d'écriture, variance et horizon. Le meilleur choix dépend de ce qu'il faut reconstruire. |
| Heterogeneous Memory Adaptation (HMA) | Déplacer des données entre des cellules de fiabilité différente améliore-t-il leur usage ? | Pour une seule décision terminale scalaire, dans le contrat établi, une affectation fixe optimale existe. Plusieurs échéances ou garanties séparées changent le problème. |

Le point commun est la séparation entre **ce qu'un système conserve**, **comment il le conserve** et **ce que l'on lui demandera**. Il ne justifie ni une formule universelle de l'agencité, ni une équivalence entre mémoire électronique, humaine, biologique et matérielle. Une mesure de variance n'est pas un nombre de bits ; un taux de réussite n'est pas de l'énergie.

## 2. M-SLAB : une solution courte ne signifie pas une mémoire courte

### P1. Deux tolérances, deux effets (MS-P01)

Imaginons un banc de réglage dont les contrôles anciens restent obligatoires, puis une dernière demande connue seulement à la fin. Deux augmentations normalisées de tolérance, α pour anciennes contraintes et β pour la dernière, n'ont pas le même effet. Pour la famille continue exacte de l'article, N=2T, M=40N²+4N+4, la séparation historique persiste si Mα+β<1. À Mα+β≥1, un témoin commun existe, indépendant de l'histoire. Cette frontière asymétrique est une nouvelle déduction interne, non une nouvelle loi physique. Pour T=4, M=2596 : le seuil correspond à α=1/2596 avec β=0, ou β=1 avec α=0. L'amplification est issue de la normalisation du problème, pas d'une comparaison de coûts ou d'unités mécaniques.

Contre-vérification : la borne σᵢ(x−mᵢ)≤(Mα+β−1)/8 explique la séparation ; à l'égalité, le témoin médian de la preuve satisfait toutes les contraintes. En plus du contrôle du dossier (680 témoins, 14 960 contrôles historiques), une implémentation entière distincte avec BigInt et β=k/7, T=1…12, a validé 624 témoins et 10 400 contrôles historiques sans divergence. Cela complète la preuve, ne remplace pas sa relecture spécialisée.

Test : calcul rationnel exact ou LP certifié autour de la frontière, puis représentation de bandes sur écran. Un témoin commun certifié strictement sous le seuil, ou le témoin de frontière non admissible, contredirait la conséquence mathématique dans son contrat. En pratique une erreur métrologique peut d'abord invalider le modèle.

### P2. Le carnet des futures demandes (MS-P02)

Dans le jeu exact, l'historique contient 64 choix indépendants. Si seuls huit indices publics peuvent être demandés et que la liste est connue avant l'effacement, les huit décisions suffisent comme distinctions historiques ; si chacun des 64 peut être demandé seulement après, la garantie redevient 64 bits. Le compteur, le menu et l'état de contrôle ne sont pas gratuits; il s'agit des distinctions historiques après le préfixe. Cette conséquence est proche de l'INDEX et de la compression conditionnelle classiques.

Test : jeu de T=8, menu de trois indices, 256 historiques et 768 demandes autorisées. Vérifier une conception à trois bits contre toute conception à deux bits, puis élargir le menu après la coupure. Un encodage garanti à moins de trois bits, sans autre trace et pour toutes les projections, contredirait le contrat.

### P3. Deux cadrans de cent positions (MS-P03)

Un réglage final comporte deux coordonnées, mais deux cadrans de 100 positions ne disposent que de 10 000 états historiques discernables. Dans la famille exacte de M-SLAB, 14 choix indépendants donnent 16 384 histoires à distinguer : les deux cadrans seuls ne peuvent garantir chaque réponse. À 13 choix, 8192 états suffisent à coder ces choix. La sortie finale est calculée séparément avec résolution suffisante; aucun autre support historique n'est permis.

Test : dispositif numérique fermé puis maquette sans action sur une machine réelle. Auditer électronique, journaux, temps, compteurs, rémanence et résolution. Une réussite universelle avec seulement 10 000 états prouverait que l'hypothèse de fermeture ou une autre correspondance est erronée, ou exigerait une contre-expertise de la preuve; ce n'est pas un jugement sur la mémoire d'une personne.

## 3. Dynamic Memory Frontier : écrire, oublier, reconstruire

### P4. Quatre capteurs et une voie d'écriture (DMF-01)

Si un dispositif linéaire stationnaire n'a qu'une voie d'écriture fixe et s=α²≤0,5, son spectre signal doit respecter λ₂≤0,5λ₁. Un exemple mesurable : spectre estimé (2 ; 1,3 ; 0,65 ; 0,29), erreur absolue ≤0,05, alors λ₂ min=1,25 >0,5×2,05=1,025. On peut exclure cette description particulière, non identifier automatiquement un vrai câble supplémentaire. Un changement de direction des écritures ou un bruit non conforme peut produire une autre covariance.

Test : dispositif linéaire à quatre états/capteurs, entrées blanches, estimation et blanchiment du bruit stationnaire, contrôle de la contraction et de l'incertitude spectrale. Une violation certifiée exclut le modèle fixe à une voie ; ne pas interpréter le résultat comme causalité observée ni mesure de bits. Cette utilisation inverse est précise, mais l'inégalité et ses outils spectraux ont des antériorités.

### P5. Faut-il oublier ou faire circuler le signal ? (DMF-03)

Deux cellules, mêmes plafonds Q≤1,5 et q≤0,75, s=0,5. À l'horizon H=2 (retard zéro inclus), la chaîne ouverte atteint un score 0,701299, contre 0,625 pour le cycle. À H=3, le cycle atteint 0,71875 et dépasse cette chaîne ouverte (0,701299). À horizon infini, le cycle atteint 0,833333. Même plafond et injection, mais stockage effectivement réalisé distinct ; le score est une somme de réductions d'erreur relatives sans unité, pas un taux de réussite. L'optimum global H=3 avec ces deux plafonds et n=2 n'est pas établi : c'est une comparaison entre deux architectures.

Test : simulation ou circuit basse tension équivalent, lire exclusivement l'état courant, appliquer des entrées standardisées et bruit indépendant selon le contrat, évaluer la reconstruction des H derniers signaux. Contrôle : égaliser les plafonds, pas supposer même consommation électrique. Comparer à un shift registre/cycle classique et tester l'intervalle de confiance du contraste.

### P6. Deux modes physiques et la réciprocité (DMF-04)

Un système passif à relaxation symétrique positive (facteurs propres dans [0,1 ; √0,5]), deux modes, une voie d'écriture et Q=2 a une borne C∞≈0,832732. Une architecture cyclique abstraite sous les mêmes plafonds peut atteindre 0,971429. Le cycle n'est pas automatiquement physiquement réalisable par deux ressorts passifs ou un réseau RC réciproque. C'est un contrôle classique de l'applicabilité physique, pas une découverte thermodynamique.

Test : comparer un modèle de relaxation réciproque à un modèle de propagation cyclique, contrôler les valeurs propres, covariance et bruit. Mesurer séparément l'énergie et le coût si un dispositif réel est utilisé. Une valeur au-dessus de la borne dans un système supposé réciproque impose de vérifier la classe et les hypothèses, sans attribuer automatiquement un avantage énergétique.

## 4. Heterogeneous Memory Adaptation : protéger maintenant ou plus tard

### P7. Le poids d'une échéance change la bonne décision (H02)

Deux signes binaires, une seule cellule plus fiable, deux intervalles : corrélations forte s=0,8 et faible r=0,2 par intervalle. Si une tâche doit restituer X₁ à la première échéance et X₂ à la seconde, le basculement entre « protéger X₁ puis X₂ » et « protéger X₂ tout le temps » se produit lorsque le rapport des poids w₁/w₂ dépasse s. Poids égaux : rotation 74 % contre 71 % au meilleur fixe ; poids 0,5:1 : rotation 68,67 % contre 74,67 %. Ces valeurs supposent les taux de flips symétriques, l'absence de coût et d'erreur de transfert et des lectures contemporaines sans rétroaction. Ce seuil est une conséquence quantitative du contrat et non validation d'un dispositif.

Test : quatre programmes (11,22,12,21), deux échéances, même état initial, estimer s et r indépendamment ; vérifier le changement de signe du contraste autour de 0,8. Si le transfert est perturbateur ou coûteux, il faut un autre modèle.

### P8. La moyenne peut cacher la fragilité (H03)

Une seule échéance, deux signes et une protection. Sur l'horizon complet, s=0,8, r=0,2. Pour la pire tâche d'une configuration fixe, la réussite est 60 %. Rotation équilibrée : 70 %. Tirage au sort du placement fixe, label connu : moyenne par tâche 75 %, mais pire tâche par configuration toujours 60 %. En revanche, la probabilité de réussir les deux signes ensemble est 54 % en fixe contre 49 % en rotation. On ne peut donc pas passer d'une moyenne à une garantie par configuration, ni d'une garantie individuelle au succès conjoint. Le théorème scalaire terminal ne dit pas le contraire.

Test : même distribution initiale indépendante, comparer les programmes, enregistrer le label, calculer trois critères séparément. Préenregistrer les objectifs avant l'essai. Le critère de contradiction porte sur les probabilités et le modèle d'indépendance, pas sur une appréciation générale de la qualité.

### P9. Le temps total ou l'ordre des protections ? (H06)

Pour deux dispositifs bistables idéalisés, si les fluctuations sont des flips symétriques indépendants à taux exponentiels et si changer de protection ne perturbe pas le signe, seul le temps dans chaque classe fixe le canal terminal. Dans un exemple avec s=0,8 et r=0,2 par demi-horizon, inverser l'ordre à durées égales laisse la réussite individuelle à 58 % et la probabilité de parité correcte à 51,28 %. L'invariance est cohérente avec les processus à deux états classiques ; l'intérêt est de tester si un support réel entre dans le contrat.

Test : calibrer les taux des états, effet de commutation, stationnarité, autocorrélation et indépendance des deux composants. Comparer des séquences à durées strictement égales mais ordre inversé. Préfixer une marge d'équivalence et des intervalles de confiance; une absence de significativité n'est pas une preuve d'équivalence. Le bruit télégraphique exponentiel mesuré dans certains dispositifs ne valide pas à lui seul ces hypothèses. Si l'ordre compte, chercher le biais, les effets de commutation et le couplage avant toute conclusion sur une nouvelle physique.

## 5. Comparaison et prochaine étape proportionnée

Les rapports ne sont pas trois théories unifiées. M-SLAB traite une limite informationnelle exacte sous promesse de faisabilité, DMF une frontière de reconstruction linéaire dans une classe de transitions, HMA une comparaison d'expériences statistiques sous rétention exponentielle. Le premier peut diagnostiquer une spécification de mémoire, le second exclure une architecture supposée, le troisième distinguer ce que le calendrier et le critère rendent utile. Le monde avant disposait d'INDEX, de l'interlacement, de la comparaison de Blackwell, de l'optimisation et des modèles physiques spécialisés. Après, ces manuscrits et leurs extensions proposent des contrastes mathématiques précis qui réunissent certaines de ces contraintes. Sans eux, ces sciences ne perdraient aucune loi universelle démontrée ; elles manqueraient certains témoins, seuils et protocoles explicites.

Priorité proposée : (1) contre-expertise humaine de la frontière asymétrique M-SLAB, puis test rationnel sur la frontière ; (2) diagnostic spectral et inversion de l'horizon DMF sur un banc computationnel linéaire ; (3) seuil HMA et objectifs divergents numériquement, puis étalonnage bistable seulement si un dispositif civil approprié et réellement accessible justifie le modèle. Aucun achat ou laboratoire supplémentaire n'est engagé. Les témoins physiques les plus attractifs ne sont pas déclarés confirmés, et l'échec d'un appariement modèle-réalité est conservé comme résultat négatif.

### Dossiers complets et patrimoine

- [M-SLAB — 10 fiches, 3 majeures et contre-exemples](https://github.com/Gilbert243/AgencityLab/blob/ddd5eb6dd25f32a9fa915ffd2b548bf1439f7831/research/systems-hybrids/requalification-phenomenes-fondamentaux/recherche-contributions-originales/qualification-m-slab/complement-predictif-20261230/README.md).
- [Dynamic Memory Frontier — 10 fiches](https://github.com/Gilbert243/AgencityLab/blob/5a811954b544f4d063a45ee7a86b44dad64a7531/research/systems-hybrids/organisation-memoire-physique/complement-predictif/dynamic-memory-frontier/README.md).
- [Heterogeneous Memory Adaptation — 10 fiches](https://github.com/Gilbert243/AgencityLab/blob/5a811954b544f4d063a45ee7a86b44dad64a7531/research/systems-hybrids/organisation-memoire-physique/complement-predictif-heterogeneous-20261230/README.md).

Les dossiers détaillés contiennent les 30 fiches et les 21 autres pistes (y compris les impossibilités, résultats classiques, analogies et échecs), les antériorités avec le niveau réel de lecture, hypothèses, alternatives, protocoles et limites. Les nombres présentés ici ont été contre-vérifiés arithmétiquement lorsqu'ils sont issus de comparaisons simples. Aucun manuscrit n'a été modifié. Pas de publication externe.
