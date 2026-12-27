# Deuxième campagne — Relations fondamentales entre les sciences
Direction scientifique : Ir Gilbert BEMWIZ. 27 décembre 2026.
Base : [première campagne](../recensement-phenomenes-2026-12-27/README.md), commit 87d744b37886d058fe90f01511b6f02cde23b907. Aucune archive modifiée. JERPAT-9 demeure objet d'expériences de pensée, non appareil construit.

## Résultat de la campagne
Les 65 fiches distinctes ont été reprises une à une (35 O, 5 R, 25 F), y compris les 43 initialement archivées, 15 suspendues et 7 regroupées dans Q-CARB/Q-IF. Contrôle déterministe des IDs des inventaires sources et de la nouvelle matrice : 65/65, aucune omission, aucun doublon. L'alias R01→O33 reste non compté. Les observations et les décisions de la première campagne restent intactes. 
Sept mécanismes transversaux, 21 couples interclasses examinés et réduits sans explosion combinatoire. La matrice rattache les grandeurs, unités locales, relations classiques et interactions pertinentes à chaque fiche. Sept étalons historiques ont été examinés à partir de sources primaires accessibles et références, et deux contrats quantitatifs ont été éprouvés après recherche des antériorités. Pas de nouvelle variable d'agencité.

### P1 — Mémoire thermomécanique à horizon borné
Modèle harmonique suramorti, sollicité par entrées indépendantes et thermostat fluctuation-dissipation. Les capacités de restitution linéaire récentes et totales sont exactement
C_H=q(1−x^H)/(q+1−x), C_∞=q/(q+1−x),
avec q=2W/(k_BT), W travail moyen injecté dans le potentiel par entrée, x=exp(−2Δ/τ), H nombre d'entrées récentes dont l'actuelle. U_ex=W/(1−x) est l'énergie moyenne potentielle excédentaire. Le maximum H≥2 résout une équation monotone unique ; le plafond de stockage donne un optimum explicite par troncature et se combine avec le maximum de travail. Le maximum agrégé sur toute l'histoire et le maximum à horizon fini peuvent diverger. Plusieurs modes donnent une borne de capacité en fonction de l'énergie stockée, de T, de la dimension et du spectre des excitations. Ce résultat a un contrat physique explicite et une conséquence vérifiable : temps de relaxation optimal, pas simplement le plus long possible.
Verdict : démonstration conditionnelle dans un modèle. La géométrie de régression, les limites de capacité, la fluctuation-dissipation et les compromis temporels préexistent. La frontière particulière à plafond de travail/stockage et horizon constitue une spécialisation analytique intéressante, mais sa nouveauté internationale et sa portée scientifique indépendante ne sont pas établies. Ne pas revendiquer priorité. Pas d'avantage sur le meilleur modèle existant démontré.

### P2 — Frontière précision-délai-dissipation
Un capteur binaire suit un milieu à commutation stochastique ; fixation du délai et d'un plafond de vitesse interne. Expression exacte de la corrélation maximale et du flux dissipatif minimal requis pour une précision donnée sous bilan détaillé local. Une augmentation du budget énergétique ne supprime pas le plafond cinétique. 
Verdict : conséquence directe du réseau de Barato-Hartich-Seifert, 2013, figure 1 et équations (3)–(4), et de l'autocorrélation exponentielle. Les relations énergie-vitesse-précision ont de solides antériorités ; aucune contribution indépendante. Clôture.

## Qualification effective
- P1 : 1 600 280 comparaisons de grille, 10 000 spectres, 20 simulations stochastiques OU (4 configurations, 5 répétitions, 120 000 points chacune après 3 000 de chauffe), en JS V8. Les résultats du modèle et le code sont conservés. Dispersion reportée, pas d'inférence statistique sur des dispositifs physiques.
- P2 : 90 052 comparaisons sur grilles et 134 combinaisons impossibles identifiées, bilan stationnaire vérifié.
- Au total 1 690 332 comparaisons de grilles et 10 000 vérifications spectrales (pas 1,7 million d'expériences physiques) ; aucune violation numérique des expressions candidates. Les preuves exactes hors grille sont détaillées dans les dossiers. Aucun appareil ni nouvelle mesure physique ; aucune dépense et aucune exécution matérielle de JERPAT.
- Recherche de textes primaires et d'antériorités ciblées, y compris Ganguli et al., Dambre et al., Rodan et al., Govern & ten Wolde, Still et al. et Barato et al. Elle n'est ni systématique exhaustive ni suffisante pour certifier absence mondiale d'équivalent. Sources et limites dans chaque étude.
- Contre-expertise analytique intégrée : capacité à horizon infini n'implique pas capacité dans une fenêtre ; énergie seule ne détermine pas la mémoire ; sans contrat physique, pas de généralisation des bornes ; information de trajectoire n'est pas précision instantanée. Aucune contre-expertise humaine ou agent indépendant supplémentaire n'a été exécutée dans cette deuxième campagne. 

## Valeur contrefactuelle
Avant, le monde connaissait déjà les mécanismes thermiques, la mémoire de réservoir, les canaux gaussiens, les limites d'information et les lois de perception sous ressources.
Après, le programme dispose d'une carte des 65 fiches orientée grandeurs et relations, deux frontières exactes conditionnelles et d'un optimum explicite de relaxation qui permet de calculer une mémoire récente à budget et horizon imposés dans un modèle physique élémentaire. Il dispose aussi d'un contre-exemple à la confusion entre mémoire agrégée et récente. L'utilisateur du modèle peut sélectionner le temps de relaxation au lieu de chercher sur grille ; une régression/covariance classique fournit déjà les mêmes prédictions. La valeur d'ingénierie réelle reste à mesurer sur dispositif.
Sans ces travaux, le programme perdrait une synthèse traçable et une formule analytique de dimensionnement ; il n'est pas établi que les sciences internationales perdraient une connaissance majeure inaccessible par leurs méthodes. 
**Arbitrage : une relation spécialisée de modèle à conserver (P1), une déduction classique à archiver (P2), aucune loi fondamentale originale internationalement établie.** Ne pas prolonger pour multiplier les théorèmes. La validation P1 est définie mais pas lancée sans données/calibrations réellement appropriées. Q-CARB et Q-IF de la première campagne restent conditionnelles, non réouvertes, sans impacter leurs décisions.

## Livrables
1. [Matrice des 65 fiches](01-MATRICE-65-FICHES.md).
2. [Étalons historiques et filtre](02-ETALONS-ET-ANTERIORITES.md).
3. [P1, preuves, limites et protocole](03-P1-MEMOIRE-THERMOMECANIQUE.md), [code](p1-verification.js), [résultats](p1-resultats.json).
4. [P2, preuve et antériorités](04-P2-CAPTEUR-DELAI-DISSIPATION.md), [code](p2-verification.js), [résultats](p2-resultats.json).
Reproduction : exécuter node p1-verification.js et node p2-verification.js ; les graines et paramètres sont dans le code. Les scripts produisent les JSON, à comparer aux résultats conservés (arrondis machine possibles).
