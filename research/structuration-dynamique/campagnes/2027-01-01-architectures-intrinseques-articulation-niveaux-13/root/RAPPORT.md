# E / B / F — Le passage du contenu agencitique à la manifestation : réalisations, algèbres situées et critère de descente

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Base [campagne 12](https://github.com/Gilbert243/AgencityLab/commit/56723b735a610fa1f8539bd36892e2cfcf7c01e0) ; continuité des [architectures A–G de 11](https://github.com/Gilbert243/AgencityLab/commit/fafb4b15c956abfb59286c54a0cdac6b35e53d3d), particularisations de [10](https://github.com/Gilbert243/AgencityLab/commit/4d0d9bf11e646eb206b595c287727d6c2b36adba), 32 fondements de [09](https://github.com/Gilbert243/AgencityLab/commit/8189371b76c78bbb6fb4c4649e4d83672e283b61). Pas de reprise des expériences précédentes, pas de redéfinition des documents historiques.

## 1. Choix intellectuel principal

La constitution matérielle d'un système est le **conteneur**, et non une première variable d'une chaîne causale universelle S→A→E. Le contenu agencitique se caractérise à partir de l'articulation des trois rôles Iint/Ipot/Icaus, sous la contrainte de contenance. Les trois rôles peuvent porter sur des configurations différentes ou sur des aspects d'une même configuration ; aucune disjonction matérielle n'est imposée. Une même information peut exercer des rôles différents selon opération, frontière et durée. L'origine du port ou de la source peut être extérieure au système considéré. Les trois niveaux ne sont ni trois substances ni trois domaines de matière.

Démarches intellectualisées : Maxwell–Minkowski (articuler avant de supposer un espace de coordonnées commun), Einstein–Noether (rechercher les conditions de descente et changements de repère), Riemann–Hamilton (construire une structure intrinsèque de réalisations), Shannon (abstraction du support sous condition de transport), Planck (contre-exemples lorsqu'une propriété est fausse). Nous faisons deux constructions : une algèbre de processus réalisables, puis son secteur linéaire opératoriel. La seconde ne remplace pas la première.

## 2. Architecture générale : algèbre des processus situés et réalisations

Déclarons un **contrat physique** k : frontière, domaine de temps, conditions externes disponibles, règles de mesure, ressources, lois physiques et précision. Fixons une constitution s dans une catégorie S de supports et transformations admissibles. Une transformation de support est un acte physiquement décrit (réorganisation, modification matérielle, changement de connectique), ou un isomorphisme de représentation explicitement distingué. On ne présuppose pas que toute flèche a un inverse.

Pour s fixe, la fibre R_s est une catégorie de processus physiquement réalisables. Ses objets contiennent l'état matériel nécessaire à la composition (dont état interne auxiliaire, ressources restantes, frontière et préparation lorsque cela est pertinent) et un marquage de rôles int/pot/caus. Les morphismes sont des segments d'évolution **matériellement admissibles**, avec rôle, trajectoire locale et conditions de garde, et non des phrases causales arbitraires. Leur composition est la concaténation compatible : états terminaux/initiaux, interfaces, ressources et contraintes, pas juxtaposition sans contrôle. Les compositions non réalisables ne sont pas des flèches. Les identités sont des segments de durée nulle, pas l'affirmation que toute dynamique non nulle a un coût nul.

Au niveau mathématique, les familles d'agents ou de mécanismes donnent des endomorphismes partiels de ces fibres, et leurs compositions forment une algèbre de transformations (monoïde seulement si clôture, domaine commun et associativité justifiés). L'inverse d'un transport peut exister formellement sans être un acte réalisable. On peut enrichir les hom-objets par budgets ordonnés, formes de coût ou relations de compatibilité, sous règles de composition prouvées. Une flèche de réalisation vers une autre constitution peut relier plusieurs états internes admissibles ; une catégorie fibrée (Grothendieck) est pertinente **si** les relèvements de changement de support existent avec leurs lois de composition. Sinon, conserver une relation de réalisations avec domaines et témoins ; ne pas imposer a priori une fibration.

Définir alors l'architecture agencitique candidate comme la **famille structurée de données opératoires** situé dans cette fibre : configuration interne représentable, domaine de possibilités admissibles et opération effectivement choisie/configurée, règles de transformation de ces possibilités et mémoire de leurs interventions. Les trois rôles ne sont pas trois composantes indépendantes. Une réalisation est un objet de R_s satisfaisant effectivement les marquages et mécanismes de ce contenu. La classe des réalisations, et l'opération effectivement exercée dans une réalisation, sont distinctes. Les propriétés candidates incluent conditions de fermeture, symétries, relations d'accessibilité, ressources et informations transportées. Voir les constructions des territoires informationnels parallèles.

Le niveau effectif est une famille d'algèbres de trajectoires E_{s,k} sous lois, avec projections physiques. La réalisation vers E est une relation typée sur **histoires** : pour chaque conteneur, préparation et intervention, choisir les solutions physiques admissibles, puis projeter les variables retenues. Cette étape peut être un foncteur de trajectoires composables quand les interfaces, le temps et les états nécessaires sont préservés. Elle n'est pas toujours un foncteur sur les seules observations : la projection peut effacer un état terminal indispensable au raccord. Deux segments observés compatibles peuvent avoir des états internes incompatibles, et donc ne pas se relever en une trajectoire physique. C'est l'obstruction de préparation commune de 11/12, désormais interprétée entre niveaux.

**L'objet fondamental à conserver est le couple de relations** : (contenu, réalisation matérielle dans la fibre du conteneur), puis (réalisation, trajectoire effective). Une flèche de réalisation respecte conformité aux lois ; la première relation n'est pas un mécanisme causal en soi. Aucun ajout de force ou d'énergie. La seconde produit une manifestation via les mécanismes physiques déclarés.

### Proposition E1 — condition exacte de descente sur le contenu seul

Soit R l'ensemble des réalisations avec toutes les données nécessaires à un contrat, p:R→A l'application d'abstraction des contenus, m:R→E la manifestation déterministe sur histoires complètes. Sur p(R), une application π:A→E avec m=π∘p existe et est unique **ssi m est constante sur chaque fibre de p** ; preuve : choix d'un représentant, indépendance exactement la condition. Si p n'est pas surjective, π n'est déterminée que sur les contenus réalisables. Si m est une correspondance, l'analogue s'applique à la famille des ensembles de manifestations (ou à des lois conditionnelles si distributions justifiées), pas à une trajectoire choisie arbitrairement.

Afin que π soit aussi un **morphisme de processus**, une condition supplémentaire est nécessaire : toute paire de classes de processus à composer possède des relèvements composables dans le contrat, et le résultat manifesté est indépendant de ces relèvements. Les choix doivent en outre être cohérents pour toute suite composable (en particulier les triples et l’associativité) : des relèvements paire par paire ne suffisent pas. La condition sur les valeurs seules ne suffit pas à préserver l'existence d'une composition. Ex. deux opérations visibles "ouvrir/fermer" peuvent partager un état intermédiaire affiché, mais avoir des réserves internes différentes ; un raccord d'observations ne définit pas un raccord matériel. Il en découle le principe : **le passage A→E sans S est une propriété à établir, non un axiome**. On ne peut oublier S, initialisation, environnement et contraintes que si leur effet est exactement quotienté par la relation de réalisation et les opérations pertinentes.

Cette proposition est une propriété classique de quotient et non une loi naturelle nouvelle ; sa portée est de préciser ce qui doit être démontré pour que les manifestations puissent être vues comme des projections intrinsèques d'une architecture agencitique.

## 3. Particularisation riche : secteur linéaire d'opérateurs matériau–mémoire–port

On construit un exemple indépendant de l'agencité historique, dans une famille de systèmes à temps discret (échantillonnés) linéaires finis, sans bruit. Notons x∈X_s état physique du support (les coordonnées manifestées ne sont pas nécessairement x complet), z∈Z état interne de mémoire, w intervention/ressource d'environnement explicitement définie, u acte de port, y lecture physique. Une réalisation donnée vérifie

$$
x_{k+1}=P_s x_k+Q_s u_k,\quad y_k=C_s x_k,
\quad z_{k+1}=F z_k+G y_k,\quad
u_k=K z_k+L y_k+Nw_k.
$$

P,Q,C décrivent le mécanisme physique, la constitution et les interfaces dans ce contrat. F,G décrivent une structure de mémoire des configurations internes, le domaine de u,w et les configurations accessibles relèvent des possibilités, K,L,N et le port effectivement exercé articulent la configuration causale aux autres rôles. Cette séparation est une convention de réalisation, pas une partition absolue entre matière et information : P,Q,C peuvent aussi contenir les mécanismes matériels qui réalisent le contenu, et un dispositif analogique ou externe peut réaliser F,G,K,L,N sans ordinateur. Ressources d'action et d'observation doivent être physiquement modélisées ; aucune gratuité énergétique présumée. On suppose ici que les signaux choisis restent admissibles (sinon le modèle linéaire ne vaut que localement).

L'opérateur articulé est

$$
\mathcal L_{s,a}=
\begin{pmatrix}
P_s+Q_sLC_s & Q_s K\\
GC_s & F
\end{pmatrix},\quad
\mathcal U_{s,a}=\begin{pmatrix}Q_sN\\0\end{pmatrix},\quad
\mathcal O_s=(C_s,0).
$$

Il caractérise intrinsèquement l'évolution couplée dans une classe de réalisations. Ses composantes ne sont pas individuellement invariantes de coordonnées. Contrairement à une somme de domaines, la composition introduit les produits croisés Q_sLC_s, Q_sK, GC_s ; annuler un seul bloc peut désarticuler une boucle sans supprimer ses constituants. L'interconnexion modifie l'opérateur total sans nouvelle force physique : u est l'acte du port ordinaire intégré aux lois du support.

Le morphisme effectif en temps discret, à état initial ξ_0=(x_0,z_0), suit la conséquence déduite par itération :

$$
y_k=\mathcal O_s\mathcal L_{s,a}^{k}\xi_0+
\sum_{j=0}^{k-1}\mathcal O_s\mathcal L_{s,a}^{k-1-j}\mathcal U_{s,a}w_j .
$$

Les matrices de Markov \(H_j=\mathcal O_s\mathcal L_{s,a}^j\mathcal U_{s,a}\) et les réponses libres (premier terme) sont des caractères effectifs précis. Le transport d'une mémoire z→Tz avec T inversible impose \(F'=TFT^{-1},G'=TG,K'=KT^{-1}\), les autres blocs inchangés, et le transport de l'état initial. Alors \(\mathcal L'=\operatorname{diag}(I,T)\mathcal L\operatorname{diag}(I,T)^{-1}\), \(\mathcal U'=\operatorname{diag}(I,T)\mathcal U\), \(\mathcal O'=\mathcal O\operatorname{diag}(I,T)^{-1}\). Les H_j, réponse libre et tous y restent identiques. Ce sont des transformations de représentation, pas des réorganisations physiques nécessairement gratuites.

### Proposition E2 — équivalence opérationnelle vérifiable sur une famille finie

Deux réalisations linéaires de dimensions totales d1,d2, mêmes entrées w étiquetées et sorties y, sont indistinguables pour toutes histoires de commande à état initial nul ssi leurs matrices de Markov coïncident pour j=0,…,d1+d2−1. Pour états initiaux fixés non nuls, ajouter l'égalité des réponses libres aux mêmes indices. Preuve : matrice bloc diagonale A*=diag(L1,L2), entrée concaténée U*, sortie (O1,−O2) ; leur produit O*A*^j U* est la différence. Cayley-Hamilton donne une récurrence d'ordre d1+d2, donc les premiers termes nuls entraînent la nullité de tous. Réciproque : lire les réponses à impulsions unités et commande nulle. Si une impulsion n'est pas admise physiquement, le test d'égalité sur toutes entrées n'est plus justifié ; il faut la famille admissible réellement excitée. L'équivalence de systèmes minimaux est le résultat classique de réalisation, pas une identité de l'architecture entière.

**Conséquences** : un contenu peut être transporté entre deux conteneurs et donner la même trajectoire seulement si les opérateurs réalisés et états sont équivalents relativement aux ports choisis. Une égalité de P_s seuls ou de F seuls ne suffit pas. Un contenu peut différer par mémoire inaccessible à la lecture, ou par intervention non excitée ; les matrices de Markov de la projection peuvent alors coïncider sans équivalence physique globale. Pour certaines familles de mécanismes, un conteneur et des contenus distincts peuvent produire exactement la même réponse. Les observations sont un quotient, pas le support du phénomène.

## 4. Démonstrations physiques indépendantes : ni S seul ni A seul ne suffit, et exercice nul n'est pas repos

**Même contenu, deux conteneurs physiques.** Ressort/oscillateur ordinaire, masse m>0, raideur de structure k_s≥0, avec un port physique de force u dont un dispositif de rétroaction exerce la règle u=−k_c q (k_c>0, raideur de rétroaction). Par les lois classiques :

$$
m\ddot q+k_s q=u,\qquad q(0)=1,\quad\dot q(0)=0.
$$

La même règle, les mêmes informations initiales et possibilités idéalisées donnent \(\ddot q(0)=-(k_s+k_c)/m\). Avec k_s=0,k_c=1 et m=1,2, les réponses initiales sont −1 et −1/2. Le contenu n'a pas changé mais le conteneur change la manifestation. Le travail du port est une grandeur physique usuelle et doit être fourni/restitué ; aucune « puissance d'agencité » n'est injectée pour compenser m. Cela réfute une projection universelle A→(q,v) oubliant le conteneur/masse. Réciproquement, changement de k_s et k_c conservant leur somme donne même q(t) dans ce contrat, bien que l'articulation de constitution et actuation diffère. La mesure du port permet de les distinguer, la seule trajectoire ne le permet pas.

**Capacité, exercice et dégénérescence.** Un oscillateur libre avec k_s>0, port u absent, possède une dynamique non nulle : q(t)=cos(√(k_s/m)t). Le contrat définit absence d'exercice de l'opération de rétroaction considérée comme la flèche neutre (port de contrôle non exercé), non comme absence de mouvement ou de constitution. À l'inverse un mécanisme dont deux ports exercent des puissances opposées peut laisser la manifestation de q inchangée alors que ces exercices physiques et leurs coûts sont non nuls. Une sortie constante n'est donc pas preuve d'un exercice nul. Ne pas identifier ces exemples à b=0 dans la formule historique : ce dernier est calculé sur la manifestation et ses références, pas une mesure directe de l'acte.

**Contre-exemple opératoriel.** Deux contenus conservent le même conteneur P=0,Q=C=1 et le même noyau de mémoire F=1,G=0,L=0,N=1, mais K=0 et K=1. Sur z_0=0, les deux systèmes ont exactement la même trajectoire pour tous w ; les matrices H_j coïncident. Sur z_0=1, le second produit une contribution constante au port et les réponses diffèrent. Le mécanisme change, la manifestation peut rester identique dans une préparation. Les états internes et leur admissibilité ne doivent pas être remplacés par la seule réponse d'une préparation particulière. Ce modèle discret est un témoin de réalisation mathématique, pas un montage matériel effectué.

### Proposition E3 — séparer une propriété de contenu au moyen de plusieurs réalisations qualifiées

Dans un secteur où trois architectures sont concrètement réalisées par des opérateurs linéaires de lecture \(R_j:X\to Y_j\) sur une **même** configuration intrinsèque a∈X (après transport et préparation établis), les observations jointes des contenus sont \(R(a)=(R_1a,\dots,R_na)\). Le noyau vaut exactement \(\bigcap_j\ker R_j\). Une cible linéaire T(a) est identifiable si et seulement si \(\bigcap_j\ker R_j\subseteq\ker T\). La preuve utilise différence de deux contenus et définition de noyau. L'équivalence est stable au changement simultané de représentation ; elle ne suppose pas d'addition des grandeurs physiques. Dans un contrat à bruit et coût de lecture déclarés, ce noyau est à compléter par le conditionnement de R et par les critères de mesure de 12. Sur une famille A non linéaire on remplace les noyaux par les fibres ; sur un domaine affine on doit restreindre aux différences réellement admissibles. L'identification d'une configuration ne prouve pas celle de sa capacité entière.

Témoin : X=R² et deux réalisations ou ports donnant R1=(1,0), R2=(0,1). Une seule lecture ne détermine pas la deuxième coordonnée ou la première respectivement ; leur jointure identifie X **ssi même préparation et même contenu transporté**. Si l'on n'a que deux préparations non appariées, chaque mesure peut être exacte et leur combinaison fausse. Il faut le certificat de contenance/réalisation du chantier D et le recollement effectif du chantier C. La proposition généralise la comparaison des cadres A/F à plusieurs territoires sans additionner leurs b.

## 5. Particularisations aux sept territoires et retour des architectures effectives

| Territoire | Conteneur s | Articulation effective possible et limite |
|---|---|---|
| Mécanique | masse, géométrie, raideur, ports d'effort, contraintes | Boucles mécaniques avec état interne, x=(q,v) ou enrichi ; O extrait q,v. Corps libre peut évoluer sans exercice considéré. |
| Thermodynamique | matière, quantités, capacité et conductance, contraintes d'échange | Régimes locaux de relaxation, action paramétrique/thermostat ou contact ; O retient U,V,n lorsque suffisants. Régimes hors équilibre non linéaires : relation de trajectoires, pas forcément opérateur LTI. |
| Électromagnétisme | constitution, géométrie, permittivité, champs et frontières | Modes de circuit/diffusion pour réalisations finies ; champ E,B exige les lois de Maxwell, conditions de frontière, contraintes et éventuellement états de polarisation, pas seulement un circuit. |
| Thermomécanique | réseau de contraintes, constitutif thermoélastique | Couplages entre action, température et déformation, ressources; formes classiques T04 apparaissent par linéarisation sous réciprocité, pas toute physique. |
| Électromécanique | transducteur et ports conjugués, inertie/inductance | Blocs croisés et signe de couplage, réponse au port ; T05 magnéto-symplectique réclame une structure de champ/connexion au-delà du cas LTI. |
| Thermo-électromagnétisme | réseau thermoélectrique, réserves communes, états des champs | contraintes de réciprocité et pertes, Schur conditionnel ; mêmes paramètres locaux ne garantissent pas la même compatibilité des échanges. |
| Triple | matière, architecture d'interconnexion et frontière commune | contraintes des trois régimes et ressources simultanées ; les projections communes demandent la réalisation/recollement compatible des histoires. Aucun produit libre ni somme b_mec+b_th+b_em. |

Les architectures de 10–12 sont ainsi récupérées **comme modèles effectifs conditionnels**, lorsqu'on impose leurs lois et états, non automatiquement déduites de la seule définition de R. Exemple T04/T05 : choisir énergie quadratique et relaxation passive pour P_s, avec ports conjugués, fait apparaître la famille 12 de Schur et pénalité temporelle en T⁻³ ; le théorème de 12 doit encore être prouvé dans sa propre classe. Une architecture réellement universelle devrait traiter champs continus, changements de régimes et comportements stochastiques ; la particularisation linéaire ne suffit pas.

## 6. Place de b et décision scientifique

Le calcul historique reste une fonctionnelle \(h_{\tau,w,L,P_c}:E_{\mathrm{mec}}\to\mathbb C\) sur manifestations et références déclarées, avec \(b=P_c\beta\). On peut composer h avec m, mais cela ne le transforme pas en une coordonnée intrinsèque de A. E1 donne la condition de descente sur A, E2 et E3 les tests de pertes d'information dans certaines familles. Même contenu, masse différente → trajectoires différentes, donc b n'est pas garanti invariant ; même q,v intégralement et références identiques → même b, même si port/mémoire/capacité diffèrent. La campagne 12 conserve les branches de signe et les quasi-singularités historiques. Aucune nouvelle formule imposée.

Pour b=0 conceptuellement, distinguer le cas où l'exercice est neutre **relativement à la structuration étudiée** (opérateur neutre/acte non exercé sous conditions déclarées), l'absence d'articulation capacité (cas plus fort), la disparition d'une manifestation projetée (nullité observable), et la valeur nulle numérique de h. Ces quatre notions ne sont pas universellement équivalentes. L'architecture proposée ne prétend pas que la théorie a déjà une métrique de neutralité unique indépendante du contrat. Une absence d'exercice de structuration n'annule pas la dynamique physique.

**Antériorités consultées** : Kalman, *Mathematical Description of Linear Dynamical Systems* (1963) [DOI 10.1137/0301010](https://doi.org/10.1137/0301010) (réalisations, controllabilité/observabilité et équivalence entrée-sortie) ; Willems, *The Behavioral Approach to Open and Interconnected Systems* (2007) [article auteur](https://homes.esat.kuleuven.be/~sistawww/smc/jwillems/Articles/JournalArticles/2007.1.pdf) (comportements comme trajectoires admissibles, interconnexion par variables partagées) ; Baez et Fong, *A Compositional Framework for Passive Linear Networks* (2018) [article](https://tac.mta.ca/tac/volumes/33/38/33-38abs.html) (catégorie de réseaux et foncteur de comportement externe). Ces structures sont des constituants connus ; la portée de campagne13 est leur articulation au conteneur–contenu–manifestation et l'examen de ce qui se perd, pas leur réinvention. Les preuves E1–E3 sont classiques/conditionnelles et ne revendiquent aucune priorité internationale. Aucun montage réel.

**Verdict** : retenir R_s enrichie comme architecture générale candidate de réalisation et famille de modèles spécifiques ; conserver distinctes les constructions intrinsèques des territoires et le secteur des opérateurs. Rejeter projection autonome universelle A→E sans certificat de descente ; rejeter valeur nulle d'une observation comme preuve générale d'absence d'exercice ; conserver les manifestations physiques distinctes. Poursuivre lorsque des contrats physiques permettent la comparaison en information et ressources égales avec une approche de référence.
