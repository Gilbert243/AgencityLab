# Épreuve de contrôle — même comportement global apparent, dissipation cachée arbitraire

Direction scientifique : Ir Gilbert BEMWIZ, 27 décembre 2026. Épreuve du coordinateur, aucun dispositif physique utilisé. Phénomène : une variable macroscopique et même une information d'activité ne déterminent pas nécessairement l'irréversibilité microscopique. Ce témoin sert de contrôle **classique** de la classification, non de revendication d'originalité ni de nouvelle théorie.

## Question et filtre préalable

Peut-on déduire la dissipation d'un système dont la trajectoire macroscopique et les horodatages de chaque transition interne (non leur direction) sont exactement connus, si on connaît aussi le nombre de micro-états, le taux de changement macro et l'activité microscopique totale ? Cette question distingue une insuffisance d'observation d'une insuffisance de la thermodynamique ou de la computation.

Antériorités décisives : [Ehrich 2021, *Tightest bound on hidden entropy production from partially observed dynamics*](https://doi.org/10.1088/1742-5468/ac150e), [texte](https://arxiv.org/pdf/2105.08803), résumé et introduction lus : la thermodynamique stochastique sur états masqués borne inférieurement la dissipation à partir des réalisations compatibles avec les données. [Blom et al. 2024](https://doi.org/10.1073/pnas.2318333121), [article PDF](https://www.pnas.org/doi/pdf/10.1073/pnas.2318333121), pp. 2–3 (modèle de cycles dissipatifs internes ; fig. 2) et p. 7 (limite explicite du milestoning lorsque tous les cycles dissipatifs sont masqués). La littérature donne déjà le mécanisme et des méthodes de borne ; elle ne demande pas une loi supplémentaire. [Skinner et Dunkel 2021](https://doi.org/10.1073/pnas.2024300118) étudient des bornes optimisées sous statistiques observées ; contre-expert a lu les équations, le coordinateur a consulté extrait indexé (ouverture directe PMC bloquée). La difficulté de prédire la dissipation réelle sans observations supplémentaires est une impossibilité conditionnelle connue, pas une anomalie.

## Construction asymétrique minimale

Deux états macro $x\in\{0,1\}$ avec chacun trois états cachés $z\in\mathbb Z_3$. Chaîne de Markov continue sur six états. Transitions :
- $(x,z)\to(1-x,z)$ au taux commun $c>0$ ;
- $(x,z)\to(x,z+1)$ au taux $p_x=(1-\varepsilon)r_x$ ;
- $(x,z)\to(x,z-1)$ au taux $q_x=\varepsilon r_x$ ;
- $r_0,r_1>0$ et $0<\varepsilon\le1/2$.

Les taux sont en s$^{-1}$ si le temps est mesuré en secondes. La dépendance $r_0\ne r_1$ rend le rythme interne dépendant de l'état macro ; ce n'est pas seulement une variable de bruit déconnectée ayant les mêmes paramètres à tous instants. On observe $x(t)$ ainsi que l'horodatage de **chaque** transition interne sans son sens (en plus des transitions macro). On ne voit pas l'état $z$, ni la direction.

Pour une transition depuis $(x,z)$, l'attente est exponentielle de taux $c+r_x$, la probabilité d'une transition macro est $c/(c+r_x)$, celle d'une transition interne $r_x/(c+r_x)$. Ni l'une ni l'autre ne dépend de $z$ ou $\varepsilon$. En cas interne, le sens (seul mark caché) est tiré avec probabilité $1-\varepsilon$ ou $\varepsilon$. Si la transition est macro, $z$ ne change pas. Par induction de temps de saut en temps de saut, la loi **complète** de l'observation, y compris les marques non directionnelles et leurs temps, est la même pour toutes les valeurs de $\varepsilon$ et toute initialisation cachée, pour un même état macro initial. Ce n'est pas seulement une égalité de taux moyen ou d'histogramme de présence. Le taux de sortie macro reste $c$ dans chaque état microscopique (lumpabilité forte).

La chaîne est irréductible pour ces paramètres et la distribution uniforme $\pi(x,z)=1/6$ est stationnaire : à chaque état, entrées et sorties ont mêmes taux totaux ; les changements macro sont symétriques. L'entropie de production **stationnaire** en unités $k_B$ par seconde est la somme sur arêtes non orientées $(\pi_i k_{ij}-\pi_j k_{ji})\ln[(\pi_i k_{ij})/(\pi_j k_{ji})]$. Les arêtes macro ne contribuent pas ; trois arêtes internes par état macro contribuent. Ainsi
$$
\sigma(\varepsilon)=\frac{r_0+r_1}{2}(1-2\varepsilon)\ln\frac{1-\varepsilon}{\varepsilon}.
$$
À $\varepsilon=1/2$, équilibre détaillé, $\sigma=0$. Quand $\varepsilon\downarrow0$ à activité interne fixe, $\sigma\to+\infty$. La même observation a donc une borne inférieure exacte nulle et aucune borne supérieure finie *dans cette classe sans borne a priori sur l'affinité*. Dans un vrai dispositif, les taux, l'affinité, la force de commande, la température et le mécanisme de dissipation doivent être physiquement contraints ; on ne suppose pas une énergie infinie disponible. Une borne sur le rapport de taux donne immédiatement une borne finie. Si l'on connaît le sens des sauts internes, on peut estimer $p_x/q_x$ et lever cette indétermination. Une mesure directe de chaleur ou de force thermodynamique change également le contrat. Le symbole $\sigma$ est un taux d'entropie normalisée, pas une puissance électrique mesurée.

## Epreuve numérique réalisée

Le [script](verification-irreversibilite.js) a été exécuté en V8 avec graine 20261227 et [sortie JSON](verification-irreversibilite.json). Un couplage construit la même suite d'attentes et de types de transitions pour six valeurs de $\varepsilon$ (exactitude garantie par la preuve). Seuls les sens cachés diffèrent. Paramètres $c=.5,r_0=1,r_1=3$, 200 000 événements, dont 39 902 macro, 39 024 internes dans x=0 et 121 074 internes dans x=1. Le temps simulé est 79 538.39 unités. Même empreinte illustrative de l'observation pour les six modèles.

| $\varepsilon$ | Taux analytique stationnaire | Moyenne empirique sur la trajectoire simulée |
|---:|---:|---:|
| .5 | 0 | 0 |
| .25 | 1.0986 | 1.0968 |
| .1 | 3.5156 | 3.5422 |
| .01 | 9.0064 | 9.0703 |
| .001 | 13.7859 | 13.8711 |
| .000001 | 27.6310 | 27.8081 |

Le couplage emploie la même variable uniforme pour les sens cachés ; les six trajectoires ne sont donc pas des réplications indépendantes. Ce sont six alternatives d'un modèle; la simulation vérifie l'algorithme de génération, pas une mesure du monde. Dans le cas le plus rare, un seul événement inverse observé : ne pas inférer un taux nul ni une précision expérimentale. La borne non finie est analytique, pas extrapolée de cette grille.

## Valeur, limites et décision

Une observation plus riche (compteur total d'activité interne) ne suffit pas à ce contrat : le mécanisme manquant est l'orientation des flux. Les modèles existants de Markov, lumpabilité et entropie production rendent compte du phénomène entier, en distinguant une question d'identifiabilité de la dynamique réelle. Les cycles masqués et les limites de bornes sont connus. La composition du témoin fournit une illustration reproductible pour nos 65+ phénomènes, pas une contribution autonome. Ne pas poursuivre pour « trouver » une nouvelle relation. Un estimateur qui prétend identifier exactement la dissipation depuis ces seules observations contredirait la construction; il doit changer les données ou les hypothèses. Ni agencité, ni autre variable résiduelle ne résout cette indistinguabilité : une telle grandeur ne serait mesurable que par information supplémentaire ou par un contrat différent. 

JERPAT-9 (expérience de pensée) : si deux sous-systèmes moléculaires ou électroniques d'un module hybride changent leurs cycles internes tout en conservant la même activité et commande macroscopique, une observation de la fonction externe peut ne pas révéler le coût. Le témoin ne prouve pas que JERPAT-9 existe, ni que ses composants réels suivent cette chaîne. Pour qualifier un module réel, instrumenter au moins une observable discriminant les flux ou l'affinité, mesurer coûts et conditions du modèle. Aucun essai matériel financé ou simulé en détail ici.

**Verdict : mécanisme expliqué et impossibilité conditionnelle comprise par la science existante. Archiver comme contrôle négatif.**
