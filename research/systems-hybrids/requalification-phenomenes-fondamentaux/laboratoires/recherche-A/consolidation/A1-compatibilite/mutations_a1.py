#!/usr/bin/env python3
"""Actual source mutation tests; never modify the historical files.
python3 mutations_a1.py ../../dot/A1-compatibilite/a1.mjs a1_qualification.py
"""
from pathlib import Path
import json, subprocess, sys
JS_MUTANTS=[
 ("strict-feasibility","if(f*X+g*Y>h*D)","if(f*X+g*Y>=h*D)","oracle disagreement",False),
 ("FM-elimination-sign","(-v)*r+c*w","(-v)*r-c*w","oracle disagreement",False),
 ("shared-lower-relaxation","-BigInt(l))","-BigInt(l)+1n)","E02 expected failure",False),
 ("tap-KCL-wrong-node","Ik=mul(R(k),V);","Ik=mul(R(k),U);","tap KCL",False),
 ("ignore-resource-constraint","const strict=O0(box(1,3,1,3),tasks);","const strict=O0(base,tasks);","resource restriction mismatch",True),
]
PY_MUTANTS=[
 ("sample-miss-as-NO","return 'NO' if complete else 'UNKNOWN'","return 'NO'","continuum sample tri-state"),
 ("clip-strict-boundary","start_ok,end_ok=ds<=0,de<=0","start_ok,end_ok=ds<0,de<0","domain empty/outside declared containing rectangle"),
]
def mutate(source,before,after):
    if source.count(before)!=1:raise AssertionError('mutation anchor not unique: '+before)
    return source.replace(before,after,1)
def run(js,py):
    results=[]
    for name,old,new,expected,check_python in JS_MUTANTS:
        proc=subprocess.run(['node','--input-type=module'],input=mutate(js,old,new),text=True,capture_output=True,check=False)
        node_exit=proc.returncode
        if check_python:
            if node_exit!=0:raise AssertionError('expected JS internal controls to pass the targeted mutation')
            proc=subprocess.run([sys.executable,'-c',py],input=proc.stdout,text=True,capture_output=True,check=False)
        caught=proc.returncode!=0 and expected in proc.stderr
        results.append(dict(id=name,before=old,after=new,nodeExit=node_exit,exit=proc.returncode,detector='independent Python' if check_python else 'historical Node',expectedDiagnostic=expected,caught=caught))
    for name,old,new,expected in PY_MUTANTS:
        proc=subprocess.run([sys.executable,'-c',mutate(py,old,new),'--witness-only'],text=True,capture_output=True,check=False)
        caught=proc.returncode!=0 and expected in proc.stderr
        results.append(dict(id=name,before=old,after=new,exit=proc.returncode,detector='independent Python',expectedDiagnostic=expected,caught=caught))
    if not all(row['caught'] for row in results):raise AssertionError(results)
    return dict(total=len(results),caught=sum(row['caught'] for row in results),results=results)
if __name__=='__main__':
    if sys.argv[1]=='--inline':
        inputs=json.loads(sys.argv[2]);js,py=inputs['js'],inputs['py']
    else:
        js,py=(Path(arg).read_text(encoding='utf-8') for arg in sys.argv[1:3])
    print(json.dumps(run(js,py),indent=2))
