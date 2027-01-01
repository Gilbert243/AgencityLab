import itertools,json
import sympy as s
# Every bipartite relation with 3+3 vertices, including empty projections.
domains=range(3)
all_pairs=list(itertools.product(domains,repeat=2))
rectn=0
for mask in range(1<<9):
    R={p for i,p in enumerate(all_pairs) if mask>>i&1}
    active={('A',a) for a,e in R}|{('E',e) for a,e in R}
    adj={v:set() for v in active}
    for a,e in R:
        adj['A',a].add(('E',e));adj['E',e].add(('A',a))
    remaining=set(active); saturated=set()
    while remaining:
        component={remaining.pop()}; stack=list(component)
        while stack:
            for v in adj[stack.pop()]:
                if v not in component:
                    component.add(v);stack.append(v);remaining.discard(v)
        saturated|={(a,e) for t,a in component for u,e in component if t=='A' and u=='E'}
    rect=all((a,e2) in R for a,e in R for a2,e1 in R if e1==e for a3,e2 in R if a3==a2)
    assert rect==(R==saturated)
    rectn+=rect
# Scalar C/P on a two-dimensional common realization
cases=0
for c1,c2,p1,p2 in itertools.product(range(-1,2),repeat=4):
    C=s.Matrix([[c1,c2]]);P=s.Matrix([[p1,p2]])
    dimA=C.rank();dimE=P.rank();join=C.col_join(P).rank()
    def im_dim(M,ker):
        return s.Matrix.hstack(*(M*v for v in ker)).rank() if ker else 0
    ak=im_dim(C,P.nullspace());ek=im_dim(P,C.nullspace())
    common=dimA+dimE-join
    assert dimA-ak==dimE-ek==common
    assert ak==join-dimE and ek==join-dimA
    cases+=1
print(json.dumps({'relations':512,'rectangular':rectn,'not_rectangular':512-rectn,'linear_rank_cases':cases,'status':'PASS'},sort_keys=True,indent=2))
