"""Cross-check the independent five triple candidates, abstract exact witnesses."""
from itertools import product, permutations
import json
from fractions import Fraction
bits=list(product((0,1),repeat=3))
budget=[x for x in bits if sum(x)<=2]
assert len(budget)==7 and all(len({(x[i],x[j]) for x in budget})==4 for i,j in [(0,1),(0,2),(1,2)])
# T7.2 projection with and without resource, explicit partial actions
def a(x):
    return (1,0,0) if x==(0,0,1) else None
def b_c(x):
    return (1,1,0) if x==(1,0,1) else None
def b_alt(x):
    return (1,1,0) if x==(1,0,0) else None
assert b_c(a((0,0,1))) is None and b_alt(a((0,0,1)))==(1,1,0)
# T7.3 latent bit r; all words with <=2 symbols cannot expose it; finite check, proof by monotone flags.
def response(r,w):
    x=[0,0,0]
    for i in w:x[i]=1
    return tuple(x)+((r if all(x) else 0),)
words=[w for n in range(7) for w in product(range(3),repeat=n)]
two_types=[w for w in words if len(set(w))<=2]
assert all(response(0,w)==response(1,w) for w in two_types)
assert response(0,(0,1,2))!=response(1,(0,1,2))
# T7.4 exact flows from origin
def step(state,label,t=Fraction(2),s=Fraction(3),u=Fraction(5)):
    x,y,z=state
    return (x+t,y,z) if label=='X' else ((x,y+s,z) if label=='Y' else (x,y,z+u*x*y))
orders={}
for order in permutations("XYZ"):
    v=(Fraction(0),)*3
    for label in order:v=step(v,label)
    orders[''.join(order)]=str(v[2])
assert orders['XYZ']==orders['YXZ']=='30' and set(orders.values())=={'0','30'}
# T7.5 optional monotone mechanism gallery: minimal sufficient sets reconstruct family.
U=frozenset("mte")
subs=[frozenset(x for x,bit in zip(U,b) if bit) for b in bits]
edges=[frozenset("me"),frozenset("te")]
success=[S for S in subs if any(e<=S for e in edges)]
minimal=[S for S in success if not any(T<S for T in success)]
assert set(minimal)==set(edges)
print(json.dumps({"T7_1_budget":len(budget),"T7_2_sequence":"hidden resource prevents composition",
"T7_3_pair_words_checked_length_at_most_6":len(two_types),"T7_3_distinguishing_word":[1,2,3],
"T7_4_flow_orders_z":orders,"T7_5_minimal_edges":sorted(''.join(sorted(e)) for e in minimal)
},indent=2,sort_keys=True))
