"""Témoin abstrait de composition à trois canaux agencitiques.
Pas une simulation électromécanique/thermique ni une preuve de nouveauté.
Python 3, bibliothèque standard. Lancer: python3 parite.py > parite.json
"""
from collections import Counter
from itertools import product, combinations
import json
import math

# Réduction analytique de calcul_stable.py aux historiques affines intérieurs,
# échelle normalisée, hors fenêtre de démarrage, vitesse centrée constante.
# β=J U_phase avec M=1, O=0, S=1, D=s et U_phase=1.
slopes = (0.5, 2.0)
beta = tuple(math.log((math.e+s)/(math.e+1)) for s in slopes)
assert beta[0] < 0 < beta[1]
assert abs(beta[0]) < abs(beta[1])
# Pc propre à chaque substrat, supposé positif, fixe; présenter β sans
# introduire de choix arbitraire des Pc physiques.
rows = {g: [(x,y,x^y^g) for x,y in product(range(2), repeat=2)] for g in range(2)}
indices = list(combinations(range(3),1)) + list(combinations(range(3),2))

def get_marginal(rs, ids):
    return Counter("".join(str(r[i]) for i in ids) for r in rs)

for ids in indices:
    assert get_marginal(rows[0],ids) == get_marginal(rows[1],ids)
for g, rs in rows.items():
    for r in rs:
        assert r[0]^r[1]^r[2] == g
        # Le module suffit, indépendamment de la convention sur le signe.
        decoded = tuple(int(abs(beta[i]) > (abs(beta[0])+abs(beta[1]))/2) for i in r)
        assert decoded[0]^decoded[1]^decoded[2] == g

noise = []
for p in (0, 0.1, 0.2, 0.5):
    p_error = sum(math.prod(p if e else 1-p for e in errors)
                  for errors in product(range(2), repeat=3) if sum(errors)%2)
    p_closed = (1-(1-2*p)**3)/2
    assert math.isclose(p_error, p_closed, abs_tol=1e-15)
    noise.append({"independent_channel_flip_probability":p,
                  "triple_decoding_error":p_error})

result = {
    "status":"abstract exact counterexample; no physical simulation",
    "normalized_slopes":slopes,
    "beta_values":beta, "normalized_b_modulus":tuple(map(abs,beta)),
    "rows":rows,
    "common_marginals":{"".join(str(i) for i in ids):dict(get_marginal(rows[0],ids)) for ids in indices},
    "noiseless_unique_triple_decoder":"g=x XOR y XOR z",
    "noise":noise,
    "limits":[
        "b values computed under affine-window assumptions, fixed channel-specific positive Pc; no numerical Pc imposed.",
        "Classical slopes also distinguish the two families: no independent incremental information demonstrated.",
        "Parity belongs to the internal/causal command organization, not to a new physical interaction law.",
        "Identical full effective histories and fixed contracts imply identical observable b estimates.",
        "The conceptual precedence of b over Ieff is distinct from measurement direction.",
    ],
    "references":[
        "Williams and Beer (2010), https://arxiv.org/abs/1004.2515",
        "James and Crutchfield (2017), https://doi.org/10.3390/e19100531",
        "AgencityLab 95b859a, research/systems-hybrids/dynamiques-informationnelles/post-traitement-agencite/vectoriel/stabilisation/calcul_stable.py",
    ],
}
print(json.dumps(result,indent=2,ensure_ascii=False))
