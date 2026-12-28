"""Independent aggregation of raw B3/B4 results; not a second physical experiment."""
import gzip,json,hashlib
from pathlib import Path
from collections import Counter,defaultdict
base=Path(__file__).resolve().parent.parent
def stream(path):
    with gzip.open(base/path,'rt') as f:
        for row in f: yield json.loads(row)
def read(path): return json.loads((base/path).read_text())
def check(actual,reference):
    for k,v in actual.items():
        assert v==reference.get(k,0),(k,v,reference.get(k))
b3=defaultdict(Counter); status=defaultdict(lambda:defaultdict(Counter)); names=['service','portA','portB','redundant']
for r in stream('B3/observations-B3.jsonl.gz'):
    m=b3[r['corpus']]; m['rows']+=1
    for n,v in r['status'].items():
        s='FEASIBLE' if r['bounded'][n] is not None else ('OUTSIDE_CONTRACT' if r['unbounded'][n] is not None else 'UNREACHABLE_IN_MODEL')
        assert v==s;status[r['corpus']][n][s]+=1
    if 'service' in r['beforeF']:
        m['service_initial']+=1
        if 'service' in r['afterF']: m['service_preserved_immediately']+=1
        else:
            m['service_lost_initially']+=1
            if r['bounded']['service']:
                m['service_recovered_after_loss']+=1
                for n,tag in [('role_configuration','role_config'),('serial_configuration','serial'),('full_state','full')]:
                    m[f'service_recovered_{tag}_no']+=not bool(r['bounded'][n])
    start={n for n in names if r['before'][n] is not None};end={n for n in names if r['bounded'][n] is not None}
    m['available_options_before']+=len(start);m['available_options_after']+=len(end)
    m['lost_options']+=len(start-end);m['opened_options']+=len(end-start)
    m['nonempty_lost_rows']+=bool(start-end);m['nonempty_opened_rows']+=bool(end-start)
    if r['beforeF']:
        m['initial_nonempty_function_set']+=1
        if r['after_joint']['cost'] is None:
            m['original_joint_infeasible']+=1
            m['joint_original_impossible_all_separately_feasible']+=all(r['bounded'][n] is not None for n in r['beforeF'])
        else: m['original_joint_feasible']+=1
    if r['continuous_start_missing']:m['continuous_start_absent']+=1
    if r['continuous']:
        m['continuous_rows']+=1
        c=r['continuous']['bounded'];s=r['bounded']
        m['continuous_loses_target']+=any(s[n] is not None and c[n] is None for n in s)
        m['continuous_cost_increases']+=any(s[n] is not None and c[n] is not None and s[n]['cost']<c[n]['cost'] for n in s)
ref=read('B3/resultats.json')
for cohort,m in b3.items():
    check(m,ref[cohort])
    for n,counts in status[cohort].items():check(counts,ref[cohort]['targets_by_status'][n])
b4=defaultdict(Counter);rows={}
for x in stream('B4/raw.jsonl.gz'):
    cohort='exploration' if x['ctx'].startswith('e') else 'confirmation'
    m=b4[cohort];m['rows']+=1;m[x['status']]+=1
    assert x['id']==len(rows)
    r=x['resource'];key=(x['ctx'],(r['keys'],r['H'],r['C']),x['known'],x['reversible'],x['wait'],x['kind'],x['width'],x['O'])
    assert key not in rows;rows[key]=x['status']
    if x['status']=='OBSERVATION_INADMISSIBLE':
        assert not x['predictions'];continue
    m['admissible']+=1;m['offline_uniform']+=x['off']
    m['offline_only']+=x['off'] and x['status']!='GUARANTEED'
    m['offline_impossible']+=not x['off'] and x['status']!='GUARANTEED'
    if x['status']=='GUARANTEED':assert x['certReplay'] and x['certReplay']['fail']==0
    for p in x['predictions']:
        count=Counter(cell[2] for cell in p['cells'])
        m['claim_cells']+=count['YES']+count['NO'];m['abstention_cells']+=count['UNKNOWN'];m['yes_cells']+=count['YES'];m['no_cells']+=count['NO']
        assert p['falseCertificates']==0
ref=read('B4/summary.json')
for co,m in b4.items():check(m,ref['statistics'][co])
contr=defaultdict(lambda:defaultdict(Counter))
for k,v in rows.items():
    co='exploration' if k[0].startswith('e') else 'confirmation'
    pairs=[]
    if k[5:7]==('continuity',2): pairs.append(('width3_vs_width2',k[:6]+(3,)+k[7:]))
    if k[1]==(2,2,2):pairs.append(('effort_horizon_2_to_3',(k[0],(2,3,3))+k[2:]))
    for name,k1 in pairs:
        m=contr[co][name];w=rows[k1];m['pairs']+=1
        if 'OBSERVATION_INADMISSIBLE' in (v,w):
            m['one_or_both_unavailable']+=1;m['old_unavailable_new_guaranteed']+=v=='OBSERVATION_INADMISSIBLE' and w=='GUARANTEED'
        else:
            m['comparable']+=1;m['same']+=v==w;m['improves']+=v=='NO_GUARANTEE' and w=='GUARANTEED';m['degrades']+=v=='GUARANTEED' and w=='NO_GUARANTEE'
for co,vs in contr.items():
    for name,m in vs.items():check(m,ref['contrasts'][co][name])
print(json.dumps({'B3':b3,'B4':b4,'B4_matched_contrasts':contr,'mismatches':0,'raw_sha256':{f:hashlib.sha256((base/f).read_bytes()).hexdigest() for f in ['B3/observations-B3.jsonl.gz','B4/raw.jsonl.gz']}},indent=2))
