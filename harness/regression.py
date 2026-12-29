#!/usr/bin/env python3
import pathlib, shutil, tempfile, subprocess, sys, json
ROOT=pathlib.Path(__file__).resolve().parents[1]
def check(root):
    p=subprocess.run([sys.executable,str(root/'harness/book.py'),'check'],capture_output=True,text=True,cwd=root)
    return p.returncode,p.stdout

def main():
    assert check(ROOT)[0]==0
    outcomes={}
    for name in ['unknown_citation','dependency_cycle','pending_and_resolved','missing_chapter']:
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'book'
            shutil.copytree(ROOT,p,ignore=shutil.ignore_patterns('.git','build','runs','__pycache__'))
            if name=='unknown_citation':
                f=p/'manuscript/chapters/01.md'; f.write_text(f.read_text()+'\n[999]\n')
            elif name=='dependency_cycle':
                f=p/'arguments/graph.json'; g=json.loads(f.read_text());g[0]['depends_on']=['P13'];f.write_text(json.dumps(g))
            elif name=='pending_and_resolved':
                f=p/'alignment/pending/A-001.md';f.parent.mkdir(exist_ok=True);f.write_text('synthetic conflict')
            elif name=='missing_chapter': (p/'manuscript/chapters/08.md').unlink()
            rc,out=check(p);assert rc!=0,name
            outcomes[name]={'rejected':True,'diagnostic':out.strip()}
    print(json.dumps(outcomes,indent=2))
if __name__=='__main__':main()
