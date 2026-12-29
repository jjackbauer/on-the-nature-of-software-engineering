"""Compare a voice-only revision to a Git baseline. No semantic certification."""
import argparse, pathlib, re, subprocess, sys
import book

def compare(base):
    def original(p):
        return subprocess.check_output(['git','show',base+':'+str(p)],cwd=book.ROOT)
    errors=[]
    for p in ['arguments/graph.json','research/evidence.json','manuscript/references.md',
              'manuscript/order.json','manuscript/appendices.md']:
        if original(p)!=(book.ROOT/p).read_bytes():
            errors.append('Substantive review required for '+p)
    if subprocess.run(['git','diff','--quiet',base,'--','alignment/decisions'],cwd=book.ROOT).returncode:
        errors.append('Review changed alignment decisions')
    if not book.read('manuscript/preface.md').splitlines()[4].startswith('Ricardo Medeiros —'):
        errors.append('Review public byline')
    for chapter in book.load('manuscript/order.json'):
        n=chapter['chapter']
        path='manuscript/chapters/'+n+'.md'
        old=original(path).decode()
        new=book.read(path)
        for key,pat in [('citations',r'\[\d+[^\]]*\]'),('headings',r'(?m)^#+ .*')]:
            if re.findall(pat,old)!=re.findall(pat,new):
                errors.append(path+' changed '+key)
        if 'Editorial voice • editorial mandate' not in book.packet(n):
            errors.append('Missing charter in packet '+n)
    return errors

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',help='Commit immediately before the editorial revision')
    args=parser.parse_args()
    base=subprocess.check_output(['git','rev-parse','--verify','--end-of-options',args.base+'^{commit}'],cwd=book.ROOT,text=True).strip()
    errors=compare(base)
    if errors:
        sys.exit('\n'.join(errors))
    print('Voice-only comparison passed. Meaning and style require a reader.')
