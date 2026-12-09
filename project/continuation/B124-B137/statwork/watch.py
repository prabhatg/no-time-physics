"""Start the next statistical intervention only after inspecting its public predecessor."""
import json
import subprocess
import time
from pathlib import Path
from make import ROOT,freeze,score
workspace=ROOT.parent
def git(*args):
    return subprocess.check_output(['git','-C',str(workspace/'repo'),*args],text=True)
bridges={
120:('G386','closed-loop drive work','The existence of a regenerative closed-drive control motivates cycling the external field back to zero and comparing two reversible kernels against both a work identity and a material clock.'),
125:('T337','conditioned quantum readout','The dependence of a selected return on its reading motivates feeding a noisy recorded bit into the subsequent drive and scoring the information-corrected work identity.'),
130:('G412','recovery after broad drive','Conditional work recovery motivates reversing entire finite protocols, comparing every forward and reverse path probability, and auditing affordable returns against the issued population.'),
135:('T362','material-dependent recoil','The material-specific gain test motivates changing the symmetric exchange exposure under a neighboring spectator while retaining its strain-sensitive end reader and microscopic reversibility.')}
import sys
if len(sys.argv) != 2:
    raise SystemExit("Supply one verified continuation batch number as an argument.")
for n,(identifier,theme,bridge) in bridges.items():
    if n != int(sys.argv[1]):
        continue
    if (ROOT/f'B{n}'/f'B{n}.json').is_file():continue
    flag=workspace/'publish'/f'verified-B{n-1}.json'
    while True:
        time.sleep(.5)
        if not flag.is_file():continue
        try: prev=json.loads(flag.read_text())
        except json.JSONDecodeError:continue
        if len(prev['original_archives'])!=5 or git('rev-parse','HEAD').strip()!=prev['commit']:
            continue
        checkpoint=git('show',f"{prev['commit']}:docs/theory-after-B{n-1}.md")
        finding=next((line for line in checkpoint.splitlines() if line.startswith('**'+identifier+' ')),None)
        if not finding:raise ValueError(f'missing {identifier} predecessor result')
        context=f'B{n-1} reported this {theme} intervention: '+finding.split('**')[2].split(' [')[0].strip()
        branch=bridge
        print(f'B{n} prior read: {context[:255]}',flush=True)
        if n!=120:
            old=json.loads((ROOT/f'B{n-5}'/f'B{n-5}.json').read_text())
            context+=f" The previous exclusion-chain batch B{n-5} yielded "+old['studies'][0]['finding']
        if 'failed' in finding.lower() or 'unresolved' in finding.lower():
            branch+=' The previous unresolved response makes the negative symmetry and closure channels primary interpretation limits here.'
        freeze(n,prev['commit'],context+' '+branch)
        score(n)
        print(f'B{n} SCORED AND CLEAN',flush=True)
        break
