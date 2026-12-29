"""Executable source investigation. Python stdlib, real SQLite engine."""
import sqlite3, json
from pathlib import Path
CLAIMS=('foreign_key','exact_unique','case_unique','nonnegative')
DEPS={'foreign_key':('fk',),'exact_unique':('unique',),'case_unique':('unique','nocase'),'nonnegative':('check',)}
SOURCE=dict(fk=True,unique=True,nocase=True,check=True)
def connect(context, ignore=False):
    db=sqlite3.connect(':memory:')
    db.execute('PRAGMA foreign_keys='+str(int(context['fk'])))
    db.execute('PRAGMA ignore_check_constraints='+str(int(ignore)))
    db.executescript('CREATE TABLE parent(id INTEGER PRIMARY KEY); CREATE TABLE child(pid REFERENCES parent(id)); CREATE TABLE names(n TEXT COLLATE '+('NOCASE' if context['nocase'] else 'BINARY')+(' UNIQUE' if context['unique'] else '')+'); CREATE TABLE amounts(n INTEGER '+('CHECK(n>=0)' if context['check'] else '')+');')
    return db

def probe(context, claim, ignore=False):
    db=connect(context,ignore)
    setup,sql={'foreign_key':(None,"INSERT INTO child VALUES(9)"),'exact_unique':("INSERT INTO names VALUES('x')","INSERT INTO names VALUES('x')"),'case_unique':("INSERT INTO names VALUES('x')","INSERT INTO names VALUES('X')"),'nonnegative':(None,"INSERT INTO amounts VALUES(-1)")}[claim]
    try:
        if setup: db.execute(setup)
        try: db.execute(sql); return False
        except sqlite3.IntegrityError: return True
    finally: db.close()

def main():
    result={'sqlite_version':sqlite3.sqlite_version,'context':SOURCE,'claims':{k:probe(SOURCE,k) for k in CLAIMS},'dependencies':DEPS,'probe_count':len(CLAIMS)}
    Path(__file__).with_name('sqlite_transfer_source.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__': main()
