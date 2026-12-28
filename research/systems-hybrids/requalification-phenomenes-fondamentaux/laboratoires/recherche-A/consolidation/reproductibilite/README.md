# Reproduction complète
Prérequis Python 3 standard et Node.js ≥20 ; vérifiés avec Python 3.12.16 et Node 24.24.0. Depuis `laboratoires/recherche-A/`, lancer :
```sh
python3 consolidation/run_all.py
```
Le runner local sans réseau exécute les 4 sources historiques et valide leur JSON intégral, y compris les sous-fichiers A4, les contrôles croisés, les témoins et les ressorts, puis tous nouveaux contrôleurs à leur CLI. Il compare les sorties enregistrées, les deux JSONL A3 byte pour byte. Temporaire effacé automatiquement. Si le test échoue, ne pas annoncer une qualification sur une nouvelle plateforme ; vérifier version numérique et différence sans changer rétroactivement la preuve. Pour reproduction constituant une contre-expertise externe, utiliser la branche et le SHA de la livraison. Les résultats bruts restent dans les dossiers des instruments ; cette recette ne les écrase pas. 
Commandes spécifiques :
- `node dot/A1-compatibilite/a1.mjs | python3 consolidation/A1-compatibilite/a1_qualification.py`
- `python3 consolidation/A1-compatibilite/mutations_a1.py dot/A1-compatibilite/a1.mjs consolidation/A1-compatibilite/a1_qualification.py`
- `node consolidation/A2-accessibilite/verifier.mjs dot/A2-accessibilite/raw.json`
- `node consolidation/A3-acquisition/verification.mjs dot/A3-acquisition/laboratoire.mjs dot/A3-acquisition/resultats.json /tmp/A3-sortie`
- `node dot/A4-information-memoire/a4-causal-oracle.mjs | python3 consolidation/A4-information-memoire/audit_a4.py`
- `node consolidation/A4-information-memoire/mutations-a4.mjs < dot/A4-information-memoire/a4-causal-oracle.mjs`
- `python3 temoins-accessibles/experiences_A.py`
- `python3 consolidation/substrat-mecanique/ressorts.py`
Le runner unique a été réellement exécuté sur les sources et données historiques vérifiées, ainsi que les modules d'audit. Les sorties brutes sont comparées sémantiquement ou byte pour byte ; Node/Python n'exigent aucun paquet externe. Le temps de calcul de cette recette ne constitue pas une mesure scientifique de performance matérielle. 
