# Architecture éditoriale comparée
Préparation, aucune section rédigée.

A. Phénomène puis contrat spécialisé, preuve, frontières et observations sélectionnées : recommandé, sous forme note scientifique, 6–9 pages si format IPL. B. Construction géométrique et toutes variantes : utile pour revue géométrique, risque de diluer la thèse ; variantes longues en supplément. C. Investigation théorie/computation/reconfiguration très large : inadéquate actuellement, risque d'extrapolation à des phénomènes dont le cycle de maturation a reconnu les explications déjà connues. Conserver la motivation K&D et une courte discussion.

Titres :
- Short Feasible Witnesses Can Require Linear Streaming Memory / Des témoins de faisabilité courts peuvent exiger une mémoire linéaire en flux.
- One-Pass Memory Lower Bounds for Promised-Feasible Affine Slab Constraints in Two Dimensions / Bornes inférieures de mémoire à une passe pour des contraintes affines en bandes garanties faisables en dimension deux.

Question : à une passe, combien de distinctions historiques doivent être conservées pour garantir un témoin après une contrainte imprévisible malgré faisabilité ? Thèse : une construction explicite sépare l'encodage du témoin et l'état total nécessaire. 

| Section | Argument / preuve | Figure / références | Placement |
|---|---|---|---|
| 1 Motivation | témoin vs préservation, problème précis | K&D §6.4, Luo | corps, 1 p |
| 2 Contrat | d=2, rationalité et bits, promesse, horizon | qualification 02, 03 | corps |
| 3 Construction | points paraboliques, sélection, vrais slabs | Fig01, preuves détaillées | corps 2 p |
| 4 Séparation | suffixe indépendant; disjonction; INDEX | Fig04, INDEX | corps |
| 5 Aléa | Fano, capacité fixe/longueur variable | 03 | corps, détail annexe |
| 6 Comparaison | Luo décision vs témoin promis, Helly1D | Luo §VI, K&D | corps |
| 7 Frontières | relaxation, grille, dyadique, relecture | Fig02 ; 05 | corps bref, annexe preuves |
| 8 Expérimentation | contrôles exacts et observations non universelles | Fig03, scripts historiques | corps bref, supplément |
| 9 Discussion | portée B, limites précision/contrat, perspectives G | maturation 5e9534d | corps |

Allocation indicative, ajuster après choix de revue et longueur réelle. Ne pas rédiger ni promettre acceptation. Banque des preuves et vérifications, non nouvelles contributions par corollaire.
