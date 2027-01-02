"""Exact controls for campaign 18: intrinsic material container (no dynamics)."""
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product

import sympy as sp


def gaussian_curvature(g, coords):
    """Compute R^0_{101}/g_11 (diagonal 2D chart) by Christoffel symbols."""
    inverse = g.inv()
    gamma = [[[sp.simplify(sum(
        inverse[i, l] * (sp.diff(g[l, j], coords[k])
                         + sp.diff(g[l, k], coords[j])
                         - sp.diff(g[j, k], coords[l])) / 2
        for l in range(2)
    )) for k in range(2)] for j in range(2)] for i in range(2)]
    # R^i_{jkl} = partial_k Gamma^i_{lj} - partial_l Gamma^i_{kj}
    #             + Gamma^i_{km} Gamma^m_{lj} - Gamma^i_{lm} Gamma^m_{kj}.
    i, j, k, l = 0, 1, 0, 1
    curvature = sp.diff(gamma[i][l][j], coords[k]) - sp.diff(
        gamma[i][k][j], coords[l]
    ) + sum(gamma[i][k][m] * gamma[m][l][j]
            - gamma[i][l][m] * gamma[m][k][j] for m in range(2))
    return sp.simplify(curvature / g[1, 1])


def balanced_words(n):
    for positions in combinations(range(n), n // 2):
        chosen = set(positions)
        yield tuple(int(i in chosen) for i in range(n))


def agreement(p, q):
    # Half-period material directors are P=e1e1^T or e2e2^T.
    # Trace(PQ) is 1 if directors coincide, 0 if perpendicular.
    return Fraction(sum(a == c for a, c in zip(p, q)), len(p))


def material_components(pattern):
    # Open boundary strip geometry with phase 1 occupying consecutive strips.
    return sum(x == 1 and (i == 0 or pattern[i - 1] == 0)
               for i, x in enumerate(pattern))


def main():
    x, y = sp.symbols("x y", real=True)
    g0 = sp.eye(2)
    g1 = sp.diag(sp.exp(2*x), sp.exp(-2*x))
    A = sp.diag(sp.exp(x), sp.exp(-x))
    assert A.T * A == g1
    assert sp.simplify(g1.det()) == g0.det() == 1
    K0, K1 = (gaussian_curvature(g, (x, y)) for g in (g0, g1))
    assert K0 == 0 and sp.simplify(K1 + 2*sp.exp(-2*x)) == 0
    # Degenerate common choice of frame field, not an integrable Jacobian.
    incompatibility = sp.diff(A[1, 1], x) - sp.diff(A[1, 0], y)
    assert sp.simplify(incompatibility + sp.exp(-x)) == 0

    # Verify exact pullback conservation and groupoid composition for
    # rational diagonal frame factors and rational rotations.
    factors = tuple(sp.diag(sp.Rational(i), sp.Rational(1, i))
                    for i in range(1, 5))
    rotations = (sp.eye(2), sp.Matrix([[0, -1], [1, 0]]),
                 sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5)],
                            [sp.Rational(4, 5), sp.Rational(3, 5)]]))
    checks = 0
    for AX, AY, AZ, R, S in product(factors, factors, factors,
                                     rotations, rotations):
        LXY, LYZ = AY.inv()*R*AX, AZ.inv()*S*AY
        assert LXY.T * (AY.T*AY) * LXY == AX.T*AX
        assert LYZ*LXY == AZ.inv()*S*R*AX
        assert LXY.det() == LYZ.det() == 1
        checks += 1

    # Enumerate exact two-director marginals with all cross-alignments.
    words6 = tuple(balanced_words(6))
    agreements = Counter(agreement(p, q) for p, q in product(words6, repeat=2))
    assert agreements == {
        Fraction(0): 20, Fraction(1, 3): 180,
        Fraction(2, 3): 180, Fraction(1): 20,
    }
    words4 = tuple(balanced_words(4))
    permutation_checks = 0
    for p, q in product(words4, repeat=2):
        for indices in permutations(range(4)):
            assert agreement(p, q) == agreement(
                tuple(p[i] for i in indices), tuple(q[i] for i in indices)
            )
            permutation_checks += 1
    # Same one-species phase mass for every eight-strip pattern, different
    # connected components; a coarse measure does not reconstruct topology.
    patterns = tuple(balanced_words(8))
    components = Counter(material_components(p) for p in patterns)
    assert set(components) == {1, 2, 3, 4}
    assert sum(components.values()) == 70
    result = {
        "model": "synthetic material descriptors only; no simulated trajectory",
        "symbols": {"det_g0": str(g0.det()), "det_g1": str(g1.det()),
                    "K0": str(K0), "K1": str(K1),
                    "frame_curl": str(incompatibility)},
        "rational_groupoid_controls": checks,
        "orientation_pairs_n6": len(words6)**2,
        "agreement_counts": {str(k): v for k, v in sorted(agreements.items())},
        "common_permutation_controls_n4": permutation_checks,
        "phase_partitions_n8": len(patterns),
        "components_counts": dict(sorted(components.items())),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
