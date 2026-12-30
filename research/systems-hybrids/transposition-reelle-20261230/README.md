# Transposition scientifique et utilité réelle des trois résultats
Direction scientifique : Ir Gilbert BEMWIZ · 30 décembre 2026

## Verdict

Les trois prédictions sélectionnées sont MS-P01 (M-SLAB), DMF-03 (Dynamic Memory Frontier), H02 (Heterogeneous Memory Adaptation). L'étude a confronté 23 situations provenant de plusieurs disciplines (8 + 7 + 8) à leurs mécanismes réels et aux solutions classiques. **Aucune application opérationnelle nouvelle suffisamment justifiée n'est retenue.** Une seule piste, la calibration de capteurs de qualité de l'air, montre le mécanisme qualitatif MS-P01 à partir de mesures réelles ; la frontière numérique particulière du théorème n'y est pas applicable. Ce verdict préserve les résultats formels dans leurs hypothèses ; il ne constitue ni une réfutation des manuscrits ni une revendication de priorité.

Les documents de référence sont les [30 fiches et neuf prédictions](https://github.com/Gilbert243/AgencityLab/blob/48e5dd1c638b41b326e9b403c4d0d7a5bcfc13a6/research/systems-hybrids/requalification-phenomenes-fondamentaux/complement-predictif-trois-articles-20261230/RAPPORT-TRANSVERSAL.md). Les manuscrits originaux et historiques restent sur leurs branches scientifiques.

## 1. M-SLAB — quand une mesure nouvelle rend une ancienne distinction nécessaire

**Situation réelle examinée :** calibration de capteurs chimiques de qualité de l'air. Un capteur fournit une réponse électrique ; un instrument de référence indique une concentration. Un réglage linéaire (pente et intercept) doit satisfaire des observations antérieures puis un contrôle ultérieur. Deux périodes d'observation peuvent admettre un réglage commun aujourd'hui, tandis qu'une observation nouvelle impose demain un réglage différent pour chacune, sans qu'aucune période prise séparément devienne impossible.

Le corpus [UCI Air Quality](https://doi.org/10.24432/C59K5F) (Vito, 2008) contient des réponses de capteurs réellement collectées à côté d'un analyseur de référence en Italie en 2004–2005. Archive exacte SHA-256 `d4a64013fb385288a8a48d9d193ca7079b2e1bbddf6f8d458feb8c08ab2b8a2a`, CC BY 4.0. 9 357 lignes datées lues, 7 344 paires CO/capteur exploitables après exclusion des valeurs manquantes. 190 blocs chronologiques disjoints de 49 heures : deux préfixes disjoints de 24 heures puis un contrôle ; 131 blocs admissibles. Neuf couples de tolérances exploratoires, 1 572 problèmes d'optimisation linéaire exécutés. 677 profils satisfont les trois conditions préalables de comparaison, dont 670 conservent une solution commune après contrôle et **7 sur 1 179 profils explorés, dans 6 blocs distincts, la perdent**.

Exemple du 14–16 mars 2004 : à 1 mg/m³ de tolérance historique et 0,1 mg/m³ finale, erreur historique minimax commune avant le contrôle 0,9123 ; après le contrôle elle doit atteindre au moins 1,3079457. Chaque historique isolément reste admissible (0,9393 et 0,6723). Une augmentation de la tolérance ancienne ou finale de 0,3079457 mg/m³ rend de nouveau possible un réglage commun dans cet exemple. Dans d'autres blocs, les deux augmentations diffèrent : 0,0466495 contre 0,1274648, puis 0,0605816 contre 0,2659574. Il n'existe donc pas un coefficient M universel déterminé par les données.

**Épreuve de contournement :** l'intersection des bandes de calibration, représentée par un polygone convexe exact, suffit à conserver les contraintes nécessaires dans ce modèle. 21 calculs d'enveloppe ont confirmé les décisions ; 35 certificats primal-dual rationnels vérifient les optima. Sur les exemples retenus, la représentation JSON rationnelle des polygones occupe 1 824 octets contre 5 995 pour les couples complets (~69,6 % de réduction). Ce sont des tailles de sérialisation choisies, non des mesures de RAM, énergie ou temps. Une archive ou une méthode d'identification par ensembles peuvent être plus pratiques. Le théorème Mα+β=1 ne s'identifie pas au contrat expérimental : échelle, distribution des contraintes, incertitude métrologique et indépendance des histoires diffèrent.

**Monde avant/après/sans :** la faisabilité robuste et l'identification ensembliste connaissaient déjà les intersections et bandes. Le résultat attire l'attention sur la séparation tardive et permet une expérience de données reproductible ; le monde conserve la solution classique même sans notre formule. Il n'est pas démontré que notre théorème simplifie la calibration en service.

**Protocole prospectif :** fixer avant consultation les fenêtres, le modèle, les tolérances justifiées par la métrologie, les requêtes futures autorisées et le budget de rétention ; comparer historique complet, enveloppe convexe, résumé simplifié ; vérifier les cas où un ancien résumé accepte les deux régimes à tort, mesurer coûts réels et erreurs. Ne retenir un gain que si supérieur au comparateur simple. Les tolérances et sept profils actuels sont exploratoires a posteriori et ne fournissent ni taux de population ni preuve physique du seuil exact.

[Registre des huit situations, références, programmes, données dérivées et contre-expertise](https://github.com/Gilbert243/AgencityLab/tree/c0757659a84771ff3eb08907ce82850db76ff4e2/research/systems-hybrids/requalification-phenomenes-fondamentaux/recherche-contributions-originales/qualification-m-slab/transposition-utile-MS-P01-20261230)

## 2. DMF-03 — le bon temps de mémoire dépend de l'architecture et du bruit

La situation réelle la plus proche est le calcul de réservoir à rétroaction dans des dispositifs analogiques. [Riou et al., Physical Review Applied, 2019](https://doi.org/10.1103/PhysRevApplied.12.024049) ont déjà étudié expérimentalement l'utilité d'une rétroaction réglable sur un nano-oscillateur pour des tâches de reconnaissance de motifs. Il ne s'agit pas de notre modèle à deux cellules, linéaire, à covariance stationnaire de bruit normalisée. Les expériences publiées n'établissent pas notre horizon de renversement.

Dans le contrat du manuscrit, deux cellules, q=0,75, s=0,5, plafonds Q≤1,5 : à horizon H=2, chaîne ouverte 0,701299 > boucle 0,625 ; à H=3, boucle 0,71875 > chaîne 0,701299. Les 80 008 points calculés montrent cependant que cette comparaison binaire n'est pas une règle d'optimalité : une circulation partielle r=0,4, Q=1,40625 donne 0,719835 à H=3. La meilleure valeur sur la grille est légèrement supérieure encore. Si l'on impose au contraire le même bruit d'innovation brut, hors contrat initial, la limite à horizon infini peut être 0,933333 pour l'ouvert et 0,833333 pour le cycle : la conclusion change. La consommation réelle de ressources n'est pas identique sous les seuls plafonds.

**Épreuve de contournement :** mémoire numérique tampon, filtres de Wiener, choix classique du gain de rétroaction et optimisation du Gramien sont des comparateurs sérieux. Ne pas vendre la circulation ou l'oubli utile comme une découverte. Le phénomène de rétroaction déjà observé ne justifie pas une nouvelle loi physique sur la seule base du modèle.

**Monde avant/après/sans :** la mémoire finie, l'interférence et le réglage de rétroaction étaient bien étudiés. Les chiffres ci-dessus donnent une frontière diagnostique explicite dans un modèle étroit ; la comparaison de gain partiel et le contre-exemple de bruit empêchent une recommandation binaire erronée. Aucun bénéfice matériel supplémentaire par rapport à la synthèse classique n'est démontré.

**Protocole de reprise :** banc numérique ordinaire à deux états, source indépendamment calibrée, estimation du bruit stationnaire, lecture linéaire et même plafonds ; comparer ouvert, cycle, gain partiel balayé et mémoire numérique de même coût. Comparer les erreurs pour H=2,3,… ; tester le changement de modèle de bruit. Une réalisation analogique ne devient pertinente que si le contrat et le coût complet sont identifiés, et non parce que la simulation retrouve ses propres équations.

[Registre des sept situations, 14 références, script et résultat](https://github.com/Gilbert243/AgencityLab/tree/9c13524f4dd44dc4de0373555628acf07eed2de5/research/systems-hybrids/organisation-memoire-physique/complement-predictif/dynamic-memory-frontier/transposition-utile-20261230)

## 3. H02 — protéger une information à l'instant de son usage

La proximité physique la plus forte est la mémoire magnétique commandée : [El Valli et al., Tunable Random Telegraph Noise in Stable Perpendicular Magnetic Tunnel Junctions](https://arxiv.org/abs/2509.13458) décrivent des jonctions à rétention/rates de fluctuation réglables, avec temps de séjour d'environ 29 ns à plus de 2,3 µs. Ce dispositif n'établit pas l'indépendance des deux mémoires, le canal markovien exact, une seule protection disponible, les coûts de commutation ni la décision à échéances distinctes. Une corrélation secondaire vers 144 ns est rapportée : le modèle ne doit pas être imposé.

Le seuil théorique w₁/w₂>s distingue l'intérêt du déplacement dans le contrat binaire exact. Pour illustrer numériquement la distance au réel, les temps de séjour publiés τ≈2300 et 28,8 ns ont été injectés dans deux approximations (continue et discrète) sur 10 durées. 280 comparaisons/4 480 trajectoires de flips vérifiées. Sur la grille, l'avantage idéal maximum de rotation atteint 0,824 point de pourcentage en continu (48 ns) et 0,767 point en discret (38,4 ns). À 48 ns en discret, gain 0,359 point. Si deux protections fortes sont disponibles, le score théorique de 96,976 % dépasse très largement la rotation 74,833 %. Ces scores ne sont pas des taux observés sur dispositif.

**Épreuve de contournement :** ne pas provoquer de flips lorsqu'une rétention stable est possible ; conserver les deux informations dans des cellules stables ou un support auxiliaire, ou les relire/corriger selon les techniques usuelles. La contrainte de protection unique doit émerger d'un budget réel. DRAM, SRAM, flash, calcul intermittent et systèmes de capteurs présentent des mécanismes différents.

**Monde avant/après/sans :** la rétention réglable et l'allocation de protection étaient déjà connues. H02 donne un seuil simple et falsifiable pour un contrat mathématique particulier. Il évite une décision sous-optimale dans ce contrat, mais aucun domaine n'a encore montré que le choix forcé procure un gain net face aux solutions usuelles.

**Protocole de reprise :** si un système réel atteste une ressource unique, deux tâches véritablement indépendantes et des échéances distinctes, calibrer sur données séparées les taux, les coûts et les dépendances, puis comparer aveuglément fixe, rotation, double protection, stockage auxiliaire et méthode optimale classique. Une divergence dans les modèles continus/discrets impose de vérifier ces hypothèses avant d'interpréter le seuil.

[Registre des huit situations, neuf sources, script et résultat](https://github.com/Gilbert243/AgencityLab/tree/9c13524f4dd44dc4de0373555628acf07eed2de5/research/systems-hybrids/organisation-memoire-physique/transposition-reelle-h02-20261230)

## Qualification, traçabilité et décision finale

| Recherche | Situations | Vérification réalisée | Décision |
|---|---:|---|---|
| MS-P01 | 8 | Corpus public, 1 572 LP, 35 certificats rationnels, 21 enveloppes | Témoin empirique post-hoc du mécanisme, réserve prospective |
| DMF-03 | 7 | Calculs 80 008 points et 45 combinaisons de seuils | Réserve, modèle réel non identifié |
| H02 | 8 | 280 comparaisons et 4 480 chemins de flips | Réserve, ressource unique non établie |
| Total | 23 | Aucune nouvelle mesure physique | Zéro application opérationnelle qualifiée |

Les trois dossiers ont été produits indépendamment. Contre-vérifications de coordination : lecture des sources primaires UCI, Riou/NIST et A-sMTJ ; rejeu intégral du code UCI et des deux certificats/enveloppes, trois JSON identiques octet pour octet ; rejeu Node DMF JSON identique ; rejeu Node H02 177 valeurs numériques, écart maximal 2,22·10⁻¹⁶, zéro divergence au seuil 10⁻¹². Ces contrôles confirment les calculs, pas la validité externe d'une nouvelle application.

Les résultats défendables, programmes et données dérivées sont consolidés par ajouts documentaires sur main, sans écraser les branches, manuscrits, travaux A/B ni autres recherches. Les sources historiques sont épinglées par SHA. Aucun nouveau dépôt scientifique externe, aucune mesure physique, aucune dépense matérielle. Une réouverture ne se justifie que si un besoin réel et une contrainte mesurable rendent les solutions classiques insuffisantes ; la piste UCI est la plus directement vérifiable avec un ordinateur ordinaire. Ne pas élargir le portefeuille au-delà de ces conditions.
