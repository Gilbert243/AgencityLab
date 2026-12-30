# SD-P01 — Validité d'une description réduite selon l'histoire et le protocole
## Réanalyse empirique de la mémoire d'un bain viscoélastique, 30 décembre 2026

**Référence de travail :** cycle SD-P01 au commit `9650ba509683e5b3acac21f0734f34c61697d22d`. Aucun résultat de SD-P04 n'est utilisé. **Statut :** observation secondaire sur données source expérimentales publiées ; antériorité forte ; aucune découverte originale ni réplication matérielle revendiquée.

### 1. Question et lien au cycle antérieur

Le cycle précédent avait construit un stockage passif (x) à deux composantes, évoluant selon `x'=-a x+v u`, avec sortie `y=vᵀx` et bilan énergétique `E'=uy-a||x||²`. Chaque port fixe possède la même fonction de transfert scalaire, alors que changer l'orientation du port modifie la fraction d'énergie accessible à travers l'observable. Après un changement idéal, le bilan énergétique complet n'est pas modifié instantanément ; c'est la description réduite et la capacité de récupération par le port qui changent. Ce résultat mathématique reste un exemple spécialisé, non une loi nouvelle ; la théorie des réalisations et des systèmes commutés constitue une antériorité directe.

Cette étude cherche une situation matérielle où la description accessible est appariée, mais où une information historique transforme les possibilités d'évolution et d'action. Dans le cas retenu, le mécanisme matériel ne commute pas. Le protocole de mesure/conditionnement, puis le protocole externe de travail, sélectionnent des états différents d'un même bain. Ce fait oblige à distinguer le changement du mécanisme, le changement du protocole, et le changement de l'état caché. Il ne valide pas le contrat strict de commutation du port.

### 2. Corpus primaire et antériorités

* Muruga, Ginot, Loos et Bechinger, Nature Physics (16 octobre 2026), DOI [10.1038/s41567-026-03442-w](https://www.nature.com/articles/s41567-026-03442-w). Texte officiel, méthodes, légendes et quatre classeurs de source data consultés intégralement pour les figures 1–4. Particule brownienne en piège optique dans un bain viscoélastique ; la mémoire du milieu joue le rôle de degrés de liberté cachés. Deux observations binaires séparées de δt définissent quatre ensembles |ij⟩, puis les auteurs suivent la relaxation ou extraient du travail par déplacement du piège. Ils ont conçu un contrôle essentiel : rééchantillonner des trajectoires issues d'une seule mesure afin d'apparier la **distribution initiale de position** du sous-ensemble doublement mesuré, pas seulement le dernier résultat binaire. Dans un modèle markovien de position doté de la même transition, cette distribution appariée détermine la distribution future. L'écart de relaxation observé réfute ce modèle réduit sous leurs conditions ; il est compatible avec un bain caché. La validation expérimentale est celle des auteurs, pas une expérience nouvelle effectuée ici.
* Ginot et Bechinger, Nature Communications (2025), DOI [10.1038/s41467-025-66191-z](https://pmc.ncbi.nlm.nih.gov/articles/PMC12627702/). Publication primaire consultée ; un modèle de relaxation viscoélastique et récupération de travail rendent déjà manifeste la distinction entre énergie de la coordonnée accessible et énergie du bain. L'accès automatisé au dépôt Figshare 30365002 a répondu 403 ; aucune récupération ni analyse de ses données effectuée.
* Petreczky, ESAIM COCV (2011), DOI [10.1051/cocv/2010014](https://doi.org/10.1051/cocv/2010014), et Bencherki et al., [arXiv:2106.10942](https://arxiv.org/abs/2106.10942), antériorités retenues au cycle précédent : la description des systèmes commutés ne se réduit pas aux réponses entrée-sortie de chaque mode stationnaire. Pas de nouvelle consultation intégrale dans ce cycle.
* Caspers et al., J. Chem. Phys. (2023), DOI [10.1063/5.0129639](https://doi.org/10.1063/5.0129639) : relation entre mobilité et friction dans un bain viscoélastique, repérée bibliographiquement ; pas de données exploitées ici.

Le corpus 2026 absorbe déjà la revendication générale « même description instantanée, conséquences différentes pour l'énergie, en fonction de l'histoire ». Le travail scientifique restant n'est donc pas de redécouvrir cette propriété : c'est d'examiner un contrat de transformation de la **validité et des possibilités** spécifiquement lié à une transformation effective des mécanismes de structuration. Un changement du protocole d'observation n'est pas une modification matérielle du bain.

### 3. Vérifications effectivement réalisées

Les quatre classeurs de données des figures sont téléchargeables depuis les liens « Source data » de l'article. Chaque fichier a été téléchargé et son SHA-256 vérifié dans le programme. Les séries sont des agrégats/données préparées par les auteurs, pas des trajectoires brutes indépendantes. Les échantillons temporels ne sont pas des répétitions expérimentales indépendantes. Pas de test statistique, ni intervalle de confiance reconstruit abusivement.

La figure 2 comprend 30 001 instants par panneau. Les contrastes d'énergie (en unités kBT selon la figure) 00−10 et 01−11 à δt=1 s ont respectivement des minima −0,14860 à 1,01 s et −0,56325 à 0,20 s. À δt=200 s, leurs intégrales signées entre le premier instant disponible et 5 s sont +0,09274 et +0,13326 kBT·s, contre −0,64442 et −2,26960 pour δt=1. Cela est cohérent qualitativement avec l'effacement de mémoire à long délai, mais ne constitue **pas** une comparaison à distributions initiales appariées ; ce dernier contrat relève de Fig.3.

#### 3.1 Perte de validité dépendant de l'horizon

Nous avons calculé pour chaque état les intégrales trapézoïdales signées des écarts de KL « double mesure moins contrôle apparié », entre le premier instant réellement disponible (0,01 s) et un horizon fixé descriptivement. Nous ne transformons pas en nouvelle métrique universelle cette intégrale en temps de quantité sans dimension. Les horizons sont sélectionnés après consultation des données pour examiner leur sensibilité ; aucune hypothèse prédictive préenregistrée.

| Etat / série | 1 s | 5 s | 30 s | 100 s | 300 s |
|---|---:|---:|---:|---:|---:|
| 00 | 0,01104 | 0,04545 | 0,12817 | 0,11501 | −1,09146 |
| 01 | −0,19115 | −0,90044 | −3,24294 | −4,24891 | −6,09571 |
| 10 | 0,34824 | 1,64305 | 5,17308 | 6,59579 | 5,84927 |
| 11 | 0,38234 | 1,70006 | 5,06352 | 5,45937 | 3,75619 |
| Agrégat publié | 0,03359 | 0,14898 | 0,42057 | 0,45018 | −0,78643 |

L'identification du cas maximisant l'écart dépend donc de l'horizon : 11 dépasse 10 à 1 et 5 s, mais 10 le dépasse à 30 s. L'agrégat signé est positif à 30 s, négatif à 300 s. Cela ne prouve pas une inversion physique de la mémoire : la petite différence d'estimation à l'équilibre, le bruit accumulé ou la convention d'intégration peuvent inverser le signe. L'intégration arbitraire d'un long plateau est une mauvaise procédure de décision. L'écart signé peut aussi s'annuler malgré des conséquences conditionnelles de signes différents. Un zéro de l'intégrale ne prouve donc pas l'absence de mémoire ; cette observation suit déjà de l'algèbre de l'intégration et ne mérite pas un théorème autonome.

**Conséquence spécialisée pour SD-P01 :** lorsqu'une description réduite est évaluée à la suite d'un changement, son domaine de validité doit se rapporter à l'action et à l'horizon considérés. Un protocole de qualification qui intègre une différence signée sur un horizon arbitraire peut confondre des pertes de validité opposées selon les ensembles. Le test empirique utile reste l'égalité (ou un écart borné) des distributions futures sous interventions spécifiées. Ici, les données publiées confirment que la question est réelle, et l'antériorité la plus proche a déjà établi le rejet markovien. La contribution présente est une contre-lecture reproductible de la sensibilité de l'agrégation ; elle ne suffit pas pour une publication indépendante.

#### 3.2 Cohérence source à clarifier avant exploitation quantitative

Les deux vérifications ci-dessous ne corrigent pas les données et ne mettent pas en cause le résultat expérimental publié sans données brutes, code exact de préparation et explication des auteurs. Elles empêchent d'utiliser automatiquement des étiquettes de classeurs comme des mesures certifiées.

* Figure 3d : à δt=1 s, la cellule total est 0,4209686 ; les quatre cellules étiquetées Φ00, Φ01, Φ10, Φ11 valent 0, −0,1930421, 0,3387619 et 0,1947492. Leur somme est 0,3404690, soit un résidu 0,0804996. Même constat pour d'autres délais. Les sommes de colonnes d'histogramme Fig.1 pour les quatre ensembles valent 0,7695466, 0,0557241, 0,0557432 et 0,0353750 ; elles ne totalisent pas l'unité (0,9163889). Sans preuve qu'il s'agit exactement des poids de Fig.3, elles ne peuvent pas servir de probabilité normalisée. Leur combinaison des différences KL échoue à reconstruire exactement la série agrégée de Fig.3c (RMS 0,00065614 sur 30 001 instants). On conserve la série agrégée publiée séparément des composantes ; définition de la fenêtre, des poids et éventuel traitement du bruit à clarifier.
* Figure 4 : les 301 valeurs horodatées de la colonne dt=1 s du panneau 4a (étiquetée W11 dans le classeur, annoncée normalisée dans la légende) sont **exactement identiques** aux 301 valeurs de la colonne W00 absolue de l'encart 4b ; maximum commun 1,4173446 à 2,41 s. Pourtant l'encart 4a indique au même délai un maximum normalisé de 0,835561, compatible avec la légende « sous l'unité ». De même, les colonnes horodatées du panneau 4b donnent un maximum 3,005205 sous étiquette W11/W*, et seulement 0,409564 sous W10/W*, alors que le texte attribue le rapport voisin de 3 à W10. L'encart absolu donne un maximum 1,417345 à W00 contre 0,328341 à W11, tandis que la légende annonce W11 comme maximum absolu. Les ratios par étiquette entre panneau normalisé et encart absolu sont néanmoins constants avec les séries comparables (écarts-types numériques <1e−12). Ces identités sont incompatibles avec une lecture simultanément littérale des étiquettes et légendes. Une permutation apparente n'est pas une correction autorisée ; les feuilles ont aussi des valeurs finales sans horodatage, exclues des maxima calculés. **Aucun classement énergétique par état ni gain comparatif n'est retenu sur ces fichiers** avant résolution. Le texte publié reste source descriptive et la provenance de chaque cellule reste disponible.

### 4. Contre-expertise et portée du résultat

La mémoire cachée et l'énergie que l'action peut récupérer sont liées ici à l'état du bain, à des temps de relaxation, à la condition de mesure et à la forme du protocole de travail. L'égalité de distributions d'une observable ne garantit pas l'égalité de distributions conjointes, des transitions cachées ni des ressources accessibles. La thermodynamique stochastique et les modèles non markoviens le prédisent déjà. Aucun passage de KL à joules n'a été effectué ; la relation n'est ni une identité dimensionnelle ni une preuve que l'information crée de l'énergie.

Monde avant : la description réduite non markovienne, l'extraction énergétique sous conditionnement et les modèles à degrés de liberté cachés sont établis pour ce dispositif. Monde après : la réanalyse permet de retrouver les écarts horizon par horizon des courbes source et signale les incohérences de lecture de deux tables. Sans cette réanalyse, la science publiée ne perd pas de propriété démontrée ; notre programme perdrait surtout un garde-fou de qualification et la trace d'une source matérielle proche. Le statut original reste négatif.

**Piste exacte encore non qualifiée :** trouver un dispositif passif/matériel dont les deux mécanismes (ou couplages à deux ports) possèdent des réponses stationnaires appariées et dont des séquences de commutation réelles modifient la récupération à état initial et bilan externe contrôlés. Il faut mesurer les coûts de reconfiguration eux-mêmes, la relaxation, les asymétries du port et l'équivalence des observations. Les classeurs présents n'établissent pas ce contrat. À défaut d'un corpus adapté, conserver le résultat antérieur théorique, sans l'appeler une découverte physique. Pas d'expérience matérielle ni de dépense engagée.

### 5. Reproductibilité

Télécharger les quatre fichiers via les liens officiels ci-dessous, en les nommant `muruga_fig1.xlsx` à `muruga_fig4.xlsx`. Le script n'accède qu'aux classeurs fournis et vérifie les signatures SHA-256. Exécution locale Python/openpyxl 3.1.5, sans données synthétiques ni modification des originaux.

```sh
python p01_muruga.py /chemin/vers/fichiers --out results.json
```

Liens source directs, dans l'ordre des figures :
* [Fig.1](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03442-w/MediaObjects/41567_2026_3442_MOESM3_ESM.xlsx)
* [Fig.2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03442-w/MediaObjects/41567_2026_3442_MOESM4_ESM.xlsx)
* [Fig.3](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03442-w/MediaObjects/41567_2026_3442_MOESM5_ESM.xlsx)
* [Fig.4](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03442-w/MediaObjects/41567_2026_3442_MOESM6_ESM.xlsx)

`results.json` conserve les entêtes, tailles, lignes horodatées, intégrales, maxima, minima, résidus et correspondances calculées. Les quatre classeurs (11 Mo) ne sont pas réhébergés. Aucune revendication de simulation physique, expérience indépendante, accès à trajectoires brutes ou priorité scientifique mondiale.
