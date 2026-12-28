"""Reanalysis of published Lee et al. 2022 PPS measured displacement records.
Reads only one 60,845-byte MAT file, verifies Git SHA, exports all 10 recorded
best-point joint observations; no compatibility threshold invented.
"""
import urllib.request, hashlib, io, json, csv
from pathlib import Path
import scipy.io, numpy as np, scipy
COMMIT='aa5a281aea741fd9da4dea46b9bcf4f9d6a47500'
F='ExperimentalStudyPPS/PartialPattern_At20210916T181524_WithTargets.mat'
GIT_BLOB='a1ae8c82ab8c28377b5cdc79d51dc29b639643da'
URL=f'https://raw.githubusercontent.com/Ryan-H-Lee/MechanicalNeuralNetworkData/{COMMIT}/{F}'
raw=urllib.request.urlopen(URL,timeout=30).read()
assert len(raw)==60845
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==GIT_BLOB
m=scipy.io.loadmat(io.BytesIO(raw))
x=m['xHistB']; p=m['pHistB']; target=m['target']; forces=m['forceCases']; e=m['eHistB'].ravel()
assert x.shape==(21,10) and p.shape==(32,10) and target.shape==(2,2,2) and forces.shape==(2,2,2)
assert np.all(np.isfinite(x)) and np.all(np.isfinite(p))
observations=[]
for i in range(10):
    # MATLAB original plotting file: reshape(pHistB(:,ind),8,2,[])
    # rows 4,8, all coords, separate behaviors; columns in xHistB retained.
    y=p[:,i].reshape((8,2,2),order='F')[[3,7],:,:]
    err=y-target
    mse=np.mean(err**2,axis=(0,1))
    observations.append(dict(record=i+1,step_iter=int(m['stepIter'].ravel()[i]),record_time=float(m['tHistB'].ravel()[i]),setting=x[:,i].tolist(),response=y.tolist(),mse_per_behavior=mse.tolist(),aggregate_mse_components=float(np.mean(err**2)),mean_squared_euclidean_per_node=float(np.mean(np.sum(err**2,axis=1))),author_eHistB=float(e[i]),max_abs_error_per_behavior=np.max(np.abs(err),axis=(0,1)).tolist()))
result=dict(source_url=URL,sha256=hashlib.sha256(raw).hexdigest(),git_blob=GIT_BLOB,doi='10.1126/scirobotics.abq7278',numpy=np.__version__,scipy=scipy.__version__,target=target.tolist(),forceCases=forces.tolist(),unit_displacement='mm (publication)',unit_mse='mm² (publication)',verdict='UNKNOWN for A1 joint feasibility under fixed admissibility margins; descriptive joint measurement only',n_records=len(observations),max_author_mse_difference=float(max(abs(r['mean_squared_euclidean_per_node']-r['author_eHistB']) for r in observations)),observations=observations)
assert result['max_author_mse_difference'] < 1e-13
Path('lee_pps_results.json').write_text(json.dumps(result,indent=2)+'\n')
with open('lee_pps_summary.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['record','step_iter','mse_behavior_1','mse_behavior_2','aggregate_mse_components','mean_squared_euclidean_per_node','source_eHistB','max_abs_error_1','max_abs_error_2'])
  for r in observations:w.writerow([r['record'],r['step_iter'],*r['mse_per_behavior'],r['aggregate_mse_components'],r['mean_squared_euclidean_per_node'],r['author_eHistB'],*r['max_abs_error_per_behavior']])
print(json.dumps({k:v for k,v in result.items() if k!='observations'},indent=2))
for r in observations: print(r['record'], r['step_iter'],r['mse_per_behavior'],r['aggregate_mse_components'],r['mean_squared_euclidean_per_node'],r['author_eHistB'],r['max_abs_error_per_behavior'])
