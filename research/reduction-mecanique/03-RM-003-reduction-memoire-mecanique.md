# RM-003 — Réduction de M en grandeurs mécaniques
Suite de RM-002 (627688be32262730777323b86ce85c53b5437ebe). Direction scientifique : Ir Gilbert BEMWIZ.
Objectif : garder b au membre gauche, préserver la phase complexe et éliminer explicitement M. Pas d'hypothèse de conservation de b.

Contrat : métrique normalisée et signal structural r=sqrt(W) choisis dans RM-002, W=Ec+tau²F²/(2m)=(p²+tau²F²)/(2m), m constant, E0=tau Pc, Pc>0. Fenêtre et retard tau>0; moyenne <f>=(1/tau) int_{t-tau}^t f(s) ds, W_-(s)=W(s-tau). Wdot=P+tau² F Fdot/m. W est une combinaison à dimension d'énergie et non nécessairement une énergie stockée.

M=Cov(sqrt(W),sqrt(W_-))/sqrt(Var(sqrt(W))*Var(sqrt(W_-))). En développant :
N=<sqrt(W W_-)>-<sqrt(W)><sqrt(W_-)>;
V+=(<W>-<sqrt(W)>²); V-=(<W_->-<sqrt(W_-)>²);
M=N/sqrt(V+ V-), lorsque V+ V->0 ; sinon M=0 par convention historique.
Theta=atan2(O,M), S=M/cos(Theta) si cos(Theta)!=0.
b=Pc exp(i Theta) ln[(e+sqrt(W/(tau Pc)+(Wdot/(2 Pc))²))/(e+N/(cos(Theta)*sqrt(V+V-)))] sur le domaine non dégénéré. Cette écriture élimine M,O,D,S,J,beta du membre droit, ne supprime pas la nécessité de calculer Theta à partir des corrélations. Si cos(Theta)=0 et O !=0, utiliser O/sin(Theta), avec O=rho_tau(r,rdot) ; si S=0, b=0. Pour les variances nulles, appliquer les conventions de CRM séparément avant toute division. Pas d'arrondi ou réinterprétation de [-1,1] en [0,1].

Autre identité : si les deux fenêtres ont même moyenne de r et même variance V>0, M=1-< (sqrt(W)-sqrt(W_-))² >/(2V). Dérivation : développer le carré, les deux moments d'ordre 2 étant égaux. Ce terme mesure une dissimilarité quadratique temporelle, dimension énergie, rapportée à la variance de sqrt(W), également de dimension énergie ; ne pas assimiler à une énergie mécanique dissipée. Sans cette hypothèse, la formule générale doit être utilisée.

Statut : identités algébriques démontrées sous choix explicites, pas une nouvelle loi physique, pas de mesures, d'expérimentation ou de revendication d'originalité. La dépendance à l'histoire ne peut être effacée par simple trigonométrie; la phase n'est pas une observable instantanée. La formulation métrique et le signal r choisis ne sont pas équivalents à la formulation additive historique à deux canaux.