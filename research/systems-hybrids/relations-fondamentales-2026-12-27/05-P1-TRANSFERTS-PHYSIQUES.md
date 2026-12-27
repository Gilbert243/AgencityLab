# P1 — Transferts physiques et limites

27 décembre 2026. Analyse théorique et calculs numériques, aucune mesure physique ni priorité internationale établie.

Pour z_t=A z_(t-1)+B u_t+eta_t, entrées blanches indépendantes et bruit stationnaire indépendant, S_H=sum_{j=0}^{H-1} A^j BB^T (A^T)^j, C_H=tr((S_inf+N)^(-1) S_H), lecture complète linéaire. Identité classique de régression.

RC : tau=RC, W=C dV²/2 pour sauts idéaux de tension; même P1 sous bruit Johnson à équilibre. Oscillateur inertiel et deux relaxations : coordonnées énergétiques normalisées, N=I, Delta=1, q=1, A=expm(M), B=ones(n,1)/sqrt(n). M=[[-1/t]] (scalaire), [[0,1],[-1,-1/t]] (inertiel), diag(-1/t,-0.2/t) (deux modes). Grille geomspace(0.05,1000,400), scipy solve_discrete_lyapunov(A,B@B.T), puis somme finie et trace. Calcul exécuté pour H=2,5,25 : maxima scalaires 0.535888,0.658752,0.857738; inertiels 0.808394,1.103824,1.565920; deux modes 0.570463,0.723901,1.094436. Maxima de grille seulement. A t=1000, C5 respectivement 0.009930,0.009954,0.011836, Cinf 0.998006,1.996012,1.989310. Deux modes observés vs un, coûts complets non comparés.

Bruit actif additif indépendant de variance normalisée rho par période: C_H=q(1-x^H)/(q+1-x+rho). H=5 q=1, maxima grille rho=0,.01,.1,1: .658752,.654072,.614903,.387925. Pas de bilan actif complet.

Contre-exemple discret : bit remplacé par entrée iid symétrique avec probabilité p, conservé sinon. Corrélation retard j=p(1-p)^j, C_H=p[1-(1-p)^(2H)]/(2-p), Cinf=p/(2-p). Rétention accrue diminue les deux capacités. Ce n'est pas une simulation thermodynamique bistable. Adaptation: réglages optimaux dépendent de H; coûts de commutation non résolus.

Verdict: P1 exact pour classe scalaire linéaire à équilibre; formule matricielle classique pour systèmes linéaires; compromis non universel. Pas de nouvelle loi ni validation matérielle. Ne pas fusionner main automatiquement.
