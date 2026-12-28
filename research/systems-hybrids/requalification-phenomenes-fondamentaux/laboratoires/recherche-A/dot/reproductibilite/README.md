# Reproduction des laboratoires
Scripts indépendants, sans dépendances, compatibles Node.js 20+ ; exécutés dans le moteur JavaScript V8 hébergé, version exacte non exposée, sans navigateur ni terminal. Données synthétiques, paramètres et graines inclus dans les scripts et sorties. 
Depuis le dossier dot/ :
```sh
node A1-compatibilite/a1.mjs > /tmp/a1.json
node A2-accessibilite/a2.mjs > /tmp/a2.json
node A3-acquisition/laboratoire.mjs > /tmp/a3.json
node validation/contre-expertise-croisee.mjs > /tmp/cross.json
```
Les commandes ci-dessus sont instructions de reproduction Node, pas une affirmation d'exécution locale via Node. Comparer JSON sémantiquement aux sorties conservées (listes ordonnées et valeurs identiques ; format compact vs indenté possible). Le coordinateur a exécuté les sources des agents en V8 et comparé les données brutes. Les contrôles croisés A1–A2–A3 sont une exécution indépendante supplémentaire. 
Les répertoires des agents contiennent leur contrat, les programmes bruts, et les résultats ; ne pas confondre décompte de scénarios avec décompte de contrôles. Les coûts sont des opérations/logiques de modèle, non mesures temps/énergie. N'exécuter les algorithmes exhaustifs que sur domaines prévus ou après validation des limites mémoire (croissance combinatoire).

- `node A4-information-memoire/a4-causal-oracle.mjs > /tmp/a4.json`: output complet ; les champs analytic, factorial, generated, heldout, computeCutoffs correspondent aux fichiers resultats-bruts/ de A4 et les autres champs au résumé (computeCutoffs y est condensé aux totaux). Le coordinateur a comparé tous ces champs après exécution en V8 ; identiques.
