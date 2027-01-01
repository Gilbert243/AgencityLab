from pathlib import Path
import pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
o=Path(__file__).resolve().parent/'resultats';r=pd.read_csv(o/'conditional_cca.csv')
fig,axs=plt.subplots(1,2,figsize=(11,4));ca=r[r.scenario.str.contains('_to_')].copy()
for kind,g in ca.groupby('kind'):
 axs[0].scatter(g.train_corr,g.test_corr,label='Conditionnelle' if kind=='physics_conditioned' else 'Sans conditionnement')
axs[0].plot([-1,1],[-1,1],'k--',alpha=.4);axs[0].legend();axs[0].set(xlabel='Corrélation canonique entraînement',ylabel='Corrélation transfert')
z=r[r.kind=='physics_conditioned'];sc=axs[1].scatter(z.test_corr,z.mean_relative_residual_rmse_change,c=z.w,cmap='viridis',alpha=.7);fig.colorbar(sc,ax=axs[1],label='Fenêtre (s)');axs[1].axhline(0,color='k');axs[1].axvline(.5,color='gray',ls='--');axs[1].set(xlabel='Corrélation conditionnelle test',ylabel='Variation relative RMSE (4 sorties)')
fig.tight_layout();fig.savefig(o/'diagnostic.png',dpi=150);plt.close(fig)
