"""Build the notebook and execute verification cells in Python (not a Jupyter kernel)."""
from pathlib import Path
import contextlib,io,json
DIRECTORY=Path(__file__).resolve().parent
cells=[]
def md(s):cells.append({'cell_type':'markdown','metadata':{},'source':s.splitlines(keepends=True)})
def code(s):cells.append({'cell_type':'code','metadata':{},'execution_count':None,'outputs':[],'source':s.splitlines(keepends=True)})
md('# Agencité et composition physique — investigation 02\nNotebook de reproduction et lecture des preuves. Les scripts exécutés constituent l’exécution de référence. `RECOMPUTE=False` vérifie les artefacts enregistrés ; `True` relance intégralement l’expérience et les analyses si les deux archives sources sont placées dans un répertoire accessible. Aucun changement de b ni des paramètres des campagnes.')
code('''from pathlib import Path
import json, hashlib, subprocess, sys, zipfile
import numpy as np
import pandas as pd
ROOT=Path.cwd()
RESULTS=ROOT/'resultats'
# Configurer ces chemins si RECOMPUTE=True.
RECOMPUTE=False
ARCHIVES=ROOT
sources={'analyse_conjointe_campagnes_001_002.zip':('resultats/observations_fusionnees.parquet','6b0e76650db15e310aa8228a1d0ee95ccaaddd97aa83bfa2a0f3a2ba8c6bfbd2'), 'analyse_macroscopique_agencite.zip':('resultats/bilans_fenetres.csv','39b37f89534332877fdbf922d06d33abf7e4e40c15d0271f7acee4d0f03aab03')}
if RECOMPUTE:
    inp=ROOT/'entrees_reproduction';inp.mkdir(exist_ok=True)
    for name,(member,expected) in sources.items():
        target=inp/Path(member).name
        with zipfile.ZipFile(ARCHIVES/name) as z: target.write_bytes(z.read(member))
        assert hashlib.sha256(target.read_bytes()).hexdigest()==expected
    subprocess.run([sys.executable,'experience_direction.py','--out',str(RESULTS)],check=True)
    args=['--parquet',str(inp/'observations_fusionnees.parquet'),'--windows',str(inp/'bilans_fenetres.csv'),'--out',str(RESULTS)]
    subprocess.run([sys.executable,'composition.py',*args],check=True)
    subprocess.run([sys.executable,'verifier.py',*args],check=True)
    subprocess.run([sys.executable,'figures.py','--out',str(RESULTS)],check=True)
print('Lecture des résultats conservés; reproduction complète via RECOMPUTE= True.')''')
md('## 1. Contre-exemple : histoires scalaires d’énergie identiques')
code('''a=pd.read_csv(RESULTS/'experience_direction.csv')
p=pd.read_csv(RESULTS/'bornes_identifiabilite.csv')
assert len(a)==65 and len(p)==130 and a.max_energy_trace_diff.max()==0
assert sum(p.complex_integral_distance>1e-6)==129
print(a.loc[a.setting.eq(3),['orientation','B_re','B_im','B_abs','mean_K','work_in','work_out']].to_string(index=False))
print(p.loc[p.setting.eq(3)&p['first'].eq('parallel'),['second','worst_case_complex_error_lower','worst_case_module_error_lower']].to_string(index=False))''')
md('![Flux distincts](resultats/01_directions_b.png)\n\n![Énergie et puissance identiques](resultats/02_bilans_identiques.png)')
code('''v=pd.read_csv(RESULTS/'inverse_dissipation.csv')
assert v.B_abs.nunique()==v.B_re.nunique()==v.B_im.nunique()==1
print(v[['gamma_kg_s','B_abs','work','heat','entropy']].to_string(index=False))''')
md('## 2. Identité énergie-puissance et borne macroscopique\nLa preuve et ses hypothèses sont détaillées dans RAPPORT.md. On distingue la cinétique centrée, reconstruite à partir de la position, de la cinétique physique instantanée enregistrée.')
code('''m=json.loads((RESULTS/'manifest_data.json').read_text());assert m['windows_rebuilt']==6395 and m['replayed_b_max']==0 and m['max_b_upper_violation']==0 and m['conditional_lower_max_violation']==0
print(json.dumps(m,indent=2,ensure_ascii=False))
bounds=pd.read_csv(RESULTS/'bornes_fenetres.csv',dtype={'campagne':str});print(bounds.loc[bounds.subset.eq('all'),['campagne','window_s','n','mean_b_W_nat','mean_macro_rms_upper','thermal_proxy_exceeds_b']].to_string(index=False))''')
md('![Bornes](resultats/05_borne.png)')
md('## 3. Reconstruction et prospective, partitions bloquées\nLes modèles ne modifient pas la théorie et ne constituent pas des lois physiques.')
code('''s=pd.read_csv(RESULTS/'synthese_stress.csv');q=s[s.scope.eq('10s_main')&s.subset.eq('all')];print(q[['candidate','gain_complex_pct_median','gain_module_pct_median']].round(3).to_string(index=False));v=pd.read_csv(RESULTS/'prospective_vs_K.csv');print(v.groupby('candidate')[['gain_complex_vs_K','gain_module_vs_K']].median().round(3).to_string())
check=json.loads((RESULTS/'verification_resultats.json').read_text());assert check['reconstruction_metric_rows_checked']==1080 and check['prospective_metric_rows_checked']==56;print(json.dumps(check,indent=2))''')
md('![Reconstructions](resultats/03_reconstruction.png)\n\n![Prédictions prospectives](resultats/04_prospectif.png)\n\nConclusion : une borne de définition conditionnelle et une impossibilité de reconstruire b à partir des historiques énergétiques scalaires considérés ; les modèles empiriques demeurent conditionnels. Voir [rapport consolidé](RAPPORT.md).')
context={'__name__':'__notebook__'};n=0
for cell in cells:
 if cell['cell_type']=='code':
  n+=1;src=''.join(cell['source']);compiled=compile(src,f'notebook-cell-{n}','exec');buf=io.StringIO()
  with contextlib.redirect_stdout(buf):exec(compiled,context)
  cell['execution_count']=n;cell['outputs']=[{'output_type':'stream','name':'stdout','text':buf.getvalue().splitlines(keepends=True)}]
nb={'cells':cells,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python','version':'3.12.16'},'qualification':'Cinq cellules de lecture/vérification ou configuration exécutées par Python; pas de noyau Jupyter. Scripts complets exécutés séparément.'},'nbformat':4,'nbformat_minor':5}
# Stable cell IDs for nbformat 4.5.
for i,c in enumerate(cells):c['id']=f'macro-{i:02d}'
(DIRECTORY/'analyse_compositions_physiques.ipynb').write_text(json.dumps(nb,ensure_ascii=False,indent=1)+'\n')
print(f'{n} cellules exécutées en Python, notebook JSON écrit.')
