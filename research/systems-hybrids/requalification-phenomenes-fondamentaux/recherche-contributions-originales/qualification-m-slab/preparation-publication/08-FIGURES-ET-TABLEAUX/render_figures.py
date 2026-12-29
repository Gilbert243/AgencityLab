import sys,json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
src,out=map(Path,sys.argv[1:3]);out.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','svg.fonttype':'none','pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':130})
blue,orange,gray='#176D9C','#B35C18','#555555'
def save(fig,name):
    for ext in ('svg','pdf','png'):
        fig.savefig(out/f'{name}.{ext}',bbox_inches='tight',dpi=300 if ext=='png' else 130)
    plt.close(fig)
f,a=plt.subplots(figsize=(5.5,3.8));u=np.linspace(-.7,.7,1500);limit=np.full_like(u,1/8);floor=np.full_like(u,-1/8)
for sigma,col,lab in [(1,blue,'Historical bit 0'),(-1,orange,'Historical bit 1')]:
    low=np.maximum(floor,sigma*u+1/4);a.plot(u,sigma*u+1/4,c=col,lw=1.6,label=lab);a.fill_between(u,low,limit,where=low<=limit,color=col,alpha=.3);a.scatter([-sigma/2],[0],c=col,marker='o',zorder=4)
a.axhline(1/8,c=gray,ls='--',lw=1,label='Common suffix');a.axhline(-1/8,c=gray,ls='--',lw=1);a.axvspan(-1/8,1/8,color='0.7',alpha=.18);a.set(xlim=(-.7,.7),ylim=(-.23,.52),xlabel='u = x − mᵢ',ylabel='Qᵢ(x, y)');a.legend(loc='upper center',fontsize=8);save(f,'fig01-construction')
T=np.arange(1,65);N=2*T;M=40*N*N+4*N+4;L=64*N*N+16;f,a=plt.subplots(figsize=(5.3,3.5));a.loglog(T,1/(M+1),c=blue,label='Real, one suffix slab');a.loglog(T,2/(2*M+L),c=orange,ls='--',label='Real, two suffix slabs');a.loglog(T,6/M,c='#24754A',ls='-.',label='Integer grid, either suffix');a.set(xlabel='T (historical slabs)',ylabel='Critical relaxation η');a.grid(True,which='both',alpha=.18);a.legend(fontsize=8);save(f,'fig02-thresholds')
l=json.loads((src/'L1-execution.txt').read_text());rs=list(l['summary'].values());down=sum(r.get('class_decreases',0) for r in rs);same=sum(r.get('class_decreases_same_eligible_count',0) for r in rs);assert (down,same)==(286,61)
d=json.loads((src/'audit-live/diagnostic-audit.json').read_text())['groups_including_ineligible']; names=['params','approx','full','archive'];label=['Parameters','Approximate','Full history','Archive'];good=[d[f'{k}|unbounded|adequate']['joint'] for k in names];short=[d[f'{k}|unbounded|short']['joint'] for k in names];assert good==[24,36,48,48] and short==[0]*4
f,(a,bx)=plt.subplots(1,2,figsize=(8.7,3.5),gridspec_kw={'width_ratios':[1,1.3]});a.barh([0],[down-same],color=blue,label='Histories removed');a.barh([0],[same],left=[down-same],color=orange,label='Promised cells removed');a.text((down-same)/2,0,str(down-same),ha='center',va='center',c='white');a.text(down-same+same/2,0,str(same),ha='center',va='center',c='white');a.set(xlim=(0,down),ylim=(-.7,.7),yticks=[],xlabel='Observed class decreases',title='A. Change of contract');a.legend(loc='upper center',fontsize=7);a.text(0,-.58,'0 under a common promise',fontsize=8)
y=np.arange(len(label));bx.barh(y,good,color=blue,height=.45,label='H = δ');bx.scatter(short,y,c=orange,marker='x',s=36,label='H = δ−1',zorder=4);bx.set(yticks=y,yticklabels=label,xlim=(-2,54),xlabel='Joint successes / 48',title='B. Paired diagnostic');bx.invert_yaxis();bx.legend(loc='upper center',bbox_to_anchor=(.5,-.22),ncol=2,fontsize=8);[bx.text(n+.8,j,str(n),va='center',fontsize=8) for j,n in enumerate(good)];f.tight_layout();save(f,'fig03-observation')
T=np.arange(1,257);N=2*T;w=np.ceil(np.log2(N))+np.ceil(np.log2(N*N))
f,a=plt.subplots(figsize=(5.3,3.5));a.plot(T,T,c=blue,label='Persistent memory lower bound T');a.step(T,w,where='post',c=orange,label='One explicit grid witness encoding');a.set(xlabel='T (historical slabs)',ylabel='Bits',xlim=(1,256));a.legend(fontsize=8);a.grid(alpha=.17);save(f,'fig04-memory')
