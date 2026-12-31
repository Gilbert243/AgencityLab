from pathlib import Path
import argparse
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
NAMES={'net_energy_J':'Énergie nette future','thermal_delta_J':'Énergie interne future','regen_event':'Récupération > 1 J','contact_event':'Contact futur'}
COMP={'gain_vs_physics_compact4':'4 classiques','gain_vs_physics_pca4_gram':'ACP 4','gain_vs_physics_gram_history':'Gram complet','gain_add_agency_to_gram':'Ajout b au Gram'}

def run(out):
 w=pd.read_csv(out/'comparaison_embeddings.csv');g=w[(w.horizon==5)&(w.kind=='nonlinear')&~w.task.str.startswith('cross_campaign_robot_')]; fig,axs=plt.subplots(2,2,figsize=(11,7),sharex=True)
 for ax,(target,label) in zip(axs.flat,NAMES.items()):
  q=g[g.target==target];med=np.array([q[c].median() for c in COMP]);mi=np.array([q[c].min() for c in COMP]);ma=np.array([q[c].max() for c in COMP]);y=np.arange(len(COMP));ax.barh(y,med,color=['#397d87' if x>=0 else '#b65f42' for x in med]);ax.errorbar(med,y,xerr=np.stack([med-mi,ma-med]),fmt='none',ecolor='black',capsize=3);ax.set_yticks(y,list(COMP.values()));ax.axvline(0,color='black',lw=.8);ax.axvline(10,color='#888',ls='--',lw=.8);ax.set_title(label+f' ({len(q)} partitions)');ax.set_xlabel('Gain médian de b / comparateur (%)');ax.grid(axis='x',alpha=.15)
 fig.tight_layout();fig.savefig(out/'04_utilite_prediction.png',dpi=150);plt.close(fig)
 r=pd.read_csv(out/'metriques.csv');g=r[(r.horizon==5)&(r.kind=='nonlinear')&~r.task.str.startswith('cross_campaign_robot_')];choices=['physics','physics_agency','physics_compact4','physics_pca4_gram','physics_tensor12','physics_raw_history','physics_gram_history','physics_gram_agency'];names=['Physique seule','+ β et Θ','+ 4 classiques','+ ACP 4','+ tensoriel 12','+ historique brut','+ Gram complet','+ Gram et β/Θ'];fig,axs=plt.subplots(2,2,figsize=(12,8),sharey=True)
 for ax,(target,label) in zip(axs.flat,NAMES.items()):
  a=g[g.target==target].groupby('candidate').gain_vs_physics_pct.median().reindex(choices);y=np.arange(len(choices));ax.barh(y,a,color=['#397d87' if x>=0 else '#b65f42' for x in a]);ax.set_yticks(y,names);ax.axvline(0,color='black',lw=.7);ax.set(title=label,xlabel='Gain médian vs physique seule (%)');ax.grid(axis='x',alpha=.15)
 fig.tight_layout();fig.savefig(out/'05_comparaison_classique.png',dpi=150);plt.close(fig)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=HERE/'resultats');a=p.parse_args();run(a.out)
