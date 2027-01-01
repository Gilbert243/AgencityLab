"""Reconstruct sampled inputs from public mirror; verify original Git blob hashes."""
import hashlib,json,urllib.request
from pathlib import Path
P=Path(__file__).parent/'pendule'
records=json.loads((P/'provenance.json').read_text())
base='https://raw.githubusercontent.com/bulletphysics/tiny-differentiable-simulator/master/data/ibm-double-pendulum/original/dpc_dataset_csv/'
for r in records:
    with urllib.request.urlopen(base+r['file'],timeout=60) as response:
        content=response.read()
    sha=hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
    if sha!=r['sha']: raise ValueError('Source changed: '+r['file'])
    rows=content.decode().strip().splitlines()
    assert len(rows)==r['rows']
    (P/r['file']).write_text('\n'.join(rows[::10])+'\n')
