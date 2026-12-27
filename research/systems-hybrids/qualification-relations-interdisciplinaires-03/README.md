# Troisième campagne — Qualification des relations fondamentales interdisciplinaires

Direction scientifique : Ir Gilbert BEMWIZ. 27 décembre 2026. Base scientifique immuable : [a6dec17](https://github.com/Gilbert243/AgencityLab/commit/a6dec17a0281fe6d81d599ffc0622c890703f529). Les 65 fiches, la matrice, les sept territoires et les arbitrages historiques sont conservés dans les branches antérieures. Aucune fusion main.

## Arbitrage

| Chantier | Validité | Originalité et portée | Décision |
|---|---|---|---|
| P1 mémoire thermomécanique | Relation exacte sous contrat harmonique OU, preuve et modèles numériques confirmés | Réduction exacte à White, Lee & Sompolinsky 2004 ; FDT et optimisation élémentaire ; aucune validation matérielle | Conserver comme connaissance classique spécialisée, clôturer la revendication |
| F15/F21/F25 intermittence, stockage et service imposé | Borne exacte pour stockage à rétention géométrique, contrôle exhaustif des petites traces | Déficit cumulé maximal (sequent-peak) et bilan de rétention classiques | Conserver comme contrôle négatif, clôturer |

P1 ne constitue pas une loi universelle de conservation énergétique de l'information. Le cas de mémoire à horizon infini ne supprime ni énergie stockée ni coût d'actuation. Aucune nouvelle relation fondamentale originale n'est établie dans ces territoires. Aucun article de découverte n'est justifié ; les archives demeurent utilisables comme référence interne.

## Dossiers et preuves

- [P1 : réduction, sources, preuve, coûts, protocole et limites](01-P1-QUALIFICATION.md).
- [Programme rationnel indépendant](p1-reduction-verification.js) et [sortie](p1-reduction-resultats.json) : 39 032 contrôles scalaires et 21 609 matriciels, zéro divergence. Le programme historique a aussi été réexécuté, avec résultat JSON identique.
- [Énergie intermittente : contrôle négatif](02-INTERMITTENCE-DEFICIT-ENERGIE.md).
- [Programme de test](energy-deficit-verification.js) et [sortie](energy-deficit-resultats.json) : 585 900 comparaisons, aucune divergence sur 19 530 traces.
- Reproduction via Node.js (aucun paquet tiers), ou moteur JavaScript V8 avec console.log disponible. Les exécutions effectivement effectuées utilisent V8. Pas de données physiques nouvelles, pas d'archive expérimentale lourde téléchargée, pas de dépenses, pas de soumission. Les résultats négatifs ne déclenchent aucune relance automatique.

Le coordinateur a confronté les deux investigations, reproduit les tests décisifs et distingué preuve, simulation et observation. La littérature citée a été consultée par passages discriminants, non intégralement chaque publication. Aucune prétention de vérification exhaustive mondiale de priorité. La présence d'une réduction exacte et la nature classique du mécanisme suffisent à abandonner les revendications concernées.
