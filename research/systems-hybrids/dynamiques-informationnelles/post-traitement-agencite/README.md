# Post-traitement expérimental — Agencité, campagnes 001–002
Direction scientifique : Ir Gilbert BEMWIZ — 31 décembre 2026.

## Reproduire
Placer `campagne001_complete.zip` et `campagne002_complete.zip` (archives expérimentales originales, non modifiées) dans le répertoire courant. Python ≥3.10; dépendances numpy, pandas, matplotlib.
```
python -m pip install numpy pandas matplotlib
python calcul_agencite.py --c001 campagne001_complete.zip --c002 campagne002_complete.zip --out resultats_agencite
```
Ou ouvrir le notebook autonome dans Jupyter/Colab, charger les deux ZIP, exécuter les cellules dans l'ordre. Le script est exécuté localement; le notebook a été vérifié syntaxiquement, pas exécuté dans un noyau Jupyter/Colab dans cet environnement.

## Contrat
A_ref=L0=1 m; tau=1 s; mu=12 kg; E0=0,5 J/kg; Pc canonique=6 W (pas puissance nominale des moteurs). Observable: x,y,z en mètres, dans le repère fixe des simulations. Différences centrées (Volume 2) et b_i=2 W × beta_i, b_total=sum b_i; répartition égale conventionnelle, non déduite de la physique. Les variables classiques restent dans les CSV originaux. Les différences centrées sont rétrospectives; les extrémités ont des stencils unilatéraux.
CRM: deux blocs adjacents de n=w/delta échantillons; corrélation du bloc récent u avec bloc précédent u (M) ou X (O). Pearson centré directement; zéro si variance nulle, pas d'epsilon. Normalisation, D,S,J,Theta,U,beta,b suivent docs/theory/equations.md et docs/theory_mapping.md. S=0 => U=beta=b=0; Theta stockée zéro, orientation non définie (indicateur). Les premières 2n-1 lignes sont conservées avec indicateur d'historique incomplet.

## Fenêtre commune
9 candidats 1–30 s; Phi2 (variance des angles déroulés, fenêtres avec S>0) moyennée à poids égal sur 204 axes-trajectoires non constants définis pour tous les candidats. Garde de résolution supplémentaire: ≥5 échantillons par bloc, donc w≥2,5 s pour delta=0,5 s. Sans garde le minimum est 1 s au bord; avec garde le minimum est 2,5 s au bord. Ce n'est pas un optimum universel. Couverture moyenne des intervalles définis à 2,5 s: 41,38 %. Deux fenêtres CRM totalisent 5 s. L'optimisation est rétrospective sur les mêmes données, non prédiction hors échantillon.

## Exécution et vérification
72 CSV compressés (un par robot et expérience), 76 colonnes, 194 472 instants, dont 191 424 avec historique CRM complet. C001: 60 × 1801 (0,1 s); C002: 12 × 7201 (0,5 s). Short/Long identiques exactement sur les séries de b dans 12/12 expériences. Tests: constante, polynôme quadratique, contrôle Pearson indépendant sur sinusoïde, b=Pc beta, finitude. Contrôle supplémentaire sur 2400 Pearson de trajectoires contre calcul centré longdouble: écart max 4,44e-16. Comparaison à l'implémentation CRM roulante de la bibliothèque: différences importantes dans les fenêtres presque constantes (fluctuations de représentation ~1e-14 m). La bibliothèque complète n'était pas installée; les modules source CRM/différences du dépôt ont été consultés et testés séparément. Notre calcul direct sur CSV bruts ne corrige pas silencieusement les données. Un test d'arrondi à 1e-10 m, et des variantes w=1s, 6s, tau=1/3s à Pc fixe sont consignés dans sensibilite.csv. Écart moyen par trajectoire entre flux complexes brut/arrondi: moyenne 0,063239 W·nat, maximum ponctuel 2,222947 W·nat. Ne pas interpréter les fluctuations proches de la précision numérique comme signal physique; la sensibilité doit être résolue avant inférence scientifique. Aucune relation physique nouvelle n'est qualifiée.

## Dictionnaire des colonnes
- t_s (s), t_star (sans unité); crm_history_complete (bool), derivative_centered (bool).
- position_{x,y,z}_m (m); u_star, X_star, A_star (réduits, sans unité).
- M,O,D,S (sans unité); J (nat); Theta (rad), orientation_defined (bool).
- U,beta,b par axe: re, im, abs (respectivement sans unité, nat, W·nat); b_abs_W_bit = b_abs_W_nat/ln2. Pour les axes, b_{axe}_re/im/abs en W·nat.
- beta_multi_re/im/abs (nat); b_re/im/abs_W_nat et _W_bit (flux complexe total et module). La somme des modules n'est pas le module de la somme.
- synthese.csv: résumés descriptifs par expérience/robot, uniquement historique complet.
- selection_fenetre.csv, selection_detail.csv: critères, couverture, qualification de résolution.
- sensibilite.csv: écarts complexes absolus entre variantes, calculés sur historique commun; diagnostic, pas correction.
- manifest.json: paramètres, SHA256 sources, versions, témoins.
- graphiques PNG: critères et b(t) des six robots pour une expérience de chaque campagne.
