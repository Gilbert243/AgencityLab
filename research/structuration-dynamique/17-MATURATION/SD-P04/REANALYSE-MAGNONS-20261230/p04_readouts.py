"""Independent analysis of Heins et al. RODARE archive. No hardware claim."""
import hashlib, itertools, json, sys, zipfile
import numpy as np

path = sys.argv[1]
with open(path,'rb') as fp:
    md5=hashlib.md5(fp.read()).hexdigest()
assert md5=="ce72242c3b15279f7f887030bc32ba4f"
z=zipfile.ZipFile(path)
profiles=[]
checks=[]
for name in sorted(z.namelist()):
    if not name.startswith("Fig4/") or "/capacity_" not in name:
        continue
    c=np.loadtxt(z.open(name),delimiter=",")
    m=np.loadtxt(z.open(name.replace("capacity_","correlation_memory_")),delimiter=",")
    p=np.loadtxt(z.open(name.replace("capacity_","correlation_parity_")),delimiter=",")
    assert np.array_equal(m[:,0],p[:,0]) and np.array_equal(m[:,0],np.arange(len(m)))
    assert m.shape[1]==c.shape[0]+1 and p.shape[1]==c.shape[0]+1
    mc=m[1:11,1:].sum(axis=0); pc=p[1:11,1:].sum(axis=0)
    diff=max(np.max(np.abs(mc-c[:,1])),np.max(np.abs(pc-c[:,2])))
    diff19=max(np.max(np.abs(m[1:20,1:].sum(axis=0)-c[:,1])),np.max(np.abs(p[1:20,1:].sum(axis=0)-c[:,2])))
    checks.append({"file":name,"n":len(c),"max_abs_diff_1_10":float(diff),"max_abs_diff_1_19":float(diff19)})
    for j,row in enumerate(c):
        profiles.append({"file":name,"bin":float(row[0]),"capacity":[float(mc[j]),float(pc[j])],"archive_capacity_1_19":[float(x) for x in row[1:]],"stm":m[1:11,j+1].tolist(),"pc":p[1:11,j+1].tolist()})
def crossed_pairs(relative,profile_gap,include_extra=False):
    total=0;different=0;crossed=[]
    for a,b in itertools.combinations(profiles,2):
        if "/spectral_output/" not in a["file"] or "/timetraces_output/" not in b["file"]:
            if "/spectral_output/" not in b["file"] or "/timetraces_output/" not in a["file"]: continue
            a,b=b,a
        if not include_extra and ("equivalent" in b["file"]): continue
        ca=np.array(a["capacity"]);cb=np.array(b["capacity"])
        if np.any(np.abs(ca-cb)/np.maximum(np.maximum(ca,cb),1e-12)>relative):continue
        total+=1
        da=np.r_[np.array(a["stm"][:5])-b["stm"][:5],np.array(a["pc"][:5])-b["pc"][:5]]
        if np.max(np.abs(da))>profile_gap:
            different+=1
            k=int(np.argmax(np.abs(da)))
            crossed.append({"spectral":{"file":a["file"],"bin":a["bin"],"capacity":a["capacity"]},"temporal":{"file":b["file"],"bin":b["bin"],"capacity":b["capacity"]},"task":"STM" if k<5 else "PC","delay":k%5+1,"a":(a["stm"] if k<5 else a["pc"])[k%5],"b":(b["stm"] if k<5 else b["pc"])[k%5],"gap":float(da[k]),"crosses":bool(da.min()<-profile_gap and da.max()>profile_gap)})
    return {"relative_capacity_tolerance":relative,"absolute_profile_gap":profile_gap,"matched":total,"non_equivalent":different,"examples":sorted(crossed,key=lambda x:abs(x["gap"]),reverse=True)[:6]}
out={"archive_md5":md5,"checks":checks,"profiles_count":len(profiles),"pair_comparison":[crossed_pairs(r,g) for r in [.025,.05,.1] for g in [.05,.1]],"profiles":profiles}
# Raw BLS spectrum reconstruction, independent of authors' scoring files.
pre="Fig2/all_positions_integrated/full_range/"
t=np.loadtxt(z.open(pre+"time_axis.dat")); f=np.loadtxt(z.open(pre+"freq_axis.dat"))
u=np.frombuffer(z.read("input_sequency.txt"),dtype=np.uint8)
assert set(np.unique(u))=={65,66}
u=(u==65).astype(float)
# Fixed offset and duration from the authors' plot-spectra_per_pulse.py.
offset=70; length=14
raw=np.loadtxt(z.open(pre+"data.dat"),delimiter=",")
assert raw.shape==(len(t),len(f))
pulse=raw[offset:offset+len(u)*length,:].reshape(len(u),length,len(f))
assert pulse.shape==(2000,14,380)
out["raw_shape"]=list(raw.shape)
out["pulse_alignment_train"]={
    "A_8.9GHz":float(np.corrcoef(u[10:1460],pulse[10:1460,:,np.abs(f-8.9)<.15].mean(axis=(1,2)))[0,1]),
    "B_7.4GHz":float(np.corrcoef(u[10:1460],pulse[10:1460,:,np.abs(f-7.4)<.15].mean(axis=(1,2)))[0,1])
}
# Match total output dimensionality, not bandwidth, sampling hardware, energy, or processing latency.
centers=[9,7.5,6,5.4,5.1,5.0,4.5,3.9,3.6,3.0,2.5] # archive filenames, 11 rather than article text's 10
mode=np.stack([pulse[:,:,np.abs(f-c)<.15].mean(axis=2) for c in centers],axis=-1)
spec=pulse[:,:, (f>=1.9)&(f<=10)].mean(axis=1)
fits={}
predictions={}
for bins in (2,7,14):
    temporal=mode.reshape(len(u),14//bins,bins,len(centers)).mean(axis=2).reshape(len(u),-1)
    dim=temporal.shape[1]
    spectral=np.stack([x.mean(axis=1) for x in np.array_split(spec,dim,axis=1)],axis=1)
    for label,X in [('T',temporal),('F',spectral)]:
        # Delay 1..10, readout fitted on each declared training interval, test never used to choose settings.
        targets=[]
        for lag in range(1,11):
            shifted=np.roll(u,lag);targets.append(shifted)
        for lag in range(1,11):
            targets.append(np.mod(sum(np.roll(u,k) for k in range(lag+1)),2))
        Y=np.stack(targets,axis=1)
        for nt,nv in ((1450,500),(1550,400)):
            train=slice(10,10+nt);test=slice(10+nt,10+nt+nv)
            Xtr=X[train];mu=Xtr.mean(axis=0);sig=Xtr.std(axis=0);sig[sig==0]=1
            Z=np.c_[np.ones(len(X)),(X-mu)/sig]
            B=np.linalg.lstsq(Z[train],Y[train],rcond=None)[0]
            yp=Z[test]@B;yt=Y[test]
            scores=[float(np.corrcoef(yp[:,j],yt[:,j])[0,1]**2) for j in range(20)]
            name=f"{label}_dim{dim}_train{nt}_test{nv}"
            predictions[name]=(yp,yt)
            fits[name]={"dim":dim,"stm":scores[:10],"pc":scores[10:],"capacity":[sum(scores[:10]),sum(scores[10:])]}
out["raw_fits"]=fits
# Paired circular block bootstrap of fixed held-out predictions, exploratory.
# Resample all 20 target series jointly; no re-training and no independent physical replicate.
rng=np.random.default_rng(20261230)
boot={}
for dim in (11,22,77):
    for nt,nv in ((1450,500),(1550,400)):
        ft,yt=predictions[f"F_dim{dim}_train{nt}_test{nv}"]
        tt,yt2=predictions[f"T_dim{dim}_train{nt}_test{nv}"]
        assert np.array_equal(yt,yt2)
        key=f"dim{dim}_train{nt}_test{nv}"
        def r2(x,y):
            x=x-x.mean(axis=0);y=y-y.mean(axis=0)
            return (np.sum(x*y,axis=0)**2)/(np.sum(x*x,axis=0)*np.sum(y*y,axis=0))
        point=r2(tt,yt)-r2(ft,yt)
        boot[key]={"point_T_minus_F":point.tolist(),"intervals":{}}
        for block in (10,20,40):
            arr=[]
            for _ in range(500):
                idx=((rng.integers(0,nv,size=(nv+block-1)//block)[:,None]+np.arange(block)[None,:])%nv).ravel()[:nv]
                arr.append(r2(tt[idx],yt[idx])-r2(ft[idx],yt[idx]))
            # Percentile pointwise intervals, no family-wise protection.
            boot[key]["intervals"][str(block)]={"lower":np.quantile(arr,.025,axis=0).tolist(),"upper":np.quantile(arr,.975,axis=0).tolist()}
out["paired_fixed_prediction_bootstrap"]=boot
print(json.dumps(out,indent=2,allow_nan=False))
