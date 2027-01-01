# Confrontation T2–T5–T7 : dualité de préparation et d'observation, deux échelles d'identifiabilité

Direction scientifique : Ir Gilbert BEMWIZ — AgencityLab. Campagne 08, après dépôt indépendant. Sources : [T2 thermodynamique, blob ef80c5fcd8043534980f9cb31d3e77ff222d70a3](https://github.com/Gilbert243/AgencityLab), proposition 4 de la fibre de Krylov ; T05/RAPPORT.md, §3B (invariance sous opérations) ; T7/TRIPLE.md, §7, théorème de la limite effective au premier ordre ; campagnes 06/07. Les rapports originaux demeurent inchangés. Construction de confrontation mathématique, non un modèle complet d'un système à trois substrats.

## 1. Problème transverse déplacé

T2 suppose toutes les températures étiquetées observées et caractérise les différences H de laplaciens qui annihilent le sous-espace de Krylov excité. ME3 montre qu'une mesure modale restreinte ne préserve les réponses aux transformations que si son espace de lignes est invariant sous elles. Ce sont deux côtés différents de la question d'identifiabilité : **ce que l'on peut préparer** et **ce que l'on peut observer**.

La restriction simultanée des deux côtés peut engendrer une dégénérescence à un ordre plus élevé que chacune prise isolément. Le théorème 7 traite le premier ordre effectif projeté dans le quotient du codomaine et indique déjà que le premier ordre seul est insuffisant lorsque celui-ci s'annule. Ici nous construisons expressément l'annulation et la limite du second ordre dans une classe de mesures bilinéaires physiquement motivée. Ce n'est pas une répétition de la famille diagonale donnée en T7 : le secteur du second ordre provient de la **composition de deux restrictions de l'expérience**, et sa projection effective élimine les réponses nuisibles de premier ordre.

## 2. Symétrie et structure d'une expérience bilatérale

Soit E un espace euclidien réel de dimension m, H un opérateur symétrique inconnu. Deux sous-espaces U,V de E représentent les perturbations de préparation et les directions de lecture autorisées. À défaut de connaître H en entier, on relève

    d_H(u,v)=⟨v,H u⟩, u∈U, v∈V.

Cela peut être une mesure de variation de force à une perturbation de position dans un problème de rigidité linéarisée (ME2), ou de pente initiale thermique projetée pour un réseau de corps isolés : −⟨v,L u⟩/C pour une capacité uniforme C connue. Une préparation est obtenue autour d'une température uniforme positive, et U,V vivent dans le plan de moyenne nulle ; L y est symétrique. La question concerne les **pentes instantanées**, pas l'intégralité des histoires partiellement observées ni toutes les mesures de susceptibilité. Mesurer des projections de Hessienne est distinct de mesurer directement les forces modales hermitiennes de ME3 (qui exigeraient une préparation cohérente ou une polarisation supplémentaire). Le rapprochement avec ME3 porte sur la restriction d'expérience, non une assimilation de dispositifs.

L'objet est l'opérateur linéaire de mesure sur Sym(E), H↦d_H. Son noyau est l'orthogonal, pour le produit de Frobenius, de

    W(U,V)=span{(uvᵀ+vuᵀ)/2 : u∈U, v∈V}.

Notons r=dim U, s=dim V, k=dim(U∩V). Alors **dim W(U,V)=rs−k(k−1)/2.** Preuve : choisir une base de U∩V, de compléments U₀ dans U et V₀ dans V ; leur réunion est libre et peut être complétée dans E. Dans cette base, les tenseurs symétriques provenant du croisement se répartissent en quatre blocs indépendants : k(k+1)/2, k(s−k), k(r−k), (r−k)(s−k). La somme donne la formule. Le calcul est indépendant de l'orthogonalité de cette base : le changement de base par congruence est inversible sur les tenseurs symétriques.

Conséquence : le rang de la mesure n'est pas en général r+s ni la dimension de U+V. Même si U+V=E, des directions de H peuvent être invisibles. Si U≠E, choisir un w≠0 orthogonal à U et H=wwᵀ ; toute lecture de toutes préparations admises est nulle. De même si V≠E. La mesure de pente identifie donc toute matrice symétrique **si et seulement si U=V=E**, sans autres restrictions imposées à H. Une classe paramétrique plus étroite (par exemple sparsité connue du graphe, valeurs propres fixées) peut être identifiable avec moins d'expériences ; ne pas extrapoler.

Application conditionnelle au thermique T2 : prolonger H par zéro sur la direction de température uniforme. Au laplacien L₀ d'un graphe complet à conductances positives, toute perturbation suffisamment petite conserve les signes hors diagonale et la conservation L1=0. L'espace affine compatible aux pentes initiales possède près de L₀ une dimension m(m+1)/2−rs+k(k−1)/2. Le noyau non trivial représente alors des réalisations thermiques admissibles, pas seulement des matrices violemment non physiques. Les moyens de préparer ces profils et de mesurer les pentes exactes ne sont pas certifiés. À graphe incomplet fixé, ajouter les contraintes de support peut réduire cette dimension.

Un contre-exemple aux conclusions trop fortes : sur E=R² avec U=span(e₁) et V=span(e₂), U+V=E mais on ne mesure que H₁₂. Si, de plus, les générateurs symétriques sont diagonaux dans cette base, toutes les lectures dynamiques de la composante e₂ à partir de préparations e₁ sont identiquement nulles à tous temps, quelle que soit la paire de taux. Pour un couplage non diagonal, les histoires temporelles peuvent révéler davantage ; le théorème de mesure de pente n'est donc pas le théorème de Krylov de T2 et ne le remplace pas.

## 3. Composition des restrictions : apparition exacte d'une échelle de second ordre

Prenons E=R². Écrivons H=[[h₁,h₂],[h₂,h₃]]. On utilise deux préparations u₀=e₁, u₁=e₁+t e₂ et deux lectures v₀=e₁,v₁=e₁+t e₂, t>0. Elles forment des bases pour tout t non nul, mais chacune dégénère en une seule direction à t=0. Les quatre lectures complètes donnent

    d₀₀=h₁,
    d₁₀=d₀₁=h₁+t h₂,
    d₁₁=h₁+2t h₂+t²h₃.

L'identification de H à données exactes est possible pour tout t>0. Cependant le canal h₃ est visible exclusivement par la **différence mixte**

    d₁₁−d₁₀−d₀₁+d₀₀=t²h₃.

Si seule la préparation est faiblement variée et toutes les lectures sont disponibles, h₃ peut être mesuré à ordre t ; de même si les rôles sont inversés. Le second ordre est causé par la composition des deux restrictions. En présence d'erreurs bornées η sur chaque lecture, la différence mixte amplifie au plus 4η/t². L'ordre de cette divergence est également nécessaire : deux matrices qui diffèrent seulement par Δh₃=η/t² donnent trois lectures identiques et la quatrième séparée de η ; une expérience avec cette tolérance ne peut garantir leur distinction. Le cas h₃ non borné est un témoin de conditionnement ; pour des matériaux admissibles dans un voisinage borné, remplacer η/t² par sa troncature à ce rayon, ce qui donne indistinguabilité pratique dès que t² ne domine plus le bruit.

Généralisation déséquilibrée : préparation e₁+s e₂, lecture e₁+t e₂. La différence mixte exact vaut st h₃. Une condition de mesure faible sur les deux côtés conduit à un ordre produit ; ni le seul minimum des deux amplitudes ni leur somme n'indiquent le seuil de visibilité du dernier canal. Si l'un est nul, cette composante cesse exactement d'être observable. Normaliser les vecteurs de préparation/lecture est possible en divisant leurs facteurs connus avant comparaison, mais le bruit transformé doit alors être comptabilisé. Ici le contrat porte sur des vecteurs non normalisés en unités normalisées compatibles.

### Régularisation effective, au-delà du premier ordre de T7

Soit A(t) l'opérateur de mesure des quatre lectures, en coordonnées h=(h₁,h₂,h₃). Ses colonnes sont

    c₁=(1,1,1,1),
    c₂=t(0,1,1,2),
    c₃=t²(0,0,0,1).

Choisissons la métrique euclidienne sur les trois coefficients h (et non la métrique de Frobenius qui pondérerait deux fois h₂) et celle, euclidienne, sur les quatre lectures. On étudie S_λ(t)=(I+λ A(t)ᵀA(t))⁻¹. Comme en T7, il s'agit d'un opérateur de pénalisation abstrait ; il ne s'agit pas d'une raideur physique ni d'une erreur de mesure réelle.

À l'échelle λt²→γ>0, T7 s'applique : projetée orthogonalement à c₁, la pente du canal h₂ est (−1,0,0,1), de norme² 2 ; celle de h₃ est nulle. Donc S_λ→diag(0,1/(1+2γ),1). Le premier ordre ne distingue pas le secteur h₃.

**À l'échelle λt⁴→γ>0, la limite devient diag(0,0,1/(1+γ/4)).** Preuve : pour v fixé, le minimiseur h(t) de ||h−v||²+λ||A(t)h||² reste borné et A(t)h=O(t²). La première lecture impose h₁=O(t²) et la deuxième impose h₂=O(t). Écrivons h₁=t²a_t,h₂=t b_t,h₃=z_t. Par extraction de sous-suite bornée, le terme pénalisé converge à γ||a c₁ + b d + z e₄||², d=(0,1,1,2), et le premier terme à ||(0,0,z)−v||². Les tests h=(t²a,t b,z) permettent toutes valeurs finies de ces paramètres, donc toute limite minimise le fonctionnel correspondant. En éliminant a et b, le résidu de e₄ après projection sur span(c₁,d) vaut (1,−1,−1,1)/4 de norme² 1/4. Il reste ||(0,0,z)−v||²+γz²/4 ; minimiseur unique z=v₃/(1+γ/4). Toute sous-suite a donc la même limite h, et convergence en norme d'opérateur en dimension finie. Cela montre pourquoi le coefficient effectif est 1/4 et non la norme² brute de e₄ (1) : les secteurs de nuisance éliminés d'ordre inférieur peuvent compenser une partie du signal.

Régimes intermédiaires :
- λ→∞ et λt²→0 : projection diag(0,1,1), par test ajustant h₁=−t h₂ et coût résiduel négligeable.
- λt²→∞ et λt⁴→0 : projection diag(0,0,1), en testant h₁=h₂=0, h₃=v₃ et par coercivité des deux premiers coefficients.
- λt⁴→∞ : tout h→0, car ||A(t)h||=O(λ^{-1/2})=o(t²), différence mixte impose h₃→0 et les premières lectures imposent h₂,h₁→0.

Les limites n'imposent aucune puissance de divergence pour un capteur réel et ne sont pas invariantes sous changement de métrique non transporté. Elles sont démontrées pour le modèle exact à deux directions et les quatre lectures. Si les variations physiques de préparation simultanément modifient le générateur H, la différence mixte mélange mesure et changement de constitutive ; le contrat H fixe est essentiel. Une mesure indépendante d'un flux ou d'une force adéquate peut lever la singularité sans recourir aux amplitudes faibles.

## 4. Portée, qualification et décision

Les démonstrations sont distinctes de celle du premier ordre de T7 et de la fibre de Krylov de T2. La formule dimensionnelle donne une obstruction bilatérale, tandis que la différence mixte et la limite pénalisée montrent **comment la composition de restrictions d'expérience produit une échelle de second ordre même quand chaque restriction isolée est de premier ordre**. L'analyse thermique et la Hessienne électromécanique rendent ce contrat interprétable sans exiger une géométrie universelle de la physique. ME3 motive la fermeture sous transformations ; le présent objet ne suppose pas que ses mesures soient exactement des projections modales disponibles dans l'appareil.

Séquence intellectuelle : D05/D06 séparer les descriptions et abstraire → D09 varier séparément préparation et lecture → D04 supprimer la pleine observabilité → D20 inverser les rôles des variables → D03 chercher l'ordre perdu → D26 composer les restrictions → D11/ST11 déduire les invariants de dimension et le résidu effectif. S03/S11/S18/S21/S26, ST04/ST06/ST08/ST12/ST13/ST16/ST18, F30 et F35 (mémoire et directions aveugles). La voie méthodologique conduit au contre-exemple U+V=E insuffisant ; la voie structurelle à la dimension puis à l'échelle effective.

Antériorités primaires : [Stanhope, Rubin & Swigon 2014](https://doi.org/10.1137/130937913), identifiabilité linéaire par géométrie des trajectoires ; [Segarra, Schaub, Jadbabaie 2017](https://arxiv.org/abs/1708.05329), reconstruction de réseaux via plusieurs préparations ; [Michael Stewart 2006](https://doi.org/10.1016/j.laa.2006.04.013), perturbation SVD aux petites valeurs singulières. Ces articles ont été consultés au niveau des résumés/notices et rapprochés des résultats, pas entièrement reproduits. Le produit de deux petits paramètres dans une expérience bilinéaire est classique ; la preuve de limite est une construction interne explicite et sa priorité internationale n'est pas établie. Il faudrait comparer aux problèmes inverses bilinéaires, à la conception optimale d'expériences et aux expansions multiscales des valeurs singulières. Aucune nouvelle loi de la nature n'est revendiquée.

**Premier intérêt concret futur** : savoir si l'on doit consacrer un budget supplémentaire à la préparation ou à la mesure pour lever une ambiguïté de canaux de chaleur ou de rigidité, avant d'essayer un ajustement statistique. Les coûts réels des capteurs et de préparation ne sont pas modélisés ici. Ne pas poursuivre si la SVD ou la conception classique d'expériences donne exactement la même décision à coût égal. Le script joint vérifie les rangs de Sym(E) sur des exemples, les différences mixtes, et les limites de pénalisation avec arithmétique rationnelle exacte puis convergence contrôlée. Aucune expérimentation physique ni nouvelle estimation n'a été exécutée. Aucun ref modifié.
