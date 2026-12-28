"""Consolidated B qualification. Python standard library; --historical also uses Node >=20.
Run from any working directory. Writes no historical files.
"""
from pathlib import Path
import subprocess, sys, json, argparse
ROOT=Path(__file__).resolve().parent
def run(cmd,cwd=None):
 return subprocess.run([str(x) for x in cmd],cwd=cwd,capture_output=True,check=True,timeout=300).stdout
def compare(got,ref,environment=()):
 a=json.loads(got);z=json.loads(ref.read_bytes())
 for k in environment:a.pop(k,None);z.pop(k,None)
 assert a==z,ref.name
 return {'semantic_equal':True,'byte_identical':got==ref.read_bytes()}
def main():
 p=argparse.ArgumentParser();p.add_argument('--historical',action='store_true');args=p.parse_args()
 out={}
 out['modular_and_observation']=compare(run([sys.executable,'-I',ROOT/'B3B4_protocol.py']),ROOT/'B3B4_protocol.json')
 out['graphs_extended']=compare(run([sys.executable,'-I',ROOT/'controls.py']),ROOT/'controls.json')
 out['independent']=compare(run([sys.executable,'-I',ROOT.parent/'contre-expertise-independante'/'experiences_B.py']),ROOT/'independent-replay.json')
 # Rail control imports exact historical rail via a path declared in source, standard Python.
 d=ROOT/'B1-B2';out['rail_extension']=compare(run([sys.executable,d/'controle_consolidation.py'],cwd=d),d/'consolidation-brut.json',('python','platform'))
 if args.historical:
  out['dot_historical']=compare(run([sys.executable,'-I',ROOT.parent/'dot'/'run_all.py']),ROOT/'dot-replay.json')
 print(json.dumps(out,sort_keys=True,indent=2))
if __name__=='__main__':main()
