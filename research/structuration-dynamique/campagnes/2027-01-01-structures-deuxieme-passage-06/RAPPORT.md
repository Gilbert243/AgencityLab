# Campagne scientifique 06 — Construction et confrontation de structures mathématiques candidates
**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab**  
**Date : 1er janvier 2027.** Branche de recherche `research/structuration-dynamique`.

## 1. Objet, continuité et méthode

Nous étudions les structures avant leurs applications : configurations, transformations, compositions, équivalences, possibilités et contraintes de réalisation. Nous n'avons ni imposé une équation de l'agencité ni recherché une régression entre grandeurs. La base de travail est le mandat du deuxième passage (8132c2411eaf968c3d264d29dea4e2881f4a9d59), le premier passage (0ee919bc67f6dfc6e6ae7b38ad1b818e439ffdcf), le plan (498be5ccfdd4da5e7b48625150eff49fd6037798) et le socle (9791de605b17c44c3c21f2aa06473b8f326c7ce1). Les travaux historiques restent intacts.

Six agents ont construit des objets séparément : les trois paires de territoires complémentaires, le triple, et deux investigations transversales de compatibilité/transformations. Quatre lectures contradictoires ont ensuite confronté les constructions. La coordination a vérifié les programmes, explicité des rapprochements, testé des contre-exemples résiduels et regroupé les familles communes. Les registres des 26 démarches, 31 soupçons, 18 stratégies et 38 phénomènes ont été consultés pour orienter et contester les constructions, avec une revue explicite des éléments qui ne figuraient pas directement dans les premières séances. Consulter [la revue résiduelle](coordination/EPREUVES-REGISTRES-RESIDUELS.md) et les traces de chaque investigation. Cela ne signifie pas que chaque phénomène ait fait l'objet d'une nouvelle expérimentation, ni que l'ensemble des deux volumes historiques ait été relu indépendamment par chacun des agents. Aucune requalification matérielle ni preuve nouvelle de la théorie elle-même n'a été menée.

## 2. Résultats dans les sept territoires

| Territoire | Structures principales construites | Rapport |
|---|---|---|
| Mécanique | Fibrés/holonomie; quotients variationnels; cônes de contraintes | [T1–T4](T01-T04/RAPPORT.md) |
| Thermodynamique | Ordre des transformations passives; jets de constitutions; processus à canaux marqués | [T2–T6](T02-T06/RAPPORT.md) |
| Électromagnétisme | Recollement de traces; réalisations spectrales; relations de diffusion | [T3–T5](T03-T05/RAPPORT.md) |
| Mécanique–thermodynamique | Formes différentielles; transport de distributions contraint; majorisation | [T1–T4](T01-T04/RAPPORT.md) |
| Mécanique–électromagnétisme | Cotangent magnétique; dualités et stabilité; ensembles numériques de forces modales | [T3–T5](T03-T05/RAPPORT.md) |
| Thermodynamique–électromagnétisme | Géométrie de stabilité par dualité; transport pair/impair; ports énergétiques et thermiques | [T2–T6](T02-T06/RAPPORT.md) |
| Composition des trois | Relations globales, chemins avec ressources, quotient expérimental, crochets emboîtés, hypergraphes conditionnels, stabilisateurs, rang/continuité et compatibilité cyclique | [T7](T07/RAPPORT.md), [transformations](indep-triple-transformations/), [compatibilité](indep-compatibilite/) |

23 entrées principales, cinq compléments indépendants et un cycle complémentaire : 29 entrées décrites, 25 unités provisoires après quatre regroupements structurels. Voir [cartographie et verdicts](CARTOGRAPHIE.md). Les rapports conservent les définitions, axiomes, opérations, propriétés, limites, étapes de découverte et références primaires. Les nombres comptent les constructions documentées, non des découvertes originales.

## 3. Résultats transversaux substantiels

### 3.1. La composition ne se réduit pas aux couples

Pour une relation ternaire R, l'intersection des trois préimages de ses projections binaires est une fermeture : extensivité, monotonie, idempotence. Deux relations distinctes peuvent avoir les mêmes projections; elles ne disposent pas nécessairement des mêmes configurations triples. L'abstraction relationnelle rend ce défaut exact et indépendant d'une métrique.

Notre énumération des **256** relations sur trois ensembles binaires donne **166** classes de projections, **166** points fixes et **90** relations non reconstructibles par leurs paires. **35** relations ont toutes les projections binaires pleines. Parmi 343 triplets de relations binaires à domaines non vides étudiés dans la vérification de compatibilité, quatre présentent des conditions locales compatibles mais aucun témoin global. Le recollement en arbre sous compatibilité des interfaces admet en revanche un témoin. Une autre condition positive apparaît via Helly : sur une interface convexe de dimension d, le seuil d+1 est pertinent, et les couples ne suffisent pas en dimension 2.

Ce sont des conséquences de la théorie des relations, des contraintes, des jointures et de la convexité. Elles établissent une distinction indispensable pour la construction des structures physiques, pas une nouvelle loi de la matière. Une contrainte de budget partagée doit décrire des ressources réellement non réutilisables ou des flux indépendants nets : compter plusieurs fois un transfert interne serait erroné.

Voir [complément de recollement](coordination/COMPLEMENT-RECOLLEMENT.md), [résultats](coordination/closure-results.json).

### 3.2. L'objet effectivement observable, l'objet réalisable et sa constitution ne coïncident pas nécessairement

Dans une famille mécanique, deux métriques de Jacobi identiques à une énergie de référence peuvent correspondre à des temps différents (rapport 3/2 dans le témoin), et diverger à une autre énergie. Deux constitutions thermodynamiques ont le même état et le même premier jet mais des Hessiennes distinctes. Dans un processus à canaux marqués, deux réalisations peuvent produire la même loi complète du chemin énergétique tout en différant par une production d'entropie stationnaire cachée (témoin k_B ln(2)/11). En électromagnétisme, deux moments spectraux identiques n'impliquent pas une même susceptibilité intermédiaire.

Autre distinction : une géométrie statistique du transport peut fournir une distance et un coût borné, mais une famille de réalisations imposant une raideur non négative peut exclure la cible. Le témoin de deux modes électromagnétiques montre que trois images de force conjointes peuvent former une sphère pour un état pur, séparément des disques pour les projections, et une boule pour les mélanges. La convexification ne préserve donc pas toujours la nature de la réalisation.

Il serait faux de réunir ces objets au seul motif qu'ils parlent de « possibilité ». Leur point commun est l'exigence de préciser ce qui est conservé par une représentation et les transformations sous lesquelles on lui demande de rester valide. Une loi observée intégralement peut elle-même perdre la distinction des canaux si le choix de l'observable les efface. Sans intervention ni information supplémentaire, l'identification n'est pas acquise.

### 3.3. La composition peut modifier la structure et les transformations admissibles

Le stabilisateur d'une interconnexion n'est généralement pas le produit des stabilisateurs locaux. Dans la construction à trois ports, les dilatations locales inverses de l'effort et du flux conservent chacune la puissance; l'interconnexion ne reste identique que pour les facteurs compatibles. C'est une action sur un modèle physique typé, pas un simple changement d'unités.

Pour la classe spéciale de relations linéaires idéales D(C)=C⊕C°, la continuité correspond à la continuité de la projection et exige un rang localement constant; deux contraintes régulières peuvent avoir une intersection dont le rang saute. Ce témoin ne démontre pas une instabilité d'un matériau réel. Dans une colligation de diffusion, la relation extérieure peut rester déterminée alors que l'état interne est indéterminé ou diverge à la limite. Il faut distinguer bien-posé externe, régularité interne et préparation finie.

Le triple crochet [X,[Y,Z]] pour X=∂x, Y=∂y, Z=xy∂z est non nul au point où les crochets par paires s'annulent. Les six ordres d'opérations finis permettent de distinguer l'effet; la réversibilité des flots mathématiques n'est pas une preuve de réversibilité thermodynamique. Enfin, des paires linéaires stables peuvent constituer un cycle instable : pour un gain normalisé de 6/5, les témoins de signe positif et négatif donnent respectivement une partie réelle spectrale maximale de 1/5 et −2/5. Le produit normalisé de gains est invariant sous similitude diagonale. Cette dernière construction est classique en stabilité des interconnexions.

Voir [confrontation géométrique](confrontation/CONFRONTATION-T7-GEOMETRIE.md), [complément cycles](coordination/COMPLEMENT-CYCLES.md) et [résultats](coordination/cycle-results.json).

## 4. Contre-expertise et décisions

Les rapports indépendants n'ont pas été réécrits pour produire un accord artificiel. Les corrections de qualification se lisent dans les quatre notes contradictoires :
- [contre-expertise physique](confrontation/CONTRE-EXPERTISE-PHYSIQUE.md) : propagateur non autonome si conductances variables; énergie eΦ plutôt que volts dans le Hamiltonien; au seuil électrostatique, Hessien nul ne suffit pas, le terme cubique exclut un minimum.
- [T7, M, MT, T, TE](confrontation/CONTRE-EXPERTISE-T7-M-MT-T-TE.md) : exemples thermiques exacts, budget non redondant, domaines partiels, distinction déterministe/stochastique.
- [géométrie](confrontation/CONFRONTATION-T7-GEOMETRIE.md) : holonomie malgré groupe abélien, fermeture locale vs exactitude globale, singularité de diffusion, forces modales conjointes.
- [électromagnétisme et mécanique–EM](confrontation/NOTE-EM-ME.md) : conditions de dualité, distinction entre moments et loi complète, congruence sous composition.

Écartons donc les postulats suivants : géométrie unique obligatoire; conservation de la stabilité par toute composition; reconstructibilité universelle par couples; équivalence entre même observation et même mécanisme; convexité implicite des possibilités; possibilité de traiter une opération sans conserver ses conditions persistantes. L'hypergraphe monotone est conservé seulement sous activation optionnelle; les transformations dissipatives et les processus stochastiques ne sont pas absorbés par une catégorie d'isomorphismes ou un quotient déterministe.

Les antériorités en géométrie symplectique, théorie des contraintes, majorisation, optimal transport, stochastic thermodynamics, réseau de ports, scattering et théorie des systèmes sont indiquées dans les travaux individuels. Originalité internationale d'une nouvelle théorie : **non établie**. Les rapprochements sont qualifiés comme objets de maturation, pas comme une démonstration de priorité.

## 5. Place de l'agencité

L'information reste la configuration du substrat. Is (structure), Iint (interne), Ipot (potentielle), Icaus (causale) et Ieff (effective) décrivent des rôles, non des substances. La structuration peut être naturelle ou extérieurement organisée. L'agencité est conceptuellement liée à l'articulation Iint/Ipot/Icaus sous Is, en amont de la manifestation Ieff; l'inférence à partir d'Ieff relève de l'ordre de mesure et n'inverse pas cet ordre causal.

La mécanique (q, vitesse), la thermodynamique (U,V,n) et les champs (E,B) sont nos descriptions effectives de travail, sous conditions de validité. Aucun candidat ne leur impose une représentation universelle, et aucun ne définit ni additionne arbitrairement b_mec, b_th, b_em. On ne confond pas un quotient d'observation, une contrainte, une capacité de commande, une causalité ou une transformation avec l'agencité elle-même. Une extension future des formalismes devra être justifiée, non imposée à la théorie historique.

## 6. Qualification effectivement exécutée

- Les rapports donnent les démonstrations locales et les témoins exacts; aucune expérimentation matérielle.
- Les programmes T2–T6, T3–T5, triple transformations et compatibilité ont été réellement rejoués en coordination; les résultats numériques concordent (la première ligne du journal T2–T6 est une indication d'exécution propre au journal initial).
- Les vérifications complémentaires M/MT, T7, fermeture et cycles ont été exécutées avec les fichiers de résultats conservés. Dans le dernier script, une incompatibilité d'hypothèses du symbole de polynôme caractéristique dans SymPy a été corrigée avant le calcul concluant.
- La vérification exhaustive discrète est limitée aux ensembles énumérés; la validité générale provient des démonstrations et non du nombre d'essais.
- L'absence d'expérience physique, les limites de lecture des volumes historiques et l'absence de revendication de nouveauté sont explicites.

Voir [manifestation des sources et fichiers](MANIFESTE.json). Les données de cette campagne sont des témoins analytiques/synthétiques et non les campagnes expérimentales 001/002, qui restent archivées séparément.

## 7. Patrimoine à retenir

Trois ensembles me paraissent particulièrement féconds pour la construction ultérieure, sans imposer de finalité immédiate : (1) structures d'équivalence des réalisations compatibles avec les transformations et interventions; (2) géométries des réalisations conjointes distinctes des projections, des relaxations et des descriptions convexifiées; (3) composition et transformation des structures elles-mêmes (rangs, singularités, holonomies, stabilisateurs). Ils permettent de poser des questions structurales précises sans redéfinir prématurément une grandeur physique.

Ce passage est consolidé pour son périmètre de construction et qualification analytique. Il n'établit ni loi universelle nouvelle ni agencité globale. Les constructions restent des matériaux scientifiques distincts et contradictoirement examinés, dont la portée devra être particularisée ultérieurement. Le patrimoine historique et les pistes non retenues sont conservés.
