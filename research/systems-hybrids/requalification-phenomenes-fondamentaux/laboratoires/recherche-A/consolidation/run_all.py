"""Recette coordonnée Recherche A. Python 3 stdlib + Node>=20. Aucun réseau.
Lancer depuis n'importe où : python3 chemin/vers/consolidation/run_all.py.
Sorties de contrôle en dossier temporaire (pas d'écrasement historique).
"""
import json, pathlib, subprocess, tempfile, hashlib, sys
ROOT=pathlib.Path(__file__).resolve().parent
A=ROOT.parent; DOT=A/"dot"
def run(args,cwd=None,stdin=None):
    p=subprocess.run([str(x) for x in args],cwd=cwd,input=stdin,capture_output=True,check=True,timeout=180)
    return p.stdout
def parse(data): return json.loads(data)
def read(path): return parse(path.read_bytes())
def same(got,path):
    expected=path.read_bytes()
    assert parse(got)==parse(expected),f"Mismatch {path.name}"
    return {"sha1_git":hashlib.sha1(b"blob "+str(len(expected)).encode()+b"\0"+expected).hexdigest(),"byte_identical":got==expected,"json_equal":True}
def main():
    results={}
    for key,src,res in [
        ("A1","A1-compatibilite/a1.mjs","A1-compatibilite/resultat.json"),
        ("A2","A2-accessibilite/a2.mjs","A2-accessibilite/raw.json"),
        ("A3","A3-acquisition/laboratoire.mjs","A3-acquisition/resultats.json"),
        ("croise","validation/contre-expertise-croisee.mjs","validation/contre-expertise-croisee.json")]:
        results[key]=same(run(["node",DOT/src]),DOT/res)
    g=parse(run(["node",DOT/"A4-information-memoire/a4-causal-oracle.mjs"]))
    a4=DOT/"A4-information-memoire"
    results["A4"]={}
    for k in ("analytic","factorial","generated","heldout","computeCutoffs"):
        path=a4/"resultats-bruts"/(k+".json");raw=path.read_bytes()
        assert g[k]==parse(raw),k
        serialized=(json.dumps(g[k],ensure_ascii=False,separators=(",",":"))+"\n").encode()
        results["A4"][k]=same(serialized,path)
    s={k:g[k] for k in ("contract","totals","summary","policyRepresentation","factorialModel")};s["computeCutoffs"]={k:g["computeCutoffs"][k] for k in ("trials","statuses","divergence")}
    results["A4"]["summary"]=same((json.dumps(s,ensure_ascii=False,indent=2)+"\n").encode(),a4/"resultats-synthese.json")
    witness=run([sys.executable,"-I",A/"temoins-accessibles"/"experiences_A.py"]).decode()
    assert "Tous les contrôles témoins ont réussi." in witness
    results["temoins"]=witness
    results["ressorts"]=same(run([sys.executable,"-I",ROOT/"substrat-mecanique"/"ressorts.py"]),ROOT/"substrat-mecanique"/"ressorts.json")
    # Vérifications indépendantes, chaque vérificateur a son propre CLI. 
    with tempfile.TemporaryDirectory(prefix="labo-A-") as tmp:
        out=pathlib.Path(tmp)
        A1=ROOT/"A1-compatibilite"; A2=ROOT/"A2-accessibilite"; A3=ROOT/"A3-acquisition"; A4=ROOT/"A4-information-memoire"
        src1=DOT/"A1-compatibilite"/"a1.mjs"
        src4=DOT/"A4-information-memoire"/"a4-causal-oracle.mjs"
        got=run([sys.executable,"-I",A1/"a1_qualification.py"],stdin=run(["node",src1]))
        results["A1_independent"]=same(got,A1/"resultats.json")
        results["A1_mutations"]=same(run([sys.executable,"-I",A1/"mutations_a1.py",src1,A1/"a1_qualification.py"]),A1/"mutations.json")
        results["A2_independent"]=same(run(["node",A2/"verifier.mjs",DOT/"A2-accessibilite"/"raw.json"]),A2/"qualification.json")
        dest=out/"a3";run(["node",A3/"verification.mjs",DOT/"A3-acquisition"/"laboratoire.mjs",DOT/"A3-acquisition"/"resultats.json",dest])
        results["A3_independent"]=same((dest/"resultats.json").read_bytes(),A3/"resultats.json")
        for f in ("traces-holdout.jsonl","traces-neutral.jsonl"):
            assert (dest/f).read_bytes()==(A3/f).read_bytes(), f
            results["A3_"+f]={"byte_identical":True}
        results["A4_independent"]=same(run([sys.executable,"-I",A4/"audit_a4.py"],stdin=run(["node",src4])),A4/"audit-results.json")
        results["A4_mutations"]=same(run(["node",A4/"mutations-a4.mjs"],stdin=src4.read_bytes()),A4/"mutation-results.json")
    print(json.dumps(results,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
