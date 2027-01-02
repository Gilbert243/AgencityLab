# Campagne 18 — Consolidation et articulation des trois niveaux
Direction scientifique : Ir Gilbert BEMWIZ • AgencityLab • 2 janvier 2027.

Base historique conservée : `1cc74a9888e7a37ce3d194d6a5c1a55ee59b943f` (campagne 17). Phase I conduite indépendamment en parallèle : A (`b8f8150d1235013749e6f3b6d88e8f0d66da9239`), B (`04fd03d735cffdfd8d4e68dd9b40644e58ba08ba`), C-discret (`0ada7de855c6dc71c230e4142f928aa8d6697e37`) et C-continuum (`ee516fe70cbd300f4874dbbc7e9374e59586273a`). Phase I consolidée dans le commit indépendant `72906a9414c5f4678f7132f0dc026a0013e4a369` avant phase II. Recherche exclusivement dans la branche de travail, sans modification de documents historiques.

- [Rapport consolidé](08-RAPPORT-CONSOLIDE.md) : résultat, preuves, limites, conditions d'arrêt.
- [Catalogue final](09-CATALOGUE-FINAL-DES-STRUCTURES.md) : synthèse mathématique des architectures et sept territoires.
- [A — Agencitique](01-CHANTIER-A-AGENCITIQUE/RAPPORT.md), [antériorités et qualification](01-CHANTIER-A-AGENCITIQUE/ANTERIORITES-ET-QUALIFICATION.md).
- [B — Effectif](02-CHANTIER-B-EFFECTIF/RAPPORT.md), [sept territoires](02-CHANTIER-B-EFFECTIF/CATALOGUE-SEPT-TERRITOIRES.md).
- [C — Structurel, mesure et interfaces](03-CHANTIER-C-STRUCTUREL/STRUCTURE-MESURE-INTERFACES.md), [continuum et groupoïdes matériels](03-CHANTIER-C-STRUCTUREL/CONTINUUM.md).
- [Confrontations et contre-expertises](04-CONFRONTATIONS-ET-CONTRE-EXPERTISES/CONTRE-EXPERTISE-CROISEE.md).
- [D — Articulation fondamentale](05-ARTICULATION-DES-TROIS-NIVEAUX/ARCHITECTURE-SITUEE.md), [épreuves physiques et JERPAT-9](05-ARTICULATION-DES-TROIS-NIVEAUX/EPREUVES-PHYSIQUES.md).
- [Démonstrations et contrôles](06-DEMONSTRATIONS-ET-CONTRE-EXEMPLES/), [qualification et antériorités](07-ANTERIORITES-ET-QUALIFICATION/SYNTHESE.md).
- [Décisions et questions ouvertes](10-DECISIONS-ET-QUESTIONS-OUVERTES.md).

## Reproduction des contrôles

Depuis ce dossier, Node.js (v24.24.0 utilisé) et Python 3 avec SymPy 1.14.0 pour le continuum (agent Python 3.12.16; intégration relecture et rejeu sur l'environnement courant) :
```sh
node 01-CHANTIER-A-AGENCITIQUE/controle_politiques.js
node 02-CHANTIER-B-EFFECTIF/controles.js
python -B 03-CHANTIER-C-STRUCTUREL/verify_structure.py
python -B 03-CHANTIER-C-STRUCTUREL/continuum/verify.py
python -B 06-DEMONSTRATIONS-ET-CONTRE-EXEMPLES/verify_articulation.py
```

Les quatre résultats indépendants sont rejoués à l'identique. Le cinquième programme est celui de l'articulation. Les JSON conservés contiennent les effectifs exacts; il ne s'agit pas d'expérimentations physiques. Ne pas additionner les contrôles de contrats hétérogènes comme une mesure de précision ou preuve universelle.
