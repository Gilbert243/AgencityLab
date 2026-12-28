"""Quatre expériences témoins A1–A4. Python 3, bibliothèque standard.
Les résultats portent sur des modèles finis explicites, pas sur une mesure physique.
"""
from collections import deque
from fractions import Fraction as F
from itertools import product

def atteignables(depart, voisins, admissible=lambda s: True, horizon=None):
    if not admissible(depart):
        return set()
    distances = {depart: 0}
    queue = deque([depart])
    while queue:
        s = queue.popleft()
        if horizon is not None and distances[s] >= horizon:
            continue
        for t in voisins(s):
            if t not in distances and admissible(t):
                distances[t] = distances[s] + 1
                queue.append(t)
    return set(distances)

def voisins_grille(s, verrou=None, maximum=4, minimum=0):
    for i in range(len(s)):
        if i == verrou:
            continue
        for d in (-1, 1):
            t = list(s); t[i] += d
            if minimum <= t[i] <= maximum:
                yield tuple(t)

def a1_a2():
    grille = set(product(range(5), repeat=2))
    ancien = lambda s: s[0] >= 2
    nouveau = lambda s: s[1] >= 2
    commun = {s for s in grille if ancien(s) and nouveau(s)}
    contradictoire = {s for s in grille if ancien(s) and s[0] <= 1}
    depart = (2, 0)
    libre = atteignables(depart, voisins_grille, ancien)
    verrou = atteignables(depart, lambda s: voisins_grille(s, verrou=1), ancien)
    assert ancien(depart) and not nouveau(depart)
    assert len(commun) == 9 and not contradictoire
    assert len(commun & libre) == 9 and not commun & verrou
    print("A1 : 9 états compatibles ; 0 état en cas de contradiction.")
    print("A2 : depuis un état possédant A, 9 états communs accessibles librement ; 0 si y est verrouillé.")

def a3():
    # S: A seul, P: B seul, U et V: A seul, G: A et B.
    arcs = {"S": ("P", "U"), "P": (), "U": ("V",), "V": ("G",), "G": ()}
    ancien = lambda s: s != "P"
    nouveau = lambda s: s in ("P", "G")
    # Trois politiques déterministes avec le même horizon. Le repos est autorisé.
    def bilan(trace):
        return ancien(trace[-1]), nouveau(trace[-1]), all(map(ancien, trace))
    assert bilan(["S", "P"]) == (False, True, False)
    assert bilan(["S"]) == (True, False, True)
    assert bilan(["S", "U", "V", "G"]) == (True, True, True)
    for h in (0, 1, 2, 3):
        normal = atteignables("S", arcs.__getitem__, horizon=h)
        continu = atteignables("S", arcs.__getitem__, ancien, h)
        joint = any(ancien(s) and nouveau(s) for s in normal)
        joint_continu = any(nouveau(s) for s in continu)
        assert joint == joint_continu == (h >= 3)
    print("A3 : raccourci = B seul ; immobilité = A seul ; chemin de 3 pas = A et B.")
    print("     Horizon 1 ou 2 : aucun succès conjoint ; horizon 3 : succès conjoint.")

def a4():
    # Deux historiques différents convergent vers le même état observable S.
    # Toutes les actions sont identiques pour l'agent, mais les exigences anciennes diffèrent.
    histories = ("gauche", "droite")
    actions = ("gauche", "droite")
    def succes(h, a):
        return a == h  # B est satisfaite par chaque action ; A dépend de l'historique.
    assert all(any(succes(h, a) for a in actions) for h in histories)
    sans_memoire = [a for a in actions if all(succes(h,a) for h in histories)]
    avec_memoire = [p for p in product(actions, repeat=2)
                    if all(succes(h,a) for h,a in zip(histories,p))]
    assert not sans_memoire and avec_memoire == [histories]
    print("A4 : chaque historique est faisable ; 0 décision commune garantie sans mémoire.")
    print("     Un bit distinguant les deux historiques suffit dans ce contrat déterministe.")

def circuit():
    # Résistances en série depuis la masse vers une source idéale 1 V.
    # Les deux prises sont lues à impédance infinie ; aucune mesure réelle.
    def sorties(r):
        total = sum(r)
        return F(r[0], total), F(r[0]+r[1], total)
    ancien = lambda r: sorties(r)[0] == F(1,4)
    nouveau = lambda r: sorties(r)[1] == F(3,4)
    depart, cible = (1,1,2), (1,2,1)
    voisins = lambda r: voisins_grille(r, minimum=1, maximum=3)
    grille = set(product(range(1,4), repeat=3))
    commun = {r for r in grille if ancien(r) and nouveau(r)}
    terminal = atteignables(depart, voisins)
    continu = atteignables(depart, voisins, ancien)
    verrou = atteignables(depart, lambda r: voisins_grille(r, verrou=1, minimum=1, maximum=3))
    assert sorties(depart) == (F(1,4), F(1,2))
    assert commun == {cible}
    assert cible in terminal and cible not in continu and cible not in verrou
    # Action supplémentaire: variation simultanée r2=1+t, r3=2-t.
    # Pour tout t dans [0,1], somme=4 et r1=1, donc A=1/4 exactement.
    assert all(sorties((1, 1+t, 2-t))[0] == F(1,4)
               for t in (F(0), F(1,2), F(1)))
    print("Circuit idéal : 1 état commun sur 27 ; accessible en 2 réglages simples.")
    print("     Aucun chemin préservant A à chaque pas avec un seul réglage à la fois.")
    print("     Réglage simultané R2↑ R3↓ : A constant (preuve par somme constante).")

if __name__ == "__main__":
    a1_a2()
    a3()
    a4()
    circuit()
    print("Tous les contrôles témoins ont réussi.")
