"""Test local finite-history equivalence; optional historical reference path."""
from experience import canonical
import numpy as np
from pathlib import Path
import sys
q=np.cumsum(np.random.default_rng(1).normal(size=(100,3)),axis=0)
z=canonical(q)
e=max(np.max(abs(canonical(q[i-12:i+1])[-2]-z[i-1])) for i in range(12,len(q)))
assert e<1e-12
assert np.all(canonical(np.ones((40,3)))==0)
print('finite-history maximum error:',e)
if len(sys.argv)>1:
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
    import calcul_stable as r
    I,k=r.integer_positions(q);p=r.pipeline(I,k,.5)
    e=np.max(abs(np.c_[p['b'].real,p['b'].imag]-z))
    print('reference maximum error:',e)
    assert e<1e-10
