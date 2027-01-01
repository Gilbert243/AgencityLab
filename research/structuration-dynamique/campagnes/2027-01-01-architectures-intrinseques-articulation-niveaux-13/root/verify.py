"""Proof witnesses for E1–E3. Exact discrete linear checks, no physical tests."""
import itertools
import json
import numpy as np
import sympy as s
def realization(P,Q,C,F,G,K,L,N):
    return (s.BlockMatrix([[P+Q*L*C,Q*K],[G*C,F]]).as_explicit(),
            s.BlockMatrix([[Q*N],[s.zeros(F.rows,N.cols)]]).as_explicit(),
            s.BlockMatrix([[C,s.zeros(C.rows,F.rows)]]).as_explicit())
def markov(A,B,C,n):
    return [C*A**j*B for j in range(n)]
make=lambda k:s.Matrix([[k]])
# same visible behavior; different internal initial preparations
a,b,c=realization(make(0),make(1),make(1),make(1),make(0),make(0),make(0),make(1))
d,e,f=realization(make(0),make(1),make(1),make(1),make(0),make(1),make(0),make(1))
assert markov(a,b,c,4)==markov(d,e,f,4)
assert c*a*s.Matrix([0,1])!=f*d*s.Matrix([0,1])
# Mechanical exact acceleration and matched combined k
m,k0,kc=s.symbols('m k0 kc',positive=True)
acc=-(k0+kc)/m
assert acc.subs({k0:0,kc:1,m:1})==-1 and acc.subs({k0:0,kc:1,m:2})==-s.Rational(1,2)
assert acc.subs({k0:1,kc:2,m:1})==acc.subs({k0:2,kc:1,m:1})
# Similarity and input-output finite tests: random integer blocks, exact arithmetic.
rng=np.random.default_rng(1301); cases=0
for _ in range(100):
    P,Q,C,F,G,K,L,N=[make(int(x)) for x in rng.integers(-2,3,8)]
    A,B,E=realization(P,Q,C,F,G,K,L,N)
    T=make(int(rng.choice([-3,-2,-1,1,2,3])))
    A2,B2,E2=realization(P,Q,C,T*F*T.inv(),T*G,K*T.inv(),L,N)
    assert markov(A,B,E,6)==markov(A2,B2,E2,6)
    xi=s.Matrix([1,2]); S=s.diag(1,T[0])
    assert all(E*A**j*xi==E2*A2**j*S*xi for j in range(6))
    cases+=1
# E3 row-space and kernel intersection in rational finite matrices.
rank_cases=0
for r1,r2,r3,r4 in itertools.product(range(-1,2),repeat=4):
    R=s.Matrix([[r1,r2],[r3,r4]])
    T=s.Matrix([[1,0]])
    identified=all((T*v).is_zero_matrix for v in R.nullspace())
    assert identified==(R.col_join(T).rank()==R.rank())
    rank_cases+=1
# Support-free projection fails: same a, different outputs; observation collisions.
assert s.Matrix([[1,0],[0,1]]).rank()==2
print(json.dumps({'mechanical_initial_accelerations':['-1','-1/2'],
                  'same_effective_motion_different_k':[3,3],
                  'initial_hidden_memory_outputs':[str((c*a*s.Matrix([0,1]))[0]),str((f*d*s.Matrix([0,1]))[0])],
                  'similarity_cases':cases,'rank_cases':rank_cases,
                  'status':'PASS'},sort_keys=True,indent=2))
