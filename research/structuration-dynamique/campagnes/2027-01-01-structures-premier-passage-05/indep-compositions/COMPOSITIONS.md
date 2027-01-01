# Première construction : compositions géométriques des trois substrats

Investigation indépendante au niveau structurel, sans nouvelle définition d'agencité, ni revendication de priorité internationale.

## Trois interfaces
- **Mécanique–thermodynamique** : la relation fondamentale \(U(S,q)\) dépend éventuellement d'une configuration mécanique. \(\partial_S U=T\), \(-\partial_q U\) agit sur la mécanique. Sous hypothèse \(C^2\), \(\partial_q T=\partial_S\partial_q U\) découle de la structure. Le frottement irréversible exige cependant une production d'entropie.
- **Mécanique–électromagnétisme** : l'énergie d'un condensateur \(Q^2/[2C(q)]\) dépend de la géométrie. Ses gradients donnent tension et contribution mécanique. Le circuit est une réduction de champs, non Maxwell complet.
- **Thermodynamique–électromagnétisme** : la résistance produit de la chaleur; \(R(T)\) peut rétroagir sur le courant. Conversion et rétroaction sont des propriétés différentes. Les effets thermoélectriques ou magnétocaloriques demanderaient d'autres relations constitutives.

Les géométries n'ont pas besoin d'être identiques pour se composer à des interfaces physiquement cohérentes.

## Triple : construction GENERIC

État \(z=(q,p,Q,\lambda,S)\) avec deux paires canoniques et une variable entropique ; \(m,L,C(q)>0,\ T=\partial_S U>0,\ \gamma,R(T)\ge0\). Hamiltonien total :

\[
H=\frac{p^2}{2m}+V(q)+\frac{\lambda^2}{2L}+\frac{Q^2}{2C(q)}+U(S,q).
\]

Posons \(v=\partial_pH\), \(i=\partial_\lambda H\), \(J=\mathrm{diag}(J_2,J_2,0)\), \(J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), et

\[
d_m=e_p-\frac vT e_S,\quad d_e=e_\lambda-\frac iT e_S,\quad
M=T\gamma d_md_m^\top+TR(T)d_ed_e^\top.
\]

Le champ est \(\dot z=J\nabla H+M\nabla S\). \(J\) est Poisson (constant), \(M\) symétrique semi-définie positive, \(J\nabla S=0\), \(M\nabla H=0\). Donc :

\[
\frac{dH}{dt}=0,\qquad
\frac{dS}{dt}=\frac{\gamma v^2+R(T)i^2}{T}\ge0.
\]

Les expressions développées sont des conséquences :

\[
\dot q=v,\quad \dot p=-V'(q)-U_q+\frac{Q^2 C'(q)}{2C(q)^2}-\gamma v,
\]
\[
\dot Q=i,\quad \dot\lambda=-\frac{Q}{C(q)}-R(T)i,\quad
\dot S=(\gamma v^2+R(T)i^2)/T.
\]

Ce modèle fermé comporte de l'énergie stockée initialement; il n'ajoute ni force ni énergie agencitique. \(S\) est une coordonnée thermique dans ce modèle particulier; matière, volume indépendant et champs spatiaux sont omis. Milieu et commande nécessiteraient leurs propres ports et bilans. Aucun métabolisme.

## Projection et particularisation : déduction structurelle

Soient variété d'état \(X\), champ dynamique \(F\in\mathfrak X(X)\), submersion surjective \(\pi:X\to Y\). Il existe un champ autonome \(F_Y\) avec \(d\pi_xF(x)=F_Y(\pi(x))\) exactement si \(d\pi_x F(x)\) est identique pour tous les \(x\) d'une même fibre \(\pi^{-1}(y)\). Nécessité directe ; suffisant, car la valeur commune définit le champ et les sections locales assurent sa lissité. Pour fibres connexes, cela revient à demander \([V,F]\) vertical pour tout champ vertical \(V\) (en coordonnées adaptées, les dérivées des composantes projetées par rapport aux coordonnées laissées de côté s'annulent). C'est une condition classique de projectabilité, non un nouvel axiome de b.

| Projection | Témoins différentiels de non-projectabilité locale, quand non nuls |
|---|---|
| mécanique | \(\partial_Q\dot p=QC'/C^2\), \(\partial_S\dot p=-U_{qS}\) |
| électromagnétique | \(\partial_q\dot\lambda=QC'/C^2-iR'(T)U_{Sq}\), \(\partial_S\dot\lambda=-iR'(T)U_{SS}\) |
| thermique | \(\partial_p\dot S=2\gamma p/(m^2T)\), \(\partial_\lambda\dot S=2R\lambda/(L^2T)\) |
| mécanique+EM | \(\partial_S\dot p=-U_{qS}\), \(\partial_S\dot\lambda=-iR'(T)U_{SS}\) |
| mécanique+thermique | \(\partial_Q\dot p=QC'/C^2\), \(\partial_\lambda\dot S=2R\lambda/(L^2T)\) |
| EM+thermique | \(\partial_q\dot\lambda=QC'/C^2-iR'(T)U_{Sq}\), \(\partial_p\dot S=2\gamma p/(m^2T)\) |

Ces témoins ne sont pas toujours non nuls : ils dépendent des lois constitutives et du domaine. Exemple exact : avec \(U=U(S)\) et \(R\) constant, la paire M–EM devient autonome sans que disparaisse la production d'entropie. L'interaction énergétique n'implique donc pas nécessairement une rétroaction qui empêche la fermeture d'un sous-système. L'introduction de thermoélasticité ou d'une résistance thermodépendante avec \(U_{SS}\ne0\) peut supprimer cette autonomie.

Une dynamique globale déterministe peut ne pas être particularisée par ses seules coordonnées projetées. Le critère ne démontre ni indéterminisme fondamental ni existence d'une nouvelle quantité appelée b. Il motive l'étude des mécanismes de structuration qui changent les conditions de fermeture.

## Vérification et antériorités

Vérification symbolique exécutée : `python verify.py`, SymPy 1.14.0 ; sorties `verification.txt`. Dégénérescences, bilans et dérivées projectives vérifiés. La positivité de \(M\) découle de sa décomposition sous hypothèses explicites. Aucune simulation ni validation matérielle.

- Grmela & Öttinger, 1997, *Dynamics and thermodynamics of complex fluids I & II*, https://doi.org/10.1103/PhysRevE.56.6620 et https://doi.org/10.1103/PhysRevE.56.6633 : GENERIC, opérateurs réversible/irréversible, dégénérescences. Résumés consultés.
- Van der Schaft & Maschke, 2018, *Geometry of Thermodynamic Processes*, https://doi.org/10.3390/e20120925 : contact, symplectisation et ports thermodynamiques. Résumé consulté.
- *An irreversible port-Hamiltonian model for a class of piezoelectric actuators*, IFAC-PapersOnLine 2021, https://doi.org/10.1016/j.ifacol.2021.10.393 : couplage électromécanique/thermique, dissipation, échange milieu déjà traité sous formalisme voisin. Résumé consulté.
- Les champs projectables sont classiques; leur critère est redémontré et testé symboliquement ici. Pas d'audit exhaustif d'originalité.

Ces structures montrent comment les relations physiques particulières se déduisent d'un cadre plus général. La suite est d'examiner ce qui agit sur la structure des transformations elle-même, sans fixer b.
