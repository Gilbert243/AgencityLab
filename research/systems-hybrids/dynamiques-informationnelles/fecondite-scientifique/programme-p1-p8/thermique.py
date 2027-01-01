"""Classic steady conduction; conditional scope audit of V2 Eq.18.7."""
from pathlib import Path
import numpy as np,pandas as pd
from experience import canonical
def main():
    # Constant volumetric heat capacity: energy relative to T0.
    # Same slab, geometry, material and average temperature; different boundary temperatures.
    A=.01;L=.1;k=1.;T0=300.;cvol=2e6;volume=A*L
    x=np.linspace(0,L,1001);rows=[]
    for delta in [0.,10.,20.,40.,80.]:
        Tc=T0-delta/2;Th=T0+delta/2;T=Tc+delta*x/L
        U=cvol*A*np.trapezoid(T,x)
        power=k*A*delta/L
        sigma=power*(1/Tc-1/Th)
        local=k*A*np.trapezoid((delta/L)**2/T**2,x)
        assert np.isclose(local,sigma,rtol=1e-6)
        # V,n fixed; use a constant observable vector in normalized coordinates.
        # Every positive finite Pc, tau, Aref gives exact zero.
        beta=canonical(np.tile([U/1e6,volume/.001,1.],(40,1)),pc=1.)
        assert np.all(beta==0)
        rows.append(dict(delta_K=delta,Tcold_K=Tc,Thot_K=Th,U_J=U,V_m3=volume,heat_flow_W=power,entropy_production_W_K=sigma,T0_sigma_W=T0*sigma,beta_abs=0))
    pd.DataFrame(rows).to_csv(Path(__file__).parent/'thermal_steady.csv',index=False)
    print(pd.DataFrame(rows).to_string(index=False))
if __name__=='__main__':main()
