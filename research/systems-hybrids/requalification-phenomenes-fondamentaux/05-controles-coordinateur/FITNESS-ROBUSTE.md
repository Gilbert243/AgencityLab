# Contrôle du coordinateur — seuil de robustesse dans un paysage de fitness publié

Source primaire : Khan et al., 2011, *Negative epistasis between beneficial mutations in an evolving bacterial population*, [DOI](https://doi.org/10.1126/science.1203801), [données Dryad](https://doi.org/10.5061/dryad.5rv40). Fichier effectivement consulté dans [le dépôt de distribution harmslab/genotype-phenotype-maps](https://github.com/harmslab/genotype-phenotype-maps/blob/HEAD/datasets/khan.json), blob `ce9fd83aec4b83df5f980a776be6af8d92a73397`, 32 conditions/fitness relatives, écarts-type rapportés, 12 répliques annoncées. Les données proviennent de la publication/distribution existante, pas de mesures propres. Aucun protocole de transformation biologique n'est développé.

## Contrat de sensibilité

On considère les 120 chemins directs entre les deux extrémités d'un cube à cinq dimensions binaires. Les valeurs de fitness possibles de chaque état sont dans l'intervalle fermé $[\mu_i-k\sigma_i,\mu_i+k\sigma_i]$ indépendamment des autres. Les bandes sont des hypothèses de sensibilité déterministes, **pas** des intervalles de confiance simultanés, ni un modèle probabiliste des répliques. Un chemin est accessible si et seulement si chaque transition augmente strictement la fitness choisie. Aucun modèle de fréquence, mutation, fixation, environnement variable, retours, interactions de populations, ou probabilité de chemin n'est inféré.

Le chemin est garanti pour tout paysage de la boîte si chacune de ses arêtes vérifie $\mu_v-\mu_u>k(\sigma_u+\sigma_v)$. Il est réalisable pour **au moins** un paysage si pour chacune des paires de positions $i<j$ sur le chemin, $L_i<U_j$. Pour le second critère, nécessité transitive, suffisance par choix croissant : fixer un écart strict $\delta>0$ assez petit par rapport au minimum des marges $U_j-L_i$ et au nombre de positions, puis choisir successivement $x_j=\max(L_j,x_{j-1}+\delta)$ ; toutes les bornes supérieures sont respectées. Les marges entre sommets du chemin sont finies et strictement positives ; les intervalles dégénérés sont permis. Énumération directe indépendante des 120 permutations, sans code de l'axe 3.

| k | Chemins individuellement garantis | Chemins individuellement possibles |
|---:|---:|---:|
| 0 | 86 | 86 |
| 0.25 | 49 | 108 |
| 0.50 | 28 | 114 |
| 1 | 2 | 120 |
| 2 | 0 | 120 |
| 3 | 0 | 120 |

Ces nombres ne sont pas des probabilités. Ils montrent qu'une bande plus large peut rendre le nombre de chemins plausibles beaucoup plus grand, alors même que le nombre garanti tombe à zéro. Ils ne signifient pas que tous les chemins « possibles » peuvent être réalisés dans un même paysage.

## Seuil de certitude de connectivité et certificat

Le maximum des minima le long de chaque chemin des rapports $g(u,v)=(\mu_v-\mu_u)/(\sigma_u+\sigma_v)$ donne le seuil $k_*=51/47\approx1.08510638$. Un chemin témoin est \(00000\to01000\to11000\to11001\to11101\to11111\); goulot $11000\to11001$ de numérateur 51 et dénominateur 47, données exprimées en milli-unités de fitness. Le graphe de toutes les arêtes forcées n'atteint plus la cible **à** $k_*$, car les inégalités sont strictes. Son ensemble atteignable a 15 états, listés dans la sortie brute. En choisissant la borne supérieure pour les états atteignables et la borne inférieure pour les autres, on obtient un seul paysage admissible où aucune arête sortant de la coupe n'est strictement croissante. Donc à $k_*$, et au-delà, il existe un paysage sans aucun chemin direct croissant. Pour $0\le k<k_*$ un même chemin reste garanti.

Le principe de goulot de maximum-minimum et l'optimisation de portée en graphe sont classiques. La preuve de coupure met en évidence la nature rectangulaire de l'incertitude. En cas de dépendances, on ne peut pas choisir indépendamment les bornes des sommets : exemple de deux chemins $s\to a\to t$ et $s\to c\to t$ avec $s=0,t=2$ et deux scénarios seuls $(a,c)=(1,3)$ ou $(3,1)$. Chaque scénario admet un chemin mais aucun des deux chemins n'est garanti dans les deux. Leur enveloppe rectangulaire contient en plus $(3,3)$ où aucun chemin n'existe. Il serait donc faux d'attribuer la robustesse du modèle à l'évolution réelle sans justifier les incertitudes et la relation entre génétique, contexte et mesure.

[Script indépendant](verification-fitness.js), [données numériques utilisées](fitness-donnees.json) et [sortie brute](verification-fitness.json). Fichier JSON minimal dérivé de la source citée (seules conditions, mesures résumées et métadonnée de réplication reprises), sans altération des valeurs. Arithmétique entière par conversion de la précision source à 0.001 ; tests aux seuils rationnels, aucun effet de l'arrondi binaire sur les comparaisons. Exécution en V8, aucune mesure nouvelle.

**Qualification :** [Sailer & Harms, 2017](https://doi.org/10.1371/journal.pcbi.1005541) établissent déjà que les termes épistatiques d'ordre supérieur changent les chemins même lorsque la précision de la fitness semble bonne. Les approches de portée et d'ordre robustes existent ; voir l'investigation 03 et sa contre-expertise pour les comparateurs détaillés. Cet exemple apporte une qualification mathématique et numérique, et une distinction opérationnelle entre approximation locale et garantie globale, non une loi biologique ni certification d'originalité. Aucun manuscrit de découverte sur ce seul témoin.
