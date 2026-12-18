"""Run at the repository root. Optional audit of archives preceding LAW-0291."""
import hashlib,subprocess as sp,zipfile,re
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

root='campaign/agent-a/'
head='dceabe4c8bc041054d082f1f0618ccb058747fd2'
sha=lambda b:hashlib.sha256(b).hexdigest()
git=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
files={s.split('\t',1)[1]:s.split()[2] for s in sp.check_output(['git','ls-tree','-r',head,root],text=True).splitlines()}
def solve(payload):
    assert b'(include' not in payload and b'(set-option :output' not in payload
    result=sp.run(['z3','-in','-T:20'],input=payload,capture_output=True)
    lines=result.stdout.decode().strip().splitlines()
    if result.returncode or len(lines)!=1 or lines[0] not in ['sat','unsat']:
        return 'other'
    return lines[0]
total=Counter()
print('LAW files manifest Lean SMT2 unsat sat other')
with ThreadPoolExecutor(max_workers=3) as pool:
    for n in range(192,291):
        label='LAW-%04d'%n
        archive=Path(root+'archives/'+label+'.zip')
        digest=archive.with_suffix('.sha256')
        for p in [archive,digest]:assert git(p.read_bytes())==files[str(p)]
        assert sha(archive.read_bytes())==digest.read_text().split()[0]
        with zipfile.ZipFile(archive) as Z:
            members={x[len(label)+1:]:Z.read(x) for x in Z.namelist() if not x.endswith('/')}
            assert all(x.startswith(label+'/') for x in Z.namelist())
            prefix=root+'studies/'+label+'/'
            expected={k[len(prefix):]:v for k,v in files.items() if k.startswith(prefix)}
            actual={k:git(v) for k,v in members.items()}
            assert actual==expected,label
            assert len(members)==len(Z.namelist())
            manifest=members['MANIFEST.sha256'].decode().splitlines()
            assert {line.split(None,1)[1].removeprefix("./") for line in manifest}==set(members)-{"MANIFEST.sha256"},label
            for line in manifest:
                h,k=line.split(None,1)
                assert h==sha(members[k.removeprefix('./')]),(label,k)
            scripts=[v for k,v in members.items() if k.endswith('.smt2')]
            lean=[v for k,v in members.items() if k.endswith('.lean')]
            counts=Counter(pool.map(solve,scripts))
            vals=[len(members),len(manifest),len(lean),len(scripts),counts['unsat'],counts['sat'],counts['other']]
            print(label,*vals,flush=True)
            total.update(dict(enumerate(vals)))
print('TOTAL',*[total[i] for i in range(7)])
