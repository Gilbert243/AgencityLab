"""Retrieve official source data by immutable Git blob SHA. No raw data duplicated."""
import base64,csv,hashlib,io,json,math,os,urllib.request
from pathlib import Path
from collections import defaultdict
OUT=Path(__file__).resolve().parent/'ants'
for item in json.loads((OUT/'provenance.json').read_text()):
    sha=item['sha']; url=f'https://api.github.com/repos/antnavteam/ant_visual_prediction/git/blobs/{sha}'
    headers={'Accept':'application/vnd.github+json','User-Agent':'AgencityLab-reproduction'}
    if os.environ.get('GITHUB_TOKEN'):headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers)) as response:
        obj=json.load(response)
    raw=base64.b64decode(obj['content'])
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
    bins=defaultdict(list);num=0
    for r in csv.DictReader(io.StringIO(raw.decode('utf-8-sig')),delimiter=';'):
        t,x,y=map(float,[r['time_sec'],r['X'],r['Y']])
        bins[math.floor(t*10)].append((x,y));num+=1
    assert num==item['raw_rows'] and len(bins)==item['bins']
    with (OUT/Path(item['path']).name).open('w') as out:
        w=csv.writer(out);w.writerow(['t_s','x','y','n'])
        for k,v in sorted(bins.items()):
            w.writerow([k/10,sum(x for x,y in v)/len(v),sum(y for x,y in v)/len(v),len(v)])
