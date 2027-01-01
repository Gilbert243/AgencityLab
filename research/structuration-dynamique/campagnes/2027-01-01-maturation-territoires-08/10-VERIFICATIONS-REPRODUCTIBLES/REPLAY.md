# Vérifications reproductibles et attestations d'exécution
Les calculs sont synthétiques/numériques ou symboliques, jamais des expériences matérielles. Ils contrôlent les cas du théorème, pas sa généralité.

Rejouer en Python 3.12 (stdlib, NumPy, SymPy selon les scripts ; voir imports), ou Node pour T01 ; les scripts impriment leurs résultats JSON/texte. La coordination a réellement rejoué, en plus de l'exécution indépendante par les agents :
- T01 : extrait exact du bloc JavaScript original, 181 comparaisons, 0 désaccord ; [script](T01/verify.js), [rejeu](T01/replay.txt).
- T02 : 117 témoins, 2 frontières, 9 900 évaluations rationnelles ; résultat JSON identique au résultat initial.
- T03 : 20 constructions spectrales et témoins symboliques/limites ; résultat JSON identique.
- T04 : 2 000 canaux, 2 000 programmes partagés, 1 000 compositions Markoviennes ; résultat JSON identique.
- T05 : résultats symboliques et dynamiques ; JSON identique.
- T06 : 512 matrices, 243 témoins, 21 splits, 8 quartiques, 27 réponses ; JSON identique.
- T07 : 640 partitions sur trois points, 1 500 contrôles sur quatre ; 60 différences mixtes, 2 688 identités monotones, 48 blocs stabilisateurs, 90 régularisations, 64 assignations K4, 108 tests de stabilité ; JSON identique. Erreur numérique maximale régularisation ≈2,98×10^−5.
- Contre-expertise T01 : contrôles JS décrits dans le rapport, trois valeurs ; non comptés comme second rejeu indépendant. Preuve variationnelle relue.
- Contre-expertises T02/ME3 : 25 039 mots/préparations, 201 changements de représentant, 16 marges ; JSON identique.
- Contre-expertise T04 : 6 561 profils, 101 réseaux ; JSON identique.
- Contre-expertise T05 : 125 rangs et 12 limites, JSON identique.
- Contre-expertise EM-MB : contrôles SymPy/NumPy et simulation de durée finie *mathématique*, JSON identique, pas une expérience de laboratoire.
- Contre-expertise T06 : 36 jeux de matrices et 5 spectres, JSON identique.
- Complément T3 marqué : 1 000 mélanges + 5 saturations, erreur d'identité ≤1,78×10^−15, aucun dépassement de la borne ; script et résultat joint.
- Registres résiduels : preuve exacte déterminant/trace et échantillonnage, 220 congruences de temps ; résultat joint.

Les rapports et résultats initiaux sont intacts ; le manifeste précise les empreintes, et le rapport consolidé distingue preuves et vérifications. Ces comptages hétérogènes ne sont pas additionnés en une métrique de qualité scientifique.
