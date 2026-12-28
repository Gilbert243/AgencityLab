"""Metadata/mask audit of exact corrected TSS repository. No synthesis."""
from pathlib import Path
import sys, hashlib
from subprocess import check_output
import numpy as np
from scipy.io import whosmat,loadmat
root=Path(sys.argv[1]); base=root/'MLsys'
head=check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
assert head=='4ace1dedd582d4aa7ec7f86d44a601f8e2c1fabf'
print('commit',head)
files=list(base.rglob('*.mat'))
print('model files',len(files),'bytes',sum(p.stat().st_size for p in files))
print('25 folders:',', '.join(sorted(p.name for p in base.iterdir())))
masks=('X','X0','Xm','Sigma_c','Sigma_u','Xplus','Xmin','X0plus','X0min','Xmplus','Xmmin','Y','G')
for case in ('TL_1','TL_2','TL_3','TL_4','TL_5','C1_r','C1','C10_r'):
    print('\nCASE',case)
    for p in sorted((base/case).glob('*.mat')):
        print(p.name,p.stat().st_size,'SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
        print(' ',whosmat(p))
        if case.startswith('TL_') or case=='C1_r':
            z=loadmat(p,variable_names=[*masks,'transplus','transmin'])
            print('  masks nonzero',{k:int(np.count_nonzero(v)) for k,v in z.items() if k in masks},
                  'trans+/-',{k:v.shape for k,v in z.items() if k in ('transplus','transmin')})
print('audit only; no Matlab or synthesis executed')
