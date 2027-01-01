from fractions import Fraction as F
import json
from pathlib import Path

def rank(matrix):
    a=[list(map(F,row)) for row in matrix]
    r=0
    for j in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]
        v=a[r][j]; a[r]=[t/v for t in a[r]]
        for i in range(len(a)):
            if i!=r:
                v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r
def gram(k):
    return [[sum(x*y for x,y in zip(a,b1)) for b1 in k] for a in k]
# x=(y_minus,u_minus,y_plus,u_plus)
L=[[1,1,0,0],[0,0,1,1]]
P=[[1,0,0,0],[0,0,1,0]]
N=[[0,1,0,-1]]
target=[-1,1,0,0]
target_ad=[-1,1,0,0,0]
aug=lambda a,t:[r+[v] for r,v in zip(a,t)]
r=rank(L+P); ra=rank(L+P+N)
assert r==rank(aug(L+P,target))==4
assert ra==4 and rank(aug(L+P+N,target_ad))==5
codim_free=rank(P)+rank(L)-rank(P+L)
codim_ad=rank(P)+rank(L+N)-rank(P+L+N)
assert (codim_free,codim_ad)==(0,1)
A=[[1,0,0],[0,1,0]];C=[[1,0,0],[0,0,1]]
ga=gram(A);gc=gram(C);assert ga==gc==[[1,0],[0,1]]
la=gram([r[2:] for r in A]);lc=gram([r[2:] for r in C]);assert la!=lc
out={'rank_without_adaptation':r,'rank_aug_without_adaptation':rank(aug(L+P,target)),'rank_adapted':ra,'rank_aug_adapted':rank(aug(L+P+N,target_ad)),'codim_free':codim_free,'codim_adapted':codim_ad,'gram_global':ga,'late_gram_A':la,'late_gram_C':lc,'status':'PASS'}
Path(__file__).with_name('contre_expertise_resultats.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
