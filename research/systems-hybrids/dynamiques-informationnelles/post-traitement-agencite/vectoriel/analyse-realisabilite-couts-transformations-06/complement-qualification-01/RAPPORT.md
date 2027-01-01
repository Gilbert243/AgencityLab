# Investigation 06 — Qualification complémentaire des possibilités, coûts et transformations

**Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab.** 1 janvier 2027. Résultats analytiques et computationnels, pas expérience matérielle.

## Continuité

Ce complément préserve le [rapport 06 déjà publié](https://github.com/Gilbert243/AgencityLab/blob/4581df17f0263ab5a0f614bc7b2c028aa186eb15/research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/analyse-realisabilite-couts-transformations-06/RAPPORT.md) : ouvert de cibles maintenues à coût mécanique infimal nul par spirales/hélices idéales, borne nécessaire énergie–durée de branche positive, classe circulaire. Ces résultats appartiennent à cette publication, ne sont pas attribués aux nouvelles expériences et ne sont pas relancés. Notre complément développe une frontière de coût minimal dans la classe rectiligne sous frottement et limite de force, une transformation de formes paraboliques et un coût de certification de la mesure. Il apporte aussi une contre-épreuve de coûts de transition pour deux manifestations ayant les mêmes valeurs finales et la même énergie.

Sources : [investigation 05](../../analyse-structures-mixtes-05/RAPPORT.md), [calcul stable](../../stabilisation/calcul_stable.py), volumes I et II, patrimoine [4ad22b7](https://github.com/Gilbert243/AgencityLab/tree/4ad22b7e678308469308e57acc3d5efb39224c3c/research/structuration-dynamique) et campagne conceptuelle indépendante [593c95b](https://github.com/Gilbert243/AgencityLab/blob/593c95b1e4f89110a7817680477e3d2625b0a4d8/research/structuration-dynamique/campagnes/2027-01-01-composition-substrats/RAPPORT.md). Respect de la boucle : conceptualisation de l'agencité issue de l'articulation Iint/Ipot/Icaus sous contraintes Is, avant Ieff ; estimation inverse depuis manifestation. La grandeur estimée n'est ni une force, ni une énergie, ni une intention. Les preuves font intervenir les définitions existantes sans modifier leur convention. Les rapprochements ont lieu au niveau du contrat d'observation actuel ; ils ne prouvent pas une propriété intrinsèque universelle de l'agencité.

## 1. Réalisabilité et coût minimal : une frontière exacte sous contrat

Pour un point matériel horizontal, depuis repos, avec force bornée et frottement visqueux, viser un plateau de vitesse uniforme pendant le support historique complet. La relation classique de la vitesse au flux estimé dans cette classe est déjà connue ; on ne la redécouvre pas. La construction de contrôle tardif maximal (saturation juste avant l'entrée dans le plateau) permet d'obtenir le profil inférieur point par point pour joindre la vitesse cible. Elle minimise simultanément le travail positif/net et la distance de préparation à échéance donnée, sous les hypothèses de l'axe. Le travail est le stockage cinétique final plus l'intégrale de la dissipation visqueuse, et le maintien exige la puissance visqueuse classique. Si le milieu est conservatif, le maintien uniforme peut être sans travail mécanique continu ; l'énergie préparée reste distincte. Récupérer idéalement celle-ci ne fait pas disparaître les coûts de préparation et les limites de l'actionneur.

Les contraintes temps, effort, travail ou déplacement donnent un cap sur la vitesse de préparation. Lorsque ce cap est positif mais inférieur à la vitesse pour laquelle le contraste historique s'annule, l'ensemble des valeurs complexes accessibles dans la famille est **disconnexe et non fermé** : branche réelle négative ouverte en bas, plus repos b=0 isolé. Cap nul : seul repos. Cap suffisamment grand : la branche mobile rejoint zéro. Cela vient de la singularité de la représentation historique normalisée ; la dynamique classique n'a pas changé. La valeur limite négative près de l'arrêt n'est pas atteinte au repos. Le coût n'est pas monotone en |b| sur toutes branches, ni déterminé univoquement par b=0.

40 calculs de la chaîne stable, résidu max 6,66×10⁻¹⁶ W·nat ; 1 080 cas de paramètres dont 927 réalisables, 153 inaccessibles sous limite force/frottement ; 168 rampes de comparaison respectent le minimum démontré. Exemple m=12 kg, force 4 N, coefficient visqueux .25 N·s/m, plateau 5.05 s : v=.1 m/s donne b≈−1,6628 W·nat, coût préparation+plateau .072876 J et maintien .0025 W ; v=1 m/s, b=0 malgré 7.524837 J et .25 W. Ces chiffres ne sont pas une loi universelle de l'agencité.

[Preuve, code, courbes, résultats et hypothèses](cost/RAPPORT.md).

## 2. L'accessibilité physique n'implique pas la certification

Dans une autre famille, l'oscillateur harmonique conservatif à phase et fréquence fixées, la préparation énergétique tend vers zéro avec l'amplitude alors que la valeur estimée à une phase terminale choisie tend vers un module non nul. Le volume II reconnaît déjà le petit signal structuré ; le complément formalise la non-fermeture de cette image dans la famille et son effet sur la mesure.

Si les positions mesurées ont une erreur absolue bornée η, une trajectoire de maximum observé inférieur ou égal à 2η et le repos peuvent produire une trace observée identique. Toute estimation des sorties à partir de cette trace doit donc comporter une erreur pire cas ≥ la moitié de la distance de leurs flux. Le coût de préparation nécessaire pour garantir la distinction entre ces deux hypothèses à phase connue est alors conditionné par η, la masse et la pulsation. C'est une condition de **certification avec un instrument**, non un coût universel de réalité physique. Cela reste vrai si l'estimateur est arbitrairement puissant.

117 historiques analytiques, neuf familles de cadence/fréquence, 702 lignes de variations masse/bruit : à amplitude 10⁻¹² m, erreur au module limite 6,93×10⁻¹² W·nat, modules limites 1,51769–2,31017 W·nat ; repos exactement nul. 486 lignes indiscernables sous les bornes de bruit considérées, erreur pire cas de très faible amplitude 0,75884–1,15509 W·nat. Aucun coût de capteur ni bruit réel n'est prétendu mesuré.

[Preuve et expériences](realisability/RAPPORT.md).

## 3. Transformations de réalisations à module terminal conservé

La publication 06 précédente traite les mouvements circulaires. Cette troisième investigation construit une famille de trajectoires paraboliques sous force constante, où la forme change physiquement, les corrélations normalisées déterminent une orientation variable, et une amplitude positive obtenue par inversion de la définition préserve la valeur signée du module terminal. Le changement de forme n'est ni rotation d'axes ni changement d'unité. Des cibles de contraste négatif sont incompatibles avec une amplitude positive dans certaines formes. Un budget de force ou de stockage initial impose une restriction d'orientation dans cette famille.

372 lignes, 348 réalisables et 24 refus conditionnels ; trois masses, quatre pas ; erreur max complexe 1,59×10⁻¹⁴ W·nat. À module terminal .6 W·nat, m=12 kg et pas .025 s, la variation de forme étudiée déplace Θ de −.04964 à −.77067 rad, l'effort résultant de .666 à 86.04 N et l'énergie préparée de 12.004 à 7 730.804 J. Le travail signé peut être négatif. Sous budget de préparation 200 J et force 100 N, seules les formes les moins courbées testées passent. Même module, coûts de réalisation et orientations très différents.

Ce sont des réalisations préparées distinctement. Une transition en cours de mouvement conservant l'orientation ou le module à chaque instant, et les coûts complets de cette opération, ne sont pas démontrés. Le flux terminal seul ne constitue pas le coût ni le plan de contrôle.

[Rapport et construction analytique](transform/RAPPORT.md).

## 4. Contre-expertise indépendante

Le contre-expert a vérifié les trois preuves, les unités, les singularités, la phase de mesure, le caractère non causal d'une dérivée centrée en temps réel et la nécessité de distinguer coût d'une manifestation spécifiée, coût de rejoindre une classe de sortie et coût de certification. Les limites sont documentées, pas éliminées par un réglage.

Nouvelle expérience discriminante : deux plateaux de mouvements libres opposés ont les **mêmes β, Θ, b complexe signé, |b| et K** sous la convention archivée ; conserver le mouvement initial coûte zéro, renverser la manifestation exige une impulsion au moins 2mv, un temps au moins 2mv/F et un travail positif de stockage au moins mv²/2, même si le travail net du retour est nul. Exemple m=12 kg, v=2 m/s, F=24 N : impulsion 48 N·s, durée minimale 2 s, 24 J à fournir et 24 J à extraire. Les 27 cas de calcul rationnel vérifient l'égalité de la caractérisation terminale à 10⁻¹². La borne concerne la transformation physique spécifiée, non la simple cible b qui est déjà réalisée au départ. Le contrôle classique explique le coût ; le résultat ne revendique pas une nouvelle énergie.

[Contre-expertise](contre-expertise.md) · [contre-exemple et contrôle](review/).

## 5. Articulation des trois axes et fécondité

La même caractérisation peut être obtenue dans des classes de coût différentes ; une ressource peut limiter la forme accessible sans limiter arbitrairement le module ; l'acquisition, le maintien, la récupération et la mesure correspondent à des problèmes distincts. Le cas du maintien à coût arbitrairement faible de l'investigation antérieure n'est pas une gratuité matérielle universelle. Le complément confirme qu'une mesure de structuration ne doit pas être interprétée d'office comme une quantité de ressources, ni comme une description complète de ce qui sera réalisé.

Les résultats dérivent de l'association d'un descripteur historique et de lois/techniques classiques (atteignabilité, optimalité, dissipativité, identification et observation bornée). Le véritable intérêt potentiel serait une caractérisation qui permette de considérer la constitution et la transformation des possibilités de manière plus informative ou économique que les méthodes classiques, à contraintes physiques comparables. Nous n'avons pas établi cette supériorité. La géométrie de réalisabilité, l'ordre des coûts et la distinction mesure/constitution sont des **restrictions de qualification** pour chercher une meilleure représentation, non preuves que l'agencité telle qu'actuellement calculée soit une loi autonome.

Conserver ces résultats avec la campagne conceptuelle ; suspendre l'ambition d'une loi universelle coût-module à partir des seules définitions. Rechercher un phénomène utile où deux systèmes possèdent des manifestations nominales semblables mais des manières matériellement distinctes de structurer la réalisation, puis confronter les méthodes de mesure à des comparateurs classiques. L'objectif est de comprendre, prévoir ou réaliser autrement, pas de multiplier les conséquences symboliques de b. Aucun gain internationalement qualifié, aucune mesure matérielle ni nouvelle formule imposée.

## 6. Reproductibilité et conservation

Chaque sous-dossier contient rapport, code exécuté, données et manifeste. [Notebook de lecture](lecture_reproductible.ipynb) : cellules réellement vérifiées. Recalculer via les commandes propres à chaque rapport et le calcul stable référencé. Les journaux conservent les échecs et les limites ; seuls les chemins techniques locaux sont anonymisés. Aucun travail antérieur modifié ou supprimé. Les résultats de l'investigation 06 antérieure demeurent dans le dossier parent.
