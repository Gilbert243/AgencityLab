"""Aggregate-only reproduction of published PLOS ONE supplementary tables.
Usage: python reproduce.py DIRECTORY > results.json
Obtain s004.zip and s005.zip from publisher URLs in the accompanying report.
No participant-level records are exported.
"""
import sys, hashlib, io, zipfile, json
from pathlib import Path
import scipy
import numpy as np
from scipy import stats
import openpyxl

base = Path(sys.argv[1] if len(sys.argv)>1 else '.')
expected = {'s004.zip':'8da83c18be6d9f7ec28d6b7343bbb54e0b1c6b2a20857457c11aac3789db06e9',
            's005.zip':'353a6d2864fae83e5eb885b8ec4dc12209d840c6e5c3e8bd8e3a8668e83a43bb'}
def workbook(name):
    raw=(base/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==expected[name]
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.namelist())==1
        return openpyxl.load_workbook(io.BytesIO(z.read(z.namelist()[0])),read_only=True,data_only=True)
meta=workbook('s004.zip')
data=workbook('s005.zip')
def matrix(sheet,start,width):
    rows=list(data[sheet].values)[start-1:start+11]
    assert [r[0] for r in rows]==list(range(1,13)), sheet
    return np.asarray([r[1:width+1] for r in rows],dtype=float)
def summary(x):
    return {'mean':np.mean(x,axis=0).tolist(),'sem':stats.sem(x,axis=0).tolist()}
def paired(x,y,comparisons):
    d=x-y;n=len(d);t=stats.ttest_rel(x,y)
    ci=stats.t.interval(.95,n-1,loc=d.mean(),scale=stats.sem(d))
    return {'difference_mean':float(d.mean()), 'sem':float(stats.sem(d)),
            'ci95_unadjusted':[float(v) for v in ci], 'p_unadjusted':float(t.pvalue),
            'p_sidak':float(-np.expm1(comparisons*np.log1p(-t.pvalue))),
            'n_positive':int(sum(d>0)), 'n_negative':int(sum(d<0)), 'n_zero':int(sum(d==0))}
def rm_anova(x):
    n,k=x.shape
    grand=x.mean()
    treatment=n*np.sum((x.mean(axis=0)-grand)**2)
    err=np.sum((x-x.mean(axis=0)-x.mean(axis=1,keepdims=True)+grand)**2)
    f=(treatment/(k-1))/(err/((n-1)*(k-1)))
    return {'F':float(f),'df':[k-1,(n-1)*(k-1)],'p_uncorrected':float(stats.f.sf(f,k-1,(n-1)*(k-1)))}
m=matrix('Net Metabolic Rate',2,5)
e=matrix('Elec Power',2,3)
p=matrix('Mech Power',2,3)
eff=matrix('Efficiency',2,3)
h=matrix('HAMS',3,5)
q=matrix('QUADS',63,5)
cost=matrix('COH & TCOH',3,6)
# Verify the published sheet's efficiencies and cost arithmetic without reconstructing body mass.
assert np.max(abs(e/p*100-eff))<1e-10
# Ratios cancel unknown participant mass. Where both nonzero, the reported COH:TCOH ratio
# should agree with the corresponding normalized metabolic differences (rounded by authors).
dw=m[:,2:]-m[:,1:2];dn=m[:,2:]-m[:,0:1]
# check COH and TCOH with cross-product scaled by electrical power; no division by tiny metabolic differences
lhs=cost[:,:3]*dn;rhs=cost[:,3:]*dw
# no row-level values exported
cost_consistency={'max_abs_cross_product_residual':float(np.max(abs(lhs-rhs))),
                  'sign_agreement_COH':int(np.sum(np.sign(cost[:,:3])==np.sign(dw))),
                  'sign_agreement_TCOH':int(np.sum(np.sign(cost[:,3:])==np.sign(dn)))}
out={'source_sha256':expected,'n_paired':12,'n_mod_below_normal_and_high_above_normal':int(sum((m[:,3]<m[:,0])&(m[:,4]>m[:,0]))),'conditions_metabolic':['Normal','Weighted','Low','Mod','High'],
     'conditions_power':['Low','Mod','High'],'workbook_sheets':data.sheetnames,
     'net_metabolic_rate_W_kg':summary(m),
     'change_pct_normal':summary(100*(m[:,2:]-m[:,0:1])/m[:,0:1]),
     'change_pct_weighted':summary(100*(m[:,2:]-m[:,1:2])/m[:,1:2]),
     'electrical_W':summary(e),'mechanical_removed_W':summary(p),'efficiency_pct':summary(eff),
     'published_COH_TCOH_values':summary(cost),'cost_ratio_check':cost_consistency,
     'mechanical_minus_load_electrical_W':summary(p-e),
     'hamstrings_mod_change_pct_normal':summary(100*(h[:,3]-h[:,0])/h[:,0]),
     'anova':{'metabolic':rm_anova(m),'electrical':rm_anova(e),'mechanical':rm_anova(p),'hamstrings':rm_anova(h)},
     'paired':{'mod_minus_normal_metabolic':paired(m[:,3],m[:,0],10),
               'high_minus_normal_metabolic':paired(m[:,4],m[:,0],10),
               'mod_minus_weighted_metabolic':paired(m[:,3],m[:,1],10),
               'high_minus_weighted_metabolic':paired(m[:,4],m[:,1],10),
               'high_minus_mod_metabolic':paired(m[:,4],m[:,3],10),
               'high_minus_mod_load_electrical':paired(e[:,2],e[:,1],3),
               'high_minus_mod_mechanical':paired(p[:,2],p[:,1],3),
               'high_minus_mod_quads_late':paired(q[:,4],q[:,3],10)},
     'versions':{'python':sys.version.split()[0],'numpy':np.__version__,'openpyxl':openpyxl.__version__,'scipy':scipy.__version__}}
print(json.dumps(out, indent=2, allow_nan=False))
