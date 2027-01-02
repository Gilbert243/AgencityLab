# C — Le conteneur comme architecture matérielle, organisée et transformable

## Continuité et contrat

La campagne 13, chantier D, avait déjà distingué support, réalisations et contraintes de coût, ainsi que les obstructions à la réduction par une seule forme de Gram. La campagne 18 reprend le problème à son niveau intrinsèque : décrire le conteneur sans générer celui-ci à partir du niveau agencitique ou des observations. Les lois physiques, la frontière système/environnement, l'échelle et la date de référence sont des conditions explicites, non des résultats du modèle. Les démarches de Newton (rapprocher des organisations distinctes), Riemann (distinguer géométrie et coordonnées), Shannon (abstraction des étiquettes physiques) et Simon (décomposer, puis recomposer) sont appliquées à la constitution et aux interfaces.

## C1. Architecture matérielle mesurée et typée

À une échelle fixée, on propose une famille de carriers structurés, et non un espace universel de dimension fixe :

$$
\mathfrak S=(X,\mathcal R,\partial, (\mu_\alpha)_{\alpha\in L},\kappa,\mathcal K,\mathcal T_S).
$$

- X : support muni d'une topologie, éventuellement d'une stratification, d'une structure différentiable ou d'un complexe cellulaire selon le domaine. \(\mathcal R\) : régions et leur incidence; \(\partial\) : interfaces typées, avec les identifications admissibles.
- \(\mu_\alpha\): mesures non négatives de constituants physiques identifiés (masse, quantité de matière si pertinente); unité et système de comptage indiqués. On ne somme pas des espèces ou unités incompatibles. Une mesure n'a pas à être absolument continue.
- \(\kappa\): sections constitutives locales (tenseurs, coefficients matériels, règles d'incidence ou relations d'organisation), avec leur domaine et règle de transformation. Les sections sont des propriétés du conteneur; un état instantané ou un flux n'est pas supposé être une propriété structurelle.
- \(\mathcal K\): contraintes de configurations structurelles admissibles, incluant compatibilité géométrique, interfaces et inventaire. Ne décrit pas les trajectoires effectivement réalisées.
- \(\mathcal T_S\): correspondances de transformations du support (assemblage, retrait, reconfiguration, changement de matériau ou de structure). Une transformation n'est pas automatiquement réversible, ni interne au système. Une variation de masse nécessite son propre bilan et la frontière pertinente. L'ensemble est une famille d'objets éventuellement de dimension ou topologie différentes; ne postule pas une variété globale.

L'équivalence de description exige un isomorphisme f de support préservant typage, incidence, interfaces et sections constitutives, avec pushforward des mesures f_*mu=mu' et transport des contraintes. Une équivalence de présentation ne constitue pas une transformation physique. S'il s'agit de préserver une famille spécifiée de changements matériels, on exige en plus conjugaison des correspondances T_S; le simple isomorphisme à un instant ne garantit pas cela. Les phénomènes lent/rapide et fixe/reconfigurable dépendent du contrat et de l'échelle, et non de la nature d'une variable en tout domaine.

Cette construction contient des systèmes matériels passifs, naturels et artificiels. Une organisation formelle n'est pas un constituant matériel indépendant : pour un artefact computationnel, le support matériel et ses implantations possibles sont distingués de l'architecture logique; celle-ci exige un contrat de réalisation. Pour un continuum, voir le complément indépendant CONTINUUM.md; ne confondre ni les symétries locales et les intégrabilités globales, ni la mesure et les lois constitutives.

## C2. Assemblage et conservation des inventaires

Pour deux carriers X et Y avec interface commune I, un assemblage peut être construit comme un recollement X ⊔_I Y dans la catégorie des supports et morphismes compatibles. L'existence du recollement topologique ne certifie pas l'existence d'une structure matérielle/constitutive sur celui-ci. Il faut que les sections se recollent (ou que la discontinuité soit décrite par une loi d'interface) et que les mesures soient cohérentes. Dans le cas mesurable simple d'inclusions, avec même mesure sur I :
$$
\mu_{X\cup Y}(X\cup Y)=\mu_X(X)+\mu_Y(Y)-\mu_I(I).
$$
Pour interfaces de mesure nulle la correction disparaît; un dépôt matériel d'interface non nul doit avoir son propre propriétaire physique. Un recollement non injectif ou une réaction exige une définition explicite du quotient et des bilans; l'identité n'est pas universelle. Les relations entre configurations locales admissibles se composent par jointure sur l'interface et vérification des contraintes globales; des restrictions compatibles deux à deux ne suffisent pas dans tout système.

Les cospans structurés et décorés, les faisceaux cellulaires et la géométrie des matériaux fournissent des fondements classiques à ces opérations. Aucun invariant de connectivité ne remplace une vérification constitutive, et la section globale peut être absente.

## C3. Réduction exacte pour une classe spécifiée de questions

Considérons le secteur fini d'un carrier muni d'un graphe d'incidence non orienté G=(V,E), de ports frontières B et de coûts de séparation w_e ≥0 déclarés par le modèle de contact. Ces nombres ne sont pas nécessairement des énergies, et le graphe ne prétend pas représenter toute la constitution matérielle. Pour chaque étiquetage s:B→{0,1}, définissons la signature
$$
\kappa_G(s)=\min_{\eta:V\to\{0,1\},\eta|_B=s}\sum_{uv\in E}w_{uv}|\eta(u)-\eta(v)|.
$$
Elle est intrinsèque à ce contrat de représentation, invariante sous réétiquetages des sommets intérieurs respectant les poids et les ports; elle peut être dégénérée. Si G et H partagent exactement les ports I, leurs arêtes gardent leurs identités, et les coûts sont additifs pour cette question particulière, alors
$$
\kappa_{G\bowtie_I H}(s)=\min_{\sigma:I\to\{0,1\},\;\sigma\text{ cohérente avec }s}
 (\kappa_G(s|_G,\sigma)+\kappa_H(s|_H,\sigma)).
$$
**Preuve.** Toute affectation globale impose une même valeur sur I et se restreint aux deux modules, fournissant une borne inférieure par la somme des minima conditionnels. Réciproquement, pour tout sigma, les deux minimisateurs conditionnels se recollent en une affectation globale; le coût s'additionne car les arêtes sont disjointes. Minimiser sigma donne l'égalité. L'associativité pour trois modules en chaîne résulte de l'élimination des étiquettes communes dans un même minimum fini. L'exigence de compatibilité n'est pas déductible des minima non conditionnés.

Deux modules avec les mêmes ports et la même signature sont substituables dans toute composition de ce type pour **ces seules questions de coupe**. Il s'agit d'un quotient opératoire de la structure et non d'une équivalence matérielle complète; antériorité directe : mimicking networks, où l'on préserve exactement les minimum cuts entre terminaux.

## C4. Épreuves et réfutations

Contrôles exacts, Python sans bibliothèque extérieure, programme et JSON adjacents :
- 2 916 vérifications d'étiquetages pour 27×27 modules pondérés (0,1,2), zéro écart.
- 2 048 vérifications d'étiquetages, 8³ modules en chaîne, deux parenthésages et résultat global identiques.
- Six atomes, six contacts, mêmes degrés : cycle et deux triangles. Attribuer un même poids matériel à chaque atome donne la même quantité totale; les deux ports choisis donnent cependant des coupes 2 et 0. Les inventaires et statistiques locales ne déterminent pas l'organisation.
- Quatre atomes, trois contacts : chemin et étoile ont les mêmes signatures de coupe [0,1,1,0], mais le nombre de retraits unitaires d'une arête qui déconnectent les deux ports vaut respectivement 3 et 2. Donc l'équivalence de coupe ne préserve pas les possibilités de changement structurel. Ces exemples sont adversariaux mathématiques, pas des expérimentations physiques.
- Deux modules dont les minima individuels non conditionnés valent 0 peuvent imposer un minimum conjoint 1 lorsque leurs conditions externes divergent et partagent un port; il faut conserver le témoin d'interface.

Une construction ne peut donc être réduite sans annoncer les questions, la famille de transformations et les témoins d'interconnexion qu'elle devra préserver. Les quantités de matière, la structure d'incidence et les propriétés constitutives constituent des données complémentaires; aucune n'est en général la reconstruction des autres.

## Antériorités et verdict

- J. Baez, K. Courser, *Structured Cospans*, Theory and Applications of Categories 35 (2020), https://www.tac.mta.ca/tac/volumes/35/48/35-48abs.html : composition catégorielle classique de systèmes ouverts.
- J. Baez, K. Courser, C. Vasilakopoulou, *Structured versus Decorated Cospans*, https://compositionality.episciences.org/13517 : distingue les mécanismes de décoration et de structure.
- J. Hansen, R. Ghrist, *Toward a Spectral Theory of Cellular Sheaves*, https://arxiv.org/abs/1808.01513 : restrictions locales et sections globales, structures spectrales.
- R. Krauthgamer, I. Rika, *Mimicking Networks and Succinct Representations of Terminal Cuts*, https://arxiv.org/abs/1207.6246 ; https://epubs.siam.org/doi/10.1137/1.9781611973105.128 : antériorité précise sur signatures de coupe, y compris limites de compression.
- M. Epstein, *Material Geometry of Binary Composites*, https://arxiv.org/abs/2105.00341 : architecture constitutive non réductible à la matière agrégée.

Connaissances acquises : la composition par témoins et le quotient par coupe sont classiques, la preuve et les contre-modèles sont explicites. Architecture C1 : proposée comme synthèse interne, valide pour les classes munies des données indiquées; non universellement qualifiée. C2 : résultats conditionnels (recollement et bilan). C3 : démontré dans son secteur fini; aucune priorité internationale. C4 : contre-exemples exacts. Aucune grandeur agencitique calculée, aucune loi physique nouvelle; la distinction conteneur/contenu reste un cadre d'investigation et n'implique pas une substance indépendante.
