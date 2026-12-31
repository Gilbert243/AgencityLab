"""Independent comparison against unmodified Python simulator at historical step."""
import sys, subprocess, io, json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import pandas as pd
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import campagne_physique as phy
FIELDS=['q_x_m','dq_x_m_s','motor_I_A','thermal_T_K','cap_V_V','cum_source_draw_J']
def verify(p):
    orig=phy.simulate(phy.PROGRAMS[p],phy.Material(),.02,.1)
    new=pd.read_csv(io.StringIO(subprocess.check_output([str(Path(__file__).resolve().parent/'simulation'),str(p),'.02','.1'],text=True)))
    error={k:float(np.max(np.abs(np.array([x[k] for x in orig])-new[k].to_numpy()))) for k in FIELDS}
    assert max(error.values())<1e-5,(p,error)
    return phy.PROGRAMS[p],error
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=6) as pool: result=dict(pool.map(verify,range(6)))
    print(json.dumps(result,indent=2))
