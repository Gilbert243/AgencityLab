"""Contrôles combinatoires et rationnels exacts, aucune expérience matérielle."""
from itertools import product
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import json

def subsets(points):
    points=tuple(points)
    return [frozenset(x for i,x in enumerate(points) if mask & (1<<i))
            for mask in range(1<<len(points))]

def observe(rel,K):
    return frozenset((a,e) for a,e,p in rel if p in K)

def marg(rel):
    return tuple(frozenset(tuple(t[i] for i in axes) for t in rel)
                 for axes in [(0,1),(0,2),(1,2)])

def main():
    cells=tuple(product(range(2),repeat=2))
    rels=subsets(cells)
    # Context classes: upper and lower joint possibility, same marginals need not suffice.
    n=eq=same_marg_bad=0
    for r,s in product(rels,repeat=2):
        n+=1
        u=r|s; v=r&s
        assert (u==v)==(r==s)
        eq+=u==v
        margins=lambda t:(frozenset(x[0] for x in t),frozenset(x[1] for x in t))
        same_marg_bad+=margins(r)==margins(s) and r!=s
    cubes=subsets(product(range(2),repeat=3))
    groups=defaultdict(list)
    for r in cubes:
        groups[marg(r)].append(r)
    ambiguous=[g for g in groups.values() if len(g)>1]
    parity=frozenset(t for t in product(range(2),repeat=3) if sum(t)%2==0)
    full=frozenset(product(range(2),repeat=3))
    assert marg(parity)==marg(full) and parity!=full
    # Contextual tests at interfaces: all admissible subsets of P, including singletons.
    # 256 relations × 256 relations. Exact equality of testing profiles iff identical.
    probes=subsets(range(2))
    signatures=[tuple(observe(r,K) for K in probes) for r in cubes]
    paircount=eqprofile=0
    for i,j in product(range(len(cubes)),repeat=2):
        paircount+=1
        same=(signatures[i]==signatures[j])
        assert same==(cubes[i]==cubes[j])
        eqprofile+=same
    # Exact DC steady-state example only, two identical resistors, ideal prescribed voltage.
    # Same quantities of material, distinct interconnections of identical elements.
    electrical=0
    for R,V in product((Fraction(1,2),Fraction(1),Fraction(3),Fraction(11,7)),
                        (Fraction(0),Fraction(1),Fraction(5,3),Fraction(12))):
        Rseries=2*R; Rparallel=R/2
        Ps=V*V/Rseries; Pp=V*V/Rparallel
        assert Pp==4*Ps
        assert Ps==(V/(2*R))**2*2*R
        assert Pp==(V/R)**2*2*R
        electrical+=1
    out={'contract':'exact finite relation checks and DC ideal algebra, no real experiment',
         'context_pairs':n,'union_equals_intersection':eq,
         'equal_margins_but_different_relation_ordered_pairs':same_marg_bad,
         'ternary_relations':len(cubes),'distinct_binary_margin_profiles':len(groups),
         'ambiguous_binary_margin_profiles':len(ambiguous),
         'relations_in_ambiguous_profiles':sum(map(len,ambiguous)),
         'parity_same_margins_as_cube':True,'port_context_pair_checks':paircount,
         'identical_port_testing_profiles':eqprofile,'rational_resistor_cases':electrical,
         'discrepancies':0}
    Path(__file__).with_name('resultats-articulation.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__': main()
