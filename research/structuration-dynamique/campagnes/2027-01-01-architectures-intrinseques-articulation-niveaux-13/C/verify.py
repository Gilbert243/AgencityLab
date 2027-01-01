"""Exact rational witnesses, no measurements nor universal constitutive law."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def rank(rows, ncols):
    a = [[F(x) for x in row] for row in rows]
    pivot = 0
    for j in range(ncols):
        i = next((i for i in range(pivot, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[pivot], a[i] = a[i], a[pivot]
        d = a[pivot][j]
        a[pivot] = [x / d for x in a[pivot]]
        for i in range(len(a)):
            if i != pivot:
                d = a[i][j]
                a[i] = [x - d * y for x, y in zip(a[i], a[pivot])]
        pivot += 1
    return pivot


def nullspace(rows, ncols):
    a = [[F(x) for x in row] for row in rows]
    pivots = []
    for j in range(ncols):
        k = len(pivots)
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        d = a[k][j]
        a[k] = [x / d for x in a[k]]
        for i in range(len(a)):
            if i != k:
                d = a[i][j]
                a[i] = [x - d*y for x, y in zip(a[i], a[k])]
        pivots.append(j)
    basis = []
    for free in set(range(ncols)) - set(pivots):
        x = [F(0)]*ncols
        x[free] = F(1)
        for i, j in enumerate(pivots):
            x[j] = -a[i][free]
        basis.append(x)
    return basis


def mapped_rank(matrix, columns):
    values = [
        [sum(x*y for x,y in zip(row,col)) for col in columns]
        for row in matrix
    ]
    return rank(values, len(columns))


# Finite-dimensional trace subspace S expressed in independent coordinates.
# Independently form nullspace lifts and compare dimension of projected solutions.
vectors = list(product((-1, 0, 1), repeat=3))
count = 0
histogram = {}
for p, l1, l2 in product(vectors, repeat=3):
    P, L = [p], [l1, l2]
    rp, rl = rank(P,3), rank(L,3)
    expected = rp + rl - rank(P + L,3)
    tested = rp - mapped_rank(P, nullspace(L,3))
    quot = rl - mapped_rank(L, nullspace(P,3))
    assert expected == tested == quot
    assert expected >= 0
    histogram[expected] = histogram.get(expected,0) + 1
    count += 1

# Mechanically evidenced normalized thermoelectromechanical quadratic constitutive
# candidates. The off-diagonal signs are genuine changes relative to each other:
# diagonal sign changes of variables preserve the triple product.
cases = []
for alpha, beta, gamma in product((-1,1),repeat=3):
    a, u, c = F(alpha), F(beta), F(gamma)
    determinant = F(27) - 3*(a*a+u*u+c*c) + 2*a*u*c
    assert determinant > 0 and 9-a*a > 0
    det_inner = F(9)-c*c
    thermal = -(3*a-c*u)/det_inner # for x=1
    electric = -(-c*a+3*u)/det_inner
    assert a+3*thermal+c*electric == 0
    assert u+c*thermal+3*electric == 0
    k = 3 + a*thermal + u*electric
    k_expected = 3-(3*a*a+3*u*u-2*a*u*c)/det_inner
    energy = (3*(1+thermal**2+electric**2)+2*(a*thermal+u*electric+c*thermal*electric))/2
    assert k == k_expected == 2*energy
    pair_relaxed = F(3)-a*a/3
    assert pair_relaxed == F(8,3)
    assert k == (F(5,2) if alpha*beta*gamma == 1 else F(2))
    cases.append(dict(alpha=alpha,beta=beta,gamma=gamma,product=alpha*beta*gamma,
                      determinant=str(determinant),thermal=str(thermal),electric=str(electric),
                      stiffness=str(k),stored_energy=str(energy),pair_relaxed=str(pair_relaxed)))
out = {"rank_checks":count,"codimension_histogram":histogram,"reciprocal_cases":cases}
print(json.dumps(out,indent=2))
Path(__file__).with_name("resultats.json").write_text(json.dumps(out,indent=2)+"\n")
