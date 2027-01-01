from itertools import product
from collections import Counter
import json

def trace(x, word, transitions, obs):
    out=[obs[x]]
    for a in word:
        x=transitions[2*x+a]
        out.append(obs[x])
    return tuple(out)

def signatures(transitions, obs, depth):
    words=[w for k in range(depth+1) for w in product(range(2),repeat=k)]
    return [tuple(trace(x,w,transitions,obs) for w in words) for x in range(3)]

def eq(s):
    return {(x,y) for x in range(3) for y in range(3) if s[x]==s[y]}

cases=0
classes=Counter()
max_history_depth=0
for tr in product(range(3),repeat=6):
    for obs in product(range(2),repeat=3):
        s0,s1,s2,s3=[signatures(tr,obs,k) for k in range(4)]
        e0,e1,e2,e3=map(eq,(s0,s1,s2,s3))
        assert e3==e2 and e2<=e1<=e0
        for x,y in e2:
            assert obs[x]==obs[y]
            for a in (0,1):
                assert (tr[2*x+a],tr[2*y+a]) in e2
        classes[len(set(s2))]+=1
        max_history_depth=max(max_history_depth, 2 if e2!=e1 else 1 if e1!=e0 else 0)
        cases+=1

response_types=[(a,c) for a,c in product((0,1),repeat=2)]
maps=tuple(product(response_types,repeat=2))
balanced=[]
for model in maps:
    if all(sum(t[a] for t in model)==1 for a in (0,1)):
        balanced.append(model)
assert len(balanced)==4
diff_counts=[sum(a!=c for a,c in model) for model in balanced]
assert set(diff_counts)=={0,2}
# Coupling with a reference reporting the common hidden preparation z.
A=((0,0),(1,1))
B=((0,1),(1,0))
jointA=[[(z,A[z][a]) for z in (0,1)] for a in (0,1)]
jointB=[[(z,B[z][a]) for z in (0,1)] for a in (0,1)]
assert jointA[0]==jointB[0] and jointA[1]!=jointB[1]

# Sharp extrema on a denominator-8 joint distribution with two given marginals.
bounds=0
n=8
for p0,p1 in product(range(n+1),repeat=2):
    admissible=[]
    for both in range(n+1):
        c10=p0-both
        c01=p1-both
        c00=n-both-c10-c01
        if min(c10,c01,c00)>=0:
            admissible.append(c10+c01)
    assert min(admissible)==abs(p0-p1)
    assert max(admissible)==min(p0+p1,2*n-p0-p1)
    bounds+=1

# Arbitrary finite horizon fails to separate a dormant delayed response.
# Two initial states at positions 0 and 1 in a chain of length h+2;
# output is zero until the final position, and the action advances once.
delayed=[]
for h in range(0,21):
    end=h+2
    observation=lambda x: int(x==end)
    left=[observation(min(end,k)) for k in range(h+2)]
    right=[observation(min(end,1+k)) for k in range(h+2)]
    assert left[:h+1]==right[:h+1] and left[h+1]!=right[h+1]
    delayed.append(h)
print(json.dumps({"delay_horizons":len(delayed),"machines":cases,"class_counts":dict(classes),"max_distinguishing_depth":max_history_depth,"response_models":len(maps),"balanced_models":len(balanced),"individual_difference_counts":diff_counts,"coupled_joint_A":jointA,"coupled_joint_B":jointB,"sharp_bound_grid_pairs":bounds},indent=2))
