# Recalcul — observable position vectorielle unique
Direction scientifique : Ir Gilbert BEMWIZ — 31 décembre 2026.

Les anciens registres par axes sont conservés intacts. Les deux campagnes et le même w=2,5 s sont repris pour une comparaison contrôlée. La position r(t) dans R³ est un seul observable physique; pas trois substrats. Aref=L0=1 m, tau=1 s, mu=12 kg, E0=0,5 J/kg, Pc=6 W (canonique, non mesurée nominalement).

## Convention
u*=r/Aref, X=d u*/dt*, A=d X/dt* (stencils discrets du volume 2; unilatéraux aux bornes). D=sqrt(||X||²+(A·X)²), définition 12.4 pour métrique euclidienne. Le volume 2, §12.2, définit la CRM sur fonctions réelles et suggère des scalaires issus de la cinématique, sans prescrire le calcul CRM directement vectoriel. Ici, **convention opérationnelle explicite**, la CRM compare les deux blocs adjacents de vecteurs en utilisant le produit scalaire des vecteurs centrés par leur moyenne temporelle (Pearson sur l'espace des blocs). M=CRM(u*,u*), O=CRM(u*,X). Pas de moyenne des corrélations par axes. S=hypot(M,O), J=ln((e+D)/(e+S)), U=(M+iO)/S si S>0, 0 sinon, beta=JU, b=6 beta. Les vecteurs X,A restent complets; b est une réduction et ne permet pas de retrouver toute la trajectoire. D ne contient pas directement la composante normale de A. La CRM vectorielle est à qualifier scientifiquement; aucune modification du cœur de la bibliothèque ni du texte théorique.
 
L'historique incomplet (2n-1 premières observations) et l'orientation indéfinie sont marqués; b est instantané. Les dérivées centrées utilisent des observations futures: analyse rétrospective, pas algorithme causal en ligne. Les données primaires restent non arrondies.

## Reproduction
Charger les deux ZIP de simulations et le ZIP antérieur agencite_campagnes_001_002_resultats.zip. Python 3.10+, numpy, pandas, matplotlib. Exécuter :
```sh
python calcul_vectoriel.py --c001 campagne001_complete.zip --c002 campagne002_complete.zip --axes agencite_campagnes_001_002_resultats.zip --out resultats_vectoriels
```
Ou utiliser le notebook autonome, vérifié syntaxiquement (pas de noyau Jupyter exécuté ici). Le script a été exécuté intégralement.

## Résultats
72 trajectoires, 194 472 instants, 191 424 avec historique complet; 39 colonnes, dont valeurs historiques par axes et écart complexe. Les deux constructions ne sont pas équivalentes. Moyennes pondérées par instants valides, campagne 001 : module vectoriel 0,452067 contre axes 0,424643 W·nat; écart complexe absolu moyen 0,429912. Campagne 002 : 0,802583 contre 0,651184 W·nat; écart complexe absolu moyen 1,008079. Fraction d'égalité à 1e-12 : 38,16 % et 5,43 %. Ces valeurs ne valident pas une interprétation physique.

Tests : repos nul, polynôme, cercle (D non nul), changement rigide de repère sur cercle bien résolu, équivalence 1D/immersion 3D, 2880 CRM contre centrage direct longdouble (écart max 5,56e-16), témoin Short/Long exact 12/12. Rotation de 90° par permutation signée sur les données : écart max 2,85e-15 W·nat. En revanche translation de 100 m : écart max 4,683026; arrondi à 1e-10 m : max 6,579929. La CRM étant indéfinie à variance nulle, les fenêtres presque constantes sont numériquement sensibles; ces max ne prouvent pas une dépendance physique au repère. Il faut lever ce problème métrologique avant toute interprétation scientifique; les tests de sensibilité w=1 et 6 s sont aussi archivés. Aucun seuil arbitraire de variance ajouté à la formule.

## Fichiers
Chaque CSV contient t, t*, coordonnées physiques et réduites, X*, A* en trois composantes (une seule variable vectorielle par stade), M,O,D,S,J,Theta scalaires, U,beta,b complexes séparés en Re/Im/module, b également en W·bit, anciens b par axes et écart complexe. comparaison.csv : statistiques par trajectoire; sensibilite.csv : diagnostics; manifest.json : paramètres, tests, empreintes SHA256; PNG : comparaisons graphiques.
