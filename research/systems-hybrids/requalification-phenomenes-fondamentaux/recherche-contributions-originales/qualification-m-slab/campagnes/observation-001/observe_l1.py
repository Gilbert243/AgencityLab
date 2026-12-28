"""Preregistered 096547e. New finite corpus on qualified L1. No physical or streaming optimum claim."""
import sys,importlib.util,json,hashlib
from pathlib import Path
from random import Random
from collections import Counter
p=Path(sys.argv[1]);out=Path(sys.argv[2]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='ef7b93ceeb4434d17d3c89066f21107c2f386e2ffd0683f848fce478f0424d8b'
sp=importlib.util.spec_from_file_location('l1',p);L=importlib.util.module_from_spec(sp);sp.loader.exec_module(L)
rows=[];agg={}
for split,n,seed in [('exploration',80,99271),('confirmation',48,99272)]:
 rng=Random(seed)
 for j in range(n):
  family=j%4;hs=[]
  for i in range(8):
   v=[rng.randrange(256) for _ in range(6)]
   if family==1:v=[x|1 for x in v]
   elif family==2:v=v[:4]+v[:2]
   elif family==3:v=v[:3]+[v[0]|v[3],v[1]|v[4],v[2]|v[5]]
   hs.append(v)
  suff=[1<<i for i in range(8)]+[rng.randrange(256) for _ in range(6)]
  for label,q in [('weak',[255]),('diverse',suff)]:
   c=agg.setdefault(f'{split}|{family}|{label}',Counter());prev=None
   for t in range(1,7):
    h=[v[:t] for v in hs];olds=[L.intersect_masks(v,255) for v in h];obs=[(x&-x).bit_length()-1 if x else -1 for x in olds];r=L.finite_instance(8,h,q,obs,100000);s=L.conditional_finite(8,h,q,obs,100000)
    if r['upper']:
     assert r['status']=='YES_EXACT';c['current_summary_sufficient']+=r['current_summary_sufficient'];c['exact']+=1;c['old_regions_sum']+=len(set(olds)-{0});c['classes_sum']+=r['upper'];c['global_bits_sum']+=r['additional_fixed_message_bits'][1];c['extra_bits_sum']+=s['fixed_extra_bits_interval'][1];c['decoder_witness_bits_sum']+=r['decoder_witness_index_bits'];c['eligible_histories']+=len(r['eligible']);c['infeasible_suffix_cells']+=sum(not x for rr in r['suffix_cells'] for x in rr);c['computed_blocks']+=r['oracle_work']['unique_block_tests'];c['computed_dp']+=r['oracle_work']['dp_states'];
     if prev is not None:
      oldn,oldelig=prev;c['class_increases']+=r['upper']>oldn;c['class_decreases']+=r['upper']<oldn;c['class_decreases_same_eligible_count']+=r['upper']<oldn and len(r['eligible'])==oldelig
     prev=(r['upper'],len(r['eligible']))
    else:c['no_eligible']+=1;prev=None
    if j%20==0 and t in (1,6):
     v,_=L.brute_partition(8,h,q);assert v==r['upper'];c['independent_partitions']+=1
    rows.append({'split':split,'seed':seed,'family':family,'j':j,'t':t,'scenario_history':h,'suffix_type':label,'suffixes':q,'current':obs,'global':r,'conditional':s})
structured={};hs=[[1|(1<<i)] for i in range(8)]
for label,q in [('universal',[255]),('singletons',[1<<i for i in range(8)]),('excludes_anchor',[254]),('all',[255,254]+[1<<i for i in range(8)])]:
 r=L.finite_instance(8,hs,q,[0]*8);v,_=L.brute_partition(8,hs,q);assert v==r['upper'];structured[label]=r
# Separate M-SLAB adversarial control, not counted in new nonselected frequencies.
slab=L.slab_test(4)
result={'summary':{k:dict(v) for k,v in agg.items()},'structured':structured,'adversarial_mslab':slab,'rows':rows};(out/'L1-observations.json').write_text(json.dumps(result,separators=(',',':'))+'\n');print(json.dumps({'summary':result['summary'],'structured':{k:v['upper'] for k,v in structured.items()},'mslab_T4':slab['result']['upper'],'rows':len(rows)},indent=2))
