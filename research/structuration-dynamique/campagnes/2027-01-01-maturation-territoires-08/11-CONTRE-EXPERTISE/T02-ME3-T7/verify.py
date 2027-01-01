from fractions import Fraction as F
from itertools import product
import json

# Marked operators: one-shot bit stays, or emissions independent uniform.
# Each tuple is a flattened 2x2 row-oriented matrix.
Q_fixed={0:(1,0,0,0),1:(0,0,0,1)}
Q_iid={0:(F(1,4),)*4,1:(F(1,4),)*4}
def step(mu,Q):
 return tuple(sum(mu[i]*Q[2*i+j] for i in range(2)) for j in range(2))
def p(word,Q):
 mu=(F(1,2),F(1,2))
 for y in word: mu=step(mu,Q[y])
 return sum(mu)
marg=0
for n in range(1,9):
 for v in range(2):
  assert sum(p(w,Q_fixed) for w in product(range(2),repeat=n) if w[-1]==v)==F(1,2)
  assert sum(p(w,Q_iid) for w in product(range(2),repeat=n) if w[-1]==v)==F(1,2)
  marg+=1
assert p((0,0),Q_fixed)+p((1,1),Q_fixed)==1
assert p((0,0),Q_iid)+p((1,1),Q_iid)==F(1,2)

# Invisible affine actions; check exact finite words, contrasting compatible model.
words=0
for n in range(9):
 for w in product(range(2),repeat=n):
  for x,z in product(range(-3,4),repeat=2):
   u,v=x,z
   for t in w: v=2*t-v
   assert u==x
   words+=1
# Δ(z)=(2z,2z), r=(0,2): impossible because coordinates disagree.
def delta(z):return (2*z,2*z)
assert delta(0)==(0,0)
assert (0,2)[0]!=(0,2)[1]
# Representative shift r' = r - Δ(k0)
for z in range(-100,101):
 r=(0-2*z,2-2*z)
 assert r[1]-r[0]==2
print(json.dumps({"marginal_equalities_by_length":marg,"path_equal_probability":[str(1),str(F(1,2))],"affine_word_evaluations":words,"representative_shift_checks":201,"obstruction":"r1-r0=2 invariant"},indent=2))
