"""Two controllers whose entire solo intervention response maps coincide."""
from study import simulate,FAMILIES,OUT
import numpy as np,json
r={}
for name in FAMILIES:
 equal=[]
 for D in [.6,1.,1.4]:
  for z in [0.,.25,.5,.75,1.]:
   for A,B in [(z,0),(0,z)]:
    a=simulate(name,A,B,D,joint=0)
    b=simulate(name,A,B,D,joint=-.55)
    equal.append(np.array_equal(a[3][1],b[3][1]))
 assert all(equal)
 a=simulate(name,1,1,1,joint=0); b=simulate(name,1,1,1,joint=-.55)
 diff=b[0]-a[0]
 assert np.linalg.norm(diff)>.001
 r[name]={'solo_trajectory_pairs_bitwise_equal':sum(equal),'joint_outputs_lambda0':a[0].tolist(),'joint_outputs_lambda_minus_0.55':b[0].tolist(),'joint_difference':diff.tolist(),'max_energy_residual_J':max(a[1],b[1])}
(OUT/'witness.json').write_text(json.dumps(r,indent=2))
print(json.dumps(r,indent=2))
