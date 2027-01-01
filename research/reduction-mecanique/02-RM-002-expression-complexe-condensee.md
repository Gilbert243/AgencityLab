# RM-002 — Expression mécanique complexe condensée
Direction scientifique : Ir Gilbert BEMWIZ. Suite de RM-001, commit 86d9af0a66ef5f7aa56952cbb8d8f545f3525ff7.
Objectif corrigé : garder b à gauche; simplifier le membre droit, éliminer M et O comme variables explicites, conserver la nature complexe, sans chercher une loi de conservation.

Hypothèses : m constant, un degré de liberté cartésien, temps réduit t/tau, métrique euclidienne dans les coordonnées réduites (q/q0,v/v0), v0=q0/tau; E0=mv0²/2. Pour la forme condensée, hypothèse supplémentaire E0=tau Pc, qui suppose une référence choisie en accord avec Pc; en particulier compatible avec le canon passif si vref=v0. Pc>0, tau>0. Sans cette hypothèse D²=W/E0+tau² Wdot²/(4E0²).

W=(p²+tau² F²)/(2m); Wdot=Fv+tau² F Fdot/m. D²=W/(tau Pc)+(Wdot/(2Pc))².
W n'est pas nécessairement une énergie stockée; second terme lié à l'échelle temporelle. 

Définir le complexe C_tau[f]=rho_tau(f,f)+i rho_tau(f,df/dt), où rho est la CRM réelle retardée entre les fenêtres adjacentes, avec convention nulle si variance nulle. Ce regroupement exact de deux corrélations n'est pas une nouvelle variable indépendante ni la corrélation de Pearson complexe ordinaire. Pour la variante métrique, choix explicite du signal structural r=sqrt(W), proportionnel à la norme métrique de X, sur intervalles où r est suffisamment régulier et strictement positif pour les dérivées. Ce choix de signal n'est pas unique et ne rend pas la variante équivalente à l'addition multivariée historique.

C=C_tau[sqrt(W)]=rho_tau(sqrt(W),sqrt(W))+i rho_tau(sqrt(W),Wdot/sqrt(W)), car le facteur 1/2 de la dérivée ne change pas la corrélation. 
b=Pc (C/|C|) ln((e+sqrt(W/(tau Pc)+Wdot²/(4Pc²)))/(e+|C|)), si C != 0; b=0 sinon.
L'opérateur C dépend de l'histoire de W sur deux fenêtres; la formule ne prétend pas que b est une fonction de W et Wdot seulement à l'instant présent. La réduction préserve le caractère complexe, pas l'orientation de toutes les formulations possibles. Pour l'extension additive historique, utiliser séparément C_tau[q] et C_tau[v] avec les Dq et Dv de RM-001, et additionner les flux.

Statut : réécriture algébrique sous choix explicites; pas de conservation supposée, ni loi physique ni originalité qualifiée, ni mesure. À approfondir uniquement si la sélection du signal structural a une justification physique et un intérêt prédictif indépendant.