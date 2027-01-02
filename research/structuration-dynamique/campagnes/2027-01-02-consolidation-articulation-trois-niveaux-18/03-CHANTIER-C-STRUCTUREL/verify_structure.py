"""Exact combinatorial checks of structural boundary gluing (not physical experiments)."""
from itertools import product, combinations
from collections import Counter
import json
from pathlib import Path


def cut(G, labels):
    vertices, edges = G
    free = sorted(set(vertices) - set(labels))
    vals = []
    for xs in product((0, 1), repeat=len(free)):
        a = dict(labels, **dict(zip(free, xs)))
        vals.append(sum(w * (a[u] != a[v]) for u, v, w in edges))
    return min(vals)


def gluing_formula(G, H, boundary_labels, I):
    # Same label on each identified port; edge sets retain their identities.
    V, _ = G
    W, _ = H
    assert set(V) & set(W) == set(I)
    if not set(boundary_labels) <= set(V) | set(W):
        raise ValueError('unknown boundary')
    fixed = {k: v for k, v in boundary_labels.items() if k in I}
    hidden = sorted(set(I) - set(fixed))
    return min(cut(G, {k: v for k, v in {**boundary_labels, **fixed, **dict(zip(hidden, xs))}.items() if k in V})
               + cut(H, {k: v for k, v in {**boundary_labels, **fixed, **dict(zip(hidden, xs))}.items() if k in W})
               for xs in product((0, 1), repeat=len(hidden)))


def glue(G, H, I):
    V, E = G; W, F = H
    assert set(V) & set(W) == set(I)
    return sorted(set(V) | set(W)), E + F


def graphs(vertices, weights):
    edges = list(combinations(vertices, 2))
    return [(vertices, [(u, v, w) for (u, v), w in zip(edges, ws) if w])
            for ws in product(weights, repeat=len(edges))]


def connected_after_deleting(G, terminals, removed=None):
    V, E = G
    nbrs = {v: [] for v in V}
    for i, (u, v, _) in enumerate(E):
        if i != removed:
            nbrs[u].append(v); nbrs[v].append(u)
    seen={terminals[0]}; work=list(seen)
    while work:
        for v in nbrs[work.pop()]:
            if v not in seen: seen.add(v); work.append(v)
    return terminals[1] in seen


def main():
    A=graphs(['a','x','i'], [0,1,2]); B=graphs(['i','y','b'], [0,1,2])
    checks=0; witnessed=Counter()
    for G,H in product(A,B):
        Z=glue(G,H,['i'])
        for a,b in product((0,1), repeat=2):
            lab={'a':a,'b':b}; exact=cut(Z,lab); comp=gluing_formula(G,H,lab,['i'])
            assert exact == comp
            checks+=1; witnessed[exact]+=1
    # Chain of three independent unweighted modules: compare both parenthesizations.
    Gs=graphs(['a','x','i'], [0,1]); Hs=graphs(['i','y','j'], [0,1]); Ks=graphs(['j','z','b'], [0,1]); n3=0
    for G,H,K in product(Gs,Hs,Ks):
        GH=glue(G,H,['i']); HK=glue(H,K,['j']); L=glue(GH,K,['j']); R=glue(G,HK,['i'])
        for a,b in product((0,1),repeat=2):
            lab={'a':a,'b':b}
            assert cut(L,lab)==gluing_formula(GH,K,lab,['j'])==gluing_formula(G,HK,lab,['i'])==cut(R,lab)
            n3+=1
    # Distinct graphs with same material inventory and degree multiset.
    vs=list('abcdef'); cyc=(vs,[(vs[j],vs[(j+1)%6],1) for j in range(6)])
    tris=(vs,[('a','b',1),('b','c',1),('c','a',1),('d','e',1),('e','f',1),('f','d',1)])
    def degrees(G): return sorted(Counter(v for u,w,_ in G[1] for v in (u,w)).values())
    assert degrees(cyc)==degrees(tris)==[2]*6
    assert len(cyc[1])==len(tris[1])==6
    kcy=cut(cyc,{'a':0,'d':1}); ktri=cut(tris,{'a':0,'d':1}); assert (kcy,ktri)==(2,0)
    # Same two-terminal cut signature, same materials/counts, different internal change inventory.
    vs2=list('abxy'); path=(vs2,[('a','x',1),('x','y',1),('y','b',1)])
    star=(vs2,[('a','x',1),('x','b',1),('x','y',1)])
    sig=lambda G:[cut(G,{'a':a,'b':b}) for a,b in product((0,1),repeat=2)]
    assert sig(path)==sig(star)==[0,1,1,0]
    profile=lambda G:sum(not connected_after_deleting(G,('a','b'),i) for i in range(len(G[1])))
    assert (profile(path),profile(star))==(3,2)
    # Refined two-port composition: independent hidden labels form shared witness, not two minimizers.
    # Each module individually has a zero cut while forced external terminals differ; glue creates cut 1.
    G=(['a','i'],[('a','i',1)]);H=(['i','b'],[('i','b',1)])
    assert cut(G,{'a':0})==cut(H,{'b':1})==0
    assert gluing_formula(G,H,{'a':0,'b':1},['i'])==1
    out={'contract':'finite undirected weighted interface graphs; cut weights declared structural costs, not energy',
         'binary_exact_label_checks':checks,'binary_value_histogram':dict(sorted(witnessed.items())),
         'triple_associativity_label_checks':n3,
         'cycle_vs_two_triangles':{'node_count':6,'edge_count':6,'degrees':[2]*6,'terminal_cut':[kcy,ktri]},
         'path_vs_star':{'node_count':4,'edge_count':3,'equal_cut_signature':sig(path),'single_edge_deletions_disconnect':[profile(path),profile(star)]},
         'individual_minima_not_composable':{'individual':[0,0],'joint':1},'discrepancies':0}
    Path(__file__).with_name('resultats-structurels.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__': main()
