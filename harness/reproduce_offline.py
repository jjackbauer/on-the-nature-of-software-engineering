#!/usr/bin/env python3
"""Replay constructive fixtures in a temporary copy, leaving frozen records intact."""
import hashlib, json, pathlib, shutil, sqlite3, subprocess, sys, tempfile

ROOT=pathlib.Path(__file__).resolve().parents[1]

def main():
    results=[]
    with tempfile.TemporaryDirectory(prefix="book-fixtures-") as tmp:
        workspace=pathlib.Path(tmp)/"experiments"
        shutil.copytree(ROOT/"experiments",workspace,ignore=shutil.ignore_patterns("__pycache__"))
        for f in sorted(workspace.glob("*_fixture.py")):
            completed=subprocess.run([sys.executable,str(f)],cwd=workspace,capture_output=True,text=True,timeout=120)
            expected=ROOT/"experiments"/(f.stem+"_result.json")
            actual=workspace/(f.stem+"_result.json")
            same=expected.is_file() and actual.is_file() and expected.read_bytes()==actual.read_bytes()
            results.append({"fixture":f.name,"exit_code":completed.returncode,"frozen_result_byte_match":same})
        finished=subprocess.run([sys.executable,str(workspace/"conceptual_agency.py"),"--selftest","--out",str(workspace/"verification.json")],cwd=workspace,capture_output=True,text=True,timeout=120)
        results.append({"fixture":"conceptual_agency selftest","exit_code":finished.returncode,"frozen_result_byte_match":(workspace/"verification.json").is_file() and (workspace/"verification.json").read_bytes()==(ROOT/"experiments/conceptual_agency_selftest.json").read_bytes()})
        frozen=json.loads((workspace/"sqlite_transfer_source.json").read_text())
        if sqlite3.sqlite_version!=frozen["sqlite_version"]:
            print(f"SQLite benchmark: NOT RUN; pinned {frozen['sqlite_version']}, runtime {sqlite3.sqlite_version}. Frozen records remain unchanged.")
        else:
            finished=subprocess.run([sys.executable,str(workspace/"sqlite_transfer_benchmark.py")],cwd=workspace,capture_output=True,text=True,timeout=120)
            results.append({"fixture":"sqlite_transfer_benchmark","exit_code":finished.returncode,"frozen_result_byte_match":(ROOT/"experiments/sqlite_transfer_benchmark_result.json").read_bytes()==(workspace/"sqlite_transfer_benchmark_result.json").read_bytes()})
    print(json.dumps(results,indent=2))
    print("Local replay only. No independent trial or live model work.")
    return 0 if all(r["exit_code"]==0 and r["frozen_result_byte_match"] for r in results) else 1

if __name__=="__main__":sys.exit(main())
