from pathlib import Path
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
r=Path(__file__).parent/'resultats'
a=pd.read_csv(r/'stress_reversal.csv');d=pd.read_csv(r/'dissipative_circular_balance.csv')
fig,axs=plt.subplots(1,2,figsize=(11,4.4))
for h,g in a[a.period_s==4].groupby('dt_s'):
    axs[0].plot(g.axis_ratio,g.A_module_rms_W_nat,'o-',label=f'h = {h:g} s')
axs[0].set(title='Hamiltonien : aucune production d’entropie',xlabel='Rapport des demi-axes',ylabel='Écart RMS des modules de b (W·nat)')
axs[0].grid(alpha=.25);axs[0].legend()
g=d[(d.dt_s==.0125)&(d.E_J==24)]
axs[1].plot(g.entropy_J_K,g.A_module_rms_W_nat,'o-',color='#a65c30',label='Écart RMS sous inversion')
axs[1].set(title='Orbite circulaire entretenue : dissipation réelle',xlabel='Entropie du milieu par cycle (J/K)',ylabel='Écart RMS des modules de b (W·nat)',ylim=(0,1e-12))
axs[1].axhline(0,color='gray',lw=.7);axs[1].grid(alpha=.25);axs[1].text(.005,8e-13,'Moyenne |b| = 0,634 W·nat\nÉcart au plancher numérique',fontsize=10);fig.tight_layout();fig.savefig(r/'fleche_entropie.png',dpi=150);plt.close(fig)
