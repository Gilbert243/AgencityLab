"""Exact integer Gram enumeration; numerical orthogonal realization and line bundle checks."""
from itertools import product, combinations
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import numpy as np


def gram(k):
    return tuple(int(v) for v in (k @ k.T).flatten())


def align(a, c):
    # Orthogonal Procrustes: a U = c for equal row Gram matrices.
    left, _, right = np.linalg.svd(a.T @ c, full_matrices=True)
    u = left @ right
    return float(np.max(np.abs(a @ u-c))), float(np.max(np.abs(u.T @ u-np.eye(u.shape[0]))))


def main():
    matrices = []
    groups = defaultdict(list)
    for a,c,d,e,f in product((-1,0,1), repeat=5):
        k=np.array([[a,c,0],[d,e,f]],dtype=np.int64)
        matrices.append(k)
        groups[gram(k)].append(k)
    global_pairs=compatible=obstructed=0
    max_eq=max_orth=0.0
    for group in groups.values():
        for a,c in combinations(group,2):
            global_pairs += 1
            assert gram(a)==gram(c)
            er,ort=align(a,c);max_eq=max(max_eq,er);max_orth=max(max_orth,ort)
            compatible_block=all(gram(a[:,sl])==gram(c[:,sl]) for sl in (slice(0,2),slice(2,3)))
            if compatible_block:
                compatible+=1
                for sl in (slice(0,2),slice(2,3)):
                    er,ort=align(a[:,sl],c[:,sl]);max_eq=max(max_eq,er);max_orth=max(max_orth,ort)
            else:
                obstructed+=1
    assert global_pairs==compatible+obstructed and max_eq<1e-12 and max_orth<1e-12
    a=np.array([[1,0,0],[0,1,0]],int)
    c=np.array([[1,0,0],[0,0,1]],int)
    assert gram(a)==gram(c)==(1,0,0,1)
    # Prefix u1=(1/2,0) uses 1/4 unit cost and manifests y1=1/2, y2=0.
    # Late control only influences the second output in system C.
    remaining=Fraction(3,4)
    assert gram(a[:,2:])==(0,0,0,0) and gram(c[:,2:])==(0,0,0,1)
    gleft=gram(a[:,:2]); gright=gram(c[:,:2])
    # With fixed prep, late variance/radius differs; if only y1 observed, full support slice equal.
    theta=np.linspace(0,2*np.pi,1001)
    n=np.stack([np.cos(theta/2),np.sin(theta/2)],axis=1)
    g=np.einsum('ni,nj->nij',n,n)
    projection_res=float(np.max(np.abs(g@g-g)))
    endpoint_manifest_res=float(np.max(np.abs(g[0]-g[-1])))
    endpoint_mode_res=float(np.linalg.norm(n[0]+n[-1]))
    # G is a periodic 2-column factor: G G^T=G, n is nonperiodic.
    assert projection_res<1e-12 and endpoint_manifest_res<1e-12 and endpoint_mode_res<1e-12
    # Local rank-one generator is impossible to make globally periodic without zero or sign jump.
    rank_jump=[]
    for i in range(1,11):
        s=Fraction(1,i)
        rank_jump.append({"s":str(s),"required_cost_y_equals_e2":str(1/s**2)})
    # Same support under global rotation but per-time anisotropy changes:
    # K maps three input channels; two selected columns can only be switched globally.
    out={"integer_matrices":len(matrices),"distinct_global_grams":len(groups),
         "same_global_gram_unordered_pairs":global_pairs,"block_equivalent_pairs":compatible,
         "global_equivalent_but_block_obstructed_pairs":obstructed,
         "max_numerical_factor_alignment_error":max_eq,"max_numerical_orthogonality_error":max_orth,
         "counterexample":{"global_gram":gram(a),"early_gram_A":gleft,"early_gram_C":gright,
                          "late_gram_A":gram(a[:,2:]),"late_gram_C":gram(c[:,2:]),
                          "same_prefix":[str(Fraction(1,2)),"0"],"remaining_budget":str(remaining),
                          "late_radius_A":0,"late_radius_squared_C":str(remaining)},
         "mobius":{"points":len(theta),"projector_idempotence_residual":projection_res,
                   "projector_endpoint_residual":endpoint_manifest_res,
                   "antipodal_mode_endpoint_residual":endpoint_mode_res,
                   "pointwise_rank":1,"global_minimum_columns":2,
                   "global_minimum_columns_status":"analytical proof in report"},
         "rank_jump":rank_jump,"scope":"integer enumeration and numerical algebra, not physical measurement"}
    Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))

if __name__=="__main__":
    main()
