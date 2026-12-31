"""Re-render only published numerical results; no fit or simulation."""
from pathlib import Path
import argparse
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
NAMES={'K_phys':'K seule','single':'Référence univariée','triplet':'K, travail, irréversibilité','stock_flux_invariant':'Stocks/flux (invariants)','stock_flux_origine':'Stocks/flux (+ potentiel absolu)','dissipation':'Conversion/dissipation','ratios_conversions':'Rapports énergétiques','energie_puissance':'K / puissance résultante','energie_puissance_log':'K / puissance + contraste log','mean':'Moyenne entraînement','persistance':'Persistance'}

def bars(ax,values,names,title,xlabel):
    v=values.reindex(names); colors=['#397d87' if x>=0 else '#bd6849' for x in v]
    ax.barh(np.arange(len(names)),v, color=colors);ax.set_yticks(np.arange(len(names)),[NAMES.get(x,x) for x in names]);ax.axvline(0,color='black',lw=.8);ax.set_title(title);ax.set_xlabel(xlabel);ax.grid(axis='x',alpha=.2)

def generate(out):
    r=pd.read_csv(out/'reconstruction.csv');q=r[(r.window==10)&(r.model=='nonlinear')&(r.subset=='all')];groups=[q[~q.task.str.startswith('cross_')],q[q.task.str.startswith('cross_')]];order=['ratios_conversions','dissipation','stock_flux_origine','stock_flux_invariant','triplet','energie_puissance','energie_puissance_log','K_phys','single']
    fig,axs=plt.subplots(2,2,figsize=(13,9),sharey=True); 
    for i,g in enumerate(groups):
        s=g.groupby('candidate')[['gain_complex_pct','gain_module_pct']].median();label='5 tests scénario/graine/campagne' if i==0 else '5 transferts campagne + robot inconnu'
        for j,k in enumerate(s.columns):bars(axs[i,j],s[k],order,label+' — '+('flux complexe' if j==0 else 'module moyen'),'Gain médian MAE (%)')
    fig.tight_layout();fig.savefig(out/'03_reconstruction.png',dpi=150);plt.close(fig)
    x=pd.read_csv(out/'prospective.csv');keys=['window','task'];base=x[x.candidate=='K_phys'][keys+['complex_mae','module_mae']].rename(columns={'complex_mae':'kc','module_mae':'ka'});z=x.merge(base,on=keys,validate='many_to_one');z['gc']=100*(1-z.complex_mae/z.kc);z['ga']=100*(1-z.module_mae/z.ka)
    order=['mean','persistance','ratios_conversions','energie_puissance','triplet','stock_flux_invariant','K_phys'];q=z.groupby('candidate')[['gc','ga','gain_complex_persistence_pct','gain_module_persistence_pct']].median()
    fig,axs=plt.subplots(2,2,figsize=(13,8),sharey=True)
    for ax,k,title in zip(axs.flat,['gain_complex_persistence_pct','gain_module_persistence_pct','gc','ga'],['Flux complexe versus persistance','Module moyen versus persistance','Flux complexe versus K seule','Module moyen versus K seule']):bars(ax,q[k],order,title,'Gain MAE médian (%)')
    fig.tight_layout();fig.savefig(out/'04_prospectif.png',dpi=150);plt.close(fig)
    w=pd.read_csv(out/'fenetres_energie_qualifiees.csv.gz',dtype={'campagne':str});q=w[w.window_s==10].copy();fig,axs=plt.subplots(1,2,figsize=(11,5),sharey=True)
    for ax,col,title in zip(axs,['bound_point_mean','bound_macro_rms'],['Borne intégrée (énergie et puissance instantanées)','Borne macroscopique (K moyenne et P RMS)']):
        for c,h in q.groupby('campagne'):ax.scatter(h[col],h.mean_b_abs_W_nat,s=9,alpha=.35,label='Campagne '+c)
        lim=max(q[col].max(),q.mean_b_abs_W_nat.max());ax.plot([0,lim],[0,lim],color='black',ls='--',label='égalité à la borne');ax.set(xlabel='Borne (W·nat)',title=title);ax.grid(alpha=.15)
    axs[0].set_ylabel('Module moyen de b (W·nat)');axs[0].legend(fontsize=8);fig.tight_layout();fig.savefig(out/'05_borne.png',dpi=150);plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=HERE/'resultats');generate(p.parse_args().out)
