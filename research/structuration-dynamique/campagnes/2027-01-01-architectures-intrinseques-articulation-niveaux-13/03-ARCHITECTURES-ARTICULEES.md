# Architecture des trois niveaux et conditions de passage

## Proposition générale : contenance et réalisation situées, non chaîne causale S→A→E

Pour un conteneur s et un contrat physique k (frontière, temps, conditions externes, lois, ressources et observables) :

1. **S :** constitution, matière et états de structure. La relation de contenance est un ensemble structuré de témoins de réalisation admissibles, pas une variable qui cause universellement l'agencité. Une transformation de support peut changer les domaines, rang, nombre de canaux ou topologie ; les réalisations peuvent n'exister que localement.
2. **A :** assemblage marqué des configurations Iint, Ipot, Icaus, opérateurs de prolongement, possibilités et mobilisation effective. Ni partition de la matière ni information autonome. Les trois territoires simples et quatre composés sont ici des architectures complémentaires ; la capacité de structuration et son exercice sont distincts.
3. **E :** comportements de trajectoires, projections mécaniques (q,qdot), thermodynamiques (U,V,n), électromagnétiques (E,B), sous domaines de validité. Les compositions sont des raccordements par interfaces et contraintes ; leur produit libre n'est en général pas permis.

L'objet général est la catégorie de processus situés enrichis (voir [root](root/RAPPORT.md)), accompagnée d'une relation sur témoins de réalisations pour A, S et E. Elle peut devenir fibrée si relèvements et composition des supports satisfont les axiomes, ou rester relationnelle (dimensions et domaines variables). Ce n'est pas une déclaration d'une fibration universelle.

## Passages mathématiques qualifiés

**R1 : contenance.** Si $V_s$ désigne les histoires physiquement réalisables et leurs témoins, le couple de projections vers le contenu et l'effectif est un span de réalisations. Les fibres peuvent être multiples ou vides, et la coexistence de contenus possibles n'est pas leur exercice. Le [lot D](D/RAPPORT.md) fournit une obstruction temporelle et une obstruction topologique explicite. Sur les canaux quadratiques et typés d'un drapeau temporel, même Gram global ne garantit pas transport causal inversible. Avec un modèle périodique de support de rang 1 type Möbius, un relèvement continu global sur un seul canal réel n'existe pas, deux suffisent. Le cas de changement de rang impose encore davantage de précautions.

**R2 : descente dans un contrat déterministe.** Soit p:R→A l'abstraction du contenu et m:R→E sa manifestation. Une fonction A→E existe exactement sur les contenus réalisés si m est constante sur chaque fibre de p. Un morphisme de processus exige au surplus relèvements compatibles et cohérents pour toutes compositions ; de simples relèvements 2 à 2 ne suffisent pas. Sans S ou les conditions initiales et externes, cette descente peut échouer : même règle de rétroaction, deux masses, deux accélérations ; même trajectoire, décomposition constitution/action différente.

**R3 : architecture commune exacte dans la classe linéaire.** Avec a=Cv et e=Pv sur un espace des trajectoires admissibles V, la relation R=(C,P)(V) possède deux espaces d'indétermination \(A_0=C(\ker P)\) et \(E_0=P(\ker C)\). Le quotient canonique partagé

$$
A/A_0\simeq E/E_0
$$

représente exactement l'articulation, via produit fibré sur ce quotient. Sa dimension \(\dim A+\dim E-\operatorname{rank}(C,P)\) ne mesure pas une agencité. Dans la classe relationnelle finie générale un quotient commun exact de cette forme existe ssi la relation est rectangulaire ; une réserve partagée peut interdire le quatrième coin. [Démonstration et 512 relations vérifiées](root/ARTICULATION-QUOTIENT-COMMUN.md). Ainsi la forme de la composition peut être un produit fibré, mais **sous condition**, non par postulat.

**R4 : passage opératoriel.** Dans la classe discrète linéaire, la composition matériau–mémoire–port donne un opérateur bloc \(\mathcal L_{s,a}\) et des réponses effectives \(H_j=\mathcal O_s\mathcal L_{s,a}^j\mathcal U_{s,a}\). La similitude de représentation interne préserve les H_j ; égalité des premiers d1+d2 suffit pour comparaison de toutes entrées admissibles dans la classe complète, par Cayley-Hamilton, avec réponse libre distincte. Le droit d'exciter les ports doit être établi. Les conditions ne sont ni une loi universelle ni une identification de l'agencité historique.

**R5 : compatibilité effective.** Dans le [lot C](C/RAPPORT.md), pour des histoires S, raccord L et projection P, la codimension de la perte de compatibilité vaut \(\operatorname{rank}(L|S)-\operatorname{rank}(L|S\cap\ker P)\). Les états internes et ressources à conserver déterminent si élimination et composition commutent. Le même spectre des paires n'impose pas la rigidité du triple (signe du produit de trois couplages). Les lois binaires **complètes signées** peuvent déjà déterminer ce produit ; les descriptions binaires réduites seulement ne le font pas.

**R6 : réalisation temporellement adaptée.** L'existence de chaque relèvement physique ne signifie pas qu'une décision non anticipative est possible. Dans A2 les actes admissibles doivent s'intersecter par classe d'information disponible. En linéaire on peut imposer des égalités N de non-anticipation aux variables de commande des scénarios indistinguables avant raccord L, puis utiliser le critère C sur S∩ker N. Le témoin de la [contre-expertise](A2/CONTRE-EXPERTISE.md) montre codimension 0 pour chaque scénario séparé, 1 avec action commune. Même contenu de possibilités locales ≠ même capacité de garantie.

## Trois tests indépendants avant d'affirmer que A produit E

1. Réalisation matérielle contenant le contenu et conformité aux lois / raccords.
2. Suffisance des informations disponibles **au moment** de l'exercice pour la famille de possibilités considérée.
3. Projection/équivalence effective et identification des caractères visés par le protocole.

Ces trois tests ne sont pas la causalité elle-même. Les réactions, mécanismes et lois précisent comment les opérations réalisées donnent lieu à la manifestation. Les trois fonctions de projection suggérées par le mandat existent sous des contrats de descente appropriés ; la catégorie générale est une famille de relations situées dont ces fonctions sont des cas particuliers. Les trois manifestations sont préservées séparément. Le calcul de b depuis E est de l'ordre de la mesure et ne renverse pas ces tests.
