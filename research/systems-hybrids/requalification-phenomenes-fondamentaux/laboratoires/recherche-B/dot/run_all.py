"""Run Research B qualification without network. Python stdlib + Node >=20.
From this folder: python3 run_all.py. Historical raw files are not overwritten.
"""
from pathlib import Path
import subprocess,sys,json,tempfile,hashlib
ROOT=Path(__file__).resolve().parent
def run(args):return subprocess.run([str(x) for x in args],check=True,capture_output=True,timeout=240).stdout
def check(got,path,platform_fields=()):
    expected=path.read_bytes()
    a=json.loads(got);z=json.loads(expected)
    for k in platform_fields:a.pop(k,None);z.pop(k,None)
    assert a==z,path.name
    return {"json_equal_except_environment_metadata":True,"byte_identical":got==expected,"sha1_git_reference":hashlib.sha1(b"blob "+str(len(expected)).encode()+b"\0"+expected).hexdigest()}
def main():
    paths=[ROOT/"B1-possibilites-futures"/"rail.py",ROOT/"B3-preservation-restauration"/"b3.mjs",ROOT/"B4-predictibilite-information"/"b4.mjs"]
    commands=[[sys.executable,"-I",paths[0]],["node",paths[1]],["node",paths[2]]]
    out=[run(x) for x in commands]
    refs=[paths[0].with_name("resultat-brut.json"),paths[1].with_name("b3-output.json"),paths[2].with_name("b4-output.json")]
    result={k:check(x,p,("python","platform") if k=="B1B2" else ()) for k,x,p in zip(("B1B2","B3","B4"),out,refs)}
    with tempfile.TemporaryDirectory(prefix="labo-B-") as tmp:
        files=[Path(tmp)/f"raw{i}.json" for i in range(3)]
        for p,x in zip(files,out):p.write_bytes(x)
        result["cross"]=check(run([sys.executable,"-I",ROOT/"validation"/"controle.py",*files]),ROOT/"validation"/"controle.json")
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
